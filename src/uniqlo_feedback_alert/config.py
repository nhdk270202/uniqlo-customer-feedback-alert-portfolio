from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Literal

RatingStrategy = Literal["em_text", "svg_current_color", "i_light_count"]


@dataclass(frozen=True)
class ReviewSelectors:
    title: str
    date: str
    comment: str
    size: str
    color: str | None = None
    location_container: str | None = None
    rating: str | None = None
    rating_strategy: RatingStrategy = "em_text"
    container: str | None = None


@dataclass(frozen=True)
class MarketConfig:
    country: str
    link_source: Literal["excel", "manual"] = "excel"
    product_id_xpaths: tuple[str, ...] = ()
    product_name_xpaths: tuple[str, ...] = ()
    review_link_xpaths: tuple[str, ...] = ()
    wait_for_review_xpath: str | None = None
    selectors: ReviewSelectors = field(default_factory=ReviewSelectors)
    date_format: str | None = None
    max_reviews_per_product: int = 6
    scroll_to: int = 10000
    scroll_step: int = 1000
    after_scroll_sleep: float = 2.0


COMMON_APP_SELECTORS = ReviewSelectors(
    title="//div[contains(@class, 'fr-ec-review__header')]/h5",
    date="//div[contains(@class, 'fr-ec-review__header')]/span",
    comment="//p[contains(@class, 'fr-ec-review__comment mb-s')]",
    size="//div[contains(@class, 'fr-ec-user-review')]/dl[1]/dd[1]",
    color=None,
    location_container="//dl[contains(@class, 'fr-ec-review__info')]",
    rating="//div[contains(@class, 'fr-ec-user-review')]/div[2]/em",
    rating_strategy="em_text",
)

ITO_SELECTORS = ReviewSelectors(
    title="//*[@data-testid='ITOList']//li/div/div[1]/div[1]",
    date="//*[@data-testid='ITOList']//li/div/div[1]/div[2]",
    comment="//*[@data-testid='ITOList']//li/div/div[4]/div[1]",
    size="//*[@data-testid='ITOList']//li/div/div[3]/p[1]",
    color="//*[@data-testid='ITOList']//li/div/div[3]/p[2]",
    location_container="//*[@data-testid='ITOList']//li/div/div[5]",
    rating="//*[@data-testid='ITOList']//li/div/div[2]",
    rating_strategy="svg_current_color",
)

CN_SELECTORS = ReviewSelectors(
    title="//li[contains(@class, 'comment-item-container')]/div[1]",
    date="//div[contains(@class, 'item-date')]",
    comment="//li[contains(@class, 'comment-item-container')]/div[1]",
    size="//li[contains(@class, 'comment-item-container')]/div[1]/div[2]/div[1]",
    color=None,
    location_container="//div[contains(@class, 'comment-item-info')]",
    rating="//div[contains(@class, 'comment-item-detail')]/span",
    rating_strategy="i_light_count",
)

HK_TW_SELECTORS = ReviewSelectors(
    title="//span[contains(@class, 'comment-item-header-title')]",
    date="//li[contains(@class, 'comment-item')]/div[1]/span[2]",
    comment="//li[contains(@class, 'comment-item')]/div[4]",
    size="//div[contains(@class, 'comment-item-fit')]/p[1]",
    color=None,
    location_container="//div[contains(@class, 'comment-item-info')]",
    rating="//li[contains(@class, 'comment-item')]/div[2]/span[1]",
    rating_strategy="i_light_count",
)

COUNTRY_CONFIGS: dict[str, MarketConfig] = {}

for c in ["AU", "CA", "ID", "IN", "MY", "PH", "SG", "TH", "VN"]:
    COUNTRY_CONFIGS[c] = MarketConfig(
        country=c,
        product_id_xpaths=("//div[contains(@class, 'er-description')]/p", "//p[contains(@class, 'mb-s ')]"),
        product_name_xpaths=("//h1[contains(@class, 'fr-head h1 h1')]/span",),
        review_link_xpaths=("//*[@data-test='review-count']//a[contains(@href, '/reviews')]",),
        wait_for_review_xpath="//p[contains(@class, 'fr-ec-review__comment mb-s')]",
        selectors=COMMON_APP_SELECTORS,
        date_format=None,
        max_reviews_per_product=6,
    )

for c in ["FR", "JP", "KR", "UK", "US"]:
    COUNTRY_CONFIGS[c] = MarketConfig(
        country=c,
        product_id_xpaths=("//aside/div[contains(@class, 'fr-ec-gutter-container')]/p",),
        product_name_xpaths=("//div[contains(@class, 'fr-ec-mb-spacer-24')]/ul/li/h1",),
        review_link_xpaths=(
            "//*[@aria-label='link to review page']//a[contains(@href, '/reviews')]",
            "//a[contains(@href, '/reviews') and contains(@class, 'fr-ec-link')]",
        ),
        selectors=ITO_SELECTORS,
        date_format="%Y/%m/%d" if c in {"JP", "KR"} else None,
        max_reviews_per_product=10 if c == "JP" else 6,
        scroll_step=500 if c in {"FR", "KR"} else 700,
        after_scroll_sleep=3.0,
    )

COUNTRY_CONFIGS["CN"] = MarketConfig(
    country="CN",
    product_id_xpaths=("//div[contains(@class, 'content-id')]",),
    product_name_xpaths=("//div[contains(@class, 'product-detail-list-title')]/span",),
    review_link_xpaths=("//div[contains(@class, 'start-container')]/span[3]",),
    wait_for_review_xpath="//li[contains(@class, 'comment-item-container')]/div[1]",
    selectors=CN_SELECTORS,
    date_format=None,
    max_reviews_per_product=6,
)

for c in ["HK", "TW"]:
    COUNTRY_CONFIGS[c] = MarketConfig(
        country=c,
        product_id_xpaths=("//header[contains(@class, 'product-detail-info-item-header no-padding-border')]/p[2]",),
        product_name_xpaths=("//div[contains(@class, 'product-detail-list-inner')]/div[1]/div[1]",),
        review_link_xpaths=("//a[contains(@href, '/evaluation.html')]",),
        wait_for_review_xpath="//li[contains(@class, 'comment-item')]/div[4]",
        selectors=HK_TW_SELECTORS,
        date_format=None,
        max_reviews_per_product=6,
    )

DEFAULT_COLUMNS = [
    "Country", "product_id", "product_link", "product_name", "rating", "title",
    "size", "color", "date", "comment", "location",
]

PROJECT_ROOT = Path(__file__).resolve().parents[2]
