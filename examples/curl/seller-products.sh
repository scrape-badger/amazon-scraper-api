#!/usr/bin/env bash
# Get a seller's products with the ScrapeBadger Amazon Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/seller-products.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/seller-products

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/amazon/sellers/ALAQLAKJ574UN/products" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'domain=com'
