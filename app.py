import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="POPULASIKU | Indonesia Population Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

page_config = [
    ("Overview", "page1.py", "🏠"),
    ("Population Growth", "page2.py", "📈"),
    ("Regional Distribution", "page3.py", "🗺️"),
    ("Data Comparison", "page4.py", "📊"),
]

pages = []

for title, filename, icon in page_config:
    if Path(filename).exists():
        pages.append(
            st.Page(
                filename,
                title=title,
                icon=icon,
                default=(filename == "page2.py")
            )
        )

if not pages:
    st.error("Tidak ada file halaman yang ditemukan.")
else:
    navigation = st.navigation(pages, position="hidden")
    navigation.run()