"""List all active members with their email address.

`query` selects the fields of the answer and can follow relations, here to the
contact. The API then loads only these fields and answers faster.

Documentation: https://docs.easyverein.com/api/basics#feldauswahl
"""

import api


def get_active_members():
    return api.get_all(
        "member",
        # Unknown filters are ignored without an error, so check the spelling
        is_application="false",
        has_left="false",
        query="{id,membership_number,contact_details{name,primary_email}}",
    )


if __name__ == "__main__":
    members = get_active_members()
    for member in members:
        contact = member["contact_details"]
        print(member["membership_number"], contact["name"], contact["primary_email"], sep="\t")
    print(len(members), "active members")
