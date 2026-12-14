import base64
from html import escape
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent
EMAIL = "palakbaisla80@gmail.com"
GITHUB = "https://github.com/palakbaisla"
LINKEDIN = "https://www.linkedin.com/in/palakbaisla"

st.set_page_config(page_title="Palak Baisla | Portfolio", page_icon="💻", layout="centered")

PHOTO = base64.b64encode((ROOT / "assets" / "pfp.jpg").read_bytes()).decode()

st.markdown(
    """<style>
@import url('https://fonts.googleapis.com/css2?family=Newsreader:wght@500;600&family=Instrument+Sans:wght@400;500;600&display=swap');
:root{--ink:#14213d;--muted:#51617a;--sky:#7db7e8;--paper:#f6f9fc;--line:#d6e2ef;--link:#1f5f9e}
#MainMenu,footer,header{visibility:hidden}
.stApp{background:var(--paper)}
.block-container{max-width:820px;padding-top:3.2rem;padding-bottom:4rem}
.pf{font-family:'Instrument Sans',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:var(--ink);font-size:16px;line-height:1.6}
.pf a{color:var(--link);text-decoration:none;border-bottom:1px solid rgba(31,95,158,.35)}
.pf a:hover{border-bottom-color:var(--link)}
.hero{display:flex;gap:40px;align-items:center;margin-bottom:56px}
.photo{width:210px;flex:none;aspect-ratio:4/5;border-radius:999px 999px 22px 22px;overflow:hidden;background:var(--sky)}
.photo img{width:100%;height:100%;object-fit:cover;display:block;margin:0}
.name{font-family:Newsreader,Georgia,serif;font-weight:600;font-size:clamp(38px,7vw,54px);line-height:1.05;letter-spacing:-.02em;margin:0 0 8px}
.role{color:var(--muted);font-size:18px;margin:0 0 16px}
.lead{max-width:54ch;margin:0 0 18px}
.contact{display:flex;flex-wrap:wrap;gap:6px 24px;font-weight:500;margin:0}
.sec{font-family:Newsreader,Georgia,serif;font-weight:600;font-size:28px;letter-spacing:-.01em;margin:52px 0 8px}
.row{display:grid;grid-template-columns:150px 1fr;gap:4px 28px;padding:20px 0;border-top:1px solid var(--line)}
.date{color:var(--muted);font-size:14px;padding-top:4px}
.ttl{font-family:Newsreader,Georgia,serif;font-weight:600;font-size:20px;line-height:1.3}
.sub{color:var(--muted);margin:2px 0 6px}
.pf ul{margin:8px 0 0;padding-left:18px}
.pf li{margin:6px 0}
.pf p{margin:8px 0 0}
.links{display:flex;flex-wrap:wrap;gap:4px 20px;margin-top:10px;font-size:15px}
.foot{margin-top:56px;padding-top:20px;border-top:1px solid var(--line);color:var(--muted);font-size:15px}
@media (max-width:680px){
  .hero{flex-direction:column;align-items:flex-start;gap:24px}
  .photo{width:170px}
  .row{grid-template-columns:1fr}
}
</style>""",
    unsafe_allow_html=True,
)


def link(url, text):
    return f'<a href="{escape(url)}" target="_blank" rel="noopener">{escape(text)}</a>'


def entry(date, title, sub="", bullets=(), text="", links=()):
    body = f'<div class="sub">{escape(sub)}</div>' if sub else ""
    if text:
        body += f"<p>{escape(text)}</p>"
    if bullets:
        body += "<ul>" + "".join(f"<li>{escape(b)}</li>" for b in bullets) + "</ul>"
    if links:
        body += '<div class="links">' + "".join(link(u, t) for t, u in links) + "</div>"
    return (
        f'<div class="row"><div class="date">{escape(date)}</div>'
        f'<div><div class="ttl">{escape(title)}</div>{body}</div></div>'
    )


def section(title, rows):
    return f'<div class="sec">{escape(title)}</div>' + "".join(rows)


hero = (
    '<div class="hero">'
    f'<div class="photo"><img src="data:image/jpeg;base64,{PHOTO}" alt="Portrait of Palak Baisla"></div>'
    "<div>"
    '<div class="name">Palak Baisla</div>'
    '<div class="role">B.Tech CSE (AIML) student, building with LLMs</div>'
    '<p class="lead">I build LLM-powered features, SBERT/FAISS retrieval systems and Python/FastAPI '
    "backends. IEEE Xplore author, looking for an SDE internship in LLM agents, semantic search "
    "and recommendations.</p>"
    f'<p class="contact">{link("mailto:" + EMAIL, "Email")}{link(GITHUB, "GitHub")}{link(LINKEDIN, "LinkedIn")}</p>'
    "</div></div>"
)

