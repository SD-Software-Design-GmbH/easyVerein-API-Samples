"""Create a member.

A member consists of two entries: the contact with name and address, and the
membership itself. The contact has to exist first.

With `"is_application": True` in the second request, this creates a membership
application instead.

Documentation: https://docs.easyverein.com/api/data-model#mitglied-anlegen
"""

import api


def create_member(first_name, family_name, email, join_date):
    contact = api.post("contact-details", {
        "first_name": first_name,
        "family_name": family_name,
        "private_email": email,
    })
    try:
        return api.post("member", {
            "contact_details": contact["id"],
            # The login name of the member, it can be used only once
            "email_or_user_name": email,
            "join_date": join_date,
        })
    except api.ApiError:
        # Otherwise a contact without a member would be left over
        api.delete(f"contact-details/{contact['id']}")
        raise


if __name__ == "__main__":
    member = create_member("Erika", "Mustermann", "erika@example.org", "2027-01-01")
    print("Created member", member["id"])
