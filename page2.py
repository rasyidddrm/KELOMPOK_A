
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ==========================================================
# POPULASIKU | PAGE 2 - POPULATION GROWTH
# ==========================================================

# DATA SIMULASI SEMENTARA
df = pd.DataFrame({
    "Tahun": [2021, 2022, 2023, 2024, 2025],
    "Penduduk": [269.0, 272.4, 275.0, 278.5, 281.6],
    "Penambahan": [2.4, 3.4, 2.6, 3.5, 3.1],
    "Pertumbuhan": [0.90, 1.26, 0.95, 1.27, 1.12]
})

# WARNA
FOREST = "#153D32"
DEEP = "#0D2924"
OXBLOOD = "#702D3D"
BURGUNDY = "#8B3D4C"
SAGE = "#71877A"
CHAMPAGNE = "#D9C5A3"
IVORY = "#F5F2EA"
CREAM = "#EAE5D9"
WHITE = "#FFFFFF"

# ==========================================================
# CSS DESIGN SYSTEM
# ==========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

:root {
    --forest: #153D32;
    --deep: #0D2924;
    --oxblood: #702D3D;
    --burgundy: #8B3D4C;
    --sage: #71877A;
    --champagne: #D9C5A3;
    --ivory: #F5F2EA;
    --cream: #EAE5D9;
}

/* BACKGROUND UTAMA DENGAN ORNAMEN GEOMETRIS */

.stApp {
    background-color: #0D2924;
    background-image:
        radial-gradient(ellipse at 5% 15%, rgba(21,61,50,.95) 0%, transparent 32%),
        radial-gradient(ellipse at 95% 5%, rgba(112,45,61,.85) 0%, transparent 28%),
        radial-gradient(ellipse at 95% 95%, rgba(139,61,76,.8) 0%, transparent 26%),
        radial-gradient(ellipse at 0% 100%, rgba(21,61,50,.9) 0%, transparent 30%),
        linear-gradient(135deg, #0D2924 0%, #153D32 50%, #0D2924 100%);
    font-family: 'DM Sans', sans-serif;
}

/* Ornamen lengkung pada area luar dashboard */
.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    opacity: .75;
    background:
        radial-gradient(ellipse at 0% 100%, transparent 0 18%, rgba(183,125,130,.65) 18.2% 20%, transparent 20.2%),
        radial-gradient(ellipse at 100% 0%, transparent 0 20%, rgba(217,197,163,.24) 20.2% 22%, transparent 22.2%),
        radial-gradient(ellipse at 100% 100%, transparent 0 13%, rgba(112,45,61,.65) 13.2% 16%, transparent 16.2%);
}

#MainMenu, footer, header {
    visibility: hidden;
}

/* MAIN DASHBOARD */

[data-testid="stMainBlockContainer"] {
    position: relative;
    z-index: 1;
    max-width: 1600px;
    padding: 2.2rem 2.4rem 2rem;
    background-color: var(--ivory);
    border: 1px solid rgba(217,197,163,.65);
    border-radius: 28px;
    margin: 22px auto;
    box-shadow: 0 22px 65px rgba(0,0,0,.25);
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: var(--ivory);
    border-right: 1px solid rgba(217,197,163,.8);
}

[data-testid="stSidebar"] > div:first-child {
    background: var(--ivory);
}

[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    gap: .5rem;
}

[data-testid="stSidebar"] .stPageLink a {
    color: #344D42 !important;
    background: transparent;
    border-radius: 9px;
    padding: 9px 10px;
    font-size: 13px;
    font-weight: 500;
    text-decoration: none;
}

[data-testid="stSidebar"] .stPageLink a:hover {
    background: #EAE5D9;
    color: #153D32 !important;
}

[data-testid="stSidebar"] .stPageLink a[aria-current="page"] {
    background: #153D32 !important;
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] .stPageLink a[aria-current="page"] p {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] .stPageLink p {
    color: #344D42 !important;
    font-size: 13px;
}

.brand-name {
    color: #153D32;
    font-family: 'Playfair Display', serif;
    font-size: 27px;
    font-weight: 700;
    line-height: 1.1;
    margin-top: 9px;
}

.brand-caption {
    color: #71877A;
    font-size: 9px;
    letter-spacing: 2px;
    margin-top: 5px;
}

