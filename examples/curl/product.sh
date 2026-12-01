#!/usr/bin/env bash
# Get product details with the ScrapeBadger Amazon Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/product.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/get-product

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/amazon/products/B0CHWRXH8B" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'domain=com'
