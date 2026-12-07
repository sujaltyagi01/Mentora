"""Blog & Resources section: a horizontal slider shown at the bottom of the New Research page."""

import json
from html import escape

import streamlit as st
import streamlit.components.v1 as components

HEADING = "Explore Ideas. Discover Insights."
SUBTITLE = (
    "Stay informed with the latest ideas, AI innovations, workflow automation "
    "techniques, and research insights."
)

ARTICLES = [
    {
        "category": "Tools",
        "title": "12 Best AI Workflow Automation Software and Tools in 2026 (Compared)",
        "text": (
            "Compare popular AI workflow automation platforms, including Zapier, Make, n8n, "
            "Gumloop, Workato, and Taskade. Explore their features, pricing models, and "
            "practical automation workflows."
        ),
        "url": "https://www.taskade.com/blog/best-ai-automation-tools",
    },
    {
        "category": "Automation",
        "title": "AI Workflow Generator: Build Automations From a Single Prompt (2026)",
        "text": (
            "Discover how AI workflow generators transform simple natural-language prompts into "
            "automated workflows. Learn how AI can simplify complex processes and reduce manual "
            "configuration."
        ),
        "url": "https://www.taskade.com/blog/ai-workflow-generator",
    },
    {
        "category": "Agents",
        "title": "Agentic Workflows Explained: Patterns, Examples, and How to Build One (2026)",
        "text": (
            "Understand how autonomous AI agents reason, select tools, execute tasks, and handle "
            "errors. Explore agentic workflow patterns and practical implementation strategies."
        ),
        "url": "https://www.taskade.com/blog/agentic-workflows-explained",
    },
    {
        "category": "Agents",
        "title": "Building Effective AI Agents",
        "text": (
            "Learn practical patterns for building reliable AI agents, including tool use, "
            "workflow design, evaluation, and keeping systems simple."
        ),
        "url": "https://www.anthropic.com/engineering/building-effective-agents",
    },
    {
        "category": "Multi-agent",
        "title": "How and When to Build Multi-Agent Systems",
        "text": (
            "Explore when specialized agents are useful, how they coordinate, and why context "
            "management matters in multi-agent applications."
        ),
        "url": "https://www.langchain.com/blog/how-and-when-to-build-multi-agent-systems",
    },
]

HEAD_CSS = """
<style>
.blog-head { text-align: center; margin: 3rem 0 .6rem; }
.blog-head .label { font-family: "JetBrains Mono", ui-monospace, Consolas, monospace; font-size: .95rem;
    font-weight: 700; letter-spacing: .2em; text-transform: uppercase; color: var(--orange, #FF8500); }
.blog-head h2 { margin: .5rem 0 .6rem; padding: 0; font-size: clamp(1.12rem, 2.1vw, 1.54rem); font-weight: 800; color: #fff; }
.blog-head p { margin: 0 auto; max-width: 620px; color: #A8A8A8; line-height: 1.6; }
</style>
"""

