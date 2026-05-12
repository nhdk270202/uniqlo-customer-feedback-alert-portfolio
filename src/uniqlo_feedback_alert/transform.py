from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd
from deep_translator import GoogleTranslator

from .config import DEFAULT_COLUMNS
from .io_utils import ensure_dir, read_csv_safe


def merge_country_csvs(raw_dir: str | Path, countries: list[str], output_path: str | Path) -> Path:
    raw_dir = Path(raw_dir)
    frames = []
    for country in countries:
        df = read_csv_safe(raw_dir / f"{country.upper()}.csv", DEFAULT_COLUMNS)
        if df is not None:
            frames.append(df)
    if not frames:
        raise FileNotFoundError(f"No country csv files found in {raw_dir}")
    merged = pd.concat(frames, ignore_index=True)
    merged["product_id"] = merged["product_id"].astype(str)
    for col in ["title", "color", "location"]:
        merged[col] = merged[col].replace("", "-").fillna("-")
    merged["rating"] = pd.to_numeric(merged["rating"], errors="coerce")
    merged = merged.sort_values(by="product_id")
    output_path = Path(output_path)
    ensure_dir(output_path.parent)
    merged.to_csv(output_path, index=False, encoding="utf-8-sig")
    return output_path


def enrich_filter_reviews(
    merged_csv: str | Path,
    product_list: str | Path,
    output_csv: str | Path,
    output_excel: str | Path | None = None,
    max_rating: int = 3,
    days_back: int = 1,
    translate_to_english: bool = True,
) -> Path:
    df = pd.read_csv(merged_csv)
    product_map = pd.read_excel(product_list, usecols=["Mã sp", "Style"]).rename(columns={"Mã sp": "product_id"})
    df["product_id"] = df["product_id"].astype(str)
    product_map["product_id"] = product_map["product_id"].astype(str)
    df = pd.merge(df, product_map, on="product_id", how="left")
    df = df.drop(columns=["mục", "tên sản phẩm"], errors="ignore")

    if "Style" in df.columns:
        cols = df.columns.tolist()
        cols.insert(1, cols.pop(cols.index("Style")))
        df = df[cols]

    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    df = df[df["rating"] <= max_rating]

    today = datetime.now()
    valid_dates = {(today - timedelta(days=i)).strftime("%d/%m/%Y") for i in range(days_back + 1)}
    df = df[df["date"].isin(valid_dates)].drop_duplicates()

    if translate_to_english and not df.empty:
        translator = GoogleTranslator(source="auto", target="en")
        for col in ["product_name", "title", "comment", "location"]:
            if col in df.columns:
                df[col] = df[col].fillna("").astype(str).apply(lambda x: translator.translate(x) if x.strip() else x)

    df = df.rename(columns={
        "product_id": "Product_id",
        "product_link": "Product_link",
        "product_name": "Product_name",
        "rating": "Rating",
        "title": "Title",
        "date": "Date",
        "comment": "Comment",
        "location": "Location",
        "size": "Size",
        "color": "Color",
    })

    output_csv = Path(output_csv)
    ensure_dir(output_csv.parent)
    df.to_csv(output_csv, index=False, encoding="utf-8-sig")
    if output_excel:
        output_excel = Path(output_excel)
        ensure_dir(output_excel.parent)
        df.to_excel(output_excel, index=False)
    return output_csv
