"""'How Mentora Works': a text-based, editorial explanation of the research workflow."""

import streamlit as st

HEADING = "How Mentora Works"
SUBTITLE = "Turning research questions into meaningful insights through an intelligent multi-agent AI workflow."

INTRO = (
    "Mentora is an AI-powered multi-agent research and reporting system designed to automate the "
    "process of web research, information extraction, content analysis, and report generation. "
    "Instead of relying on a single AI model, Mentora uses specialized agents that collaborate to "
    "complete different stages of the research process."
)

# Words wrapped in <b> are shown in the orange accent colour
STAGES = [
    (
        "Web Research &amp; Discovery",
        "When a user enters a research topic, Mentora initiates its <b>Search Agent</b>, which uses "
        "web search capabilities to discover relevant websites, articles, and information sources "
        "related to the given topic.",
    ),
    (
        "Intelligent Content Extraction",
        "The <b>Reader Agent</b> processes the discovered sources, extracts meaningful information, "
        "and filters out irrelevant content. It prepares the collected research material for the "
        "next stage.",
    ),
    (
        "AI-Powered Report Generation",
        "The <b>Writer Agent</b> takes the extracted information and transforms it into a structured "
        "research report. It organizes the findings into meaningful sections with explanations and "
        "supporting references.",
    ),
    (
        "Critical Evaluation &amp; Quality Review",
        "The <b>Critic Agent</b> reviews the generated report by evaluating its relevance, clarity, "
        "completeness, and overall quality. This additional evaluation stage helps improve the "
        "reliability and quality of the final output.",
    ),
]

CLOSING = (
    "From discovering information across the web to generating structured research reports, Mentora "
    "brings multiple intelligent agents together to make research more organized, efficient, and "
    "accessible."
)

CSS = """
<style>
.hw { max-width: 860px; margin: 4.5rem auto 2rem; padding: 0 .5rem; }
.hw-label { font-family: "JetBrains Mono", ui-monospace, Consolas, monospace; font-size: .72rem; font-weight: 700;
    letter-spacing: .2em; text-transform: uppercase; color: var(--orange, #FF8500); }
.hw h2.hw-title { margin: .6rem 0 .9rem; padding: 0; font-size: clamp(2rem, 4.5vw, 3rem); font-weight: 800; line-height: 1.1; letter-spacing: -.02em; color: #fff; }
.hw-sub { margin: 0 0 2.2rem; max-width: 640px; font-size: 1.15rem; line-height: 1.6; color: #BDBDBD; }
.hw-rule { height: 1px; border: 0; margin: 0; background: linear-gradient(90deg, rgba(255,133,0,.55), rgba(255,255,255,.08) 40%, rgba(255,255,255,.04)); }
.hw-intro { margin: 2rem 0 2.6rem; font-size: 1.05rem; line-height: 1.85; color: #D6D6D6; }
.hw-kicker { margin: 0 0 .4rem; font-size: .75rem; font-weight: 700; letter-spacing: .18em; text-transform: uppercase; color: #8A8A8A; }
.hw-stage { display: grid; grid-template-columns: 96px 1fr; gap: 1.5rem; padding: 2rem 0; border-top: 1px solid rgba(255,255,255,.09); }
.hw-stage:first-of-type { margin-top: 1rem; }
.hw-num { font-size: 2.6rem; font-weight: 800; line-height: 1; letter-spacing: -.03em; color: rgba(255,133,0,.9); }
.hw-stage h3 { margin: .1rem 0 .7rem; padding: 0; font-size: 1.4rem; font-weight: 700; line-height: 1.3; color: #fff; }
.hw-stage p { margin: 0; font-size: 1rem; line-height: 1.85; color: #A9A9A9; }
.hw b { color: #FF8500; font-weight: 700; }
.hw-closing { margin: 0; padding-top: 2.2rem; border-top: 1px solid rgba(255,255,255,.09); font-size: clamp(1.15rem, 2.2vw, 1.4rem);
    font-weight: 500; line-height: 1.7; color: #EDEDED; }

/* gentle reveal while scrolling (browsers without support simply show everything) */
@keyframes hw-rise { from { opacity: 0; transform: translateY(26px); } to { opacity: 1; transform: none; } }
@supports (animation-timeline: view()) {
    .hw-reveal { animation: hw-rise linear both; animation-timeline: view(); animation-range: entry 0% entry 45%; }
}
@media (prefers-reduced-motion: reduce) { .hw-reveal { animation: none !important; } }
@media (max-width: 640px) {
    .hw { margin-top: 3rem; }
    .hw-stage { grid-template-columns: 1fr; gap: .5rem; padding: 1.6rem 0; }
    .hw-num { font-size: 2rem; }
}
</style>
"""


def _stage(number: int, title: str, text: str) -> str:
    return (
        f'<div class="hw-stage hw-reveal"><div class="hw-num">{number:02d}</div>'
        f"<div><h3>{title}</h3><p>{text}</p></div></div>"
    )


def how_it_works():
    # No blank lines or indentation in the HTML, or Markdown would turn it into a code block
    stages = "".join(_stage(i, title, text) for i, (title, text) in enumerate(STAGES, start=1))
    st.markdown(
        CSS
        + '<section class="hw" aria-labelledby="hw-title">'
        '<div class="hw-label hw-reveal">The Process</div>'
        f'<h2 class="hw-title hw-reveal" id="hw-title">{HEADING}</h2>'
        f'<p class="hw-sub hw-reveal">{SUBTITLE}</p><hr class="hw-rule">'
        f'<p class="hw-intro hw-reveal">{INTRO}</p>'
        f'<div class="hw-kicker hw-reveal">How the system works</div>{stages}'
        f'<p class="hw-closing hw-reveal">{CLOSING}</p></section>',
        unsafe_allow_html=True,
    )