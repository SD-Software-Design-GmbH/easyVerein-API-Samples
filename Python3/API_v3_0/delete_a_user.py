"""Delete a member and restore it.

Deleted entries are kept in the wastebasket, by default for 30 days. The slash
after the name of the endpoint is required there.

Documentation: https://docs.easyverein.com/api/delta-sync#geloschte-eintrage
"""

import api


def delete_member(member_id):
    api.delete(f"member/{member_id}")


def restore_member(member_id):
    api.patch(f"wastebasket/member/{member_id}", {})


if __name__ == "__main__":
    delete_member(123)
    print("The member is in the wastebasket")

    restore_member(123)
    print("The member is back")
