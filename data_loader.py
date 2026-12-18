"""Pembacaan dan normalisasi workbook populasi POPULASIKU.

Mendukung tabel long (kolom tahun/provinsi/populasi) dan workbook yang diberikan
berupa wide table laju pertumbuhan per tahun. Tidak pernah mengestimasi jumlah jiwa.
"""
from __future__ import annotations

import re
import unicodedata
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

EXPECTED_FILE = "Data_Populasi_Penduduk_38_Provinsi_2010-2025.xlsx"
OUTPUT_COLUMNS = [
    "Tahun", "Provinsi", "Jumlah Penduduk (jiwa)", "Wilayah",
    "Laki-laki (jiwa)", "Perempuan (jiwa)", "Kepadatan (jiwa/km²)",
    "Luas Wilayah (km²)", "Laju Pertumbuhan (%)", "Keterangan status data",
]
OPTIONAL_ALIASES = {
    "population": ["jumlah penduduk", "penduduk", "population", "populasi", "jumlah jiwa", "penduduk (jiwa)"],
    "growth": ["laju pertumbuhan", "laju pertumbuhan penduduk", "lpp", "growth rate", "population growth", "pertumbuhan"],
    "region": ["wilayah", "pulau", "pulau wilayah", "region", "regional", "kawasan"],
    "male": ["laki laki", "laki-laki", "penduduk laki laki", "male", "pria"],
    "female": ["perempuan", "penduduk perempuan", "female", "wanita"],
    "density": ["kepadatan", "kepadatan penduduk", "density", "jiwa km2"],
    "area": ["luas wilayah", "luas", "area", "luas km2"],
    "status": ["keterangan status data", "status data", "keterangan", "status", "catatan"],
}


