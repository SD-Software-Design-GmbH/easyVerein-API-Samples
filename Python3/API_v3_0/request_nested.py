"""Load a member with contact, groups and custom fields in one request.

Groups and custom fields are connected by an assignment: the member refers to
the assignment, and the assignment to the group or to the definition of the field.

Documentation: https://docs.easyverein.com/api/data-model
"""

import api

FIELDS = (
    "{id,membership_number,"
    "contact_details{name,primary_email},"
    "member_groups{start,end,member_group{name}},"
    "custom_fields{value,custom_field{name}}}"
)


def get_member(member_id):
    return api.get(f"member/{member_id}", query=FIELDS)


if __name__ == "__main__":
    member = get_member(123)
    print(member["contact_details"]["name"])
    for assignment in member["member_groups"]:
        print("Group:", assignment["member_group"]["name"])
    for field in member["custom_fields"]:
        print(f"{field['custom_field']['name']}: {field['value']}")
