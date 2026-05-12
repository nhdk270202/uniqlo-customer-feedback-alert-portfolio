from __future__ import annotations

import argparse
from dotenv import load_dotenv

from .config import COUNTRY_CONFIGS
from .pipeline import run_pipeline


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Crawl, process, analyze, and email Uniqlo product reviews.")
    parser.add_argument("--product-list", default="Product List.xlsx", help="Path to Product List.xlsx")
    parser.add_argument("--countries", nargs="*", default=list(COUNTRY_CONFIGS.keys()), help="Market codes, e.g. AU CA JP VN")
    parser.add_argument("--headless", action="store_true", help="Run Chrome in headless mode")
    parser.add_argument("--skip-crawl", action="store_true", help="Use existing CSV files in data/raw")
    parser.add_argument("--skip-gpt", action="store_true", help="Skip GPT comment analysis")
    parser.add_argument("--send-mail", action="store_true", help="Send final Excel report by email")
    parser.add_argument("--model", default="gpt-4o-mini", help="OpenAI model for comment analysis")
    return parser.parse_args()


def main() -> None:
    load_dotenv()
    args = parse_args()
    outputs = run_pipeline(
        product_list=args.product_list,
        countries=args.countries,
        headless=args.headless,
        skip_crawl=args.skip_crawl,
        skip_gpt=args.skip_gpt,
        send_mail=args.send_mail,
        model=args.model,
    )
    for name, path in outputs.items():
        print(f"{name}: {path}")


if __name__ == "__main__":
    main()
