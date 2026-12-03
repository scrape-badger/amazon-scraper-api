#!/usr/bin/env python3
"""Free Amazon search scraper: Amazon search results to a CSV or JSON file.

    pip install -r requirements.txt
    export SCRAPEBADGER_API_KEY="your_api_key"   # 1,000 free credits: https://scrapebadger.com/auth/signup?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=amazon-scraper-api
    python scrape.py "wireless earbuds" --pages 2 --out results.csv

One row per product: position, ASIN, title, price, rating, review count, Prime, sponsored
and best-seller flags, and the product link. Runs on the ScrapeBadger Amazon Scraper API
(https://scrapebadger.com/ecommerce-scraper-api/amazon?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=amazon-scraper-api), one request per results page.
"""

from __future__ import annotations

import argparse
import asyncio
import csv
import json
import os
import sys
from pathlib import Path
from typing import Any

from scrapebadger import (
    AuthenticationError,
    InsufficientCreditsError,
    ScrapeBadger,
    ScrapeBadgerError,
)

COLUMNS = [
    "page",
    "position",
    "asin",
    "title",
    "price",
    "currency",
    "list_price",
    "rating",
    "ratings_total",
    "is_prime",
    "is_sponsored",
    "is_best_seller",
    "is_amazons_choice",
    "bought_past_month",
    "link",
]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Scrape Amazon search results to CSV or JSON.",
        epilog='Example: python scrape.py "wireless earbuds" --pages 2 --out results.csv',
    )
    p.add_argument("query", help='what to search for, e.g. "wireless earbuds"')
    p.add_argument("--pages", type=int, default=1, help="results pages to fetch (default 1)")
    p.add_argument(
        "--domain",
        default="com",
        help="Amazon marketplace: com, co.uk, de, fr, it, es, ca, co.jp, in, com.au... (default com)",
    )
    p.add_argument(
        "--sort-by",
        choices=["relevance", "price_low_to_high", "price_high_to_low", "avg_review", "newest"],
        help="sort order (default: Amazon's relevance)",
    )
    p.add_argument("--min-price", type=float, help="lowest price, in the marketplace's currency")
    p.add_argument("--max-price", type=float, help="highest price, in the marketplace's currency")
    p.add_argument("--zip", help="delivery ZIP or postal code, for local prices and availability")
    p.add_argument("--no-sponsored", action="store_true", help="leave out sponsored results")
    p.add_argument(
        "--out", default="results.csv", help="output file, .csv or .json (default results.csv)"
    )
    return p.parse_args()


def product_url(domain: str, asin: str | None, link: str | None) -> str | None:
    """The clean product page link (no tracking parameters)."""
    if not asin:
        return link
    return f"https://www.amazon.{domain}/dp/{asin}"


def row(page: int, domain: str, item: dict[str, Any]) -> dict[str, Any]:
    price = item.get("price") or {}
    list_price = item.get("list_price") or {}
    return {
        "page": page,
        "position": item.get("position"),
        "asin": item.get("asin"),
        "title": item.get("title"),
        "price": price.get("value"),
        "currency": price.get("currency"),
        "list_price": list_price.get("value"),
        "rating": item.get("rating"),
        "ratings_total": item.get("ratings_total"),
        "is_prime": item.get("is_prime"),
        "is_sponsored": item.get("is_sponsored"),
        "is_best_seller": item.get("is_best_seller"),
        "is_amazons_choice": item.get("is_amazons_choice"),
        "bought_past_month": item.get("bought_past_month"),
        "link": product_url(domain, item.get("asin"), item.get("link")),
    }


async def scrape(args: argparse.Namespace, api_key: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    seen: set[str] = set()
    async with ScrapeBadger(api_key=api_key) as client:
        for page in range(1, args.pages + 1):
            result = await client.amazon.search.search(
                args.query,
                domain=args.domain,
                page=page,
                sort_by=args.sort_by,
                min_price=args.min_price,
                max_price=args.max_price,
                zip=args.zip,
            )
            data = result.model_dump(mode="json")
            items = data.get("results") or []
            new = 0
            for item in items:
                if args.no_sponsored and item.get("is_sponsored"):
                    continue
                if item.get("asin") in seen:
                    continue
                seen.add(item.get("asin"))
                rows.append(row(page, args.domain, item))
                new += 1
            print(f"page {page}: {new} products", file=sys.stderr)
            total_pages = (data.get("pagination") or {}).get("total_pages")
            if not items or (total_pages and page >= total_pages):
                break
    return rows


def save(rows: list[dict[str, Any]], out: Path) -> None:
    if out.suffix.lower() == ".json":
        out.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
        return
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    args = parse_args()
    api_key = os.environ.get("SCRAPEBADGER_API_KEY")
    if not api_key:
        print(
            "Set SCRAPEBADGER_API_KEY first. Get a free key (1,000 credits, no card) at "
            "https://scrapebadger.com/auth/signup?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=amazon-scraper-api",
            file=sys.stderr,
        )
        return 2
    try:
        rows = asyncio.run(scrape(args, api_key))
    except AuthenticationError:
        print("The API key was not accepted. Check SCRAPEBADGER_API_KEY.", file=sys.stderr)
        return 1
    except InsufficientCreditsError:
        print("Out of credits. Top up at https://scrapebadger.com/pricing?utm_source=github&utm_medium=referral&utm_campaign=repos&utm_content=amazon-scraper-api", file=sys.stderr)
        return 1
    except ScrapeBadgerError as exc:
        print(f"The request failed: {exc}", file=sys.stderr)
        return 1
    out = Path(args.out)
    save(rows, out)
    print(f"Saved {len(rows)} products to {out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
