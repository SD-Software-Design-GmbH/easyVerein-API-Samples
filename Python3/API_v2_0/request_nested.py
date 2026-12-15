"""Load a member with contact, groups and custom fields in one request.

Groups and custom fields are connected by an assignment: the member refers to
the assignment, and the assignment to the group or to the definition of the field.

Documentation: https://docs.easyverein.com/api/data-model
"""

import api

FIELDS = (
    "{id,membershipNumber,"
    "contactDetails{name,primaryEmail},"
    "memberGroups{start,end,memberGroup{name}},"
    "customFields{value,customField{name}}}"
)


def get_member(member_id):
    return api.get(f"member/{member_id}", query=FIELDS)


if __name__ == "__main__":
    member = get_member(123)
    print(member["contactDetails"]["name"])
    for assignment in member["memberGroups"]:
        print("Group:", assignment["memberGroup"]["name"])
    for field in member["customFields"]:
        print(f"{field['customField']['name']}: {field['value']}")
