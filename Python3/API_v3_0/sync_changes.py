"""Fetch only what has changed since the last run.

Changing the address of a member changes the contact, but not `updated_at` of
the member. That is why every endpoint is asked separately.

Deleted entries are not part of the answer, the documentation describes how to
find them.

Documentation: https://docs.easyverein.com/api/delta-sync
"""

from datetime import datetime, timedelta, timezone
from pathlib import Path

import api

LAST_RUN_FILE = Path("last-run.txt")
ENDPOINTS = {
    "member": "{id,membership_number,join_date,resignation_date}",
    "contact-details": "{id,name,primary_email,street,zip,city}",
    "member-group-assignment": "{id,user_object,member_group,start,end}",
}


def get_changes(since):
    return {
        endpoint: api.get_all(endpoint, updated_at__gte=since, query=fields)
        for endpoint, fields in ENDPOINTS.items()
    }


if __name__ == "__main__":
    # The time before the first request, with some overlap, so that nothing is missed
    started = datetime.now(timezone.utc) - timedelta(minutes=10)
    since = LAST_RUN_FILE.read_text() if LAST_RUN_FILE.exists() else "2000-01-01T00:00:00Z"

    for endpoint, entries in get_changes(since).items():
        print(len(entries), "changes in", endpoint)

    LAST_RUN_FILE.write_text(started.isoformat())
