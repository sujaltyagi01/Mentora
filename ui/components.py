"""Reusable display pieces. Nothing here calls the research pipeline."""

import re
from html import escape

import streamlit as st

# (state key used by pipeline.py, stage name, activity text)
STAGES = [
    ("search_results", "Web Search", "Search agent is finding sources"),
    ("scraped_content", "Content Extraction", "Reader agent is reading selected pages"),
    ("report", "Report Generation", "Writer is drafting the report"),
    ("feedback", "Critical Review", "Critic is reviewing the report"),
]

STATE_LABELS = {
    "pending": "Pending",
    "running": "In Progress",
    "done": "Completed",
    "failed": "Failed",
}

STAGE_TEXT = {
    "search_results": "Finding relevant sources...",
    "scraped_content": "Extracting information from sources...",
    "report": "Creating structured report...",
    "feedback": "Validating results...",
}


def new_status() -> dict:
    return {key: "pending" for key, _, _ in STAGES}


def stepper(slot, status: dict):
    """Draw the four connected stage cards into an st.empty() slot."""
    items = []

    for number, (key, name, _) in enumerate(STAGES, start=1):
        state = status[key]
        mark = {"done": "✓", "failed": "!", "running": ""}.get(state, number)
        items.append(
            f'<li class="{state}"><span class="dot" aria-hidden="true">{mark}</span>'
            f'<div class="card"><div class="text"><b>{name}</b>'
            f"<small>{STAGE_TEXT[key]}</small></div>"
            f"<em>{STATE_LABELS[state]}</em></div></li>"
        )

    slot.markdown(f'<ol class="steps">{"".join(items)}</ol>', unsafe_allow_html=True)


def parse_overall(feedback: str):
    """Read 'Overall Score: X/10' from the critic's reply. None if it is not there."""
    match = re.search(r"Overall\s+Score\W*(\d+(?:\.\d+)?)\s*/\s*10", feedback or "", re.I)
    return float(match.group(1)) if match else None


def show_markdown(text: str):
    # Escape "$" so amounts such as $5 are not rendered as maths
    st.markdown(text.replace("$", "\\$"))


def friendly_error(message: str) -> str:
    checks = [
        (r"\b503\b|UNAVAILABLE", "The Gemini model is busy. Wait a little and try again, or change the model in agents.py."),
        (r"\b429\b|RESOURCE_EXHAUSTED", "Rate limit or quota reached. Wait, or check your limits in Google AI Studio."),
        (r"\b404\b|NOT_FOUND", "Model not found. Check the model name in agents.py."),
        (r"\b40[13]\b|API.?[Kk]ey|API_KEY|PERMISSION_DENIED", "There is an API key problem. Check the keys in your .env file."),
        (r"ModuleNotFoundError", "A Python package is missing. Install the project requirements."),
        (r"Recursion limit", "An agent took too many steps. Try a more specific topic."),
        (r"[Tt]imed? ?out|Timeout|DEADLINE", "The request timed out. Check your connection and try again."),
    ]
    for pattern, advice in checks:
        if re.search(pattern, message):
            return advice
    return "The research run stopped. See the technical details."


def error_panel(message: str):
    st.error(friendly_error(message))
    with st.expander("Technical details"):
        st.code(message, language=None, wrap_lines=True)


def file_slug(topic: str) -> str:
    slug = re.sub(r"[^\w]+", "-", topic.lower()).strip("-")
    return slug[:50] or "research"


def report_markdown(run: dict) -> str:
    """The writer's report, followed by the links the tools actually returned."""
    text = run["result"]["report"].strip()
    rows = [
        f"- <{r['url']}>" + ("" if r["found"] or r["read"] else " (not verified)")
        for r in run["references"]
        if r["cited"] or r["read"]
    ]
    if rows:
        text += "\n\n---\n\n## Source references\n\n" + "\n".join(rows)
    if run.get("documents"):
        text += "\n\n## Reference documents\n\n" + "\n".join(f"- {n}" for n in run["documents"])
    return text + "\n"


def download_button(slot, run: dict, key: str):
    ready = bool(run and run["result"].get("report"))
    slot.download_button(
        "Download Markdown",
        icon=":material/download:",
        data=report_markdown(run) if ready else "",
        file_name=f"{file_slug(run['topic']) if ready else 'report'}.md",
        mime="text/markdown",
        disabled=not ready,
        on_click="ignore",
        width="stretch",
        key=key,
    )


def sources_list(references: list):
    if not references:
        st.caption("No sources have been captured.")
        return

    for number, ref in enumerate(references, start=1):
        notes = []
        if ref["cited"]:
            notes.append("Cited in report")
        if ref["found"]:
            notes.append("Search result")
        if ref["read"]:
            notes.append("Page read")
        if ref["read"] is False:
            notes.append("Page could not be read")
        if not ref["found"] and not ref["read"]:
            notes.append("Not verified, check before relying on it")

        with st.container(border=True):
            # st.text keeps titles and URLs exactly as received
            st.text(f"{number}. {ref['title']}")
            st.caption(" · ".join(notes))
            st.link_button("Open source", ref["url"])


def report_tabs(run: dict):
    result = run["result"]
    report_tab, review_tab, source_tab, notes_tab = st.tabs(
        ["Report", "Critical review", "Sources", "Research notes"]
    )

    with report_tab:
        if result.get("report"):
            show_markdown(result["report"])
        else:
            st.caption("No report was produced in this run.")

    with review_tab:
        if result.get("feedback"):
            score = parse_overall(result["feedback"])
            if score is not None:
                st.progress(min(score / 10, 1.0), text=f"Overall score: {score:g}/10")
            show_markdown(result["feedback"])
            st.caption(
                "This score is an AI judgement of the report text. It does not guarantee "
                "factual accuracy, so check important claims against the sources."
            )
        else:
            st.caption("No review is available.")

    with source_tab:
        sources_list(run["references"])

    with notes_tab:
        for title, key in [("Search results", "search_results"),
                           ("Extracted content", "scraped_content")]:
            with st.expander(title):
                if result.get(key):
                    show_markdown(result[key])
                else:
                    st.caption("Not available.")
        if run.get("warnings"):
            with st.expander(f"Tool warnings ({len(run['warnings'])})"):
                for warning in run["warnings"]:
                    st.text(warning)
        if run.get("documents"):
            with st.expander(f"Reference documents ({len(run['documents'])})"):
                for name in run["documents"]:
                    st.text(name)