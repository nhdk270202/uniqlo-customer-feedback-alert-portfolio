from __future__ import annotations

from pathlib import Path
import pandas as pd


def load_links_from_product_list(excel_path: str | Path, country: str) -> list[str]:
    df = pd.read_excel(excel_path, sheet_name="Sheet1")
    required = {"Thị trường", "Link"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Product list missing columns: {sorted(missing)}")
    links = (
        df[(df["Thị trường"].astype(str).str.upper() == country.upper()) & (df["Link"] != "-")]
        .dropna(subset=["Link"])["Link"]
        .astype(str)
        .tolist()
    )
    return links


def ensure_dir(path: str | Path) -> Path:
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)
    return path


def read_csv_safe(path: str | Path, columns: list[str]) -> pd.DataFrame | None:
    path = Path(path)
    if not path.exists():
        return None
    df = pd.read_csv(path)
    for col in columns:
        if col not in df.columns:
            df[col] = ""
    return df[columns]
