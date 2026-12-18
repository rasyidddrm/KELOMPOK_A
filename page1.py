from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st
import streamlit.components.v1 as components

BURGUNDY = "#70283F"
GREEN = "#245B4A"
INK = "#24191D"
CARD = "#FFFCF8"


def _hero(df: pd.DataFrame):
    html = r'''<!doctype html><html><head><meta charset="utf-8"><style>
    *{box-sizing:border-box}html,body{margin:0;background:transparent;font-family:Inter,"Segoe UI",Arial,sans-serif;color:#24191d}
    .hero{height:304px;border:1px solid #e1cec1;border-radius:25px;overflow:hidden;position:relative;background:radial-gradient(ellipse at 94% 48%,#ead2c7 0%,transparent 40%),linear-gradient(115deg,#fffaf3 0%,#f5e9de 56%,#efe0d6 100%);display:flex;align-items:center;padding:36px 6%;box-shadow:0 12px 32px #48202a0c}
    .copy{position:relative;z-index:3;width:61%;max-width:620px}.eyebrow{display:inline-flex;align-items:center;gap:8px;color:#70283f;font-weight:800;letter-spacing:.16em;font-size:11px;text-transform:uppercase}.eyebrow:before{content:"";width:22px;height:2px;background:#245b4a;border-radius:4px}.copy h1{font-size:clamp(30px,4vw,48px);line-height:1.04;letter-spacing:-.035em;margin:14px 0 13px;color:#351c26;font-weight:820}.copy p{font-size:15px;line-height:1.62;color:#49373b;margin:0;max-width:480px}.pill{display:inline-flex;margin-top:18px;border:1px solid #d8c1b4;border-radius:999px;padding:7px 12px;background:#fffaf2;color:#563b42;font-size:11px;font-weight:750;letter-spacing:.06em}
    .stage{position:absolute;right:6%;top:50%;transform:translateY(-50%);width:300px;height:284px;perspective:900px;display:grid;place-items:center}.halo{position:absolute;width:230px;height:230px;border-radius:50%;background:#73b8aa2a;filter:blur(22px);animation:haloPulse 5s ease-in-out infinite}.planet{position:absolute;width:220px;height:220px;border-radius:50%;overflow:hidden;isolation:isolate;background:radial-gradient(circle at 32% 25%,#64b5a4 0%,#246e69 43%,#123d4a 76%,#0c2735 100%);box-shadow:inset -24px -17px 32px #071a2877,inset 12px 9px 22px #e1fff433,0 18px 38px #1d34463d;animation:planetFloat 6s ease-in-out infinite;transform-style:preserve-3d}.planet svg{position:absolute;inset:0;width:100%;height:100%;animation:mapDrift 18s ease-in-out infinite alternate}.land{fill:#b4d3a2;stroke:#e3e7be;stroke-width:1.2;opacity:.92}.gridline{fill:none;stroke:#d6f0df;stroke-width:1;opacity:.25}.shine{position:absolute;z-index:2;inset:0;border-radius:50%;background:radial-gradient(ellipse at 29% 20%,#ffffff70 0%,#ffffff1b 20%,transparent 43%),linear-gradient(110deg,transparent 42%,#04151d45 100%);pointer-events:none}.rim{position:absolute;z-index:3;inset:-3px;border-radius:50%;border:2px solid #b5eee2aa;box-shadow:0 0 16px #8fe4d866,inset 0 0 12px #b7fff566;pointer-events:none}.orbit{position:absolute;width:284px;height:115px;border:1px solid #70283f88;border-radius:50%;transform:rotate(-24deg) rotateY(64deg);animation:orbitA 12s linear infinite}.orbit.two{width:270px;height:150px;border-color:#245b4a88;transform:rotate(52deg) rotateY(67deg);animation:orbitB 18s linear infinite}.satellite{position:absolute;top:44px;right:35px;width:11px;height:11px;border-radius:50%;background:#9f4b5f;border:2px solid #fff5e8;box-shadow:0 0 0 5px #70283f20,0 0 14px #70283f77}.satellite.two{top:auto;right:auto;left:21px;bottom:58px;width:8px;height:8px;background:#d7b36b}.star{position:absolute;width:4px;height:4px;border-radius:50%;background:#bd8a55;box-shadow:0 0 10px #bd8a55;animation:twinkle 2.8s ease-in-out infinite}.star.a{right:28px;top:37px}.star.b{left:22px;top:77px;animation-delay:1s}.label{position:absolute;z-index:4;bottom:1px;right:10px;background:#fffaf2;border:1px solid #ddc9bc;padding:8px 12px;border-radius:999px;font-size:10px;color:#49373b;font-weight:800;letter-spacing:.05em;white-space:nowrap;box-shadow:0 4px 12px #48202a12}
    @keyframes orbitA{to{transform:rotate(336deg) rotateY(64deg)}}@keyframes orbitB{to{transform:rotate(412deg) rotateY(67deg)}}@keyframes planetFloat{0%,100%{transform:translateY(0) rotateZ(-2deg)}50%{transform:translateY(-7px) rotateZ(2deg)}}@keyframes mapDrift{from{transform:translateX(-5px) rotateY(-3deg)}to{transform:translateX(5px) rotateY(3deg)}}@keyframes haloPulse{0%,100%{opacity:.55;transform:scale(.92)}50%{opacity:.9;transform:scale(1.08)}}@keyframes twinkle{0%,100%{opacity:.35;transform:scale(.8)}50%{opacity:1;transform:scale(1.35)}}
    @media(max-width:760px){.hero{height:380px;padding:25px 7%;align-items:flex-start}.copy{width:100%;max-width:100%}.copy h1{font-size:34px}.copy p{max-width:80%;font-size:13px}.stage{width:205px;height:200px;right:3%;top:auto;bottom:0;transform:none}.planet{width:145px;height:145px}.orbit{width:195px;height:80px}.orbit.two{width:190px;height:100px}.halo{width:155px;height:155px}.label{font-size:9px;right:3px;bottom:5px}}
    @media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;scroll-behavior:auto!important}}
    </style></head><body><section class="hero"><div class="copy"><div class="eyebrow">POPULASIKU · DATA INDONESIA</div><h1>Kenali dinamika<br>penduduk Indonesia.</h1><p>Jelajahi ringkasan dan visualisasi per provinsi dari data Excel, dengan cakupan tahun yang mengikuti isi workbook.</p><div class="pill">RINGKASAN · DATA · VISUALISASI</div></div><div class="stage"><div class="halo"></div><div class="orbit"><i class="satellite"></i></div><div class="orbit two"><i class="satellite two"></i></div><i class="star a"></i><i class="star b"></i><div class="planet"><svg viewBox="0 0 220 220" role="img" aria-label="Globe bumi animasi"><defs><clipPath id="clip"><circle cx="110" cy="110" r="108"/></clipPath><radialGradient id="sea" cx="34%" cy="28%"><stop offset="0" stop-color="#56a999"/><stop offset=".56" stop-color="#216b68"/><stop offset="1" stop-color="#0c2a3a"/></radialGradient></defs><g clip-path="url(#clip)"><circle cx="110" cy="110" r="110" fill="url(#sea)"/><g class="land"><path d="M34 47 49 34 68 37 77 47 91 50 94 63 84 70 81 83 71 88 67 101 57 104 51 119 43 110 40 96 31 87 35 72 27 62Z"/><path d="M69 108 82 113 91 128 88 142 81 153 78 172 69 187 63 170 61 153 54 139 57 123Z"/><path d="M97 55 107 49 119 52 124 61 116 68 107 66Z"/><path d="M105 71 121 68 132 77 134 91 128 105 125 121 116 139 106 133 101 118 96 105 99 91 93 81Z"/><path d="M124 49 141 42 162 45 175 54 192 56 201 68 190 77 179 73 171 85 158 83 148 91 136 84 130 71 121 64Z"/><path d="M165 91 178 94 184 105 178 116 167 111 160 102Z"/><path d="M171 145 183 148 190 158 184 168 172 165 166 155Z"/></g><g class="gridline"><ellipse cx="110" cy="110" rx="107" ry="34"/><ellipse cx="110" cy="110" rx="107" ry="69"/><ellipse cx="110" cy="110" rx="43" ry="108"/><ellipse cx="110" cy="110" rx="78" ry="108"/><path d="M2 110h216M10 75h200M10 145h200"/></g></g></svg><div class="shine"></div><div class="rim"></div></div><div class="label">38 PROVINSI · 2010—2025</div></div></section></body></html>'''
    years = sorted(df["Tahun"].unique())
    coverage = f"{df['Provinsi'].nunique()} PROVINSI · {min(years)}—{max(years)}" if years else "CAKUPAN DATA"
    html = html.replace("38 PROVINSI · 2010—2025", coverage)
    components.html(html, height=316, scrolling=False)