def _norm(value: Any) -> str:
    text = unicodedata.normalize("NFKD", str(value or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def _year(value: Any) -> int | None:
    if isinstance(value, (int, np.integer)) and 1800 <= int(value) <= 2200:
        return int(value)
    if isinstance(value, float) and value.is_integer() and 1800 <= int(value) <= 2200:
        return int(value)
    text = str(value or "").strip()
    return int(text) if re.fullmatch(r"(?:19|20|21)\d{2}", text) else None


def _find_alias_column(headers: list[Any], aliases: list[str]) -> Any | None:
    normalized_aliases = [_norm(alias) for alias in aliases]
    for column in headers:
        normalized = _norm(column)
        if any(normalized == alias or alias in normalized for alias in normalized_aliases):
            return column
    return None


def _number(value: Any) -> float:
    if pd.isna(value) or value == "":
        return np.nan
    if isinstance(value, (int, float, np.number)):
        return float(value)
    text = str(value).strip().replace("%", "").replace(" ", "")
    # Handle Indonesian decimal/thousands conventions conservatively.
    if "," in text and "." in text:
        text = text.replace(".", "").replace(",", ".")
    elif "," in text:
        text = text.replace(",", ".")
    else:
        text = text.replace(".", "") if re.fullmatch(r"-?\d{1,3}(\.\d{3})+", text) else text
    try:
        return float(text)
    except (TypeError, ValueError):
        return np.nan


def _find_workbook() -> Path:
    folder = Path(__file__).resolve().parent
    # Susunan proyek pengguna: workbook bernama DATA RASYID.xlsx sejajar dengan app.py.
    user_named_file = folder / "DATA RASYID.xlsx"
    if user_named_file.is_file():
        return user_named_file

    data_dirs = [p for p in folder.iterdir() if p.is_dir() and p.name.casefold() == "data rasyid"]
    if data_dirs:
        data_dir = data_dirs[0]
        exact_in_data = data_dir / EXPECTED_FILE
        if exact_in_data.is_file():
            return exact_in_data
        data_candidates = [p for p in data_dir.glob("*.xlsx") if not p.name.startswith("~$")]
        if len(data_candidates) == 1:
            return data_candidates[0]
        if len(data_candidates) > 1:
            names = ", ".join(sorted(p.name for p in data_candidates))
            raise FileNotFoundError(
                f"Folder '{data_dir.name}' berisi beberapa file Excel: {names}. "
                f"Simpan satu workbook yang benar dengan nama '{EXPECTED_FILE}' agar loader memilihnya dengan pasti."
            )

    exact = folder / EXPECTED_FILE
    if exact.is_file():
        return exact
    candidates = [p for p in folder.glob("*.xlsx") if not p.name.startswith("~$")]
    if len(candidates) == 1:
        return candidates[0]
    if not candidates:
        raise FileNotFoundError(
            f"File Excel tidak ditemukan. Loader mencari '{EXPECTED_FILE}' di folder proyek atau folder 'DATA RASYID' "
            f"di dalam {folder}. Letakkan workbook .xlsx di salah satu lokasi tersebut."
        )
    names = ", ".join(sorted(p.name for p in candidates))
    raise FileNotFoundError(
        f"File prioritas '{EXPECTED_FILE}' tidak ditemukan dan ada beberapa kandidat .xlsx: {names}. "
        "Simpan workbook yang benar dengan nama prioritas tersebut agar tidak salah membaca data."
    )


def _find_header(excel: pd.ExcelFile) -> tuple[str, int, list[Any], str, dict[str, Any]]:
    candidates: list[tuple[int, str, int, list[Any], str, dict[str, Any]]] = []
    inspected: list[str] = []
    for sheet in excel.sheet_names:
        preview = pd.read_excel(excel, sheet_name=sheet, header=None, nrows=10, dtype=object)
        for row_idx in range(len(preview)):
            raw = preview.iloc[row_idx].tolist()
            nonempty = [v for v in raw if not pd.isna(v) and str(v).strip()]
            if not nonempty:
                continue
            inspected.append(f"{sheet!r} baris {row_idx + 1}: {nonempty}")
            normed = [_norm(v) for v in raw]
            years = {i: _year(v) for i, v in enumerate(raw)}
            year_cols = {i: y for i, y in years.items() if y is not None}
            province_idx = next((i for i, x in enumerate(normed) if x in {"provinsi", "nama provinsi", "province", "province name"}), None)
            year_idx = next((i for i, x in enumerate(normed) if x in {"tahun", "year", "periode"}), None)
            population_idx = next((i for i, x in enumerate(normed) if any(a in x for a in OPTIONAL_ALIASES["population"])), None)
            growth_idx = next((i for i, x in enumerate(normed) if any(a in x for a in OPTIONAL_ALIASES["growth"])), None)
            is_wide = province_idx is not None and len(year_cols) >= 2
            is_long = province_idx is not None and year_idx is not None and (population_idx is not None or growth_idx is not None)
            if is_wide or is_long:
                score = (5 if province_idx is not None else 0) + (3 if is_wide else 0) + (2 if is_long else 0) + min(len(year_cols), 16)
                kind = "wide" if is_wide else "long"
                candidates.append((score, sheet, row_idx, raw, kind, {"years": year_cols, "normed": normed}))
    if not candidates:
        raise ValueError(
            f"Tidak menemukan sheet data dengan header Tahun/Provinsi dan Jumlah Penduduk atau Laju Pertumbuhan. "
            f"Workbook: {Path(excel.io).name if isinstance(excel.io, (str, Path)) else 'Excel'}. "
            f"Header yang diperiksa pada 10 baris awal: {' | '.join(inspected) or 'tidak ada kandidat header'}"
        )
    candidates.sort(key=lambda item: item[0], reverse=True)
    score, sheet, row_idx, raw, kind, meta = candidates[0]
    return sheet, row_idx, raw, kind, meta


def _status_by_year(excel: pd.ExcelFile, sheet: str, years: list[int]) -> dict[int, str]:
    text_parts: list[str] = []
    for name in excel.sheet_names:
        frame = pd.read_excel(excel, sheet_name=name, header=None, nrows=10, dtype=object)
        text_parts.extend(str(v) for v in frame.to_numpy().ravel() if not pd.isna(v))
    verified: set[int] = set()
    estimate: set[int] = set()
    # Use only years explicitly attached to a provenance label; other years in
    # explanations may be reference periods rather than data-status labels.
    for note in text_parts:
        verified_match = re.search(r"(?:terverifikasi|verified)[^(]*\(([^)]*)\)", note, flags=re.I)
        if verified_match:
            verified.update(int(y) for y in re.findall(r"\b(?:19|20|21)\d{2}\b", verified_match.group(1)))
        estimate_match = re.search(r"(?:estimasi|interpolasi)[^(]*\(([^)]*)\)", note, flags=re.I)
        if estimate_match:
            found = [int(y) for y in re.findall(r"\b(?:19|20|21)\d{2}\b", estimate_match.group(1))]
            if len(found) >= 2:
                estimate.update(range(min(found), max(found) + 1))
        elif re.search(r"(?:estimasi|interpolasi)", note, flags=re.I):
            found = [int(y) for y in re.findall(r"\b(?:19|20|21)\d{2}\b", note)]
            if len(found) >= 2:
                estimate.update(range(min(found), max(found) + 1))
    result = {}
    for year in years:
        if year in verified:
            result[year] = "Data BPS terverifikasi (sesuai catatan workbook)"
        elif year in estimate:
            result[year] = "Estimasi/interpolasi (sesuai catatan workbook)"
        else:
            result[year] = "Status tidak dicantumkan di workbook"
    return result


def load_population_data() -> pd.DataFrame:
    """Muat data dari satu workbook dan kembalikan kolom internal POPULASIKU.

    Jika workbook berisi hanya LPP, baris valid tetap dipertahankan dan kolom
    jumlah penduduk tetap kosong; dashboard dapat menampilkan LPP tanpa
    menyamarkannya sebagai jumlah jiwa.
    """
    path = _find_workbook()
    try:
        excel = pd.ExcelFile(path, engine="openpyxl")
        sheet, header_row, raw_header, kind, meta = _find_header(excel)
        table = pd.read_excel(excel, sheet_name=sheet, header=header_row, dtype=object)
        table = table.dropna(how="all").copy()
        headers = list(table.columns)
        prov_col = next((c for c in headers if _norm(c) in {"provinsi", "nama provinsi", "province", "province name"}), None)
        if prov_col is None:
            raise ValueError(f"Kolom provinsi tidak terpetakan. Header terdeteksi: {raw_header}")

        year_columns = {int(y): headers[i] for i, y in meta["years"].items() if i < len(headers)}
        if kind == "wide":
            region_col = next((c for c in headers if any(a in _norm(c) for a in OPTIONAL_ALIASES["region"])), None)
            growth_col = next((c for c in headers if any(a in _norm(c) for a in OPTIONAL_ALIASES["growth"])), None)
            pop_col = next((c for c in headers if any(a in _norm(c) for a in OPTIONAL_ALIASES["population"])), None)
            # Infer wide values as LPP only where the workbook title/caption says so.
            caption = " ".join(str(v) for v in pd.read_excel(excel, sheet_name=sheet, header=None, nrows=3).to_numpy().ravel() if not pd.isna(v)).lower()
            is_growth_wide = ("laju pertumbuhan" in caption or "lpp" in caption or "%/tahun" in caption) and not pop_col
            if is_growth_wide:
                records = []
                for _, row in table.iterrows():
                    province = row.get(prov_col)
                    if pd.isna(province) or str(province).strip().lower() in {"indonesia", "nasional"}:
                        continue
                    region = row.get(region_col, np.nan) if region_col else np.nan
                    for year, col in year_columns.items():
                        value = _number(row.get(col))
                        records.append({"Tahun": year, "Provinsi": str(province).strip(), "Jumlah Penduduk (jiwa)": np.nan,
                                        "Wilayah": region, "Laki-laki (jiwa)": np.nan, "Perempuan (jiwa)": np.nan,
                                        "Kepadatan (jiwa/km²)": np.nan, "Luas Wilayah (km²)": np.nan,
                                        "Laju Pertumbuhan (%)": value, "Keterangan status data": ""})
                df = pd.DataFrame(records, columns=OUTPUT_COLUMNS)
            else:
                # Wide population workbook: one row per province/year.
                records = []
                for _, row in table.iterrows():
                    province = row.get(prov_col)
                    if pd.isna(province) or str(province).strip().lower() in {"indonesia", "nasional"}:
                        continue
                    for year, col in year_columns.items():
                        records.append({"Tahun": year, "Provinsi": str(province).strip(),
                                        "Jumlah Penduduk (jiwa)": _number(row.get(col)),
                                        "Wilayah": row.get(region_col, np.nan) if region_col else np.nan,
                                        "Laki-laki (jiwa)": np.nan, "Perempuan (jiwa)": np.nan,
                                        "Kepadatan (jiwa/km²)": np.nan, "Luas Wilayah (km²)": np.nan,
                                        "Laju Pertumbuhan (%)": np.nan, "Keterangan status data": ""})
                df = pd.DataFrame(records, columns=OUTPUT_COLUMNS)
        else:
            year_col = next((c for c in headers if _norm(c) in {"tahun", "year", "periode"}), None)
            alias_map: dict[str, Any] = {}
            for key, aliases in OPTIONAL_ALIASES.items():
                alias_map[key] = _find_alias_column(headers, aliases)
            pop_col = alias_map["population"]
            growth_col = alias_map["growth"]
            if year_col is None:
                raise ValueError(f"Kolom tahun tidak terpetakan. Header: {raw_header}")
            rows = []
            for _, row in table.iterrows():
                province = row.get(prov_col)
                if pd.isna(province) or str(province).strip().lower() in {"indonesia", "nasional"}:
                    continue
                getnum = lambda key: _number(row.get(alias_map[key])) if alias_map[key] is not None else np.nan
                rows.append({"Tahun": _year(row.get(year_col)), "Provinsi": str(province).strip(),
                             "Jumlah Penduduk (jiwa)": getnum("population"),
                             "Wilayah": row.get(alias_map["region"], np.nan) if alias_map["region"] is not None else np.nan,
                             "Laki-laki (jiwa)": getnum("male"), "Perempuan (jiwa)": getnum("female"),
                             "Kepadatan (jiwa/km²)": getnum("density"), "Luas Wilayah (km²)": getnum("area"),
                             "Laju Pertumbuhan (%)": getnum("growth"),
                             "Keterangan status data": row.get(alias_map["status"], "") if alias_map["status"] is not None else ""})
            df = pd.DataFrame(rows, columns=OUTPUT_COLUMNS)

        for col in ("Jumlah Penduduk (jiwa)", "Laki-laki (jiwa)", "Perempuan (jiwa)", "Kepadatan (jiwa/km²)", "Luas Wilayah (km²)", "Laju Pertumbuhan (%)"):
            df[col] = pd.to_numeric(df[col], errors="coerce")
        df["Tahun"] = pd.to_numeric(df["Tahun"], errors="coerce")
        df["Provinsi"] = df["Provinsi"].astype("string").str.strip()
        df = df.dropna(subset=["Tahun", "Provinsi"])
        df["Tahun"] = df["Tahun"].astype(int)
        has_population = df["Jumlah Penduduk (jiwa)"].notna().any()
        has_growth = df["Laju Pertumbuhan (%)"].notna().any()
        if has_population:
            df = df.dropna(subset=["Jumlah Penduduk (jiwa)"])
        elif has_growth:
            df = df.dropna(subset=["Laju Pertumbuhan (%)"])
        else:
            raise ValueError("Tidak ada baris dengan jumlah penduduk atau laju pertumbuhan numerik yang valid.")

        # Unit conversion applies only when the workbook explicitly states thousand units.
        caption_values = pd.read_excel(excel, sheet_name=sheet, header=None, nrows=min(header_row + 1, 10), dtype=object)
        caption = " ".join(str(v) for v in caption_values.to_numpy().ravel() if not pd.isna(v)).lower()
        pop_header = (" ".join(str(v) for v in raw_header if v is not None) + " " + caption).lower()
        if has_population and ("ribu jiwa" in pop_header or "thousand" in pop_header):
            df["Jumlah Penduduk (jiwa)"] *= 1000
        years = sorted(df["Tahun"].unique().tolist())
        status_lookup = _status_by_year(excel, sheet, years)
        if "Keterangan status data" not in df or df["Keterangan status data"].isna().all() or (df["Keterangan status data"].astype(str).str.strip() == "").all():
            df["Keterangan status data"] = df["Tahun"].map(status_lookup).fillna("Status tidak dicantumkan di workbook")
        else:
            empty = df["Keterangan status data"].isna() | (df["Keterangan status data"].astype(str).str.strip() == "")
            df.loc[empty, "Keterangan status data"] = df.loc[empty, "Tahun"].map(status_lookup)
        df = df[OUTPUT_COLUMNS].sort_values(["Tahun", "Provinsi"]).reset_index(drop=True)
        df.attrs["source_info"] = {
            "file": path.name, "sheet": sheet, "header_row": header_row + 1,
            "headers": [str(x) for x in raw_header if not pd.isna(x)],
            "format": kind, "has_population": bool(has_population), "has_growth": bool(has_growth),
            "units": "jiwa" if has_population else "%/tahun (laju pertumbuhan)",
            "status_by_year": status_lookup,
            "national_province_rows_excluded": True,
        }
        return df
    except Exception as exc:
        if isinstance(exc, (FileNotFoundError, ValueError)) and str(exc).startswith(("File ", "Tidak menemukan", "Tidak ada baris")):
            raise
        raise ValueError(
            f"Gagal membaca '{path.name}', sheet '{locals().get('sheet', 'belum terdeteksi')}', "
            f"header yang ditemukan {locals().get('raw_header', 'belum terdeteksi')!r}. "
            f"Alasan: {type(exc).__name__}: {exc}"
        ) from exc


def load_sources() -> pd.DataFrame:
    """Muat sheet 'Sumber Resmi' bila tersedia; jika tidak, kembalikan DataFrame kosong."""
    path = _find_workbook()
    try:
        excel = pd.ExcelFile(path, engine="openpyxl")
        match = next((s for s in excel.sheet_names if _norm(s) == "sumber resmi"), None)
        if match is None:
            return pd.DataFrame()
        return pd.read_excel(excel, sheet_name=match)
    except Exception as exc:
        raise ValueError(f"Gagal membaca sheet 'Sumber Resmi' dari '{path.name}': {exc}") from exc
