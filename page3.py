
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# POPULASIKU - PAGE 3
# REGIONAL DISTRIBUTION
# ==========================================

DARK_GREEN = "#153F34"
BURGUNDY = "#783044"
SAGE = "#D9DED5"
CREAM = "#F2EFE6"
MUTED = "#71877C"

st.set_page_config(
    page_title="Regional Distribution",
    layout="wide"
)

# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>
    .stApp {
        background-color: #F2EFE6;
        color: #153F34;
    }

    h1, h2, h3 {
        color: #153F34 !important;
        font-family: Georgia, serif;
    }

    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E8E1D5;
        padding: 22px;
        border-radius: 20px;
    }

    [data-testid="stMetricLabel"] {
        color: #71877C;
    }

    [data-testid="stMetricValue"] {
        color: #153F34;
    }

    div[data-baseweb="select"] > div {
        background-color: #FFFFFF;
        border-radius: 10px;
    }

    .section-label {
        color: #71877C;
        font-size: 12px;
        font-weight: bold;
        letter-spacing: 3px;
        margin-top: 25px;
        margin-bottom: 15px;
    }

    .info-card {
        background-color: #FFFFFF;
        border: 1px solid #E8E1D5;
        border-radius: 18px;
        padding: 22px;
        margin-bottom: 12px;
    }

    .info-card h4 {
        color: #153F34;
        margin-top: 0;
    }

    .info-card p {
        color: #71877C;
        line-height: 1.7;
    }

    .notice {
        background-color: #E8E4D9;
        border-left: 5px solid #783044;
        padding: 15px 18px;
        border-radius: 10px;
        color: #153F34;
        margin-bottom: 25px;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER
# ==========================================

st.title("Regional Distribution")

st.caption(
    "Analisis persebaran jumlah penduduk Indonesia "
    "berdasarkan provinsi dan wilayah."
)

st.markdown("""
<div class="notice">
<b>DATA SIMULASI SEMENTARA</b><br>
Angka berikut hanya untuk demonstrasi tampilan,
bukan data resmi BPS.
</div>
""", unsafe_allow_html=True)

# ==========================================
# DATA SIMULASI
# ==========================================

data = {
    "Provinsi": [
        "Jawa Barat",
        "Jawa Timur",
        "Jawa Tengah",
        "Sumatera Utara",
        "Banten",
        "DKI Jakarta",
        "Sulawesi Selatan",
        "Lampung",
        "Sumatera Selatan",
        "Kalimantan Barat"
    ],
    "Wilayah": [
        "Jawa", "Jawa", "Jawa",
        "Sumatera", "Jawa", "Jawa",
        "Sulawesi", "Sumatera",
        "Sumatera", "Kalimantan"
    ],
    "Penduduk": [
        50.0, 41.8, 37.5, 15.4, 12.5,
        10.7, 9.5, 9.0, 8.8, 4.1
    ]
}

df = pd.DataFrame(data)

# ==========================================
# FILTER
# ==========================================

st.markdown(
    '<div class="section-label">POPULATION FILTER</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    wilayah = st.selectbox(
        "Pilih Wilayah",
        ["Semua Wilayah"] + sorted(df["Wilayah"].unique())
    )

with col2:
    urutan = st.selectbox(
        "Urutan Penduduk",
        ["Terbesar ke Terkecil", "Terkecil ke Terbesar"]
    )

filtered_df = df.copy()

if wilayah != "Semua Wilayah":
    filtered_df = filtered_df[
        filtered_df["Wilayah"] == wilayah
    ]

ascending = urutan == "Terkecil ke Terbesar"

filtered_df = filtered_df.sort_values(
    "Penduduk",
    ascending=ascending
)

# ==========================================
# OVERVIEW
# ==========================================

st.markdown(
    '<div class="section-label">REGIONAL OVERVIEW</div>',
    unsafe_allow_html=True
)

total = filtered_df["Penduduk"].sum()
jumlah = len(filtered_df)

tertinggi = (
    filtered_df.loc[
        filtered_df["Penduduk"].idxmax(), "Provinsi"
    ]
    if jumlah > 0 else "-"
)

m1, m2, m3 = st.columns(3)

m1.metric("Total Population", f"{total:.1f} Juta")
m2.metric("Total Provinces", jumlah)
m3.metric("Highest Population", tertinggi)

# ==========================================
# POPULATION CHART
# ==========================================

st.markdown(
    '<div class="section-label">POPULATION ANALYSIS</div>',
    unsafe_allow_html=True
)

left, right = st.columns([2, 1])

with left:
    st.markdown(
        '<div class="info-card"><h4>Population by Province</h4>'
        '<p>Perbandingan jumlah penduduk berdasarkan provinsi.</p></div>',
        unsafe_allow_html=True
    )

    fig = px.bar(
        filtered_df,
        x="Penduduk",
        y="Provinsi",
        orientation="h",
        text="Penduduk"
    )

    fig.update_traces(
        marker_color=DARK_GREEN,
        texttemplate="%{text:.1f} Juta",
        textposition="outside",
        cliponaxis=False
    )

    fig.update_layout(
        height=480,
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color=DARK_GREEN,
        margin=dict(l=20, r=75, t=20, b=30),
        xaxis_title="Jumlah Penduduk (Juta Jiwa)",
        yaxis_title="",
        showlegend=False
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor=CREAM
    )

    fig.update_yaxes(
        categoryorder="total ascending"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.markdown(
        '<div class="info-card"><h4>Regional Insights</h4>'
        '<p><b>Population Distribution</b><br>'
        'Grafik menunjukkan persebaran penduduk pada wilayah '
        'yang dipilih.</p><hr>'
        '<p><b>Highest Population</b><br>'
        f'{tertinggi} memiliki jumlah penduduk tertinggi '
        'dalam data simulasi.</p><hr>'
        '<p><b>Regional Coverage</b><br>'
        f'Terdapat {jumlah} provinsi dalam filter saat ini.</p>'
        '</div>',
        unsafe_allow_html=True
    )

# ==========================================
# DATA TABLE
# ==========================================

st.markdown(
    '<div class="section-label">REGIONAL DATA DETAILS</div>',
    unsafe_allow_html=True
)

st.markdown("### Population Data by Province")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Sumber: Data simulasi untuk keperluan demonstrasi "
    "dashboard POPULASIKU."
)
