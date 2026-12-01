"""Get all offers for a product with the ScrapeBadger Amazon Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/offers.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/get-offers
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

asin = "B0CHWRXH8B"

response = requests.get(
    f"https://scrapebadger.com/v1/amazon/products/{asin}/offers",
    headers={"X-API-Key": API_KEY},
    params={
        "domain": "com",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
