from __future__ import annotations

import pandas as pd
import streamlit as st


def _format_number(value, decimals: int = 0) -> str:
    if pd.isna(value):
        return "—"
    return f"{value:,.{decimals}f}"


def _short_status(value) -> str:
    if pd.isna(value) or not str(value).strip():
        return "—"
    text = str(value)
    if "terverifikasi" in text.lower():
        return "Terverifikasi (BPS)"
    if "estimasi" in text.lower() or "interpolasi" in text.lower():
        return "Estimasi / interpolasi"
    return text


def render(df: pd.DataFrame, selected_year: int):
    st.title("Data per Provinsi")
    st.write(f"Data dari Excel untuk tahun **{selected_year}**.")

    # Simpan seluruh baris tahun terpilih untuk menghitung persentase dari total,
    # lalu terapkan filter tampilan hanya pada salinan tabel.
    year_data = df[df["Tahun"] == int(selected_year)].copy()
    if year_data.empty:
        st.caption(f"Belum ada baris data untuk tahun {selected_year}.")
        return

    view = year_data.copy()
    col_region, col_search = st.columns([1, 1.4], gap="large")
    regions = sorted(view["Wilayah"].dropna().astype(str).str.strip().unique())
    regions = [region for region in regions if region]
    if regions:
        selected_regions = col_region.multiselect(
            "Wilayah / pulau", regions, default=regions, key="data_region_filter"
        )
        view = view[view["Wilayah"].astype(str).isin(selected_regions)]
    search = col_search.text_input(
        "Cari provinsi", placeholder="Ketik nama provinsi…", key="data_province_search"
    )
    if search.strip():
        view = view[view["Provinsi"].str.contains(search.strip(), case=False, na=False)]

    if view.empty:
        st.caption("Tidak ada baris yang cocok dengan filter. Ubah pencarian atau pilih wilayah.")
        return

    st.caption(f"Menampilkan **{len(view)} baris** · **{view['Provinsi'].nunique()} provinsi**")
    has_population = bool(df.attrs.get("source_info", {}).get("has_population", False))

    if has_population:
        national_total = year_data["Jumlah Penduduk (jiwa)"].sum(min_count=1)
        if pd.notna(national_total) and national_total > 0:
            view["Persentase nasional (%)"] = view["Jumlah Penduduk (jiwa)"] / national_total * 100
        else:
            view["Persentase nasional (%)"] = pd.NA

        columns = [
            "Provinsi", "Wilayah", "Jumlah Penduduk (jiwa)", "Persentase nasional (%)",
            "Laki-laki (jiwa)", "Perempuan (jiwa)", "Kepadatan (jiwa/km²)",
            "Luas Wilayah (km²)", "Laju Pertumbuhan (%)", "Keterangan status data",
        ]
        columns = [column for column in columns if column in view.columns]
        display = view[columns].copy()
        integer_columns = ["Jumlah Penduduk (jiwa)", "Laki-laki (jiwa)", "Perempuan (jiwa)", "Luas Wilayah (km²)"]
        decimal_columns = ["Persentase nasional (%)", "Kepadatan (jiwa/km²)", "Laju Pertumbuhan (%)"]
        for column in integer_columns:
            if column in display:
                display[column] = view[column].map(lambda value: _format_number(value, 0))
        for column in decimal_columns:
            if column in display:
                display[column] = view[column].map(lambda value: _format_number(value, 2))
        if "Keterangan status data" in display:
            display["Keterangan status data"] = view["Keterangan status data"].map(_short_status)
    else:
        columns = [
            "Provinsi", "Wilayah", "Tahun", "Laju Pertumbuhan (%)", "Keterangan status data"
        ]
        columns = [column for column in columns if column in view.columns]
        display = view[columns].copy()
        if "Laju Pertumbuhan (%)" in display:
            display["Laju Pertumbuhan (%)"] = view["Laju Pertumbuhan (%)"].map(
                lambda value: f"{_format_number(value, 2)}%" if pd.notna(value) else "—"
            )
        if "Keterangan status data" in display:
            display["Keterangan status data"] = view["Keterangan status data"].map(_short_status)

    # Hindari pandas Styler: dataframe biasa paling konsisten dirender Jupyter/Streamlit.
    st.dataframe(
        display.reset_index(drop=True),
        use_container_width=True,
        hide_index=True,
        height=min(720, max(360, 36 * len(display) + 42)),
    )
