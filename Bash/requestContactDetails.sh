#!/usr/bin/env bash
# Look how many enties are in the APIs JSON
curl -X GET 'https://easyverein.com/api/stable/contact-details/?showCount=true' -H 'Authorization: Bearer <YOUR-API-KEY>' | jq .'count'
