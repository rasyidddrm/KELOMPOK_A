
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# POPULASIKU - PAGE 4
# DATA COMPARISON
# ==========================================

DARK_GREEN = "#153F34"
BURGUNDY = "#783044"
SAGE = "#D9DED5"
CREAM = "#F2EFE6"
MUTED = "#71877C"
WHITE = "#FFFFFF"

# ==========================================
# DATA SIMULASI SEMENTARA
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

st.title("Data Comparison")

st.caption(
    "Perbandingan jumlah penduduk antarprovinsi "
    "untuk melihat perbedaan distribusi populasi Indonesia."
)

st.markdown("""
<div class="notice">
<b>DATA SIMULASI SEMENTARA</b><br>
Angka yang digunakan hanya untuk demonstrasi dashboard,
bukan data resmi BPS.
</div>
""", unsafe_allow_html=True)

# ==========================================
# COMPARISON FILTER
# ==========================================

st.markdown(
    '<div class="section-label">COMPARISON FILTER</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

provinsi_list = sorted(df["Provinsi"].unique())

with col1:
    provinsi_1 = st.selectbox(
        "Pilih Provinsi Pertama",
        provinsi_list,
        index=provinsi_list.index("Jawa Barat")
    )

with col2:
    pilihan_kedua = [
        p for p in provinsi_list if p != provinsi_1
    ]

    provinsi_2 = st.selectbox(
        "Pilih Provinsi Kedua",
        pilihan_kedua,
        index=pilihan_kedua.index("Jawa Timur")
        if "Jawa Timur" in pilihan_kedua else 0
    )

data_1 = df[df["Provinsi"] == provinsi_1].iloc[0]
data_2 = df[df["Provinsi"] == provinsi_2].iloc[0]

penduduk_1 = data_1["Penduduk"]
penduduk_2 = data_2["Penduduk"]

selisih = abs(penduduk_1 - penduduk_2)

persentase = (
    selisih / max(penduduk_1, penduduk_2) * 100
)

# ==========================================
# COMPARISON OVERVIEW
# ==========================================

st.markdown(
    '<div class="section-label">COMPARISON OVERVIEW</div>',
    unsafe_allow_html=True
)

m1, m2, m3 = st.columns(3)

m1.metric(
    provinsi_1,
    f"{penduduk_1:.1f} Juta"
)

m2.metric(
    provinsi_2,
    f"{penduduk_2:.1f} Juta"
)

m3.metric(
    "Population Difference",
    f"{selisih:.1f} Juta"
)

# ==========================================
# POPULATION COMPARISON CHART
# ==========================================

st.markdown(
    '<div class="section-label">POPULATION COMPARISON</div>',
    unsafe_allow_html=True
)

left, right = st.columns([2, 1])

comparison_df = pd.DataFrame({
    "Provinsi": [provinsi_1, provinsi_2],
    "Penduduk": [penduduk_1, penduduk_2]
})

with left:

    st.markdown(
        '<div class="info-card"><h4>Population Comparison</h4>'
        '<p>Perbandingan jumlah penduduk dari dua provinsi yang dipilih.</p></div>',
        unsafe_allow_html=True
    )

    fig = px.bar(
        comparison_df,
        x="Provinsi",
        y="Penduduk",
        color="Provinsi",
        text="Penduduk",
        color_discrete_sequence=[
            DARK_GREEN,
            BURGUNDY
        ]
    )

    fig.update_traces(
        texttemplate="%{text:.1f} Juta",
        textposition="outside",
        cliponaxis=False
    )

    fig.update_layout(
        height=420,
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color=DARK_GREEN,
        margin=dict(l=20, r=25, t=30, b=30),
        xaxis_title="Provinsi",
        yaxis_title="Jumlah Penduduk (Juta Jiwa)",
        showlegend=False
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor=CREAM,
        rangemode="tozero"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:

    provinsi_tertinggi = (
        provinsi_1 if penduduk_1 >= penduduk_2 else provinsi_2
    )

    st.markdown(
        f"""
<div class="info-card">
<h4>Comparison Insights</h4>

<p><b>Higher Population</b><br>
{provinsi_tertinggi} memiliki jumlah penduduk lebih tinggi.</p>

<hr>

<p><b>Population Difference</b><br>
Selisih kedua provinsi sebesar {selisih:.1f} juta jiwa.</p>

<hr>

<p><b>Difference Percentage</b><br>
Selisih sebesar {persentase:.1f}% dari nilai penduduk tertinggi.</p>

</div>
""",
        unsafe_allow_html=True
    )

# ==========================================
# TOP 5 PROVINCES
# ==========================================

st.markdown(
    '<div class="section-label">POPULATION RANKING</div>',
    unsafe_allow_html=True
)

st.markdown("### Top 5 Provinces by Population")

top_5 = df.sort_values(
    "Penduduk",
    ascending=False
).head(5)

fig_top = px.bar(
    top_5.sort_values("Penduduk"),
    x="Penduduk",
    y="Provinsi",
    orientation="h",
    text="Penduduk"
)

fig_top.update_traces(
    marker_color=DARK_GREEN,
    texttemplate="%{text:.1f} Juta",
    textposition="outside",
    cliponaxis=False
)

fig_top.update_layout(
    height=350,
    plot_bgcolor="white",
    paper_bgcolor="white",
    font_color=DARK_GREEN,
    margin=dict(l=20, r=70, t=20, b=30),
    xaxis_title="Jumlah Penduduk (Juta Jiwa)",
    yaxis_title="",
    showlegend=False
)

fig_top.update_xaxes(
    showgrid=True,
    gridcolor=CREAM
)

st.plotly_chart(fig_top, use_container_width=True)

# ==========================================
# DATA COMPARISON TABLE
# ==========================================

st.markdown(
    '<div class="section-label">COMPARISON DATA DETAILS</div>',
    unsafe_allow_html=True
)

st.markdown("### Detailed Comparison Table")

st.dataframe(
    comparison_df,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Sumber: Data simulasi untuk demonstrasi dashboard POPULASIKU. "
    "Angka bukan data resmi BPS."
)
