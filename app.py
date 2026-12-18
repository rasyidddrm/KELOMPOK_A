from pathlib import Path

import streamlit as st

from data_loader import load_population_data
import page1
import page2
import page3
import page4

st.set_page_config(page_title="POPULASIKU | Dashboard Penduduk", page_icon="🌏", layout="wide")

st.markdown("""
<style>
:root{--burgundy:#70283F;--cream:#F6EEE4;--ink:#24191D;--body:#3F3035;--muted:#514247;--green:#245B4A;--panel:#FFFCF8}
html,body,[class*="css"],.stApp{font-family:"Segoe UI",Arial,sans-serif;color:var(--ink)}
.stApp{background:linear-gradient(135deg,#F6EEE4 0%,#F8F3EC 55%,#F1E5DB 100%)}
[data-testid="stHeader"]{background:rgba(246,238,228,.94)}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#70283F 0%,#4C1B2E 100%)}
[data-testid="stSidebar"] *{color:#FFFFFF!important}
[data-testid="stSidebar"] [data-baseweb="radio"] label{background:transparent;border-radius:10px;padding:5px 8px;font-weight:650}
[data-testid="stSidebar"] [data-baseweb="radio"] label:hover{background:#FFFFFF20}
[data-testid="stSidebar"] [data-baseweb="select"] div,[data-testid="stSidebar"] input{background:#FFFAF4!important;color:#24191D!important}
[data-testid="stSidebar"] [data-baseweb="select"] div *{color:#24191D!important}
.stMarkdown,.stMarkdown p,.stMarkdown li,.stCaption,.stText,.stWrite{color:var(--body)}
.stCaption{color:#514247!important;font-size:13px!important}
h1,h2,h3,h4,[data-testid="stHeading"]{color:#351C26!important;font-weight:750!important;letter-spacing:-.02em}
p,li,label{color:#3F3035}
div[data-baseweb="select"]>div,div[data-baseweb="input"]>div{background:#FFFCF8!important;border:1px solid #B9A39A!important;color:#24191D!important;border-radius:9px}
input,textarea{color:#24191D!important;background:#FFFCF8!important}
input::placeholder,textarea::placeholder{color:#65545A!important;opacity:1!important}
[data-testid="stDataFrame"]{background:#FFFCF8;border:1px solid #E1D2C8;border-radius:12px;overflow:hidden}
[data-testid="stMetric"]{background:#FFFCF8;border:1px solid #E7D8CE;border-top:3px solid #70283F;border-radius:14px;padding:15px 17px;box-shadow:0 5px 18px #48202A0A}
[data-testid="stMetricLabel"]{color:#514247!important;font-size:13px!important;font-weight:650!important}
[data-testid="stMetricValue"]{color:#351C26!important;font-size:26px!important;font-weight:750!important}
[data-testid="stMetricDelta"]{color:#245B4A!important}
button{color:#24191D!important}
hr{border-color:#DFCEC3}
</style>
""", unsafe_allow_html=True)

try:
    # Satu dataframe menjadi sumber bersama semua halaman.
    df = load_population_data()
except Exception as error:
    st.title("Data belum berhasil dibaca.")
    st.write("Periksa detail berikut, lalu pastikan file Excel berada satu folder dengan app.py.")
    st.code(str(error), language="text")
    st.info("Pastikan workbook mempunyai struktur data yang dapat dibaca loader.")
    st.stop()

with st.sidebar:
    project_dir = Path(__file__).resolve().parent
    logo_path = project_dir / "logo_populasiku.jpeg"
    if logo_path.exists():
        st.image(str(logo_path), use_container_width=True)
    else:
        st.markdown("<div style='font-size:25px;font-weight:850;letter-spacing:.08em;color:#fff;padding:8px 0 14px'>POPULASIKU</div>", unsafe_allow_html=True)
    st.caption("Dashboard data penduduk Indonesia")
    page_name = st.radio("Menu", ["Home", "Data", "Visualisasi", "Profil"], label_visibility="collapsed")
    available_years = sorted(df["Tahun"].unique(), reverse=True)
    selected_year = st.selectbox("Tahun", available_years, index=0)
    source = df.attrs.get("source_info", {})
    st.markdown("---")
    st.caption(f"Sumber: {source.get('file', 'workbook Excel')}")
    st.caption(f"Sheet: {source.get('sheet', 'terdeteksi otomatis')}")

if page_name == "Home":
    page1.render(df, selected_year)
elif page_name == "Data":
    page2.render(df, selected_year)
elif page_name == "Visualisasi":
    page3.render(df, selected_year)
else:
    page4.render(df, selected_year)
