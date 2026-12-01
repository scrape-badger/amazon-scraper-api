#!/usr/bin/env bash
# Search Amazon products with the ScrapeBadger Amazon Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/search.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/search-products

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/amazon/search" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'query=wireless earbuds' \
  --data-urlencode 'domain=com'
