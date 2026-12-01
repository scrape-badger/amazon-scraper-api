#!/usr/bin/env bash
# Get keyword suggestions with the ScrapeBadger Amazon Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/autocomplete.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/autocomplete

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/amazon/autocomplete" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'query=wireless ear' \
  --data-urlencode 'domain=com'