# The slider is its own small page (iframe) so it can use a little script for drag and arrows.
SLIDER = """
<!doctype html><html><head><meta charset="utf-8"><style>
* { box-sizing: border-box; }
html, body { margin: 0; background: transparent; font-family: "Plus Jakarta Sans", system-ui, -apple-system, "Segoe UI", sans-serif; }
.wrap { position: relative; padding: 0 4px; }
.track {
    --gap: 22px; --per: 3;
    display: flex; gap: var(--gap); overflow-x: auto; scroll-snap-type: x mandatory; scroll-behavior: smooth;
    padding: 18px 6px 26px; cursor: grab; scrollbar-width: none; overscroll-behavior-x: contain;
}
.track::-webkit-scrollbar { display: none; }
.track.drag { cursor: grabbing; scroll-snap-type: none; scroll-behavior: auto; user-select: none; }
.card {
    flex: 0 0 calc((100% - (var(--per) - 1) * var(--gap)) / var(--per)); scroll-snap-align: start;
    display: flex; flex-direction: column; min-height: 290px; padding: 22px;
    background: #141414; border: 1px solid #262626; border-radius: 18px; text-decoration: none;
    transition: all 300ms ease; outline: none; -webkit-tap-highlight-color: transparent;
}
.cat { align-self: flex-start; padding: 3px 11px; border-radius: 999px; font-size: 11px; font-weight: 700;
    letter-spacing: .08em; text-transform: uppercase; color: #FF8500; background: rgba(255,133,0,.12); }
h3 { margin: 16px 0 10px; font-size: 17px; line-height: 1.4; font-weight: 700; color: #fff; transition: color 300ms ease; }
p { flex: 1; margin: 0 0 18px; font-size: 14.5px; line-height: 1.6; color: #A0A0A0; transition: color 300ms ease; }
.more { font-size: 14.5px; font-weight: 700; color: #FF8500; transition: color 300ms ease; }
.more i { display: inline-block; font-style: normal; transition: transform 300ms ease; }
.card:hover, .card:focus-visible, .card:active {
    transform: translateY(-4px);
    background: linear-gradient(145deg, #202020 0%, #171717 55%, #141414 100%);
    border-color: rgba(255,255,255,.22);
    box-shadow: 0 12px 30px rgba(255,255,255,.055), 0 5px 18px rgba(255,255,255,.035);
}
.card:focus-visible { outline: 2px solid #FF8500; outline-offset: 3px; }
.card:hover h3, .card:focus-visible h3, .card:active h3 { color: #fff; }
.card:hover p, .card:focus-visible p, .card:active p { color: #BDBDBD; }
.card:hover .more i, .card:focus-visible .more i, .card:active .more i { transform: translateX(5px); }

.nav { display: flex; align-items: center; justify-content: center; gap: 14px; margin-top: -6px; }
.arrow { width: 40px; height: 40px; border-radius: 50%; border: 1px solid #333; background: #141414; color: #FF8500;
    font-size: 18px; cursor: pointer; transition: all 200ms ease; }
.arrow:hover:not(:disabled) { background: #FF8500; color: #080808; border-color: #FF8500; }
.arrow:disabled { opacity: .35; cursor: default; }
.arrow:focus-visible { outline: 3px solid #FF8500; outline-offset: 2px; }
.dots { display: flex; gap: 8px; }
.dot { width: 8px; height: 8px; border-radius: 50%; background: #333; transition: all 250ms ease; }
.dot.on { width: 24px; border-radius: 4px; background: #FF8500; }

@media (max-width: 900px) { .track { --per: 2; } }
@media (max-width: 600px) { .track { --per: 1; } .card { min-height: 270px; } }
@media (prefers-reduced-motion: reduce) { .track { scroll-behavior: auto; } .card, .more i { transition: none; } .card:hover, .card:focus-visible, .card:active { transform: none; } }
</style></head><body>
<div class="wrap">
  <div class="track" id="track" role="region" aria-label="Blog articles" tabindex="-1">__CARDS__</div>
</div>
<script>
const track = document.getElementById("track");

track.addEventListener("keydown", e => {
  if (e.key === "ArrowRight") track.scrollBy({left: track.clientWidth * 0.7, behavior: "smooth"});
  if (e.key === "ArrowLeft") track.scrollBy({left: -track.clientWidth * 0.7, behavior: "smooth"});
});

// Drag horizontally with the mouse; a normal click still opens the article.
let down = false, startX = 0, startLeft = 0, moved = false;

track.addEventListener("pointerdown", e => {
  if (e.pointerType !== "mouse") return;
  down = true;
  moved = false;
  startX = e.clientX;
  startLeft = track.scrollLeft;
});

addEventListener("pointermove", e => {
  if (!down) return;
  const dx = e.clientX - startX;
  if (Math.abs(dx) > 6) {
    moved = true;
    track.classList.add("drag");
  }
  if (moved) track.scrollLeft = startLeft - dx;
});

addEventListener("pointerup", () => {
  if (!down) return;
  down = false;
  track.classList.remove("drag");
});

track.addEventListener("click", e => {
  if (moved) {
    e.preventDefault();
    e.stopPropagation();
    moved = false;
  }
}, true);

track.addEventListener("dragstart", e => e.preventDefault());
</script></body></html>
"""


def _card(article: dict) -> str:
    title = escape(article["title"])
    return (
        f'<a class="card" href="{escape(article["url"])}" target="_blank" rel="noopener noreferrer" '
        f'aria-label="Read article: {title} (opens in a new tab)">'
        f'<span class="cat">{escape(article["category"])}</span><h3>{title}</h3>'
        f'<p>{escape(article["text"])}</p><span class="more">Read Article <i>&rarr;</i></span></a>'
    )


def blog_section():
    st.markdown(
        HEAD_CSS
        + '<section class="blog-head" aria-labelledby="blog-heading">'
        '<div class="label">Blog &amp; Resources</div>'
        f'<h2 id="blog-heading">{HEADING}</h2><p>{SUBTITLE}</p></section>',
        unsafe_allow_html=True,
    )
    components.html(SLIDER.replace("__CARDS__", "".join(_card(a) for a in ARTICLES)), height=420)