.sidebar-section {
    color: #71877A;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    margin: 27px 0 12px 0;
}

.sidebar-info {
    background: #EAE5D9;
    border-radius: 13px;
    padding: 16px;
    margin-top: 40px;
    color: #71877A;
    font-size: 10px;
    line-height: 1.8;
}

.sidebar-info strong {
    color: #153D32;
}

/* HEADER */

.page-title {
    color: #153D32;
    font-family: 'Playfair Display', serif;
    font-size: 42px;
    font-weight: 700;
    line-height: 1.15;
}

.page-subtitle {
    color: #829087;
    font-size: 13px;
    margin-top: 8px;
}

.period-label {
    text-align: right;
    color: #71877A;
    font-size: 9px;
    letter-spacing: 2px;
    font-weight: 600;
}

.period-value {
    text-align: right;
    color: #153D32;
    font-family: 'Playfair Display', serif;
    font-size: 20px;
    font-weight: 700;
}

/* SECTION */

.section-label {
    color: #71877A;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-top: 27px;
    margin-bottom: 13px;
}

/* KPI */

.kpi-card {
    min-height: 125px;
    padding: 20px;
    border-radius: 20px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    box-sizing: border-box;
}

.kpi-green {
    background: #153D32;
    color: #F5F2EA;
}

.kpi-cream {
    background: #EAE5D9;
    color: #153D32;
}

.kpi-red {
    background: #702D3D;
    color: #F5F2EA;
}

.kpi-sage {
    background: #D8DED4;
    color: #153D32;
}

.kpi-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.kpi-label {
    font-size: 10px;
    letter-spacing: 1.3px;
    font-weight: 600;
    opacity: .8;
}

.kpi-icon {
    font-size: 19px;
    opacity: .85;
}

.kpi-value {
    font-family: 'Playfair Display', serif;
    font-size: 30px;
    font-weight: 700;
    margin-top: 13px;
}

/* PANEL */

.panel-heading {
    background: #FFFFFF;
    border: 1px solid #EAE5D9;
    border-radius: 18px;
    padding: 20px 22px;
    min-height: 105px;
    box-sizing: border-box;
}

.panel-title {
    color: #153D32;
    font-family: 'Playfair Display', serif;
    font-size: 19px;
    font-weight: 700;
    border-left: 5px solid #8B3D4C;
    padding-left: 13px;
    line-height: 1.3;
}

.panel-subtitle {
    color: #89948B;
    font-size: 11px;
    margin-left: 18px;
    margin-top: 8px;
}

/* INSIGHTS */

.insight-card {
    background: #FFFFFF;
    border: 1px solid #EAE5D9;
    border-radius: 18px;
    padding: 20px;
    min-height: 355px;
    box-sizing: border-box;
}

.insight-heading {
    color: #153D32;
    font-family: 'Playfair Display', serif;
    font-size: 19px;
    font-weight: 700;
    border-left: 5px solid #8B3D4C;
    padding-left: 13px;
    margin-bottom: 12px;
}

.insight-item {
    border-bottom: 1px solid #EAE5D9;
    padding: 16px 2px;
}

.insight-item:last-child {
    border-bottom: none;
}

.insight-title {
    color: #153D32;
    font-size: 13px;
    font-weight: 700;
}

.insight-description {
    color: #71877A;
    font-size: 11px;
    line-height: 1.7;
    margin-top: 6px;
}

/* CHART */

[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border: 1px solid #EAE5D9;
    border-radius: 0 0 18px 18px;
    padding: 8px 10px;
    margin-top: -1px;
}

hr {
    border-color: #EAE5D9;
}

.footer-text {
    display: flex;
    justify-content: space-between;
    color: #89948B;
    font-size: 10px;
    padding: 8px 2px;
}

/* RESPONSIVE */

@media(max-width: 900px) {
    [data-testid="stMainBlockContainer"] {
        padding: 1.2rem;
        margin: 8px;
    }
    .page-title {
        font-size: 30px;
    }
    .kpi-value {
        font-size: 23px;
    }
}
</style>
""", unsafe_allow_html=True)

# ==========================================================
# SIDEBAR BRAND & NAVIGATION
# ==========================================================

with st.sidebar:

    st.markdown("""
