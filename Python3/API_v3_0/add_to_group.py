"""Add a member to a group.

Members and groups are connected by an assignment, which also stores when the
member joined and left the group.

Documentation: https://docs.easyverein.com/api/data-model#gruppen
"""

import api


def find_group(name):
    groups = api.get("member-group", name=name, query="{id,name}")["results"]
    if not groups:
        raise LookupError(f"There is no group called {name}")
    return groups[0]


def add_to_group(member_id, group_id, start):
    return api.post("member-group-assignment", {
        "user_object": member_id,
        "member_group": group_id,
        "start": start,
    })


if __name__ == "__main__":
    group = find_group("Jugend")
    assignment = add_to_group(123, group["id"], "2027-01-01")
    print("Created assignment", assignment["id"])
