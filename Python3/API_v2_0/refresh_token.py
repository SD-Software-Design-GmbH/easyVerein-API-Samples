"""Renew the API key. Run this once a day.

A key is valid for 30 days. From day 15 on, this returns a new key, before that
the current one. The old key stops working immediately, also in every other
program that uses it.

Documentation: https://docs.easyverein.com/api/authentication
"""

from pathlib import Path

import requests

KEY_FILE = Path("easyverein.key")


def refresh_key():
    old_key = KEY_FILE.read_text().strip()
    response = requests.get(
        "https://easyverein.com/api/v2.0/refresh-token",
        headers={"Authorization": f"Bearer {old_key}"},
        timeout=60,
    )
    response.raise_for_status()
    new_key = response.json()["Bearer"]
    # Save the new key right away, without it you lose access
    KEY_FILE.write_text(new_key)
    return new_key != old_key


if __name__ == "__main__":
    print("The key was renewed" if refresh_key() else "The key is still up to date")
