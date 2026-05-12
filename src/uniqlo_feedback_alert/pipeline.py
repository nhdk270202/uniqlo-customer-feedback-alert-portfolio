from __future__ import annotations

from datetime import datetime
from pathlib import Path

from .config import COUNTRY_CONFIGS
from .crawler import crawl_market
from .gpt_analyzer import analyze_file
from .mailer import send_email_with_attachment
from .transform import enrich_filter_reviews, merge_country_csvs


def run_pipeline(
    product_list: str | Path,
    countries: list[str] | None = None,
    raw_dir: str | Path = "data/raw",
    processed_dir: str | Path = "data/processed",
    headless: bool = False,
    skip_crawl: bool = False,
    skip_gpt: bool = False,
    send_mail: bool = False,
    model: str = "gpt-4o-mini",
) -> dict[str, Path]:
    countries = [c.upper() for c in (countries or list(COUNTRY_CONFIGS.keys()))]
    processed_dir = Path(processed_dir)
    processed_dir.mkdir(parents=True, exist_ok=True)

    if not skip_crawl:
        for country in countries:
            crawl_market(country, product_list=product_list, output_dir=raw_dir, headless=headless)

    merged_csv = processed_dir / "merged.csv"
    alert_csv = processed_dir / "negative_reviews.csv"
    alert_xlsx = processed_dir / "negative_reviews.xlsx"
    analyzed_xlsx = processed_dir / "negative_reviews_analyzed.xlsx"

    merge_country_csvs(raw_dir, countries, merged_csv)
    enrich_filter_reviews(merged_csv, product_list, alert_csv, output_excel=alert_xlsx)

    final_attachment = alert_xlsx
    if not skip_gpt:
        analyze_file(alert_xlsx, analyzed_xlsx, model=model)
        final_attachment = analyzed_xlsx

    if send_mail:
        today = datetime.now().strftime("%d/%m/%Y")
        send_email_with_attachment(
            subject=f"Uniqlo negative review alert - {today}",
            body="Attached is the latest low-rating Uniqlo review report with product issue analysis.",
            attachment_path=final_attachment,
        )

    return {
        "merged_csv": merged_csv,
        "negative_reviews_csv": alert_csv,
        "negative_reviews_xlsx": alert_xlsx,
        "final_attachment": final_attachment,
    }
