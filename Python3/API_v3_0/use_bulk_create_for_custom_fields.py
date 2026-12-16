"""Set a custom field for several members in one request.

A bulk request counts as one request for the rate limit. It is not atomic:
valid entries are saved even if others fail. The API then answers with the
status 400 and lists the result of every entry.

This creates new values. If a member already has a value for the field, change
it with PATCH on `member-custom-field-assignment/bulk-update` and its `id`.

Documentation: https://docs.easyverein.com/api/basics#massenoperationen-bulk
"""

import api


def set_custom_field(custom_field_id, values):
    return api.post("member-custom-field-assignment/bulk-create", {
        "entries": [
            # Values are always text, also for numbers and checkboxes
            {"user_object": member_id, "custom_field": custom_field_id, "value": value}
            for member_id, value in values.items()
        ],
    })


if __name__ == "__main__":
    results = set_custom_field(456, {123: "XL", 124: "M"})
    print("Saved", len(results), "values")
