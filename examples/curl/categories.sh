#!/usr/bin/env bash
# List category aliases with the ScrapeBadger Amazon Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/categories.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/list-categories

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/amazon/categories" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'domain=com'
