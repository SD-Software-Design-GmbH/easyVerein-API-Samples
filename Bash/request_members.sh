#!/usr/bin/env bash
#
# Lists all active members with their email address.
#
# `query` selects the fields of the answer and can follow relations, here to the
# contact. The API then loads only these fields and answers faster.
#
# Documentation: https://docs.easyverein.com/api/basics#feldauswahl

set -euo pipefail

# {id,membership_number,contact_details{name,primary_email}} with encoded braces
query='%7Bid,membership_number,contact_details%7Bname,primary_email%7D%7D'
url="https://easyverein.com/api/v3.0/member?limit=100&is_application=false&has_left=false&query=$query"

# A list comes in pages of up to 100 entries, `next` is the URL of the next page
while [[ "$url" != "null" ]]; do
    page=$(curl --silent --show-error --fail-with-body --retry 3 \
        --header "Authorization: Bearer $EASYVEREIN_API_KEY" "$url")
    jq --raw-output '.results[] | "\(.membership_number) \(.contact_details.name) \(.contact_details.primary_email)"' <<< "$page"
    url=$(jq --raw-output '.next' <<< "$page")
done
