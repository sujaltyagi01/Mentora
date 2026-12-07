"""Mentora web interface. Run with:  streamlit run app.py"""

import streamlit as st

from ui import brand, views
from ui.styles import apply_styles

st.set_page_config(page_title="Mentora", page_icon=str(brand.MARK_PATH), layout="wide", initial_sidebar_state="auto")
apply_styles()

ICONS = {
    "New Research": ":material/home:",
    "History": ":material/history:",
    "About": ":material/info:",
    "Settings": ":material/settings:",
}
PAGES = list(ICONS)

st.session_state.setdefault("page", PAGES[0])
# Taken once, so an interrupted run never leaves the controls locked
pending = st.session_state.pop("pending", None)


def open_page(name):
    st.session_state.page = name
    # "New Research" while already there clears the finished report
    if name == PAGES[0] and st.session_state.get("previous") == name:
        for key in ("run", "topic", "last_topic"):
            st.session_state.pop(key, None)
        st.session_state.docs_n = st.session_state.get("docs_n", 0) + 1


st.session_state.previous = st.session_state.page

with st.sidebar:
    brand.sidebar_brand()
    for name in PAGES:
        st.button(
            name,
            key=f"nav_{name}",
            icon=ICONS[name],
            on_click=open_page,
            args=(name,),
            type="primary" if st.session_state.page == name else "tertiary",
            disabled=bool(pending),
            width="stretch",
        )
    brand.sidebar_footer()

if "notice" in st.session_state:
    st.warning(st.session_state.pop("notice"))

# One placeholder per run, so widgets from another page never linger on screen
with st.empty().container():
    if st.session_state.page == "New Research":
        views.new_research(pending)
    elif st.session_state.page == "History":
        views.history_page()
    elif st.session_state.page == "About":
        views.about_page()
    else:
        views.settings_page()