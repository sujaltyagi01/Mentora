"""Mentora logo and the fixed parts of the layout."""

import base64
from pathlib import Path

import streamlit as st

ASSETS = Path(__file__).resolve().parent.parent / "assets"
MARK_PATH = ASSETS / "mentora-mark.svg"
LOGO_PATH = ASSETS / "mentora-logo.png"

DESCRIPTION = (
    "Automate web research, information extraction, and intelligent report generation "
    "using specialized AI agents. Generate structured, insightful research reports with "
    "AI-powered content evaluation through an interactive Streamlit dashboard."
)


def html(content: str):
    st.markdown(content, unsafe_allow_html=True)


def _mark(size: int) -> str:
    data = base64.b64encode(MARK_PATH.read_bytes()).decode()
    return f'<img src="data:image/svg+xml;base64,{data}" width="{size}" height="{size}" alt="">'


def sidebar_brand():
    # Uses assets/mentora-logo.png when it exists, otherwise the original tile and wordmark
    if LOGO_PATH.exists():
        data = base64.b64encode(LOGO_PATH.read_bytes()).decode()
        top = f'<img class="brand-logo" src="data:image/png;base64,{data}" alt="Mentora">'
    else:
        top = f'<div class="logo-tile">{_mark(46)}</div><div class="wordmark">Mentora</div>'

    html(
        f'<div class="brand">{top}'
        '<div class="tagline"><span class="tag-top">MULTI-AGENT AI</span>'
        '<span class="tag-line"></span>'
        '<span class="tag-bottom">Research System</span></div></div>'
    )


def sidebar_footer():
    html(
        '<div class="powered"><b>Powered by Multi-Agent AI</b>'
        "<span>Research • Analyze • Report</span></div>"
    )


def header():
    """Centred heading and description. The typing animation plays once per session."""
    animate = not st.session_state.get("intro_played", False)
    st.session_state.intro_played = True

    html(
        '<div class="top"><div class="label">MENTORA.AGENT · SEARCH · EXTRACT · WRITE · REVIEW</div></div>'
        f'<div class="hero{" animate" if animate else ""}">'
        '<h1 aria-label="Welcome to Mentora">'
        '<span class="ghost" aria-hidden="true">Welcome to Mentora</span>'
        '<span class="live" aria-hidden="true"><span class="t1">Welcome to</span> '
        '<span class="t2 accent">Mentora</span></span></h1>'
        '<div class="slogan">Research Smarter. Think Deeper.</div>'
        f'<p class="desc">{DESCRIPTION}</p></div>'
    )


def chips():
    names = ["Web search", "Content extraction", "Report generation", "Critical review", "Reference documents"]
    html('<div class="chips">' + "".join(f"<span>{n}</span>" for n in names) + "</div>")


def panel_title(title: str, note: str = ""):
    html(f'<div class="panel-head"><b>{title}</b><span>{note}</span></div>')


def empty_report(title: str, text: str):
    html(f'<div class="empty"><b>{title}</b><span>{text}</span></div>')


def workflow_info():
    html(
        '<div class="tip"><b>How Mentora works</b>'
        "<span>Four specialised agents work in sequence. The search agent finds sources, "
        "the reader agent extracts content from selected pages, the writer drafts a "
        "structured report, and the critic reviews it. AI reports can contain mistakes, "
        "so check important facts against the listed sources.</span></div>"
    )


def page_head(label: str, title: str, text: str):
    html(
        f'<div class="page-head"><div class="label">{label}</div>'
        f"<h2>{title}</h2><p>{text}</p></div>"
    )


def card(title: str, body: str, note: str = ""):
    """A static information card. body is trusted HTML written in this project."""
    note_html = f'<small>{note}</small>' if note else ""
    html(f'<div class="info-card"><b>{title}</b>{body}{note_html}</div>')


def empty_card(title: str, text: str):
    html(f'<div class="empty-card"><b>{title}</b><span>{text}</span></div>')