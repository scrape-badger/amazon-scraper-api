"""Get product reviews with the ScrapeBadger Amazon Scraper API.

Public reviews are the ones Amazon shows to signed-out visitors. Some marketplaces,
amazon.com among them, currently show none; there the call answers 422 and isn't billed.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/reviews.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/get-reviews
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

asin = "B0CHX1W1XY"

response = requests.get(
    f"https://scrapebadger.com/v1/amazon/products/{asin}/reviews",
    headers={"X-API-Key": API_KEY},
    params={
        "domain": "de",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
