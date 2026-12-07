"""The four pages shown from the sidebar."""

import os
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv

from ui import blog, brand, how_it_works, components, documents, history, runner


def _start():
    """Runs before the page redraws, so controls can be disabled during a run."""
    topic = st.session_state.get("topic", "").strip()
    if topic:
        st.session_state.pending = topic
    else:
        st.session_state.topic_missing = True


def new_research(pending):
    load_dotenv()
    brand.header()

    # Keep the topic when the user visits another page and comes back
    if "topic" not in st.session_state:
        st.session_state.topic = st.session_state.get("last_topic", "")

    with st.form("research"):
        input_column, button_column = st.columns([3, 1.15], vertical_alignment="center")
        input_column.text_input(
            "Research topic",
            key="topic",
            max_chars=500,
            icon=":material/search:",
            label_visibility="collapsed",
            placeholder="Enter your research topic...  e.g. Latest trends in Artificial Intelligence",
        )
        button_column.form_submit_button(
            "Generate Research Report",
            icon=":material/auto_awesome:",
            type="primary",
            on_click=_start,
            disabled=bool(pending),
            width="stretch",
        )

    if st.session_state.pop("topic_missing", False):
        st.warning("Please enter a research topic.")

    brand.chips()

    uploader_key = f"docs_files_{st.session_state.get('docs_n', 0)}"
    run = None if pending else st.session_state.get("run")

    upload_column, process_column = st.columns([1, 1.25], gap="medium")

    # Left: reference documents
    with upload_column, st.container(border=True, height=470, key="docs"):
        brand.panel_title("Reference documents", "Optional")
        st.file_uploader(
            "Reference documents",
            type=documents.ALLOWED,
            accept_multiple_files=True,
            key=uploader_key,
            label_visibility="collapsed",
            disabled=bool(pending),
        )
        st.caption(
            "Drag files here or select Upload. They are given to the writer as extra "
            f"source material alongside the web research. Up to {documents.MAX_FILES} files."
        )

    # Right: progress through the four stages
    with process_column, st.container(border=True, height=470, key="process"):
        brand.panel_title("Research Process", "Real-time progress")
        step_slot = st.empty()

    message_slot = st.empty()

    # Below both: the generated report
    with st.container(border=True, key="report"):
        title_column, download_column = st.columns([2, 1], vertical_alignment="center")
        with title_column:
            brand.panel_title("Research Report")
        button_slot = download_column.empty()
        preview_slot = st.empty()

    how_it_works.how_it_works()
    blog.blog_section()

    components.stepper(step_slot, run["status"] if run else components.new_status())

    if not pending:
        components.download_button(button_slot, run, key="download")
        if run:
            with message_slot.container():
                if "error" in run["result"]:
                    components.error_panel(run["result"]["error"])
                for note in run.get("doc_warnings", []):
                    st.warning(note)
        if run:
            with preview_slot.container():
                st.caption(run["topic"])
                components.report_tabs(run)
        else:
            with preview_slot.container():
                brand.empty_report(
                    "Your research report will appear here",
                    "once the process is complete.",
                )
        return

    # ----- a run is in progress -----
    st.session_state.last_topic = pending
    st.session_state.pop("run", None)
    components.download_button(button_slot, None, key="download_waiting")
    with preview_slot.container():
        brand.empty_report("Research in progress", "Please keep this page open. Your report appears here when it is ready.")
    shown = {"report": False}

    def on_update(live):
        components.stepper(step_slot, live["status"])

        # Show the report as soon as it exists, while the critic is still working
        if live["result"].get("report") and not shown["report"]:
            shown["report"] = True
            components.download_button(button_slot, live, key="download_live")
            with preview_slot.container():
                components.show_markdown(live["result"]["report"])

    reference = documents.read_files(st.session_state.get(uploader_key))
    finished = runner.execute(pending, on_update, reference)

    st.session_state.run = finished

    if finished["result"].get("report"):
        try:
            history.save(finished)
        except OSError as e:
            st.session_state.notice = f"The report could not be saved to history: {e}"

    st.rerun()  # redraw with the finished result and controls enabled


def _stats(run: dict) -> str:
    report = run["result"].get("report", "")
    parts = [
        f"{len(report.split()):,} words" if report else "No report",
        f"{len(run['references'])} sources",
    ]
    if run.get("documents"):
        parts.append(f"{len(run['documents'])} documents")
    return " · ".join(parts)