<div style="padding:20px 5px 25px;">
<svg width="82" height="48" viewBox="0 0 120 70" xmlns="http://www.w3.org/2000/svg">
<path d="M7 54 L37 13 L61 54 Z" fill="#153D32"/>
<path d="M37 13 L60 54 L84 54 L61 13 Z" fill="#8B3D4C"/>
<path d="M61 13 L84 54 L111 54 L84 13 Z" fill="#D9C5A3"/>
<path d="M47 42 L59 23 L71 42" fill="none" stroke="#F5F2EA" stroke-width="5" stroke-linecap="round"/>
</svg>
<div class="brand-name">POPULASIKU</div>
<div class="brand-caption">INDONESIA POPULATION ANALYTICS</div>
</div>
<div style="height:1px;background:#EAE5D9;margin-bottom:18px;"></div>
<div class="sidebar-section">MAIN MENU</div>
""", unsafe_allow_html=True)

    st.page_link("page1.py", label="Overview", icon="🏠")
    st.page_link("page2.py", label="Population Growth", icon="📈")
    st.page_link("page3.py", label="Regional Distribution", icon="📍")
    st.page_link("page4.py", label="Data Comparison", icon="📊")

    st.markdown("""
<div class="sidebar-info">
<strong>POPULASIKU</strong><br>
Population data visualization<br>
Indonesia
</div>
""", unsafe_allow_html=True)

# ==========================================================
# HEADER
# ==========================================================

header_left, header_right = st.columns([3.2, 1])

with header_left:
    st.markdown("""
<div class="page-title">Population Growth</div>
<div class="page-subtitle">
Analisis perkembangan jumlah penduduk Indonesia dari tahun ke tahun.
</div>
""", unsafe_allow_html=True)

with header_right:
    st.markdown("""
<div style="padding-top:9px;">
<div class="period-label">DATA PERIOD</div>
<div class="period-value">2021 — 2025</div>
</div>
""", unsafe_allow_html=True)

# ==========================================================
# KPI OVERVIEW
# ==========================================================

st.markdown('<div class="section-label">POPULATION OVERVIEW</div>', unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4)

kpis = [
    (k1, "kpi-green", "TOTAL POPULATION", "281.6 Juta", "♟"),
    (k2, "kpi-cream", "ANNUAL GROWTH", "1.12%", "↗"),
    (k3, "kpi-red", "POPULATION ADDITION", "+3.1 Juta", "♟"),
    (k4, "kpi-sage", "AVERAGE GROWTH", "1.2%", "▤")
]

for col, color, label, value, symbol in kpis:
    with col:
        st.markdown(f"""
<div class="kpi-card {color}">
<div class="kpi-top">
<div class="kpi-label">{label}</div>
<div class="kpi-icon">{symbol}</div>
</div>
<div class="kpi-value">{value}</div>
</div>
""", unsafe_allow_html=True)

# ==========================================================
# POPULATION ANALYSIS
# ==========================================================

st.markdown('<div class="section-label">POPULATION ANALYSIS</div>', unsafe_allow_html=True)

chart_col, insight_col = st.columns([2.05, 1])

# MAIN TREND CHART

with chart_col:

    st.markdown("""
<div class="panel-heading">
<div class="panel-title">Population Growth Trend</div>
<div class="panel-subtitle">
Perkembangan jumlah penduduk Indonesia selama periode pengamatan
</div>
</div>
""", unsafe_allow_html=True)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df["Tahun"],
        y=df["Penduduk"],
        mode="lines+markers",
        line=dict(color="#153D32", width=3.5),
        marker=dict(
            size=10,
            color="#D9C5A3",
            line=dict(color="#153D32", width=2)
        ),
        fill="tozeroy",
        fillcolor="rgba(21,61,50,0.10)",
        hovertemplate="<b>%{x}</b><br>%{y:.1f} juta jiwa<extra></extra>"
    ))

    fig.update_layout(
        height=285,
        margin=dict(l=15, r=15, t=18, b=20),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(family="DM Sans", color="#71877A", size=11),
        xaxis=dict(
            tickmode="linear",
            dtick=1,
            showgrid=True,
            gridcolor="#F0ECE4",
            zeroline=False
        ),
        yaxis=dict(
            range=[267, 285],
            tickvals=[270, 275, 280, 285],
            gridcolor="#EEECE5",
            title=""
        ),
        showlegend=False,
        hovermode="x unified"
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": False}
    )

# GROWTH INSIGHTS

with insight_col:

    st.markdown("""
