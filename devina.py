# devina.py
import streamlit as st
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import random
import cmath

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Smart Learning Bilangan Kompleks",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;500;600;700;800&family=Nunito:wght@400;500;600;700;800&family=Fira+Code:wght@300;400;500;600&display=swap');

:root {
    --bg:        #ffffff;
    --surface:   #fafafa;
    --surface2:  #f3f0ff;
    --border:    #e5e0f5;
    --accent:    #7c3aed;
    --accent2:   #ec4899;
    --accent3:   #059669;
    --accent4:   #d97706;
    --text:      #1a1a2e;
    --text2:     #4b5563;
    --muted:     #9ca3af;
    --font-main: 'Nunito', sans-serif;
    --font-serif:'Quicksand', sans-serif;
    --font-mono: 'Fira Code', monospace;
}

html, body, [class*="css"] {
    background-color: #ffffff !important;
    color: #1a1a2e !important;
    font-family: var(--font-main) !important;
}
/* ── TYPOGRAPHY GLOBAL ── */
.card-body, .info, .hero-sub, .formula-label,
.stMarkdown p, .stMarkdown li {
    font-family: 'Nunito', sans-serif !important;
    font-size: 1rem !important;
    font-weight: 500 !important;
    line-height: 1.75 !important;
    color: #1a1a2e !important;
}
h1, h2, h3, h4, h5, h6 {
    font-family: 'Quicksand', sans-serif !important;
    font-weight: 700 !important;
    color: #1a1a2e !important;
    letter-spacing: -0.01em !important;
}
.hero-title {
    font-family: 'Quicksand', sans-serif !important;
    font-size: 2.8rem !important;
    font-weight: 800 !important;
    line-height: 1.2 !important;
}
.sec-title {
    font-family: 'Quicksand', sans-serif !important;
    font-size: 1.8rem !important;
    font-weight: 700 !important;
}
.sec-label {
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.75rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.18em !important;
}
.card-title {
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.72rem !important;
    font-weight: 800 !important;
    letter-spacing: 0.18em !important;
}
.card-body {
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.95rem !important;
    font-weight: 500 !important;
    line-height: 1.75 !important;
}
.formula {
    font-family: 'Fira Code', monospace !important;
    font-size: 1.05rem !important;
    font-weight: 500 !important;
}
.info {
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.92rem !important;
    font-weight: 500 !important;
    line-height: 1.7 !important;
}
.metric-val {
    font-family: 'Fira Code', monospace !important;
    font-size: 2.2rem !important;
    font-weight: 600 !important;
}
.metric-label {
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.75rem !important;
    font-weight: 700 !important;
}
.stButton > button {
    font-family: 'Quicksand', sans-serif !important;
    font-size: 0.95rem !important;
    font-weight: 700 !important;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.82rem !important;
    font-weight: 700 !important;
}
.stApp, [data-testid="stAppViewContainer"],
[data-testid="stMain"], .main,
section[data-testid="stMainBlockContainer"] {
    background-color: #ffffff !important;
}
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }

