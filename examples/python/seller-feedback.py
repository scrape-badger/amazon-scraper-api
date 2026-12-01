"""Get seller feedback with the ScrapeBadger Amazon Scraper API.

Run:  SCRAPEBADGER_API_KEY=your_key python examples/python/seller-feedback.py
Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/seller-feedback
"""

import json
import os

import requests

API_KEY = os.environ["SCRAPEBADGER_API_KEY"]

seller_id = "ALAQLAKJ574UN"

response = requests.get(
    f"https://scrapebadger.com/v1/amazon/sellers/{seller_id}/feedback",
    headers={"X-API-Key": API_KEY},
    params={
        "domain": "com",
    },
    timeout=120,
)
response.raise_for_status()
print(json.dumps(response.json(), indent=2, ensure_ascii=False))