def _delete(name: str):
    history.delete(name)
    st.session_state.pop("history_selected", None)


def history_page():
    brand.page_head("HISTORY", "Saved reports", "Reports you generated are stored on this computer.")
    items = history.load_all()

    if not items:
        brand.empty_card("No saved reports yet", "Completed reports appear here automatically.")
        return

    runs = dict(items)
    if st.session_state.get("history_selected") not in runs:
        st.session_state.history_selected = next(iter(runs))
    selected = st.session_state.history_selected

    list_column, detail_column = st.columns([1, 2.2], gap="medium")

    with list_column, st.container(border=True, height=640, key="histlist"):
        st.caption(f"{len(runs)} saved")
        for name, run in runs.items():
            when = datetime.fromisoformat(run["created"]).strftime("%d %b %Y, %H:%M")
            title = run["topic"] if len(run["topic"]) <= 46 else run["topic"][:45] + "…"
            st.button(
                title,
                key=f"hist_{name}",
                type="primary" if name == selected else "secondary",
                on_click=st.session_state.__setitem__,
                args=("history_selected", name),
                width="stretch",
            )
            st.caption(f"{when} · {_stats(run)}")

    run = runs[selected]
    with detail_column, st.container(border=True, key="histdetail"):
        head, download, delete = st.columns([2.4, 1.3, 1], vertical_alignment="center")
        head.markdown(f"**{run['topic']}**")
        head.caption(datetime.fromisoformat(run["created"]).strftime("%d %b %Y, %H:%M") + " · " + _stats(run))
        components.download_button(download.empty(), run, key=f"history_download_{selected}")
        delete.button("Delete report", on_click=_delete, args=(selected,), width="stretch", key="history_delete")

        if "error" in run["result"]:
            st.warning("This run stopped before all stages finished.")

        components.report_tabs(run)


def about_page():
    brand.page_head(
        "ABOUT", "How Mentora works",
        "Four specialised agents work in sequence. Each one passes its output to the next.",
    )

    stages = [
        ("01", "Web Search", "A search agent uses Tavily to find recent, relevant sources."),
        ("02", "Content Extraction", "A reader agent scrapes the most relevant pages with BeautifulSoup."),
        ("03", "Report Generation", "A writer combines the research into a structured report."),
        ("04", "Critical Review", "A critic scores the report and suggests improvements."),
    ]
    for row in (stages[:2], stages[2:]):
        for column, (number, title, text) in zip(st.columns(2, gap="medium"), row):
            with column:
                brand.card(f'<span class="num">{number}</span> {title}', f"<p>{text}</p>")

    brand.card(
        "Built with",
        '<div class="tags"><span>Streamlit</span><span>LangChain</span><span>Gemini</span>'
        "<span>Tavily</span><span>BeautifulSoup</span></div>",
        "AI-generated reports can contain errors. Check important facts against the sources.",
    )


def _status_row(name: str, ok: bool) -> str:
    pill = '<span class="pill ok">Configured</span>' if ok else '<span class="pill bad">Missing</span>'
    return f'<div class="kv"><code>{name}</code>{pill}</div>'


def settings_page():
    brand.page_head(
        "SETTINGS", "Configuration",
        "Current setup, read only. Edit <code>.env</code> or <code>agents.py</code>, then restart the app.",
    )
    load_dotenv()

    keys_column, model_column = st.columns(2, gap="medium")

    with keys_column:
        rows = "".join(_status_row(n, bool(os.getenv(n))) for n in ("GEMINI_API_KEY", "TAVILY_API_KEY"))
        brand.card("API keys", rows, "Key values are never shown. A configured key is not checked for validity.")

    with model_column:
        try:
            from agents import llm

            brand.card("Language model", f'<div class="kv"><code>{llm.model}</code></div>',
                       "Change the model name in agents.py.")
        except Exception as e:
            brand.card("Language model", '<div class="kv"><span class="pill bad">Could not load</span></div>')
            components.error_panel(f"{type(e).__name__}: {e}")

    saved = len(history.load_all())
    brand.card(
        "Storage",
        f'<div class="kv"><span>Saved reports</span><b>{saved}</b></div>'
        f'<div class="kv"><span>Folder</span><code>{history.FOLDER.name}/</code></div>',
        "Reports stay on this computer. On Streamlit Cloud they are temporary.",
    )