[data-testid="stSidebar"] {
    background: #f8f5ff !important;
    border-right: 1px solid #e5e0f5 !important;
}
[data-testid="stSidebar"] * { color: #1a1a2e !important; }

.main .block-container {
    padding: 1.5rem 2rem !important;
    max-width: 1300px !important;
}

/* HERO */
.hero {
    background: linear-gradient(135deg, #fdf4ff 0%, #fce7f3 40%, #ede9fe 100%);
    border: 1px solid #f0abfc;
    border-radius: 20px;
    padding: 2.5rem 3rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -80px; right: -80px;
    width: 300px; height: 300px;
    background: radial-gradient(circle, rgba(236,72,153,0.12) 0%, transparent 70%);
    border-radius: 50%;
}
.hero::after {
    content: '';
    position: absolute;
    bottom: -60px; left: 10%;
    width: 200px; height: 200px;
    background: radial-gradient(circle, rgba(124,58,237,0.08) 0%, transparent 70%);
    border-radius: 50%;
}
.hero-badge {
    display: inline-block;
    background: rgba(236,72,153,0.12);
    border: 1px solid rgba(236,72,153,0.4);
    color: #be185d !important;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    padding: 0.3rem 1rem;
    border-radius: 100px;
    margin-bottom: 1rem;
    font-family: var(--font-mono) !important;
}
.hero-title {
    font-family: var(--font-serif) !important;
    font-size: 2.6rem;
    font-weight: 700;
    color: #1a1a2e !important;
    line-height: 1.2;
    margin-bottom: 0.5rem;
}
.hero-title span { color: #7c3aed; }
.hero-sub {
    font-size: 1rem;
    color: #6b7280 !important;
    font-style: italic;
    font-family: var(--font-serif) !important;
}
            
/* CARDS */
.card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    transition: border-color 0.2s;
}
.card:hover { border-color: var(--accent); }
.card-title {
    font-family: var(--font-main) !important;
    font-size: 0.65rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: var(--accent) !important;
    font-weight: 700;
    margin-bottom: 0.75rem;
}
.card-body {
    font-size: 0.9rem;
    color: var(--text2) !important;
    line-height: 1.7;
}

/* FORMULA BOX */
.formula {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 0 12px 12px 0;
    padding: 1rem 1.5rem;
    margin: 0.75rem 0;
    font-family: var(--font-mono) !important;
    font-size: 1rem;
    color: var(--accent4) !important;
    letter-spacing: 0.05em;
}
.formula-label {
    font-size: 0.7rem;
    color: var(--muted) !important;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin-bottom: 0.3rem;
    font-family: var(--font-main) !important;
}

/* SECTION HEADER */
.sec-label {
    font-size: 0.65rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: var(--accent) !important;
    font-weight: 700;
    margin-bottom: 0.3rem;
    font-family: var(--font-main) !important;
}
.sec-title {
    font-family: var(--font-serif) !important;
    font-size: 1.6rem;
    font-weight: 700;
    color: var(--text) !important;
    margin-bottom: 1.2rem;
    border-bottom: 1px solid var(--border);
    padding-bottom: 0.75rem;
}

/* INFO / WARN */
.info {
    background: rgba(167,139,250,0.06);
    border-left: 3px solid var(--accent);
    padding: 0.9rem 1.2rem;
    margin: 0.75rem 0;
    font-size: 0.82rem;
    color: var(--text2) !important;
    line-height: 1.6;
    font-family: var(--font-main) !important;
}
.success-box {
    background: rgba(52,211,153,0.08);
    border: 1px solid rgba(52,211,153,0.3);
    border-radius: 10px;
    padding: 1rem 1.25rem;
    margin: 0.75rem 0;
    font-size: 0.85rem;
    color: #34d399 !important;
}
.error-box {
    background: rgba(244,114,182,0.08);
    border: 1px solid rgba(244,114,182,0.3);
    border-radius: 10px;
    padding: 1rem 1.25rem;
    margin: 0.75rem 0;
    font-size: 0.85rem;
    color: #f472b6 !important;
}

/* METRIC */
.metric {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.2rem 1.4rem;
    text-align: center;
}
.metric-val {
    font-family: var(--font-mono) !important;
    font-size: 2rem;
    font-weight: 700;
    color: var(--accent) !important;
    line-height: 1;
}
.metric-label {
    font-size: 0.72rem;
    color: var(--text2) !important;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-top: 0.3rem;
}

/* SCORE BADGE */
.score-badge {
    display: inline-block;
    background: linear-gradient(135deg, rgba(167,139,250,0.2), rgba(244,114,182,0.2));
    border: 1px solid var(--accent);
    border-radius: 100px;
    padding: 0.4rem 1.2rem;
    font-family: var(--font-mono) !important;
    font-size: 0.8rem;
    color: var(--accent) !important;
    font-weight: 600;
}

/* BUTTONS */
.stButton > button {
    background: linear-gradient(135deg, var(--accent), var(--accent2)) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: var(--font-main) !important;
    font-weight: 700 !important;
    font-size: 0.85rem !important;
    padding: 0.55rem 1.5rem !important;
    transition: opacity 0.2s !important;
}
.stButton > button:hover { opacity: 0.85 !important; }

/* INPUTS */
.stTextInput input, .stNumberInput input {
    background: #ffffff !important;
    border: 1px solid #e5e0f5 !important;
    border-radius: 8px !important;
    color: #1a1a2e !important;
    font-family: var(--font-mono) !important;
}
.stTextInput input:focus, .stNumberInput input:focus {
    border-color: #7c3aed !important;
    box-shadow: 0 0 0 2px rgba(124,58,237,0.15) !important;
}
.stSelectbox > div > div {
    background: #ffffff !important;
    border: 1px solid #e5e0f5 !important;
    border-radius: 8px !important;
    color: #1a1a2e !important;
}
.stSlider > div { color: var(--text) !important; }
.stTabs [data-baseweb="tab-list"] {
    background: var(--surface) !important;
    border-bottom: 1px solid var(--border) !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: var(--muted) !important;
    font-family: var(--font-main) !important;
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    border-bottom: 2px solid transparent !important;
}
.stTabs [aria-selected="true"] {
    color: var(--accent) !important;
    border-bottom: 2px solid var(--accent) !important;
}
[data-testid="stSidebar"] .stButton > button {
    background: linear-gradient(135deg, var(--accent), var(--accent2)) !important;
    color: white !important;
}
details {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    padding: 0.5rem 1rem !important;
}
summary { color: var(--text2) !important; cursor: pointer; font-size: 0.85rem; }
hr { border-color: var(--border) !important; margin: 1.5rem 0; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PLOTLY THEME
# ─────────────────────────────────────────────
PLOT = dict(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(253,244,255,0.6)',
    font=dict(family='JetBrains Mono, monospace', color='#4b5563', size=11),
    xaxis=dict(gridcolor='#e5e0f5', zerolinecolor='#c4b5fd', linecolor='#e5e0f5'),
    yaxis=dict(gridcolor='#e5e0f5', zerolinecolor='#c4b5fd', linecolor='#e5e0f5'),
    margin=dict(l=40, r=20, t=40, b=40),
    legend=dict(bgcolor='rgba(0,0,0,0)', bordercolor='#e5e0f5', borderwidth=1),
)
C1 = '#a78bfa'
C2 = '#f472b6'
C3 = '#34d399'
C4 = '#fbbf24'

# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
if 'page' not in st.session_state:
    st.session_state['page'] = 'Beranda'
if 'skor' not in st.session_state:
    st.session_state['skor'] = 0
if 'total_soal' not in st.session_state:
    st.session_state['total_soal'] = 0
if 'soal_aktif' not in st.session_state:
    st.session_state['soal_aktif'] = None
if 'jawaban_diperiksa' not in st.session_state:
    st.session_state['jawaban_diperiksa'] = False

# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
<div style="padding:2rem 0 2rem 0; text-align:center;">
    <div style="font-size:2.2rem; margin-bottom:0.75rem;">✦</div>
    <div style="font-family:'Quicksand',sans-serif; font-size:1.25rem;
                font-weight:800; color:#1a1a2e; letter-spacing:-0.01em;
                line-height:1.2;">
        Smart Learning
    </div>
    <div style="font-family:'Nunito',sans-serif; font-size:0.72rem;
                letter-spacing:0.18em; color:#7c3aed; text-transform:uppercase;
                margin-top:0.3rem; font-weight:700;">
        Bilangan Kompleks
    </div>
</div>
<hr style="border:none; border-top:1px solid #e5e0f5; margin:0 0 1rem 0;">
    """, unsafe_allow_html=True)

    pages = [
        ("Beranda",                   "01"),
        ("Materi",                    "02"),
        ("Visualisasi",               "03"),
        ("Kalkulator Modulus",        "04"),
        ("Deteksi Kesalahan",         "05"),
        ("Aplikasi Dunia Nyata",      "06"),
        ("Latihan Soal",              "07"),
    ]
    for pg, num in pages:
        if st.button(f"{num}  {pg}", key=f"nav_{pg}", use_container_width=True):
            st.session_state['page'] = pg
            st.rerun()

    st.markdown("---")
    c1, c2 = st.columns(2)
    c1.markdown(f"""
    <div class="metric" style="padding:0.8rem;">
        <div class="metric-val" style="font-size:1.4rem;">{st.session_state['skor']}</div>
        <div class="metric-label">Skor</div>
    </div>""", unsafe_allow_html=True)
    c2.markdown(f"""
    <div class="metric" style="padding:0.8rem;">
        <div class="metric-val" style="font-size:1.4rem;">{st.session_state['total_soal']}</div>
        <div class="metric-label">Soal</div>
    </div>""", unsafe_allow_html=True)

    if st.session_state['total_soal'] > 0:
        pct = st.session_state['skor'] / st.session_state['total_soal'] * 100
        st.markdown(f"""
        <div style="text-align:center; margin-top:0.5rem;">
            <span class="score-badge">Akurasi {pct:.0f}%</span>
        </div>""", unsafe_allow_html=True)

    st.markdown("""
    <div style="font-family:'JetBrains Mono',monospace; font-size:0.8rem;
                color:#6b60a0; text-align:center; margin-top:1rem; line-height:2;">
        Created by<br>
        <span style="color:#ec4899; font-weight:700;">Devina Zuhra Utami</span><br>
        <span style="color:#7c3aed; font-weight:700;">& Amelia Putri</span><br>
        Pendidikan Matematika
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────
def sec(label, title):
    st.markdown(f'<div class="sec-label">{label}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-title">{title}</div>', unsafe_allow_html=True)

def formula(label, expr):
    st.markdown(f"""
    <div class="formula">
        <div class="formula-label">{label}</div>
        {expr}
    </div>""", unsafe_allow_html=True)

def info(text):
    st.markdown(f'<div class="info">{text}</div>', unsafe_allow_html=True)

def sukses(text):
    st.markdown(f'<div class="success-box">✓ &nbsp;{text}</div>', unsafe_allow_html=True)

def salah(text):
    st.markdown(f'<div class="error-box">✗ &nbsp;{text}</div>', unsafe_allow_html=True)

def bidang_kompleks(titik=None, sorot=None, judul="Bidang Kompleks (Argand)"):
    fig = go.Figure()
    fig.add_shape(type='line', x0=-5, x1=5, y0=0, y1=0,
                  line=dict(color='#4a3d80', width=1.5))
    fig.add_shape(type='line', x0=0, x1=0, y0=-5, y1=5,
                  line=dict(color='#4a3d80', width=1.5))
    for i in range(-4, 5):
        if i != 0:
            fig.add_shape(type='line', x0=i, x1=i, y0=-0.1, y1=0.1,
                          line=dict(color='#4a3d80', width=1))
            fig.add_shape(type='line', x0=-0.1, x1=0.1, y0=i, y1=i,
                          line=dict(color='#4a3d80', width=1))
    if titik:
        for t in titik:
            a, b, nama, warna = t
            fig.add_trace(go.Scatter(
                x=[0, a], y=[0, b], mode='lines',
                line=dict(color=warna, width=2, dash='dot'), showlegend=False
            ))
            fig.add_trace(go.Scatter(
                x=[a], y=[b], mode='markers+text',
                marker=dict(size=12, color=warna,
                            line=dict(color='white', width=2)),
                text=[nama], textposition='top right',
                textfont=dict(color=warna, size=12),
                name=nama
            ))
            fig.add_annotation(
                x=a/2, y=b/2,
                text=f"|z|={np.sqrt(a**2+b**2):.2f}",
                showarrow=False,
                font=dict(color=C4, size=10),
                bgcolor='rgba(26,19,50,0.8)'
            )
            fig.add_trace(go.Scatter(
                x=[a, a, 0], y=[0, b, b], mode='lines',
                line=dict(color=warna, width=1, dash='dash'),
                showlegend=False, opacity=0.4
            ))
    layout = {**PLOT}
    layout['xaxis'] = dict(**PLOT['xaxis'], range=[-5.5, 5.5], title='Re(z) — Bagian Real')
    layout['yaxis'] = dict(**PLOT['yaxis'], range=[-5.5, 5.5], title='Im(z) — Bagian Imajiner', scaleanchor='x')
    fig.update_layout(**layout, title=judul, height=420)
    fig.add_annotation(x=5.2, y=0.2, text="Re", showarrow=False,
                       font=dict(color='#6b60a0', size=11))
    fig.add_annotation(x=0.2, y=5.2, text="Im", showarrow=False,
                       font=dict(color='#6b60a0', size=11))
    return fig

# ─────────────────────────────────────────────
# PAGE: BERANDA
# ─────────────────────────────────────────────
def page_beranda():
    st.markdown("""
    <div class="hero">
        <div class="hero-badge">Smart Learning Dashboard</div>
        <div class="hero-title">
            Nilai Mutlak<br><span>Bilangan Kompleks</span>
        </div>
        <div class="hero-sub">
            Belajar modulus bilangan kompleks dengan visualisasi interaktif
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    items = [
        ("✦", "Materi", "Teori lengkap & rumus"),
        ("◈", "Visualisasi", "Bidang Argand interaktif"),
        ("⊕", "Kalkulator", "Hitung modulus otomatis"),
        ("◉", "Latihan", "Soal acak + koreksi"),
    ]
    for col, (icon, judul, sub) in zip([c1,c2,c3,c4], items):
        col.markdown(f"""
        <div class="card" style="text-align:center; padding:1.5rem 1rem;">
            <div style="font-size:1.8rem; margin-bottom:0.5rem; color:var(--accent);">{icon}</div>
            <div style="font-family:'Plus Jakarta Sans',sans-serif; font-size:0.9rem;
                        font-weight:700; color:var(--text); margin-bottom:0.3rem;">{judul}</div>
            <div style="font-size:0.75rem; color:var(--text2);">{sub}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")

    col_l, col_r = st.columns([3, 2])
    with col_l:
        sec("TOPIK UTAMA", "Apa yang akan Dipelajari?")
        topik = [
            ("Definisi Bilangan Kompleks", "Bentuk z = a + bi, bagian real dan imajiner"),
            ("Nilai Mutlak / Modulus", "Rumus |z| = √(a² + b²) dan interpretasi geometrisnya"),
            ("Representasi Geometris", "Visualisasi pada bidang Argand / bidang kompleks"),
            ("Sifat-sifat Modulus", "|z₁z₂| = |z₁||z₂|, |z₁/z₂| = |z₁|/|z₂|, dan lainnya"),
            ("Nilai Mutlak pada Fungsi", "Modulus untuk fungsi f(z) dengan variabel kompleks"),
            ("Aplikasi Nyata", "Rangkaian listrik AC, sinyal, dan getaran"),
        ]
        for judul, sub in topik:
            st.markdown(f"""
            <div style="display:flex; align-items:flex-start; gap:0.75rem;
                        padding:0.6rem 0; border-bottom:1px solid var(--border);">
                <div style="width:6px; height:6px; border-radius:50%;
                            background:var(--accent); flex-shrink:0; margin-top:6px;"></div>
                <div>
                    <span style="font-weight:600; font-size:0.85rem;
                                  color:var(--text);">{judul}</span>
                    <span style="font-size:0.78rem; color:var(--text2);
                                  margin-left:0.5rem;">{sub}</span>
                </div>
            </div>""", unsafe_allow_html=True)

    with col_r:
        sec("RUMUS KUNCI", "Modulus Bilangan Kompleks")
        formula("Definisi", "z = a + bi")
        formula("Modulus", "|z| = √(a² + b²)")
        formula("Modulus Kuadrat", "|z|² = a² + b² = z · z̄")
        formula("Modulus Konjugat", "|z̄| = |z|")
        formula("Segitiga Ketaksamaan", "|z₁ + z₂| ≤ |z₁| + |z₂|")

        info("z̄ = konjugat dari z = a − bi &nbsp;|&nbsp; a = Re(z) &nbsp;|&nbsp; b = Im(z)")

# ─────────────────────────────────────────────
# PAGE: MATERI
# ─────────────────────────────────────────────
def page_materi():
    st.markdown("""
    <div class="hero" style="padding:1.8rem 2.5rem;">
        <div class="hero-badge">Modul 02</div>
        <div class="hero-title" style="font-size:2rem;">
            Materi: <span>Nilai Mutlak Bilangan Kompleks</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs([
        "DEFINISI & KONSEP", "SIFAT-SIFAT", "FUNGSI KOMPLEKS", "CONTOH SOAL"
    ])

    with tab1:
        sec("DASAR", "Bilangan Kompleks dan Modulus")
        col_l, col_r = st.columns([3, 2])
        with col_l:
            st.markdown("""
            <div class="card">
                <div class="card-title">Definisi Bilangan Kompleks</div>
                <div class="card-body">
                    Bilangan kompleks adalah bilangan berbentuk <b style="color:#a78bfa">z = a + bi</b>,
                    di mana:<br><br>
                    &bull; <b>a</b> = bagian real (Re(z)) — bilangan nyata<br>
                    &bull; <b>b</b> = bagian imajiner (Im(z)) — bilangan nyata<br>
                    &bull; <b>i</b> = unit imajiner, dengan sifat i² = −1<br><br>
                    Himpunan semua bilangan kompleks dilambangkan dengan <b style="color:#a78bfa">ℂ</b>.
                </div>
            </div>""", unsafe_allow_html=True)

            st.markdown("""
            <div class="card">
                <div class="card-title">Nilai Mutlak / Modulus</div>
                <div class="card-body">
                    Nilai mutlak (modulus) dari bilangan kompleks z = a + bi adalah
                    <b style="color:#f472b6">jarak titik z dari titik asal O(0,0)</b>
                    pada bidang kompleks.<br><br>
                    Secara geometris, modulus adalah panjang vektor dari O ke titik (a, b).
                    Ini berasal langsung dari <b>Teorema Pythagoras</b>:<br><br>
                    Jika kita gambar titik z = a + bi pada bidang Argand, maka sisi tegak = b,
                    sisi datar = a, dan hipotenusa = |z|.
                </div>
            </div>""", unsafe_allow_html=True)

        with col_r:
            formula("Rumus Utama", "|z| = √(a² + b²)")
            formula("Contoh", "z = 3 + 4i<br>|z| = √(3² + 4²) = √25 = 5")
            formula("Modulus Kuadrat", "|z|² = z · z̄<br>z̄ = a − bi (konjugat)")
            formula("Notasi", "|z| = r = mod(z)")

            info("Perhatikan: |z| selalu bernilai non-negatif. |z| = 0 hanya jika z = 0.")

        st.markdown("---")
        sec("INTERPRETASI", "Representasi pada Bidang Argand")
        st.markdown("""
        <div class="card">
            <div class="card-title">Bidang Argand (Bidang Kompleks)</div>
            <div class="card-body">
                Bidang Argand adalah sistem koordinat di mana:<br>
                &bull; Sumbu horizontal = sumbu real (Re)<br>
                &bull; Sumbu vertikal = sumbu imajiner (Im)<br>
                &bull; Setiap bilangan kompleks z = a + bi dipetakan ke titik (a, b)<br><br>
                Modulus |z| = jarak Euclidean dari O(0,0) ke titik (a, b) = √(a² + b²).
            </div>
        </div>""", unsafe_allow_html=True)

        fig = bidang_kompleks(
            titik=[
                (3, 4, "z₁ = 3+4i", C1),
                (-2, 3, "z₂ = −2+3i", C2),
                (1, -3, "z₃ = 1−3i", C3),
            ],
            judul="Contoh Bilangan Kompleks pada Bidang Argand"
        )
        st.plotly_chart(fig, use_container_width=True)
        info("Garis putus-putus menunjukkan proyeksi ke sumbu real dan imajiner. "
             "Panjang garis dari O ke titik = nilai modulus.")

    with tab2:
        sec("SIFAT", "Sifat-sifat Nilai Mutlak Bilangan Kompleks")

        sifat = [
            ("Non-negatif", "|z| ≥ 0, dan |z| = 0 ⟺ z = 0",
             "Modulus selalu bernilai nol atau positif."),
            ("Simetri Konjugat", "|z̄| = |z|",
             "Modulus konjugat sama dengan modulus bilangan aslinya."),
            ("Perkalian", "|z₁ · z₂| = |z₁| · |z₂|",
             "Modulus hasil kali = hasil kali modulus masing-masing."),
            ("Pembagian", "|z₁ / z₂| = |z₁| / |z₂|, z₂ ≠ 0",
             "Modulus hasil bagi = hasil bagi modulus."),
            ("Pangkat", "|zⁿ| = |z|ⁿ",
             "Modulus pangkat n = modulus dipangkatkan n."),
            ("Ketaksamaan Segitiga", "|z₁ + z₂| ≤ |z₁| + |z₂|",
             "Panjang sisi ketiga ≤ jumlah dua sisi lainnya."),
            ("Ketaksamaan Balik", "||z₁| − |z₂|| ≤ |z₁ − z₂|",
             "Selisih modulus ≤ modulus selisih."),
            ("Modulus Kuadrat", "|z|² = z · z̄ = a² + b²",
             "Cara alternatif menghitung modulus menggunakan konjugat."),
        ]

        for i in range(0, len(sifat), 2):
            col1, col2 = st.columns(2)
            for col, j in zip([col1, col2], [i, i+1]):
                if j < len(sifat):
                    nama, rumus, penj = sifat[j]
                    col.markdown(f"""
                    <div class="card">
                        <div class="card-title">{nama}</div>
                        <div style="font-family:'JetBrains Mono',monospace;
                                    font-size:1rem; color:#fbbf24; margin-bottom:0.5rem;
                                    padding:0.5rem 0.75rem; background:var(--surface2);
                                    border-radius:8px;">
                            {rumus}
                        </div>
                        <div class="card-body" style="font-size:0.78rem;">{penj}</div>
                    </div>""", unsafe_allow_html=True)

    with tab3:
        sec("FUNGSI", "Nilai Mutlak pada Fungsi Variabel Kompleks")

        st.markdown("""
        <div class="card">
            <div class="card-title">Fungsi Kompleks f(z)</div>
            <div class="card-body">
                Fungsi kompleks adalah pemetaan f: ℂ → ℂ. Untuk z = a + bi,
                nilai fungsi f(z) pada umumnya juga berupa bilangan kompleks.<br><br>
                <b style="color:#a78bfa">Modulus fungsi |f(z)|</b> mengukur "jarak" nilai fungsi dari titik asal
                di bidang kompleks output.
            </div>
        </div>""", unsafe_allow_html=True)

        formula("Fungsi Linear", "f(z) = αz + β, α,β ∈ ℂ<br>|f(z)| = |αz + β|")
        formula("Fungsi Kuadrat", "f(z) = z²<br>|f(z)| = |z|²")
        formula("Fungsi Eksponensial", "f(z) = eᶻ = eᵃ(cos b + i sin b)<br>|f(z)| = eᵃ")
        formula("Fungsi Trigonometri", "f(z) = sin(z)<br>|sin(z)|² = sin²(a) + sinh²(b)")

        st.markdown("---")
        st.markdown("""
        <div class="card">
            <div class="card-title">Contoh Perhitungan |f(z)|</div>
            <div class="card-body">
                <b>Soal:</b> Hitung |f(z)| untuk f(z) = z² − 2z + 3 pada z = 1 + 2i<br><br>
                <b>Langkah 1:</b> Hitung z² = (1+2i)² = 1 + 4i + 4i² = 1 + 4i − 4 = −3 + 4i<br>
                <b>Langkah 2:</b> Hitung 2z = 2(1+2i) = 2 + 4i<br>
                <b>Langkah 3:</b> f(z) = (−3+4i) − (2+4i) + 3 = −3+4i−2−4i+3 = −2 + 0i = −2<br>
                <b>Langkah 4:</b> |f(z)| = |−2| = 2
            </div>
        </div>""", unsafe_allow_html=True)

    with tab4:
        sec("LATIHAN", "Contoh Soal dan Pembahasan")

        contoh = [
            {
                "soal": "Hitung |z| jika z = 5 − 12i",
                "langkah": [
                    "Identifikasi: a = 5, b = −12",
                    "|z| = √(a² + b²) = √(5² + (−12)²)",
                    "|z| = √(25 + 144) = √169",
                    "|z| = 13"
                ],
                "jawaban": "13"
            },
            {
                "soal": "Jika z₁ = 3+4i dan z₂ = 5−12i, hitung |z₁ · z₂|",
                "langkah": [
                    "|z₁| = √(9+16) = √25 = 5",
                    "|z₂| = √(25+144) = √169 = 13",
                    "Gunakan sifat: |z₁·z₂| = |z₁|·|z₂|",
                    "|z₁·z₂| = 5 × 13 = 65"
                ],
                "jawaban": "65"
            },
            {
                "soal": "Buktikan |z|² = z · z̄ untuk z = 2 + 3i",
                "langkah": [
                    "z = 2+3i, z̄ = 2−3i",
                    "z · z̄ = (2+3i)(2−3i) = 4 − 9i² = 4 + 9 = 13",
                    "|z|² = (√(4+9))² = 13 ✓",
                    "Terbukti: z · z̄ = |z|² = 13"
                ],
                "jawaban": "13"
            },
        ]

        for i, c in enumerate(contoh):
            with st.expander(f"Contoh {i+1}: {c['soal']}"):
                st.markdown("**Langkah penyelesaian:**")
                for j, l in enumerate(c['langkah']):
                    st.markdown(f"""
                    <div style="display:flex; gap:0.75rem; align-items:flex-start;
                                padding:0.4rem 0; border-bottom:1px solid var(--border);">
                        <div style="min-width:22px; height:22px; border-radius:50%;
                                    background:var(--accent); color:#0f0a1e;
                                    display:flex; align-items:center; justify-content:center;
                                    font-size:0.7rem; font-weight:700; flex-shrink:0;">{j+1}</div>
                        <div style="font-family:'JetBrains Mono',monospace;
                                    font-size:0.85rem; color:var(--text); padding-top:2px;">{l}</div>
                    </div>""", unsafe_allow_html=True)
                st.markdown(f"""
                <div class="success-box" style="margin-top:0.75rem;">
                    Jawaban: <b>{c['jawaban']}</b>
                </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PAGE: VISUALISASI
# ─────────────────────────────────────────────
def page_visualisasi():
    st.markdown("""
    <div class="hero" style="padding:1.8rem 2.5rem;">
        <div class="hero-badge">Modul 03</div>
        <div class="hero-title" style="font-size:2rem;">
            Visualisasi <span>Bilangan Kompleks</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["INPUT MANUAL", "EKSPLORASI INTERAKTIF", "LINGKARAN MODULUS"])

    with tab1:
        sec("INPUT", "Masukkan Bilangan Kompleks")
        col1, col2 = st.columns(2)
        with col1:
            a1 = st.number_input("Bagian Real z₁ (a)", value=3.0, format="%.2f", key="v_a1")
            b1 = st.number_input("Bagian Imajiner z₁ (b)", value=4.0, format="%.2f", key="v_b1")
        with col2:
            a2 = st.number_input("Bagian Real z₂ (a)", value=-2.0, format="%.2f", key="v_a2")
            b2 = st.number_input("Bagian Imajiner z₂ (b)", value=3.0, format="%.2f", key="v_b2")

        z1 = complex(a1, b1)
        z2 = complex(a2, b2)
        mod1 = abs(z1)
        mod2 = abs(z2)
        arg1 = cmath.phase(z1)
        arg2 = cmath.phase(z2)

        c1, c2, c3, c4 = st.columns(4)
        c1.markdown(f"""<div class="metric"><div class="metric-val">{mod1:.3f}</div>
                    <div class="metric-label">|z₁|</div></div>""", unsafe_allow_html=True)
        c2.markdown(f"""<div class="metric"><div class="metric-val">{mod2:.3f}</div>
                    <div class="metric-label">|z₂|</div></div>""", unsafe_allow_html=True)
        c3.markdown(f"""<div class="metric"><div class="metric-val">{np.degrees(arg1):.1f}°</div>
                    <div class="metric-label">Arg(z₁)</div></div>""", unsafe_allow_html=True)
        c4.markdown(f"""<div class="metric"><div class="metric-val">{np.degrees(arg2):.1f}°</div>
                    <div class="metric-label">Arg(z₂)</div></div>""", unsafe_allow_html=True)

        fig = bidang_kompleks(
            titik=[(a1, b1, f"z₁={a1:+.1f}{b1:+.1f}i", C1),
                   (a2, b2, f"z₂={a2:+.1f}{b2:+.1f}i", C2)],
            judul="Visualisasi z₁ dan z₂ pada Bidang Argand"
        )
        st.plotly_chart(fig, use_container_width=True)

        # Operasi
        st.markdown("---")
        sec("OPERASI", "Operasi pada z₁ dan z₂")
        ops = {
            "z₁ + z₂": z1 + z2,
            "z₁ − z₂": z1 - z2,
            "z₁ × z₂": z1 * z2,
            "z₁ / z₂": z1 / z2 if z2 != 0 else None,
        }
        cols = st.columns(4)
        for col, (nama, val) in zip(cols, ops.items()):
            if val is not None:
                col.markdown(f"""
                <div class="card" style="text-align:center;">
                    <div class="card-title">{nama}</div>
                    <div style="font-family:'JetBrains Mono',monospace; font-size:0.82rem;
                                color:var(--accent4);">
                        {val.real:+.3f}{val.imag:+.3f}i
                    </div>
                    <div style="font-size:0.75rem; color:var(--text2); margin-top:0.3rem;">
                        |{nama}| = {abs(val):.3f}
                    </div>
                </div>""", unsafe_allow_html=True)

    with tab2:
        sec("EKSPLORASI", "Eksplorasi dengan Slider")
        col1, col2 = st.columns(2)
        with col1:
            a_exp = st.slider("Bagian Real (a)", -5.0, 5.0, 2.0, 0.1)
            b_exp = st.slider("Bagian Imajiner (b)", -5.0, 5.0, 3.0, 0.1)
        with col2:
            mod_exp = np.sqrt(a_exp**2 + b_exp**2)
            arg_exp = np.degrees(cmath.phase(complex(a_exp, b_exp)))
            st.markdown(f"""
            <div class="card" style="margin-top:1rem;">
                <div class="card-title">Hasil Perhitungan</div>
                <div style="font-family:'JetBrains Mono',monospace; font-size:0.9rem;
                            color:var(--text); line-height:2;">
                    z = {a_exp:+.1f} {'+' if b_exp >= 0 else ''}{b_exp:.1f}i<br>
                    <span style="color:#a78bfa;">|z| = √({a_exp:.1f}² + {b_exp:.1f}²)</span><br>
                    <span style="color:#f472b6;">|z| = √({a_exp**2:.1f} + {b_exp**2:.1f})</span><br>
                    <span style="color:#34d399; font-size:1.1rem; font-weight:700;">
                        |z| = {mod_exp:.4f}
                    </span><br>
                    <span style="color:#fbbf24;">Arg(z) = {arg_exp:.2f}°</span>
                </div>
            </div>""", unsafe_allow_html=True)

        fig = bidang_kompleks(
            titik=[(a_exp, b_exp, f"z = {a_exp:+.1f}{b_exp:+.1f}i", C1)],
            judul=f"z = {a_exp:+.1f}{b_exp:+.1f}i  →  |z| = {mod_exp:.4f}"
        )
        # Tambah lingkaran modulus
        theta = np.linspace(0, 2*np.pi, 100)
        fig.add_trace(go.Scatter(
            x=mod_exp*np.cos(theta), y=mod_exp*np.sin(theta),
            mode='lines', line=dict(color=C1, width=1, dash='dot'),
            name=f'Lingkaran |z|={mod_exp:.2f}', opacity=0.4
        ))
        st.plotly_chart(fig, use_container_width=True)

    with tab3:
        sec("LINGKARAN", "Himpunan Titik dengan Modulus Konstan")
        info("Himpunan semua bilangan kompleks z dengan |z| = r membentuk lingkaran "
             "berpusat di O(0,0) dengan jari-jari r pada bidang Argand.")

        r_vals = st.multiselect(
            "Pilih nilai r (jari-jari lingkaran)",
            [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0],
            default=[1.0, 2.0, 3.0]
        )
        colors_circ = [C1, C2, C3, C4, '#60a5fa', '#e879f9', '#fb923c']

        fig = go.Figure()
        fig.add_shape(type='line', x0=-5, x1=5, y0=0, y1=0,
                      line=dict(color='#4a3d80', width=1.5))
        fig.add_shape(type='line', x0=0, x1=0, y0=-5, y1=5,
                      line=dict(color='#4a3d80', width=1.5))
        theta = np.linspace(0, 2*np.pi, 200)
        for i, r in enumerate(r_vals):
            c = colors_circ[i % len(colors_circ)]
            fig.add_trace(go.Scatter(
                x=r*np.cos(theta), y=r*np.sin(theta),
                mode='lines', name=f'|z| = {r}',
                line=dict(color=c, width=2)
            ))
            fig.add_annotation(x=r+0.1, y=0.2, text=f"r={r}",
                                showarrow=False, font=dict(color=c, size=10))
        layout2 = {**PLOT}
        layout2['xaxis'] = dict(**PLOT['xaxis'], range=[-5.5, 5.5], title='Re(z)', scaleanchor='y')
        layout2['yaxis'] = dict(**PLOT['yaxis'], range=[-5.5, 5.5], title='Im(z)')
        fig.update_layout(**layout2, title="Lingkaran-lingkaran Modulus pada Bidang Argand", height=450)
        st.plotly_chart(fig, use_container_width=True)

# ─────────────────────────────────────────────
# PAGE: KALKULATOR
# ─────────────────────────────────────────────
def page_kalkulator():
    st.markdown("""
    <div class="hero" style="padding:1.8rem 2.5rem;">
        <div class="hero-badge">Modul 04</div>
        <div class="hero-title" style="font-size:2rem;">
            Kalkulator <span>Modulus</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["KALKULATOR DASAR", "KALKULATOR FUNGSI"])

    with tab1:
        sec("HITUNG", "Modulus Bilangan Kompleks")
        col1, col2 = st.columns([1, 1])
        with col1:
            mode = st.radio("Mode Input", ["Bentuk a + bi", "Bentuk Polar (r, θ)"],
                            horizontal=True)
            if mode == "Bentuk a + bi":
                a_k = st.number_input("Bagian Real (a)", value=3.0, format="%.4f", key="k_a")
                b_k = st.number_input("Bagian Imajiner (b)", value=4.0, format="%.4f", key="k_b")
                z_k = complex(a_k, b_k)
            else:
                r_k = st.number_input("Modulus (r)", value=5.0, min_value=0.0,
                                       format="%.4f", key="k_r")
                theta_k = st.number_input("Argumen θ (derajat)", value=53.13,
                                           format="%.4f", key="k_theta")
                z_k = cmath.rect(r_k, np.radians(theta_k))
                a_k, b_k = z_k.real, z_k.imag

        with col2:
            mod_k = abs(z_k)
            arg_k = cmath.phase(z_k)
            konj_k = z_k.conjugate()

            st.markdown(f"""
            <div class="card">
                <div class="card-title">Hasil Perhitungan</div>
                <div style="font-family:'JetBrains Mono',monospace; line-height:2.2;
                            font-size:0.88rem; color:var(--text);">
                    <div>z = <span style="color:#a78bfa;">{a_k:.4f} {'+' if b_k >= 0 else ''}{b_k:.4f}i</span></div>
                    <div>z̄ = <span style="color:#f472b6;">{konj_k.real:.4f} {'+' if konj_k.imag >= 0 else ''}{konj_k.imag:.4f}i</span></div>
                    <div>|z| = <span style="color:#34d399; font-size:1.1rem; font-weight:700;">{mod_k:.6f}</span></div>
                    <div>|z|² = <span style="color:#fbbf24;">{mod_k**2:.6f}</span></div>
                    <div>Arg(z) = <span style="color:#60a5fa;">{np.degrees(arg_k):.4f}°</span></div>
                    <div>Arg(z) = <span style="color:#60a5fa;">{arg_k:.6f} rad</span></div>
                    <div>Bentuk Polar: <span style="color:#e879f9;">{mod_k:.4f}∠{np.degrees(arg_k):.2f}°</span></div>
                </div>
            </div>""", unsafe_allow_html=True)

            st.markdown(f"""
            <div class="card" style="margin-top:0.75rem;">
                <div class="card-title">Verifikasi |z|² = z·z̄</div>
                <div style="font-family:'JetBrains Mono',monospace; font-size:0.82rem;
                            color:var(--text2); line-height:1.8;">
                    z · z̄ = ({a_k:.3f}+{b_k:.3f}i)({konj_k.real:.3f}{konj_k.imag:+.3f}i)<br>
                    = {a_k:.3f}² + {b_k:.3f}² = {a_k**2:.3f} + {b_k**2:.3f}<br>
                    = <span style="color:#34d399;">{a_k**2+b_k**2:.6f} ✓</span>
                </div>
            </div>""", unsafe_allow_html=True)

        fig = bidang_kompleks(
            titik=[(a_k, b_k, f"z={a_k:.2f}{b_k:+.2f}i", C1)],
            judul=f"|z| = {mod_k:.4f}"
        )
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        sec("FUNGSI", "Modulus Fungsi Kompleks f(z)")
        info("Masukkan nilai z, pilih fungsi f(z), sistem akan menghitung |f(z)| secara otomatis.")

        col1, col2 = st.columns(2)
        with col1:
            a_f = st.number_input("Re(z)", value=1.0, format="%.3f", key="f_a")
            b_f = st.number_input("Im(z)", value=1.0, format="%.3f", key="f_b")
            fungsi = st.selectbox("Pilih f(z)", [
                "f(z) = z²",
                "f(z) = z³",
                "f(z) = 1/z",
                "f(z) = eᶻ",
                "f(z) = z + z̄",
                "f(z) = z · z̄",
                "f(z) = (z−1)/(z+1)",
                "f(z) = z² + 1",
            ])
        with col2:
            z_f = complex(a_f, b_f)
            try:
                if fungsi == "f(z) = z²":
                    fz = z_f**2
                elif fungsi == "f(z) = z³":
                    fz = z_f**3
                elif fungsi == "f(z) = 1/z":
                    fz = 1/z_f if z_f != 0 else None
                elif fungsi == "f(z) = eᶻ":
                    fz = cmath.exp(z_f)
                elif fungsi == "f(z) = z + z̄":
                    fz = z_f + z_f.conjugate()
                elif fungsi == "f(z) = z · z̄":
                    fz = z_f * z_f.conjugate()
                elif fungsi == "f(z) = (z−1)/(z+1)":
                    fz = (z_f-1)/(z_f+1) if z_f != -1 else None
                elif fungsi == "f(z) = z² + 1":
                    fz = z_f**2 + 1

                if fz is not None:
                    st.markdown(f"""
                    <div class="card">
                        <div class="card-title">Hasil {fungsi}</div>
                        <div style="font-family:'JetBrains Mono',monospace;
                                    line-height:2.2; font-size:0.88rem; color:var(--text);">
                            <div>z = <span style="color:#a78bfa;">{a_f:.3f}{b_f:+.3f}i</span></div>
                            <div>f(z) = <span style="color:#f472b6;">{fz.real:.6f}{fz.imag:+.6f}i</span></div>
                            <div>|f(z)| = <span style="color:#34d399; font-size:1.1rem; font-weight:700;">{abs(fz):.6f}</span></div>
                            <div>|z| = <span style="color:#fbbf24;">{abs(z_f):.6f}</span></div>
                            <div>Re(f(z)) = <span style="color:#60a5fa;">{fz.real:.6f}</span></div>
                            <div>Im(f(z)) = <span style="color:#e879f9;">{fz.imag:.6f}</span></div>
                        </div>
                    </div>""", unsafe_allow_html=True)
                else:
                    st.error("Fungsi tidak terdefinisi untuk nilai z ini.")
            except Exception as e:
                st.error(f"Error: {e}")

# ─────────────────────────────────────────────
# PAGE: DETEKSI KESALAHAN
# ─────────────────────────────────────────────
def page_deteksi():
    st.markdown("""
    <div class="hero" style="padding:1.8rem 2.5rem;">
        <div class="hero-badge">Modul 05</div>
        <div class="hero-title" style="font-size:2rem;">
            Deteksi <span>Kesalahan Umum</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    info("Masukkan jawabanmu dan sistem akan langsung memeriksa apakah benar atau salah, "
         "beserta penjelasan kesalahan yang sering terjadi.")

    tab1, tab2 = st.tabs(["CEK JAWABAN", "KESALAHAN UMUM"])

    with tab1:
        sec("CEK", "Periksa Jawaban Modulus")
        col1, col2 = st.columns(2)
        with col1:
            a_d = st.number_input("Bagian Real (a)", value=3.0, format="%.2f", key="d_a")
            b_d = st.number_input("Bagian Imajiner (b)", value=4.0, format="%.2f", key="d_b")
            st.markdown(f"""
            <div class="formula">
                z = {a_d:.2f} {'+' if b_d >= 0 else ''}{b_d:.2f}i
            </div>""", unsafe_allow_html=True)
        with col2:
            jawaban = st.number_input("Jawaban |z| menurut kamu:", value=0.0,
                                       format="%.4f", key="d_jaw")
            toleransi = st.select_slider("Toleransi kesalahan",
                                          options=[0.0001, 0.001, 0.01, 0.1],
                                          value=0.01)
            if st.button("Periksa Jawaban", type="primary", key="btn_cek"):
                benar = abs(a_d**2 + b_d**2)**0.5
                selisih = abs(jawaban - benar)
                if selisih <= toleransi:
                    sukses(f"BENAR! |z| = √({a_d}² + {b_d}²) = √{a_d**2+b_d**2:.2f} = {benar:.4f}")
                else:
                    salah(f"SALAH. Jawaban kamu: {jawaban:.4f} | Jawaban benar: {benar:.4f}")
                    st.markdown(f"""
                    <div class="card" style="margin-top:0.5rem;">
                        <div class="card-title">Pembahasan</div>
                        <div style="font-family:'JetBrains Mono',monospace; font-size:0.82rem;
                                    color:var(--text2); line-height:2;">
                            Langkah 1: a = {a_d}, b = {b_d}<br>
                            Langkah 2: a² = {a_d**2:.4f}, b² = {b_d**2:.4f}<br>
                            Langkah 3: a² + b² = {a_d**2+b_d**2:.4f}<br>
                            Langkah 4: |z| = √{a_d**2+b_d**2:.4f} = <span style="color:#34d399;">{benar:.4f}</span>
                        </div>
                    </div>""", unsafe_allow_html=True)

        st.markdown("---")
        sec("VERIFIKASI", "Cek Sifat-sifat Modulus")
        a1_v = st.number_input("Re(z₁)", value=3.0, format="%.2f", key="v1_a")
        b1_v = st.number_input("Im(z₁)", value=4.0, format="%.2f", key="v1_b")
        a2_v = st.number_input("Re(z₂)", value=1.0, format="%.2f", key="v2_a")
        b2_v = st.number_input("Im(z₂)", value=2.0, format="%.2f", key="v2_b")

        z1_v = complex(a1_v, b1_v)
        z2_v = complex(a2_v, b2_v)

        sifat_cek = {
            "|z₁·z₂| = |z₁|·|z₂|": (
                abs(z1_v*z2_v),
                abs(z1_v)*abs(z2_v)
            ),
            "|z₁+z₂| ≤ |z₁|+|z₂|": (
                abs(z1_v+z2_v),
                abs(z1_v)+abs(z2_v),
                "≤"
            ),
            "|z₁|² = z₁·z̄₁": (
                abs(z1_v)**2,
                (z1_v*z1_v.conjugate()).real
            ),
        }
        for nama, vals in sifat_cek.items():
            kiri, kanan = vals[0], vals[1]
            op = vals[2] if len(vals) > 2 else "="
            if op == "=":
                valid = abs(kiri - kanan) < 1e-9
            else:
                valid = kiri <= kanan + 1e-9
            if valid:
                sukses(f"{nama} → {kiri:.4f} {op} {kanan:.4f} ✓")
            else:
                salah(f"{nama} → {kiri:.4f} {op} {kanan:.4f} ✗")

    with tab2:
        sec("KESALAHAN", "Kesalahan Umum Mahasiswa")
        kesalahan = [
            {
                "judul": "Kesalahan 1: Lupa Mengakarkan",
                "salah": "|3+4i| = 3² + 4² = 25",
                "benar": "|3+4i| = √(3² + 4²) = √25 = 5",
                "penjelasan": "Modulus adalah AKAR KUADRAT dari jumlah kuadrat. "
                              "Banyak mahasiswa lupa langkah pengakaran terakhir.",
                "warna": C2
            },
            {
                "judul": "Kesalahan 2: |a + bi| = |a| + |b|",
                "salah": "|3+4i| = |3| + |4| = 7",
                "benar": "|3+4i| = √(9+16) = √25 = 5",
                "penjelasan": "Modulus BUKAN jumlah nilai mutlak bagian real dan imajiner. "
                              "Rumus yang benar menggunakan Pythagoras.",
                "warna": C2
            },
            {
                "judul": "Kesalahan 3: Tanda Negatif Imajiner",
                "salah": "|3−4i| = √(3² − 4²) = √(−7) (tidak terdefinisi)",
                "benar": "|3−4i| = √(3² + (−4)²) = √(9+16) = 5",
                "penjelasan": "Saat menghitung modulus, bagian imajiner SELALU dikuadratkan "
                              "sehingga hasilnya positif, meskipun b negatif.",
                "warna": C2
            },
            {
                "judul": "Kesalahan 4: Salah Menerapkan Sifat Penjumlahan",
                "salah": "|z₁+z₂| = |z₁| + |z₂|",
                "benar": "|z₁+z₂| ≤ |z₁| + |z₂| (ketaksamaan segitiga)",
                "penjelasan": "Yang benar adalah KETAKSAMAAN, bukan persamaan. "
                              "Kesamaan hanya terjadi jika z₁ dan z₂ searah.",
                "warna": C2
            },
            {
                "judul": "Kesalahan 5: Salah Menghitung Modulus Fungsi",
                "salah": "|f(z)| = f(|z|) (selalu berlaku)",
                "benar": "|f(z)| ≠ f(|z|) pada umumnya",
                "penjelasan": "Modulus fungsi ≠ fungsi dari modulus. "
                              "Hitung f(z) dahulu, baru hitung modulusnya.",
                "warna": C2
            },
        ]
        for k in kesalahan:
            with st.expander(k["judul"]):
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"""
                    <div class="error-box">
                        <b>✗ Jawaban Salah:</b><br>
                        <span style="font-family:'JetBrains Mono',monospace;">{k['salah']}</span>
                    </div>""", unsafe_allow_html=True)
                with col2:
                    st.markdown(f"""
                    <div class="success-box">
                        <b>✓ Jawaban Benar:</b><br>
                        <span style="font-family:'JetBrains Mono',monospace;">{k['benar']}</span>
                    </div>""", unsafe_allow_html=True)
                info(k['penjelasan'])

# ─────────────────────────────────────────────
# PAGE: APLIKASI DUNIA NYATA
# ─────────────────────────────────────────────
def page_aplikasi():
    st.markdown("""
    <div class="hero" style="padding:1.8rem 2.5rem;">
        <div class="hero-badge">Modul 06</div>
        <div class="hero-title" style="font-size:2rem;">
            Aplikasi <span>Dunia Nyata</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["LISTRIK AC", "SINYAL & GELOMBANG", "MEKANIKA"])

    with tab1:
        sec("APLIKASI", "Rangkaian Listrik Arus Bolak-balik (AC)")
        st.markdown("""
        <div class="card">
            <div class="card-title">Impedansi dalam Rangkaian AC</div>
            <div class="card-body">
                Dalam rangkaian AC, impedansi Z adalah bilangan kompleks:<br><br>
                &bull; <b>Resistor R</b>: Z = R (murni real)<br>
                &bull; <b>Induktor L</b>: Z = jωL (murni imajiner positif)<br>
                &bull; <b>Kapasitor C</b>: Z = 1/jωC = −j/(ωC) (murni imajiner negatif)<br><br>
                <b>Modulus |Z|</b> = impedansi total = hambatan efektif terhadap arus AC.
            </div>
        </div>""", unsafe_allow_html=True)

        formula("Impedansi Total", "Z = R + j(ωL − 1/ωC)")
        formula("Modulus Impedansi", "|Z| = √(R² + (ωL − 1/ωC)²)")
        formula("Sudut Fase", "φ = arctan((ωL − 1/ωC) / R)")

        st.markdown("---")
        sec("SIMULATOR", "Simulator Impedansi AC")
        col1, col2 = st.columns(2)
        with col1:
            R = st.number_input("Resistansi R (Ω)", value=100.0, min_value=0.0, format="%.2f")
            L = st.number_input("Induktansi L (H)", value=0.1, min_value=0.0, format="%.4f")
            C = st.number_input("Kapasitansi C (F)", value=0.0001, min_value=0.00001,
                                format="%.6f")
            f = st.number_input("Frekuensi f (Hz)", value=50.0, min_value=1.0, format="%.2f")
        with col2:
            omega = 2 * np.pi * f
            X_L = omega * L
            X_C = 1 / (omega * C) if C > 0 else 0
            X = X_L - X_C
            Z = complex(R, X)
            mod_Z = abs(Z)
            fase = np.degrees(cmath.phase(Z))

            st.markdown(f"""
            <div class="card">
                <div class="card-title">Hasil Perhitungan</div>
                <div style="font-family:'JetBrains Mono',monospace; font-size:0.82rem;
                            color:var(--text); line-height:2.2;">
                    ω = 2πf = <span style="color:#a78bfa;">{omega:.2f} rad/s</span><br>
                    X_L = ωL = <span style="color:#34d399;">{X_L:.4f} Ω</span><br>
                    X_C = 1/ωC = <span style="color:#f472b6;">{X_C:.4f} Ω</span><br>
                    X = X_L − X_C = <span style="color:#fbbf24;">{X:.4f} Ω</span><br>
                    Z = <span style="color:#a78bfa;">{R:.2f}{X:+.4f}j Ω</span><br>
                    <b>|Z| = <span style="color:#34d399; font-size:1.1rem;">{mod_Z:.4f} Ω</span></b><br>
                    φ = <span style="color:#60a5fa;">{fase:.2f}°</span>
                </div>
            </div>""", unsafe_allow_html=True)

        # Plot impedansi vs frekuensi
        freqs = np.linspace(1, 1000, 500)
        omegas = 2 * np.pi * freqs
        X_Ls = omegas * L
        X_Cs = np.where(C > 0, 1/(omegas*C), 0)
        Xs = X_Ls - X_Cs
        Zs = np.sqrt(R**2 + Xs**2)

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=freqs, y=Zs, mode='lines',
                                  line=dict(color=C1, width=2.5), name='|Z|'))
        fig.add_trace(go.Scatter(x=freqs, y=X_Ls, mode='lines',
                                  line=dict(color=C3, width=1.5, dash='dot'), name='X_L'))
        fig.add_trace(go.Scatter(x=freqs, y=X_Cs, mode='lines',
                                  line=dict(color=C2, width=1.5, dash='dot'), name='X_C'))
        fig.add_vline(x=f, line_dash='dash', line_color=C4,
                      annotation_text=f"f={f:.0f}Hz")
        fig.update_layout(**PLOT, title="Impedansi vs Frekuensi",
                          xaxis_title="Frekuensi (Hz)", yaxis_title="|Z| (Ω)", height=350)
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        sec("SINYAL", "Representasi Sinyal sebagai Bilangan Kompleks")
        st.markdown("""
        <div class="card">
            <div class="card-title">Fasor (Phasor)</div>
            <div class="card-body">
                Sinyal sinusoidal v(t) = V₀ cos(ωt + φ) direpresentasikan sebagai fasor:<br><br>
                <b>V = V₀ e^(jφ) = V₀(cos φ + j sin φ)</b><br><br>
                &bull; <b>|V| = V₀</b> = amplitudo sinyal<br>
                &bull; <b>Arg(V) = φ</b> = sudut fase<br><br>
                Modulus fasor = amplitudo sinyal. Ini sangat berguna untuk analisis
                rangkaian AC karena perkalian fasor = pergeseran fase + perubahan amplitudo.
            </div>
        </div>""", unsafe_allow_html=True)

        formula("Representasi Fasor", "V = V₀ e^(jφ) = V₀∠φ")
        formula("Perkalian Fasor", "V₁·V₂ = |V₁||V₂|∠(φ₁+φ₂)")

        col1, col2 = st.columns(2)
        with col1:
            V0 = st.slider("Amplitudo V₀", 0.1, 10.0, 5.0, 0.1)
            phi = st.slider("Sudut fase φ (derajat)", -180, 180, 30)
            f_sig = st.slider("Frekuensi (Hz)", 1, 100, 10)
        with col2:
            t = np.linspace(0, 2/f_sig, 500)
            v_t = V0 * np.cos(2*np.pi*f_sig*t + np.radians(phi))
            fig = go.Figure(go.Scatter(x=t*1000, y=v_t, mode='lines',
                                        line=dict(color=C1, width=2)))
            fig.update_layout(**PLOT, title=f"v(t) = {V0}cos(2π·{f_sig}t + {phi}°)",
                              xaxis_title="Waktu (ms)", yaxis_title="Tegangan (V)", height=300)
            st.plotly_chart(fig, use_container_width=True)

    with tab3:
        sec("MEKANIKA", "Getaran dan Osilasi")
        st.markdown("""
        <div class="card">
            <div class="card-title">Osilasi Harmonik Kompleks</div>
            <div class="card-body">
                Solusi persamaan osilasi harmonik teredam menggunakan bilangan kompleks:<br><br>
                <b>z(t) = A e^((-γ + jω)t)</b><br><br>
                &bull; <b>|z(t)| = A e^(-γt)</b> = amplitudo yang meluruh<br>
                &bull; γ = koefisien redaman<br>
                &bull; ω = frekuensi sudut<br><br>
                Modulus |z(t)| memberikan <b>amplop peluruhan</b> dari getaran.
            </div>
        </div>""", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            A_osc = st.number_input("Amplitudo A", value=5.0, min_value=0.1, format="%.2f")
            gamma = st.slider("Koefisien Redaman γ", 0.0, 2.0, 0.3, 0.05)
            omega_osc = st.slider("Frekuensi ω (rad/s)", 0.5, 20.0, 5.0, 0.5)
        with col2:
            t_osc = np.linspace(0, 10, 1000)
            z_osc = A_osc * np.exp((-gamma + 1j*omega_osc)*t_osc)
            envelope = A_osc * np.exp(-gamma*t_osc)

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=t_osc, y=np.real(z_osc), mode='lines',
                                      line=dict(color=C1, width=2), name='Re(z(t))'))
            fig.add_trace(go.Scatter(x=t_osc, y=envelope, mode='lines',
                                      line=dict(color=C2, width=1.5, dash='dash'),
                                      name='|z(t)| (amplop)'))
            fig.add_trace(go.Scatter(x=t_osc, y=-envelope, mode='lines',
                                      line=dict(color=C2, width=1.5, dash='dash'),
                                      showlegend=False))
            fig.update_layout(**PLOT, title="Osilasi Harmonik Teredam",
                              xaxis_title="Waktu (s)", yaxis_title="Amplitudo", height=320)
            st.plotly_chart(fig, use_container_width=True)

# ─────────────────────────────────────────────
# PAGE: LATIHAN SOAL
# ─────────────────────────────────────────────
def generate_soal():
    tipe = random.randint(1, 6)

    if tipe == 1:
        a = random.randint(-8, 8)
        b = random.randint(-8, 8)
        while a == 0 and b == 0:
            a = random.randint(-8, 8)
            b = random.randint(-8, 8)
        jawaban = round(np.sqrt(a**2 + b**2), 4)
        return {
            "tipe": 1,
            "soal": f"Hitung nilai mutlak (modulus) dari z = {a} {'+' if b >= 0 else ''}{b}i",
            "jawaban": jawaban,
            "petunjuk": f"|z| = √({a}² + ({b})²) = √({a**2} + {b**2}) = √{a**2+b**2}",
            "a": a, "b": b
        }
    elif tipe == 2:
        a1 = random.randint(-5, 5)
        b1 = random.randint(-5, 5)
        a2 = random.randint(-5, 5)
        b2 = random.randint(-5, 5)
        mod1 = np.sqrt(a1**2 + b1**2)
        mod2 = np.sqrt(a2**2 + b2**2)
        jawaban = round(mod1 * mod2, 4)
        return {
            "tipe": 2,
            "soal": f"Jika z₁ = {a1}{b1:+}i dan z₂ = {a2}{b2:+}i, hitung |z₁ · z₂|",
            "jawaban": jawaban,
            "petunjuk": f"|z₁·z₂| = |z₁|·|z₂| = {mod1:.4f} × {mod2:.4f}",
            "a1": a1, "b1": b1, "a2": a2, "b2": b2
        }
    elif tipe == 3:
        a = random.choice([3, 5, 8, 6, 4, 12, 15])
        b = random.choice([4, 12, 6, 8, 3, 5, 20])
        mod = np.sqrt(a**2 + b**2)
        mod_sq = round(mod**2, 4)
        return {
            "tipe": 3,
            "soal": f"Hitung |z|² untuk z = {a} + {b}i",
            "jawaban": round(mod_sq, 4),
            "petunjuk": f"|z|² = a² + b² = {a}² + {b}² = {a**2} + {b**2} = {a**2+b**2}",
            "a": a, "b": b
        }
    elif tipe == 4:
        a = random.randint(-6, 6)
        b = random.randint(-6, 6)
        while a == 0 and b == 0:
            a = random.randint(-6, 6)
            b = random.randint(-6, 6)
        mod = np.sqrt(a**2 + b**2)
        mod_konj = mod
        return {
            "tipe": 4,
            "soal": f"Jika z = {a}{b:+}i, hitung |z̄| (modulus konjugat z)",
            "jawaban": round(mod_konj, 4),
            "petunjuk": f"z̄ = {a}{-b:+}i, |z̄| = √({a}² + ({-b})²) = {mod:.4f}",
            "a": a, "b": b
        }
    elif tipe == 5:
        a = random.randint(-5, 5)
        b = random.randint(-5, 5)
        while a == 0 and b == 0:
            a, b = random.randint(-5, 5), random.randint(-5, 5)
        z = complex(a, b)
        fz = z**2
        jawaban = round(abs(fz), 4)
        return {
            "tipe": 5,
            "soal": f"Hitung |f(z)| untuk f(z) = z² dengan z = {a}{b:+}i",
            "jawaban": jawaban,
            "petunjuk": f"f(z) = ({a}{b:+}i)² = {fz.real:.2f}{fz.imag:+.2f}i, |f(z)| = {jawaban}",
            "a": a, "b": b
        }
    else:
        a1 = random.randint(-4, 4)
        b1 = random.randint(-4, 4)
        a2 = random.randint(-4, 4)
        b2 = random.randint(-4, 4)
        z1 = complex(a1, b1)
        z2 = complex(a2, b2)
        mod_sum = round(abs(z1 + z2), 4)
        return {
            "tipe": 6,
            "soal": f"Hitung |z₁ + z₂| untuk z₁ = {a1}{b1:+}i dan z₂ = {a2}{b2:+}i",
            "jawaban": mod_sum,
            "petunjuk": f"z₁+z₂ = {a1+a2}{b1+b2:+}i, |z₁+z₂| = √({(a1+a2)**2}+{(b1+b2)**2}) = {mod_sum}",
            "a1": a1, "b1": b1, "a2": a2, "b2": b2
        }

def page_latihan():
    st.markdown("""
    <div class="hero" style="padding:1.8rem 2.5rem;">
        <div class="hero-badge">Modul 07</div>
        <div class="hero-title" style="font-size:2rem;">
            Latihan <span>Soal Interaktif</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.markdown(f"""<div class="metric"><div class="metric-val">{st.session_state['skor']}</div>
                <div class="metric-label">Skor</div></div>""", unsafe_allow_html=True)
    c2.markdown(f"""<div class="metric"><div class="metric-val">{st.session_state['total_soal']}</div>
                <div class="metric-label">Total Soal</div></div>""", unsafe_allow_html=True)
    pct = (st.session_state['skor']/st.session_state['total_soal']*100
           if st.session_state['total_soal'] > 0 else 0)
    c3.markdown(f"""<div class="metric"><div class="metric-val">{pct:.0f}%</div>
                <div class="metric-label">Akurasi</div></div>""", unsafe_allow_html=True)

    st.markdown("---")

    col_btn1, col_btn2, _ = st.columns([1, 1, 3])
    if col_btn1.button("Soal Baru", type="primary", key="btn_soal_baru"):
        st.session_state['soal_aktif'] = generate_soal()
        st.session_state['jawaban_diperiksa'] = False
        st.rerun()

    if col_btn2.button("Reset Skor", key="btn_reset"):
        st.session_state['skor'] = 0
        st.session_state['total_soal'] = 0
        st.session_state['soal_aktif'] = None
        st.session_state['jawaban_diperiksa'] = False
        st.rerun()

    if st.session_state['soal_aktif'] is None:
        st.markdown("""
        <div class="card" style="text-align:center; padding:3rem;">
            <div style="font-size:3rem; margin-bottom:1rem; color:var(--accent);">✦</div>
            <div style="font-family:'Playfair Display',serif; font-size:1.2rem;
                        color:var(--text2);">Klik "Soal Baru" untuk memulai latihan</div>
        </div>""", unsafe_allow_html=True)
    else:
        soal = st.session_state['soal_aktif']

        tipe_label = {
            1: "Modulus Dasar",
            2: "Sifat Perkalian",
            3: "Modulus Kuadrat",
            4: "Modulus Konjugat",
            5: "Modulus Fungsi",
            6: "Modulus Penjumlahan"
        }

        st.markdown(f"""
        <div class="card" style="border-color:var(--accent);">
            <div class="card-title">{tipe_label.get(soal['tipe'], 'Soal')}</div>
            <div style="font-family:'Plus Jakarta Sans',sans-serif; font-size:1.1rem;
                        font-weight:600; color:var(--text); margin-bottom:1rem;">
                {soal['soal']}
            </div>
            <div style="font-family:'JetBrains Mono',monospace; font-size:0.78rem;
                        color:var(--muted);">Bulatkan jawaban hingga 4 desimal jika perlu</div>
        </div>""", unsafe_allow_html=True)

        col_jaw, col_btn = st.columns([2, 1])
        with col_jaw:
            jawaban_user = st.number_input(
                "Jawaban kamu:",
                value=0.0, format="%.4f",
                key=f"jawaban_{id(soal['soal'])}"
            )
        with col_btn:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Periksa", type="primary", key="btn_periksa",
                          disabled=st.session_state['jawaban_diperiksa']):
                st.session_state['jawaban_diperiksa'] = True
                benar = soal['jawaban']
                selisih = abs(jawaban_user - benar)
                toleransi = 0.05

                if selisih <= toleransi:
                    st.session_state['skor'] += 1
                st.session_state['total_soal'] += 1
                st.rerun()

        if st.session_state['jawaban_diperiksa']:
            benar = soal['jawaban']
            selisih = abs(jawaban_user - benar)
            toleransi = 0.05

            if selisih <= toleransi:
                sukses(f"BENAR! Jawaban: {benar:.4f}")
                st.balloons()
            else:
                salah(f"BELUM TEPAT. Jawabanmu: {jawaban_user:.4f} | Jawaban benar: {benar:.4f}")

            with st.expander("Lihat Pembahasan"):
                st.markdown(f"""
                <div class="card">
                    <div class="card-title">Petunjuk Penyelesaian</div>
                    <div style="font-family:'JetBrains Mono',monospace; font-size:0.85rem;
                                color:var(--text2); line-height:2;">{soal['petunjuk']}</div>
                </div>""", unsafe_allow_html=True)

            if st.button("Lanjut ke Soal Berikutnya", type="primary", key="btn_lanjut"):
                st.session_state['soal_aktif'] = generate_soal()
                st.session_state['jawaban_diperiksa'] = False
                st.rerun()

        # Progress bar
        if st.session_state['total_soal'] > 0:
            st.markdown("---")
            st.progress(pct/100, text=f"Progres: {st.session_state['skor']}/{st.session_state['total_soal']} benar ({pct:.0f}%)")

# ─────────────────────────────────────────────
# ROUTER
# ─────────────────────────────────────────────
pages_map = {
    'Beranda':             page_beranda,
    'Materi':              page_materi,
    'Visualisasi':         page_visualisasi,
    'Kalkulator Modulus':  page_kalkulator,
    'Deteksi Kesalahan':   page_deteksi,
    'Aplikasi Dunia Nyata':page_aplikasi,
    'Latihan Soal':        page_latihan,
}

pages_map[st.session_state['page']]()