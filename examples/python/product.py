"""Get product details with the ScrapeBadger Amazon Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/product.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/get-product
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

asin = "B0CHWRXH8B"

response = requests.get(
    f"https://scrapebadger.com/v1/amazon/products/{asin}",
    headers={"X-API-Key": API_KEY},
    params={
        "domain": "com",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
