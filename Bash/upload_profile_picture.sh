#!/usr/bin/env bash
#
# Uploads the profile picture of a member.
#
# Files can only be added to an existing entry, with PATCH and as
# multipart/form-data. The name of the form field is the name of the API field.
#
# Documentation: https://docs.easyverein.com/api/basics#datei-upload-und-download

set -euo pipefail

MEMBER_ID=123

curl --silent --show-error --fail-with-body --request PATCH "https://easyverein.com/api/v3.0/member/$MEMBER_ID" \
    --header "Authorization: Bearer $EASYVEREIN_API_KEY" \
    --form 'profile_picture=@picture.png' | jq --raw-output '.profile_picture'
