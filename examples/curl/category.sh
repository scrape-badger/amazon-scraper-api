#!/usr/bin/env bash
# Browse a category node with the ScrapeBadger Amazon Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/category.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/browse-category

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/amazon/category" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'node=172282' \
  --data-urlencode 'domain=com'
