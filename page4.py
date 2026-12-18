from __future__ import annotations

import pandas as pd
import streamlit as st

TEAM = [
    ("Muhammad Rasyid", "021002401016", "Home", "Ringkasan dan dashboard utama"),
    ("Galvan Hasbie Yahya", "021002401001", "Data", "Tabel dan eksplorasi data"),
    ("Mohammad Zaky Al-Hakim", "021002401007", "Visualisasi", "Grafik dan visualisasi populasi"),
    ("Nabil Muhammad Daniel", "021002405008", "Profil", "About POPULASIKU dan profil tim"),
]


def render(df: pd.DataFrame, selected_year: int):
    st.title("About POPULASIKU")
    years = sorted(df["Tahun"].dropna().unique().tolist())
    provinces = int(df["Provinsi"].nunique())
    if years:
        st.markdown(
            f"POPULASIKU membantu pengguna mengeksplorasi data penduduk Indonesia melalui ringkasan, tabel, dan visualisasi per provinsi. "
            f"Cakupan dataset: **{min(years)}–{max(years)}**, **{provinces} provinsi**."
        )
    else:
        st.markdown("POPULASIKU membantu pengguna mengeksplorasi data penduduk Indonesia melalui ringkasan, tabel, dan visualisasi per provinsi.")
    st.subheader("Tim POPULASIKU")
    cards = st.columns(2, gap="large")
    for idx, (name, nim, page, duty) in enumerate(TEAM):
        with cards[idx % 2]:
            st.markdown(
                f"<section style='background:#FFFCF8;border:1px solid #E5D6CC;border-top:4px solid #70283F;"
                f"border-radius:16px;padding:20px 22px;margin:0 0 18px;color:#24191D;"
                f"box-shadow:0 8px 22px rgba(52,28,38,.07);font-family:Segoe UI,Arial,sans-serif'>"
                f"<div style='font-size:19px;line-height:1.3;font-weight:750;color:#351C26;margin-bottom:13px'>{name}</div>"
                f"<div style='font-size:14px;line-height:1.75;color:#3F3035'>"
                f"<span style='font-weight:700;color:#70283F'>NIM</span> &nbsp; {nim}<br>"
                f"<span style='font-weight:700;color:#70283F'>Halaman</span> &nbsp; {page}<br>"
                f"<span style='font-weight:700;color:#70283F'>Tanggung jawab</span><br>{duty}</div></section>",
                unsafe_allow_html=True,
            )