experience = section(
    "Experience",
    [
        entry(
            "Jun 2026 – Aug 2026",
            "Intern, Klipso Technologies Private Limited",
            bullets=[
                "Built the FastAPI + Celery backend serving 8 AI features (audio enhancement, subtitles, "
                "summaries, highlight and beat detection) with an async job API using JSON payloads and "
                "Bearer-token callbacks.",
                "Integrated Groq LLM APIs (Whisper, Llama-3.3-70B) for multilingual subtitles and video "
                "summaries, returning structured JSON (summary, key moments, mood) in 50+ languages.",
                "Built an SBERT + FAISS retrieval knowledge base for an in-app advisor and designed a "
                "tool-calling agent layer to route user requests to model endpoints.",
            ],
        )
    ],
)

projects = section(
    "Projects",
    [
        entry(
            "Jun 2026 – Present",
            "Klipso: AI-Powered Hybrid Video Editing Platform",
            text="8 AI features including multilingual subtitles, summaries, highlight detection and an in-app advisor.",
            sub="Python, FastAPI",
        ),
        entry(
            "Aug 2026 – Dec 2026",
            "PPE Detection: Construction Site Safety Compliance",
            sub="Python, YOLOv8, PyTorch, FastAPI, Google Colab",
            text="Fine-tuned YOLOv8s on a 2,801-image, 10-class dataset to detect helmets, vests, gloves, "
            "goggles and masks. Built a FastAPI inference backend with a job queue and worker tracking, "
            "and a supervisor dashboard with annotated media and per-class violation counts.",
            links=[("Code on GitHub", "https://github.com/palakbaisla/PPE_Detection")],
        ),
        entry(
            "Jan 2025 – Aug 2025",
            "AlgoCock: Satellite Clock Bias Prediction",
            sub="Python, GRU, LSTM, time-series modeling",
            text="Published in IEEE Xplore. GRU and LSTM models with trend-residual decomposition predict "
            "satellite clock bias with high precision (26 ns), plus an app for real-time prediction.",
            links=[
                ("Read the paper", "https://ieeexplore.ieee.org/document/11608330"),
                ("Code on GitHub", "https://github.com/yashpandey0031/GNSS-CLK"),
            ],
        ),
    ],
)

SKILLS = {
    "Programming": "Python, Java, HTML, CSS",
    "LLM and AI": "LLM APIs (Groq: Whisper, Llama-3.3), prompt engineering, structured outputs (JSON), RAG, "
    "embeddings (SBERT), FAISS, semantic search, GRU/LSTM, YOLOv8, PyTorch, scikit-learn",
    "Backend and tools": "FastAPI, Celery, REST APIs, Git, GitHub, Google Colab, VS Code",
    "Languages": "English (fluent), Hindi (fluent), French (beginner)",
}
skills = section(
    "Skills",
    [
        f'<div class="row"><div class="date">{escape(k)}</div><div>{escape(v)}</div></div>'
        for k, v in SKILLS.items()
    ],
)

education = section(
    "Education and achievements",
    [
        entry(
            "Aug 2023 – Present",
            "Manav Rachna University, Faridabad",
            sub="B.Tech, Computer Science and Engineering (AIML), CGPA 7.5",
        ),
        entry(
            "Achievements",
            "Certifications and awards",
            bullets=[
                "NPTEL: Gold Badge, Joy of Computing (Python); certified in Design Thinking, "
                "Innovation & Entrepreneurship",
                "Gold, Grand Finale of the EDII Tech-BIP Pitch Deck Competition",
                "French Language Certification (A1), Manav Rachna University",
            ],
        ),
    ],
)

foot = (
    '<div class="foot">Open to internships and projects. Write to '
    f'{link("mailto:" + EMAIL, EMAIL)}, or find me on {link(LINKEDIN, "LinkedIn")} and {link(GITHUB, "GitHub")}.</div>'
)

st.markdown(f'<div class="pf">{hero}{experience}{projects}{skills}{education}{foot}</div>', unsafe_allow_html=True)
