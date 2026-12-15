"""Accept open membership applications.

An application is a member with `is_application` set to true. Setting it to
false accepts the application, and easyVerein assigns the next free
membership number.

Documentation: https://docs.easyverein.com/api/applications-resignations
"""

import api


def get_applications():
    return api.get_all("member", is_application="true", query="{id,contact_details{name,primary_email}}")


def accept_application(member_id):
    return api.patch(f"member/{member_id}", {"is_application": False})


if __name__ == "__main__":
    for application in get_applications():
        name = application["contact_details"]["name"]
        if input(f"Accept {name}? [y/n] ") == "y":
            member = accept_application(application["id"])
            print("Membership number:", member["membership_number"])
