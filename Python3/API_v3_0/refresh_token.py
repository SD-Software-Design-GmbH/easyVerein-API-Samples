# Since v2.0, API keys expire after 30 days. From day 15 on, the API sets the response header `token_refresh_needed` to "True".
# Then get a new key from the `refresh-token` endpoint. The old key stops working as soon as the new one is issued.
# Calling `refresh-token` earlier is harmless: it returns the current key unchanged.

import requests

header = {'Authorization': 'Bearer <YOUR-API-KEY>'}
response = requests.get('https://easyverein.com/api/v3.0/member/', headers=header)

# The header value is the string "True" or "False"
if response.headers.get('token_refresh_needed') == 'True':
    response = requests.get('https://easyverein.com/api/v3.0/refresh-token/', headers=header)
    new_token = response.json()['Bearer']
    # Store new_token where you stored the old key and use it for all further requests
    header = {'Authorization': f'Bearer {new_token}'}
