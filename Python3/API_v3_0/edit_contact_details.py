"""Change the address of a member.

Name, address, email and phone number belong to the contact, not to the
membership. The member refers to its contact with `contact_details`.

Documentation: https://docs.easyverein.com/api/data-model#mitglied-und-kontakt
"""

import api


def edit_contact_of_member(member_id, changes):
    member = api.get(f"member/{member_id}", query="{contact_details{id}}")
    return api.patch(f"contact-details/{member['contact_details']['id']}", changes)


if __name__ == "__main__":
    contact = edit_contact_of_member(123, {"street": "Musterstraße 1", "zip": "12345", "city": "Musterstadt"})
    print(contact["name"], contact["street"], contact["zip"], contact["city"])
