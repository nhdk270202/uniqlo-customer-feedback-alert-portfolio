from __future__ import annotations

import re
import time
from pathlib import Path

import pandas as pd
from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .config import COUNTRY_CONFIGS, MarketConfig, ReviewSelectors
from .io_utils import ensure_dir, load_links_from_product_list


def build_driver(headless: bool = False) -> WebDriver:
    options = Options()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    driver = webdriver.Chrome(options=options)
    return driver


def wait_first_text(driver: WebDriver, xpaths: tuple[str, ...], timeout: int = 20) -> str:
    wait = WebDriverWait(driver, timeout)
    for xpath in xpaths:
        try:
            elem = wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
            text = elem.text.strip()
            if text:
                return text
        except TimeoutException:
            continue
    return ""


def extract_product_id(raw_text: str) -> str:
    match = re.search(r"\d+", raw_text or "")
    return match.group() if match else ""


def click_first_available(driver: WebDriver, xpaths: tuple[str, ...], timeout: int = 5) -> bool:
    for xpath in xpaths:
        try:
            elem = WebDriverWait(driver, timeout).until(EC.presence_of_element_located((By.XPATH, xpath)))
            if elem.is_displayed() and elem.is_enabled():
                driver.execute_script("arguments[0].scrollIntoView(true);", elem)
                time.sleep(0.5)
                try:
                    elem.click()
                except WebDriverException:
                    driver.execute_script("arguments[0].click();", elem)
                time.sleep(2)
                return True
        except Exception:
            continue
    return False


def scroll_page(driver: WebDriver, to: int = 10000, step: int = 1000, sleep: float = 0.5) -> None:
    for y in range(0, to, step):
        driver.execute_script(f"window.scrollTo(0, {y});")
        time.sleep(sleep)


def text_list(driver: WebDriver, xpath: str | None, limit: int) -> list[str]:
    if not xpath:
        return []
    return [elem.text.strip() for elem in driver.find_elements(By.XPATH, xpath)[:limit]]


def last_non_empty_text_from_container(driver: WebDriver, xpath: str | None, limit: int) -> list[str]:
    if not xpath:
        return []
    values = []
    for elem in driver.find_elements(By.XPATH, xpath)[:limit]:
        parts = [x.strip() for x in elem.text.splitlines() if x.strip()]
        values.append(parts[-1] if parts else "")
    return values


def clean_after_colon(values: list[str]) -> list[str]:
    return [v.split(":")[-1].strip() if ":" in v else v.strip() for v in values]


def extract_ratings(driver: WebDriver, selectors: ReviewSelectors, limit: int) -> list[int | str]:
    if not selectors.rating:
        return []
    elems = driver.find_elements(By.XPATH, selectors.rating)[:limit]
    ratings: list[int | str] = []
    for elem in elems:
        if selectors.rating_strategy == "svg_current_color":
            count = 0
            for svg in elem.find_elements(By.TAG_NAME, "svg"):
                try:
                    path = svg.find_element(By.TAG_NAME, "path")
                    if path.get_attribute("fill") == "currentColor":
                        count += 1
                except Exception:
                    pass
            ratings.append(count)
        elif selectors.rating_strategy == "i_light_count":
            ratings.append(len(elem.find_elements(By.XPATH, ".//i[contains(@class, 'h-comment-star-light')]")))
        else:
            text = elem.text.strip()
            match = re.search(r"\d+", text)
            ratings.append(int(match.group()) if match else text)
    return ratings


def normalize_dates(dates: list[str], date_format: str | None) -> list[str]:
    if not date_format:
        return dates
    parsed = pd.to_datetime(pd.Series(dates), format=date_format, errors="coerce")
    return parsed.dt.strftime("%d/%m/%Y").fillna("").tolist()


def crawl_market(country: str, product_list: str | Path, output_dir: str | Path = "data/raw", headless: bool = False) -> Path:
    country = country.upper()
    if country not in COUNTRY_CONFIGS:
        raise ValueError(f"Unsupported country: {country}. Available: {sorted(COUNTRY_CONFIGS)}")
    cfg: MarketConfig = COUNTRY_CONFIGS[country]
    links = load_links_from_product_list(product_list, country)
    output_dir = ensure_dir(output_dir)
    output_path = output_dir / f"{country}.csv"

    all_rows: list[dict[str, object]] = []
    driver = build_driver(headless=headless)
    try:
        for link in links:
            driver.get(link)
            product_id_text = wait_first_text(driver, cfg.product_id_xpaths, timeout=30)
            product_id = extract_product_id(product_id_text)
            product_name = wait_first_text(driver, cfg.product_name_xpaths, timeout=10)

            click_first_available(driver, cfg.review_link_xpaths)
            if cfg.wait_for_review_xpath:
                try:
                    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, cfg.wait_for_review_xpath)))
                except TimeoutException:
                    continue

            scroll_page(driver, cfg.scroll_to, cfg.scroll_step)
            time.sleep(cfg.after_scroll_sleep)

            selectors = cfg.selectors
            titles = text_list(driver, selectors.title, cfg.max_reviews_per_product)
            n = len(titles)
            if n == 0:
                continue

            dates = normalize_dates(text_list(driver, selectors.date, n), cfg.date_format)
            comments = text_list(driver, selectors.comment, n)
            sizes = clean_after_colon(text_list(driver, selectors.size, n))
            colors = clean_after_colon(text_list(driver, selectors.color, n))
            locations = last_non_empty_text_from_container(driver, selectors.location_container, n)
            ratings = extract_ratings(driver, selectors, n)

            for i in range(n):
                all_rows.append({
                    "Country": country,
                    "product_id": product_id,
                    "product_link": link,
                    "product_name": product_name,
                    "rating": ratings[i] if i < len(ratings) else "",
                    "title": titles[i] if i < len(titles) else "",
                    "size": sizes[i] if i < len(sizes) else "",
                    "color": colors[i] if i < len(colors) else "",
                    "date": dates[i] if i < len(dates) else "",
                    "comment": comments[i] if i < len(comments) else "",
                    "location": locations[i] if i < len(locations) else "",
                })
    finally:
        driver.quit()

    pd.DataFrame(all_rows).to_csv(output_path, index=False, encoding="utf-8-sig")
    return output_path
