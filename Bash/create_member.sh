#!/usr/bin/env bash
#
# Creates a member.
#
# A member consists of two entries: the contact with name and address, and the
# membership itself. The contact has to exist first.
#
# Documentation: https://docs.easyverein.com/api/data-model#mitglied-anlegen

set -euo pipefail

BASE_URL='https://easyverein.com/api/v3.0'

request() {
    curl --silent --show-error --fail-with-body --request "$1" "$BASE_URL/$2" \
        --header "Authorization: Bearer $EASYVEREIN_API_KEY" \
        --header 'Content-Type: application/json' \
        --data "${3:-}"
}

contact_id=$(request POST contact-details '{
    "first_name": "Erika",
    "family_name": "Mustermann",
    "private_email": "erika@example.org"
}' | jq '.id')

# `email_or_user_name` is the login name of the member, it can be used only once
if ! member=$(request POST member "{
    \"contact_details\": $contact_id,
    \"email_or_user_name\": \"erika@example.org\",
    \"join_date\": \"2027-01-01\"
}"); then
    echo "$member" >&2
    # Otherwise a contact without a member would be left over
    request DELETE "contact-details/$contact_id"
    exit 1
fi

echo "Created member $(jq '.id' <<< "$member")"
