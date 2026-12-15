"""Change the data of a membership.

PATCH changes only the fields you send. Name and address belong to the
contact, see edit_contact_details.py.

Documentation: https://docs.easyverein.com/api/basics#http-methoden
"""

import api


def edit_member(member_id, changes):
    return api.patch(f"member/{member_id}", changes)


if __name__ == "__main__":
    # Dates have the format YYYY-MM-DD, None removes a date
    member = edit_member(123, {"join_date": "2027-01-01", "resignation_date": None})
    print(member["join_date"], member["resignation_date"])
