#!/usr/bin/env bash
# Look how many enties are in the APIs JSON
curl -X GET 'https://easyverein.com/api/v3.0/contact-details/?show_count=true' -H 'Authorization: Bearer <YOUR-API-KEY>' | jq .'count'
