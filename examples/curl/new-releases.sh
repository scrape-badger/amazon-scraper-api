#!/usr/bin/env bash
# Get new releases by category with the ScrapeBadger Amazon Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/new-releases.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/new-releases

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/amazon/new-releases" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'domain=com' \
  --data-urlencode 'category=electronics'
