#!/usr/bin/env bash
#
# Renews the API key. Run this once a day.
#
# A key is valid for 30 days. From day 15 on, this returns a new key, before that
# the current one. The old key stops working immediately, also in every other
# program that uses it.
#
# Documentation: https://docs.easyverein.com/api/authentication

set -euo pipefail

KEY_FILE='easyverein.key'
# Without jq the new key could not be read from the answer and would be lost
command -v jq > /dev/null

old_key=$(< "$KEY_FILE")
response=$(curl --silent --show-error --fail-with-body "https://easyverein.com/api/v3.0/refresh-token" \
    --header "Authorization: Bearer $old_key")
new_key=$(jq --exit-status --raw-output '.Bearer' <<< "$response")
printf '%s' "$new_key" > "$KEY_FILE"

if [[ "$new_key" == "$old_key" ]]; then
    echo 'The key is still up to date'
else
    echo 'The key was renewed'
fi
