"""Functions shared by all samples.

They add the API key, load all pages of a list, wait when the rate limit is
reached and turn every error response into an ApiError.

Documentation: https://docs.easyverein.com/api/basics
"""

import os
import time
import warnings

import requests

HOST = "https://easyverein.com/"
BASE_URL = f"{HOST}api/v3.0/"
PAGE_SIZE = 100
MAX_ATTEMPTS = 5


class ApiError(Exception):
    """An error response of the API, with the status code and the message."""

    def __init__(self, response):
        super().__init__(f"{response.status_code}: {response.text}")
        self.status_code = response.status_code


def request(method, path, **options):
    """Send a request and return the response. The path can also be a full easyVerein URL."""
    url = path if path.startswith(HOST) else BASE_URL + path
    headers = {"Authorization": f"Bearer {os.environ['EASYVEREIN_API_KEY']}"}

    for _ in range(MAX_ATTEMPTS):
        response = requests.request(method, url, headers=headers, timeout=60, **options)
        # 100 requests per minute are allowed, the API tells how many seconds to wait
        if response.status_code != 429:
            break
        time.sleep(int(response.headers.get("Retry-After", 60)))

    if not response.ok:
        raise ApiError(response)
    if response.headers.get("token_refresh_needed") == "True":
        warnings.warn("The API key expires soon, see refresh_token.py", stacklevel=2)
    return response


def get(path, **params):
    return request("GET", path, params=params).json()


def get_all(path, **params):
    """Load all entries of a list. Without this, the API returns only the first page."""
    page = get(path, limit=PAGE_SIZE, **params)
    entries = page["results"]
    while page["next"]:
        page = get(page["next"])
        entries += page["results"]
    return entries


def post(path, data):
    return request("POST", path, json=data).json()


def patch(path, data):
    return request("PATCH", path, json=data).json()


def delete(path):
    request("DELETE", path)


def upload(path, field, file_name):
    """Upload a file into a field of an existing entry."""
    with open(file_name, "rb") as file:
        return request("PATCH", path, files={field: (os.path.basename(file_name), file.read())}).json()
