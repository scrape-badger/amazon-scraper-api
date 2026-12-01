#!/usr/bin/env bash
# Get bestsellers by category with the ScrapeBadger Amazon Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/bestsellers.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/bestsellers

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/amazon/bestsellers" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'domain=com' \
  --data-urlencode 'category=electronics'
