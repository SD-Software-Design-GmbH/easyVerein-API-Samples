"""Find contacts by name.

Contacts are the address book of the club. Besides members they include
donors, suppliers and other people.

Documentation: https://docs.easyverein.com/api/basics#suche-und-sortierung
"""

import api


def find_contacts(text):
    return api.get_all("contact-details", search=text, ordering="family_name,id", query="{id,name,primary_email,city}")


if __name__ == "__main__":
    for contact in find_contacts("Mustermann"):
        print(contact["id"], contact["name"], contact["primary_email"], contact["city"], sep="\t")
