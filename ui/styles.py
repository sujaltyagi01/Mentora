"""Custom CSS. Theme colours and the font are set in .streamlit/config.toml."""

import streamlit as st

CSS = """
<style>
:root { --orange: #FF8500; --card: #141414; --line: #2A2A2A; --muted: #A3A3A3; }
.block-container { max-width: 1340px; padding: 2rem 2.5rem 2.5rem; }
[data-testid="stHeader"] { background: transparent; }
button, [data-testid="stSidebar"] button, .steps .card { transition: all .2s ease; }

/* ---------- sidebar ---------- */
[data-testid="stSidebar"] { border-right: 1px solid var(--line); }
[data-testid="stSidebar"][aria-expanded="true"] { min-width: 250px; max-width: 250px; }
.brand { text-align: center; padding-bottom: 1.5rem; margin-bottom: .8rem; border-bottom: 1px solid var(--line); }
.logo-tile {
    display: inline-flex; align-items: center; justify-content: center; width: 78px; height: 78px;
    border-radius: 22px; background: #141414; border: 1px solid rgba(255, 133, 0, .4);
    box-shadow: 0 0 30px rgba(255, 133, 0, .16), inset 0 0 18px rgba(255, 133, 0, .06);
}
.brand-logo { display: block; width: 120px !important; max-width: 120px !important; height: auto !important; margin: .2rem auto .3rem; }
.wordmark { font-size: 1.95rem; font-weight: 800; letter-spacing: -.02em; margin-top: .9rem; color: #fff; line-height: 1.1; }
.tagline { display: flex; flex-direction: column; align-items: center; gap: .5rem; margin-top: .8rem; }
.tag-top { font-family: "JetBrains Mono", ui-monospace, Consolas, monospace; font-size: .7rem; font-weight: 700; letter-spacing: .24em; color: var(--orange); }
.tag-line { width: 30px; height: 2px; border-radius: 2px; background: var(--orange); opacity: .8; }
.tag-bottom { font-size: .95rem; font-weight: 500; letter-spacing: .06em; color: #D4D4D4; }
.menu-label {
    font-family: "JetBrains Mono", ui-monospace, Consolas, monospace; font-size: .68rem; font-weight: 700;
    letter-spacing: .22em; color: #7A7A7A; margin: 1rem 0 .5rem .3rem; line-height: 1.4;
}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"] { gap: .6rem; }
[data-testid="stSidebar"] button {
    min-height: 3.4rem; padding: 0 .85rem; border-radius: 14px; transition: all .2s ease;
}
[data-testid="stSidebar"] button > div { justify-content: flex-start; gap: .85rem; }
[data-testid="stSidebar"] button [data-testid="stIconMaterial"] {
    box-sizing: content-box; padding: .4rem; margin-right: .35rem; border-radius: 10px; font-size: 1.25rem;
    background: rgba(255, 133, 0, .12); color: var(--orange); transition: all .2s ease;
}
/* other pages */
[data-testid="stSidebar"] [data-testid="stBaseButton-tertiary"] {
    background: #121212; border: 1px solid #262626; color: #E5E5E5; font-weight: 600;
}
[data-testid="stSidebar"] [data-testid="stBaseButton-tertiary"]:hover:not(:disabled) {
    background: #1A110A; border-color: rgba(255, 133, 0, .7); color: #fff;
    transform: translateX(4px); box-shadow: 0 4px 18px rgba(255, 133, 0, .14);
}
[data-testid="stSidebar"] [data-testid="stBaseButton-tertiary"]:hover:not(:disabled) [data-testid="stIconMaterial"] {
    background: var(--orange); color: #111;
}
/* current page */
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {
    background: var(--orange); border: 1px solid var(--orange); color: #111; font-weight: 700;
    box-shadow: 0 6px 22px rgba(255, 133, 0, .3);
}
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] [data-testid="stIconMaterial"] {
    background: rgba(0, 0, 0, .16); color: #111;
}
[data-testid="stSidebar"] button:disabled { opacity: .5; }
.powered { margin-top: 3rem; padding: 1rem; border: 1px solid var(--line); border-radius: 12px; background: var(--card); }
.powered b { display: block; font-size: .88rem; }
.powered span { display: block; margin-top: .4rem; font-size: .75rem; color: var(--muted); }

/* ---------- header ---------- */
.top { display: flex; justify-content: space-between; align-items: center; gap: 1rem; }
.label {
    font-family: "JetBrains Mono", ui-monospace, Consolas, monospace; font-size: .72rem;
    letter-spacing: .14em; color: var(--orange); font-weight: 600;
}
.hero { text-align: center; padding: 2.2rem 0 .2rem; }
.hero h1 {
    position: relative; display: inline-block; text-align: left; white-space: nowrap;
    font-size: clamp(1.9rem, 6.4vw, 3.7rem); font-weight: 800; letter-spacing: -.03em;
    line-height: 1.15; margin: 0; padding: 0; color: #fff;
}
.hero .ghost { visibility: hidden; }           /* reserves the full width so the text does not shift while typing */
.hero .live { position: absolute; left: 0; top: 0; }
.hero h1 .accent { color: var(--orange); }
.hero h1 .t1, .hero h1 .t2 { display: inline-block; overflow: hidden; vertical-align: bottom; border-right: 3px solid transparent; }
.slogan {
    margin-top: .9rem; font-family: "JetBrains Mono", ui-monospace, Consolas, monospace;
    font-size: .8rem; font-weight: 700; letter-spacing: .2em; text-transform: uppercase; color: var(--orange);
}
.hero.animate .slogan { opacity: 0; animation: rise .8s ease 4s forwards; }
.desc {
    max-width: 46rem; margin: 1.2rem auto 0 !important; text-align: center; color: #BDBDBD; font-size: 1.04rem; line-height: 1.8;
}

/* typing animation, played once per browser session */
.hero.animate .t1 { max-width: 0; animation: type1 2s steps(14, end) .5s forwards, blink .8s step-end .5s 3; }
.hero.animate .t2 { max-width: 0; animation: type2 1.5s steps(9, end) 2.7s forwards, blink .8s step-end 2.7s 5; }
.hero.animate .accent { text-shadow: 0 0 0 rgba(255, 133, 0, 0); animation-name: type2, blink, glow; animation-duration: 1.5s, .8s, 1.4s;
    animation-delay: 2.7s, 2.7s, 4.3s; animation-timing-function: steps(9, end), step-end, ease-in-out;
    animation-iteration-count: 1, 5, 1; animation-fill-mode: forwards, none, none; }
.hero.animate .desc { opacity: 0; animation: rise .8s ease 4.2s forwards; }
@keyframes type1 { to { max-width: 8em; } }
@keyframes type2 { to { max-width: 5em; } }
@keyframes blink { 0%, 100% { border-right-color: var(--orange); } 50% { border-right-color: transparent; } }
@keyframes glow { 50% { text-shadow: 0 0 26px rgba(255, 133, 0, .55); } }
@keyframes rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }

/* ---------- search pill ---------- */
[data-testid="stForm"] {
    max-width: 60rem; margin: 1.8rem auto 0; padding: .55rem .6rem .55rem 1.3rem;
    background: #0D0D0D; border: 2px solid #3A3A3A; border-radius: 999px; transition: border-color .2s ease;
}
[data-testid="stForm"]:focus-within { border-color: rgba(255, 133, 0, .75); }
[data-testid="stForm"] [data-testid="stTextInputRootElement"],
[data-testid="stForm"] [data-baseweb="input"], [data-testid="stForm"] [data-baseweb="base-input"] {
    background: transparent !important; border: 0 !important; box-shadow: none !important; min-height: 3.4rem;
}
[data-testid="stForm"] input { font-size: 1.05rem; }

/* gradient-ring buttons: Generate and Browse files */
:root { --ring: linear-gradient(100deg, #FF8500, #FFD08A 40%, #FF5A1F 75%, #FF8500); }
[data-testid="stForm"] [data-testid="stBaseButton-primaryFormSubmit"],
[data-testid="stFileUploaderDropzone"] button {
    background: linear-gradient(#150C04, #150C04) padding-box, var(--ring) border-box;
    border: 2px solid transparent; border-radius: 999px; color: #fff; font-weight: 600;
}
[data-testid="stForm"] [data-testid="stBaseButton-primaryFormSubmit"] { min-height: 3.4rem; }
[data-testid="stForm"] [data-testid="stBaseButton-primaryFormSubmit"]:hover:not(:disabled),
[data-testid="stFileUploaderDropzone"] button:hover {
    transform: translateY(-1px); box-shadow: 0 6px 22px rgba(255, 133, 0, .3); color: #fff;
}
[data-testid="stForm"] [data-testid="stBaseButton-primaryFormSubmit"]:disabled { opacity: .5; }
[data-testid="stForm"] [data-testid="stBaseButton-primaryFormSubmit"] [data-testid="stIconMaterial"] { color: var(--orange); }
[data-testid="stForm"] [data-testid="stBaseButton-primaryFormSubmit"]::after { content: "→"; margin-left: .5rem; font-size: 1.2rem; color: var(--orange); }
[data-testid="stDownloadButton"] button:hover:not(:disabled) { border-color: var(--orange); color: var(--orange); transform: translateY(-1px); }

.chips { display: flex; flex-wrap: wrap; justify-content: center; gap: .7rem; max-width: 60rem; margin: 1.3rem auto 0; }
.chips span {
    padding: .5rem 1.1rem; border: 1px solid #333; border-radius: 999px; background: #121212;
    font-size: .86rem; font-weight: 600; color: #E5E5E5; transition: all .2s ease;
}
.chips span:hover { border-color: var(--orange); color: var(--orange); transform: translateY(-1px); }

/* ---------- upload card ---------- */
.st-key-docs { margin-top: 1.4rem; background: var(--card); border-radius: 16px; border-color: var(--line); }
.st-key-process { margin-top: 1.4rem; }
.st-key-report { min-height: 320px; }
[data-testid="stFileUploaderDropzone"] {
    background: #0D0D0D; border: 1.5px dashed #4A4A4A; border-radius: 14px; padding: 1.2rem 1.4rem;
    transition: border-color .2s ease, background .2s ease;
}
[data-testid="stFileUploaderDropzone"]:hover { border-color: var(--orange); background: #120D07; }

/* ---------- panels ---------- */
.st-key-process, .st-key-report { background: var(--card); border-radius: 16px; border-color: var(--line); }
.panel-head { display: flex; align-items: baseline; gap: .8rem; flex-wrap: wrap; padding: .2rem 0 .8rem; }
.panel-head b { font-size: 1.2rem; font-weight: 700; white-space: nowrap; }
.panel-head span { margin-left: auto; font-size: .82rem; color: var(--muted); }

.steps { list-style: none; margin: 0; padding: 0; }
.steps li { position: relative; display: flex; align-items: center; gap: 1.1rem; margin: 0 0 .85rem; padding: 0; }
.steps li:not(:last-child)::after {
    content: ""; position: absolute; left: 20px; top: calc(50% + 22px);
    height: calc(100% - 30px); width: 3px; background: #333; transition: background .4s ease;
}
.steps li.done:not(:last-child)::after { background: var(--orange); }
.dot {
    flex: 0 0 44px; height: 44px; box-sizing: border-box; border-radius: 50%;
    border: 2px solid #3A3A3A; background: #0D0D0D; color: #8A8A8A;
    display: flex; align-items: center; justify-content: center; font-size: 1.1rem; font-weight: 700;
    transition: all .4s ease;
}
.done .dot { background: var(--orange); border-color: var(--orange); color: #111; }
.failed .dot { background: #E5484D; border-color: #E5484D; color: #fff; }
.running .dot {
    border-color: rgba(255, 133, 0, .25); border-top-color: var(--orange); border-right-color: var(--orange);
    box-shadow: 0 0 0 5px rgba(255, 133, 0, .1); animation: spin 1s linear infinite;
}
@keyframes spin { to { transform: rotate(360deg); } }

.card {
    position: relative; overflow: hidden; flex: 1; min-width: 0; display: flex; align-items: center; gap: 1rem;
    padding: 1rem 1.2rem; border-radius: 12px; background: #0F0F0F; border: 1px solid var(--line);
}
.card .text { flex: 1; min-width: 0; }
.card b { display: block; font-size: 1.04rem; }
.card small { display: block; font-size: .84rem; color: var(--muted); margin-top: .15rem; }
.card em {
    font-style: normal; font-size: .8rem; font-weight: 600; white-space: nowrap;
    padding: .32rem .75rem; border-radius: 999px; background: #1E1E1E; color: #9A9A9A;
}
.pending .card { opacity: .75; }
.done .card { border-color: rgba(255, 133, 0, .35); }
.done .card em { background: rgba(255, 133, 0, .14); color: var(--orange); }
.running .card { border-color: var(--orange); background: rgba(255, 133, 0, .07); box-shadow: 0 0 22px rgba(255, 133, 0, .12); }
.running .card em { background: var(--orange); color: #111; animation: pulse 1.4s ease-in-out infinite; }
.running .card::after {
    content: ""; position: absolute; left: 0; bottom: 0; height: 2px; width: 40%; background: var(--orange);
    animation: slide 1.6s ease-in-out infinite;
}
.failed .card { border-color: #E5484D; }
.failed .card em { background: rgba(229, 72, 77, .15); color: #FF7B80; }
@keyframes pulse { 50% { opacity: .65; } }
@keyframes slide { 0% { left: -40%; } 100% { left: 100%; } }
.steps .card:hover { border-color: rgba(255, 133, 0, .6); }

.empty { text-align: center; padding: 6rem 1rem 0; }
.empty b { display: block; font-size: 1.1rem; }
.empty span { display: block; color: var(--muted); margin: .4rem auto 0; max-width: 22rem; }

[data-testid="stTabs"] h1 { font-size: 1.5rem; }
[data-testid="stTabs"] h2 { font-size: 1.3rem; }
[data-testid="stTabs"] h3 { font-size: 1.1rem; }

.tip { padding: 1.4rem 1.7rem; border: 1px solid var(--line); border-left: 3px solid var(--orange); border-radius: 14px; background: var(--card); }
.tip b { display: block; font-size: 1.1rem; }
.tip span { display: block; margin-top: .35rem; color: var(--muted); line-height: 1.7; font-size: .94rem; }

[data-testid="stExpander"] details, .st-key-about_1, .st-key-about_2, .st-key-about_3, .st-key-about_4 { background: var(--card); }

/* ---------- inner pages ---------- */
.page-head { padding: .6rem 0 1.2rem; }
.page-head h2 { font-size: 2rem; font-weight: 800; letter-spacing: -.02em; margin: .3rem 0 0; padding: 0; }
.page-head p { color: var(--muted); margin: .4rem 0 0; font-size: 1rem; }
.page-head code, .info-card code { background: #1C1C1C; color: #FFB866; border-radius: 6px; padding: .1rem .4rem; font-size: .85em; }
.info-card {
    background: var(--card); border: 1px solid var(--line); border-radius: 14px;
    padding: 1.3rem 1.4rem; margin-bottom: 1rem; transition: border-color .2s ease;
}
.info-card:hover { border-color: rgba(255, 133, 0, .45); }
.info-card > b { display: block; font-size: 1.08rem; margin-bottom: .6rem; }
.info-card p { color: #BDBDBD; margin: 0; line-height: 1.65; }
.info-card small { display: block; color: var(--muted); margin-top: .8rem; line-height: 1.6; }
.num {
    display: inline-block; min-width: 2rem; margin-right: .4rem; padding: .1rem .45rem; border-radius: 8px;
    background: rgba(255, 133, 0, .14); color: var(--orange); font-size: .8rem; font-weight: 700; text-align: center;
}
.kv { display: flex; justify-content: space-between; align-items: center; gap: 1rem; padding: .7rem 0; border-bottom: 1px solid #222; }
.kv:last-of-type { border-bottom: 0; }
.kv span { color: var(--muted); }
.pill { padding: .25rem .75rem; border-radius: 999px; font-size: .8rem; font-weight: 600; }
.pill.ok { background: rgba(61, 214, 140, .14); color: #3DD68C; }
.pill.bad { background: rgba(229, 72, 77, .15); color: #FF7B80; }
.tags { display: flex; flex-wrap: wrap; gap: .6rem; }
.tags span { padding: .4rem .9rem; border: 1px solid #333; border-radius: 999px; background: #0F0F0F; font-size: .85rem; font-weight: 600; }
.empty-card { text-align: center; padding: 3.5rem 1rem; border: 1px dashed #3A3A3A; border-radius: 16px; background: var(--card); }
.empty-card b { display: block; font-size: 1.15rem; }
.empty-card span { display: block; margin-top: .4rem; color: var(--muted); }
.st-key-histlist, .st-key-histdetail { background: var(--card); border-radius: 16px; border-color: var(--line); }
.st-key-histlist [data-testid="stBaseButton-secondary"], .st-key-histlist [data-testid="stBaseButton-primary"] { justify-content: flex-start; text-align: left; }
.st-key-histlist [data-testid="stBaseButton-secondary"]:hover { border-color: var(--orange); color: var(--orange); }
.st-key-histlist [data-testid="stBaseButton-primary"] { background: rgba(255, 133, 0, .14); border: 1px solid var(--orange); color: #fff; }

@media (max-width: 640px) {
    .st-key-histlist, div:has(> .st-key-histlist) { height: auto !important; max-height: 360px !important; }
    .block-container { padding: 3.5rem 1rem 2rem; }
    .label { font-size: .58rem; letter-spacing: .08em; }
    [data-testid="stForm"] { border-radius: 26px; padding: .8rem; }
    .st-key-process, div:has(> .st-key-process), .st-key-docs, div:has(> .st-key-docs) {
        height: auto !important; max-height: none !important; flex: 0 0 auto !important; overflow: visible !important;
    }
    .card { flex-wrap: wrap; padding: .8rem; gap: .5rem; }
    .dot { flex-basis: 34px; height: 34px; font-size: .95rem; }
    .steps li:not(:last-child)::after { left: 15px; top: calc(50% + 17px); height: calc(100% - 20px); }
}
@media (prefers-reduced-motion: reduce) {
    .hero.animate .t1, .hero.animate .t2, .hero.animate .slogan, .hero.animate .desc { animation: none !important; max-width: none; opacity: 1; }
    .running .dot, .running .card em, .running .card::after { animation: none; }
}
</style>
"""


def apply_styles():
    st.markdown(CSS, unsafe_allow_html=True)