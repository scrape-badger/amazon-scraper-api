#!/usr/bin/env bash
# Get all offers for a product with the ScrapeBadger Amazon Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/offers.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/get-offers

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/amazon/products/B0CHWRXH8B/offers" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'domain=com'
