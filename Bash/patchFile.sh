#!/usr/bin/env bash
url='https://easyverein.com/api/v3.0/member/{pk}/'

curl $url -X PATCH -H 'Authorization: Bearer <YOUR-API-KEY>' -F 'profile_picture=@/path/to/your/file.png'
