"""Find contacts by name.

Contacts are the address book of the club. Besides members they include
donors, suppliers and other people.

Documentation: https://docs.easyverein.com/api/basics#suche-und-sortierung
"""

import api


def find_contacts(text):
    return api.get_all("contact-details", search=text, ordering="familyName,id", query="{id,name,primaryEmail,city}")


if __name__ == "__main__":
    for contact in find_contacts("Mustermann"):
        print(contact["id"], contact["name"], contact["primaryEmail"], contact["city"], sep="\t")
