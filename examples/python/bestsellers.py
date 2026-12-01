"""Get bestsellers by category with the ScrapeBadger Amazon Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/bestsellers.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/bestsellers
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

response = requests.get(
    "https://scrapebadger.com/v1/amazon/bestsellers",
    headers={"X-API-Key": API_KEY},
    params={
        "domain": "com",
        "category": "electronics",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