<div class="insight-card">
<div class="insight-heading">Growth Insights</div>
<div class="insight-item">
<div class="insight-title">Population Increase</div>
<div class="insight-description">
Jumlah penduduk Indonesia mengalami peningkatan
dari 269 juta jiwa pada 2021 menjadi 281,6 juta jiwa
pada 2025 berdasarkan data simulasi.
</div>
</div>
<div class="insight-item">
<div class="insight-title">Annual Growth</div>
<div class="insight-description">
Pertumbuhan penduduk pada tahun terakhir
dalam simulasi mencapai 1,12%.
</div>
</div>
<div class="insight-item">
<div class="insight-title">Population Addition</div>
<div class="insight-description">
Penambahan penduduk pada tahun 2025 dalam
simulasi mencapai sekitar 3,1 juta jiwa.
</div>
</div>
</div>
""", unsafe_allow_html=True)

# ==========================================================
# DETAILED GROWTH ANALYSIS
# ==========================================================

st.markdown('<div class="section-label">DETAILED GROWTH ANALYSIS</div>', unsafe_allow_html=True)

left_bottom, right_bottom = st.columns(2)

# ANNUAL ADDITION

with left_bottom:

    st.markdown("""
<div class="panel-heading">
<div class="panel-title">Annual Population Addition</div>
<div class="panel-subtitle">Penambahan penduduk setiap tahun</div>
</div>
""", unsafe_allow_html=True)

    fig_add = go.Figure()

    fig_add.add_trace(go.Bar(
        x=df["Tahun"],
        y=df["Penambahan"],
        marker_color=[
            "#153D32", "#153D32", "#153D32", "#8B3D4C", "#153D32"
        ],
        marker_line_width=0,
        hovertemplate="<b>%{x}</b><br>+%{y:.1f} juta jiwa<extra></extra>"
    ))

    fig_add.update_layout(
        height=245,
        margin=dict(l=15, r=15, t=15, b=15),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(family="DM Sans", color="#71877A", size=10),
        xaxis=dict(showgrid=False, dtick=1),
        yaxis=dict(
            title="Juta jiwa",
            range=[0, 4],
            dtick=1,
            gridcolor="#EEECE5"
        ),
        showlegend=False
    )

    st.plotly_chart(
        fig_add,
        use_container_width=True,
        config={"displayModeBar": False}
    )

# YEAR-ON-YEAR GROWTH

with right_bottom:

    st.markdown("""
<div class="panel-heading">
<div class="panel-title">Year-on-Year Growth</div>
<div class="panel-subtitle">Persentase pertumbuhan penduduk setiap tahun</div>
</div>
""", unsafe_allow_html=True)

    fig_yoy = go.Figure()

    fig_yoy.add_trace(go.Scatter(
        x=df["Tahun"],
        y=df["Pertumbuhan"],
        mode="lines+markers",
        line=dict(color="#702D3D", width=3),
        marker=dict(
            size=9,
            color="#D9C5A3",
            line=dict(color="#702D3D", width=2)
        ),
        fill="tozeroy",
        fillcolor="rgba(112,45,61,0.08)",
        hovertemplate="<b>%{x}</b><br>%{y:.2f}%<extra></extra>"
    ))

    fig_yoy.update_layout(
        height=245,
        margin=dict(l=15, r=15, t=15, b=15),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(family="DM Sans", color="#71877A", size=10),
        xaxis=dict(showgrid=False, dtick=1),
        yaxis=dict(
            title="Growth (%)",
            range=[0, 1.5],
            dtick=0.5,
            ticksuffix="%",
            gridcolor="#EEECE5"
        ),
        showlegend=False
    )

    st.plotly_chart(
        fig_yoy,
        use_container_width=True,
        config={"displayModeBar": False}
    )

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("""
<hr>
<div class="footer-text">
<span>POPULASIKU · INDONESIA POPULATION ANALYTICS</span>
<span>POPULATION GROWTH · 2021–2025</span>
</div>
""", unsafe_allow_html=True)
