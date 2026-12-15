"""Set several custom fields of a member in one request.

A bulk request counts as one request for the rate limit. It is not atomic:
valid entries are saved even if others fail. The API then answers with the
status 400 and lists the result of every entry.

This creates new values. If the member already has a value for a field, change
it with PATCH on `member/<id>/custom-fields/bulk-update` and its `id`.

Documentation: https://docs.easyverein.com/api/basics#massenoperationen-bulk
"""

import api


def set_custom_fields(member_id, values):
    return api.post(f"member/{member_id}/custom-fields/bulk-create", {
        "entries": [
            # Values are always text, also for numbers and checkboxes
            {"customField": custom_field_id, "value": value}
            for custom_field_id, value in values.items()
        ],
    })


if __name__ == "__main__":
    results = set_custom_fields(123, {456: "XL", 457: "2026-12-31"})
    print("Saved", len(results), "values")
