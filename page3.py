from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

BURGUNDY = "#70283F"
GREEN = "#245B4A"
INK = "#24191D"
MUTED = "#45363B"
CARD = "#FFFCF8"
PALETTE = [BURGUNDY, GREEN, "#82480B", "#713B5B", "#385E48", "#8D3E4D"]


def _style(fig, height: int = 440):
    """Apply explicit high-contrast typography/background to every Plotly chart."""
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor=CARD,
        plot_bgcolor="#FFFFFF",
        font=dict(family="Arial, sans-serif", size=14, color=INK),
        margin=dict(l=18, r=28, t=18, b=44),
        height=height,
        hoverlabel=dict(bgcolor=INK, bordercolor=INK, font=dict(color="#FFFFFF", size=13)),
        legend=dict(font=dict(color=INK, size=12), bgcolor=CARD, bordercolor="#E4D6CD", borderwidth=0),
    )
    fig.update_xaxes(
        title_font=dict(family="Arial, sans-serif", size=14, color=INK),
        tickfont=dict(family="Arial, sans-serif", size=12, color=INK),
        color=INK,
        gridcolor="#E7DDD5",
        linecolor="#95827B",
        zerolinecolor="#CBB9AF",
    )
    fig.update_yaxes(
        title_font=dict(family="Arial, sans-serif", size=14, color=INK),
        tickfont=dict(family="Arial, sans-serif", size=12, color=INK),
        color=INK,
        gridcolor="#E7DDD5",
        linecolor="#95827B",
        zerolinecolor="#CBB9AF",
        automargin=True,
    )
    return fig


def render(df: pd.DataFrame, selected_year: int):
    st.title("Visualisasi")
    years = sorted(df["Tahun"].dropna().unique().tolist())
    if not years:
        st.caption("Belum ada tahun yang dapat divisualisasikan dari workbook.")
        return

    ymin, ymax = min(years), max(years)
    year_df = df[df["Tahun"] == int(selected_year)].copy()
    has_population = bool(df.attrs.get("source_info", {}).get("has_population", False))
    left, right = st.columns([1.15, 1], gap="large")

    with left:
        if has_population:
            metric = "Jumlah Penduduk (jiwa)"
            st.subheader(f"Penduduk terbanyak · {selected_year}")
            axis_title = "Jumlah penduduk (jiwa)"
        else:
            metric = "Laju Pertumbuhan (%)"
            st.subheader(f"LPP tertinggi · {selected_year}")
            axis_title = "Laju pertumbuhan (%/tahun)"

        ranking = year_df.dropna(subset=[metric]).nlargest(10, metric).sort_values(metric)
        if ranking.empty:
            st.caption("Tidak ada nilai untuk tahun yang dipilih.")
        else:
            fig = px.bar(
                ranking,
                x=metric,
                y="Provinsi",
                orientation="h",
                color_discrete_sequence=[BURGUNDY],
            )
            if has_population:
                fig.update_traces(
                    texttemplate="%{x:,.0f}", textposition="outside",
                    textfont=dict(family="Arial, sans-serif", size=12, color=INK), cliponaxis=False,
                )
            else:
                fig.update_traces(
                    texttemplate="%{x:.2f}%", textposition="outside",
                    textfont=dict(family="Arial, sans-serif", size=12, color=INK), cliponaxis=False,
                )
            fig.update_layout(showlegend=False, bargap=0.28)
            fig.update_xaxes(title=axis_title, rangemode="tozero")
            fig.update_yaxes(title=None, categoryorder="array", categoryarray=ranking["Provinsi"].tolist())
            st.plotly_chart(_style(fig, height=max(430, 34 * len(ranking) + 110)), use_container_width=True)

    with right:
        regional = year_df.dropna(subset=["Wilayah"]).copy()
        regional = regional[regional["Wilayah"].astype(str).str.strip().ne("")]
        if regional.empty:
            st.subheader("Menurut wilayah")
            st.caption("Kolom wilayah belum tersedia pada baris data ini.")
        elif has_population:
            st.subheader(f"Distribusi penduduk · {selected_year}")
            grouped = regional.groupby("Wilayah", as_index=False)["Jumlah Penduduk (jiwa)"].sum()
            fig = px.pie(
                grouped,
                names="Wilayah",
                values="Jumlah Penduduk (jiwa)",
                hole=0.58,
                color_discrete_sequence=PALETTE,
            )
            fig.update_traces(
                textposition="inside",
                textinfo="percent",
                textfont=dict(family="Arial, sans-serif", size=13, color="#FFFFFF"),
                hovertemplate="<b>%{label}</b><br>%{value:,.0f} jiwa<br>%{percent}<extra></extra>",
                sort=False,
            )
            fig.update_layout(
                legend=dict(orientation="h", yanchor="top", y=-0.08, xanchor="center", x=0.5,
                            font=dict(family="Arial, sans-serif", size=12, color=INK)),
                margin=dict(l=12, r=12, t=18, b=65),
            )
            st.plotly_chart(_style(fig, height=480), use_container_width=True)
        else:
            st.subheader(f"Rata-rata LPP menurut wilayah · {selected_year}")
            grouped = (
                regional.groupby("Wilayah", as_index=False)["Laju Pertumbuhan (%)"]
                .mean()
                .sort_values("Laju Pertumbuhan (%)")
            )
            fig = px.bar(
                grouped,
                x="Laju Pertumbuhan (%)",
                y="Wilayah",
                orientation="h",
                color_discrete_sequence=[GREEN],
            )
            fig.update_traces(
                texttemplate="%{x:.2f}%", textposition="outside",
                textfont=dict(family="Arial, sans-serif", size=12, color=INK), cliponaxis=False,
            )
            fig.update_layout(showlegend=False, bargap=0.35)
            fig.update_xaxes(title="Rata-rata laju pertumbuhan (%/tahun)", rangemode="tozero")
            fig.update_yaxes(title=None)
            st.plotly_chart(_style(fig, height=480), use_container_width=True)

    if has_population:
        trend = df.groupby("Tahun", as_index=False)["Jumlah Penduduk (jiwa)"].sum()
        metric = "Jumlah Penduduk (jiwa)"
        st.subheader(f"Tren total penduduk · {ymin}–{ymax}")
        axis_title = "Jumlah penduduk (jiwa)"
    else:
        trend = df.groupby("Tahun", as_index=False)["Laju Pertumbuhan (%)"].mean()
        metric = "Laju Pertumbuhan (%)"
        st.subheader(f"Tren rata-rata LPP · {ymin}–{ymax}")
        axis_title = "Rata-rata laju pertumbuhan (%/tahun)"

    fig = px.line(trend, x="Tahun", y=metric, markers=True)
    fig.update_traces(line_color=GREEN, line_width=3.5, marker_color=BURGUNDY, marker_size=9)
    fig.update_xaxes(title="Tahun", dtick=1, tickmode="linear")
    fig.update_yaxes(title=axis_title, ticksuffix="%" if not has_population else "", tickformat="," if has_population else ".2f")
    st.plotly_chart(_style(fig, height=400), use_container_width=True)
    if not has_population:
        st.caption("Satuan grafik: persen per tahun. Nilai tren adalah rata-rata provinsi yang memiliki data pada tiap tahun.")