def _style_chart(fig, height: int = 390):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor=CARD,
        plot_bgcolor="#FFFFFF",
        font=dict(family="Arial, sans-serif", size=14, color=INK),
        margin=dict(l=18, r=30, t=18, b=48),
        height=height,
        hoverlabel=dict(bgcolor=INK, bordercolor=INK, font=dict(color="#FFFFFF", size=13)),
    )
    fig.update_xaxes(title_font=dict(size=14, color=INK), tickfont=dict(size=12, color=INK), color=INK, gridcolor="#E7DDD5", linecolor="#95827B")
    fig.update_yaxes(title_font=dict(size=14, color=INK), tickfont=dict(size=12, color=INK), color=INK, gridcolor="#E7DDD5", linecolor="#95827B", automargin=True)
    return fig


def render(df: pd.DataFrame, selected_year: int):
    info = df.attrs.get("source_info", {})
    _hero(df)
    st.subheader("Ringkasan data")
    year_df = df[df["Tahun"] == int(selected_year)].copy()
    if year_df.empty:
        st.caption(f"Tidak ada baris data untuk tahun {selected_year}.")
        return

    if info.get("has_population", False):
        total = year_df["Jumlah Penduduk (jiwa)"].sum(min_count=1)
        biggest = year_df.dropna(subset=["Jumlah Penduduk (jiwa)"]).nlargest(1, "Jumlah Penduduk (jiwa)")
        area = year_df["Luas Wilayah (km²)"]
        density_label = f"{year_df['Jumlah Penduduk (jiwa)'].sum() / area.sum():,.1f} jiwa/km²" if area.notna().any() and area.sum() > 0 else "—"
        growth = year_df["Laju Pertumbuhan (%)"].mean()
        a, b, c, d = st.columns(4)
        a.metric("Total penduduk", f"{total:,.0f} jiwa" if pd.notna(total) else "—")
        b.metric("Kepadatan tertimbang", density_label)
        c.metric("Rata-rata pertumbuhan", f"{growth:.2f}%" if pd.notna(growth) else "—")
        d.metric("Penduduk terbesar", biggest.iloc[0]["Provinsi"] if not biggest.empty else "—")
    else:
        growth = year_df["Laju Pertumbuhan (%)"].mean()
        leader = year_df.dropna(subset=["Laju Pertumbuhan (%)"]).nlargest(1, "Laju Pertumbuhan (%)")
        a, b, c, d = st.columns(4)
        a.metric("Provinsi tercakup", f"{year_df['Provinsi'].nunique()}")
        b.metric("Rata-rata LPP", f"{growth:.2f}%" if pd.notna(growth) else "—")
        c.metric("LPP tertinggi", f"{leader.iloc[0]['Laju Pertumbuhan (%)']:.2f}%" if not leader.empty else "—")
        d.metric("Tahun dipilih", str(selected_year))

    years = sorted(df["Tahun"].unique())
    trend = df.groupby("Tahun", as_index=False).agg(
        **{"Jumlah Penduduk (jiwa)": ("Jumlah Penduduk (jiwa)", "sum"),
           "Laju Pertumbuhan (%)": ("Laju Pertumbuhan (%)", "mean")}
    )
    left, right = st.columns([1.5, 1], gap="large")
    with left:
        if info.get("has_population", False):
            metric = "Jumlah Penduduk (jiwa)"
            st.subheader(f"Tren total penduduk · {min(years)}–{max(years)}")
            fig = px.line(trend, x="Tahun", y=metric, markers=True)
            fig.update_traces(line_color=BURGUNDY, line_width=3.5, marker_color=GREEN, marker_size=9)
            fig.update_yaxes(title="Jumlah penduduk (jiwa)", tickformat=",")
        else:
            metric = "Laju Pertumbuhan (%)"
            st.subheader(f"Tren rata-rata LPP · {min(years)}–{max(years)}")
            fig = px.line(trend, x="Tahun", y=metric, markers=True)
            fig.update_traces(line_color=BURGUNDY, line_width=3.5, marker_color=GREEN, marker_size=9)
            fig.update_yaxes(title="Laju pertumbuhan (%/tahun)", ticksuffix="%", tickformat=".2f")
        fig.update_xaxes(title="Tahun", dtick=1, tickmode="linear")
        st.plotly_chart(_style_chart(fig, 400), use_container_width=True)
    with right:
        region = year_df.dropna(subset=["Wilayah"]).copy()
        region = region[region["Wilayah"].astype(str).str.strip().ne("")]
        if not region.empty:
            if info.get("has_population", False):
                metric = "Jumlah Penduduk (jiwa)"
                st.subheader("Penduduk menurut wilayah")
                grouped = region.groupby("Wilayah", as_index=False)[metric].sum()
                axis = "Jumlah penduduk (jiwa)"
                text_format = "%{x:,.0f}"
            else:
                metric = "Laju Pertumbuhan (%)"
                st.subheader("Rata-rata LPP menurut wilayah")
                grouped = region.groupby("Wilayah", as_index=False)[metric].mean()
                axis = "Rata-rata LPP (%/tahun)"
                text_format = "%{x:.2f}%"
            fig2 = px.bar(grouped.sort_values(metric), x=metric, y="Wilayah", orientation="h", color_discrete_sequence=[GREEN])
            fig2.update_traces(texttemplate=text_format, textposition="outside", textfont=dict(size=12, color=INK), cliponaxis=False)
            fig2.update_layout(showlegend=False, bargap=.32, margin=dict(l=8, r=38, t=18, b=48))
            fig2.update_xaxes(title=axis, rangemode="tozero")
            fig2.update_yaxes(title=None)
            st.plotly_chart(_style_chart(fig2, 400), use_container_width=True)
        else:
            st.caption("Kolom wilayah tidak tersedia pada workbook.")

    status_counts = year_df["Keterangan status data"].value_counts()
    if not status_counts.empty:
        labels = ", ".join(f"{k}: {v} baris" for k, v in status_counts.items())
        st.caption(f"Status data tahun {selected_year}: {labels}.")
