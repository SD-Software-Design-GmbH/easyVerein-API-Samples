"""Create an invoice with items and attach a PDF.

The invoice has to stay a draft until everything is complete. Once `is_draft`
is false, items and file can no longer be changed.

Documentation: https://docs.easyverein.com/api/basics#datei-upload-und-download
"""

import api


def create_invoice(contact_id, description, items, pdf):
    invoice = api.post("invoice/create-invoice", {
        # "revenue" for an invoice to somebody, "expense" for one you received
        "kind": "revenue",
        "related_address": contact_id,
        "description": description,
        "invoice_items": items,
        # The API does not add up the items
        "total_price": sum(item["quantity"] * item["unit_price"] for item in items),
        "is_draft": True,
    })
    return api.upload(f"invoice/{invoice['id']}", "path", pdf)


if __name__ == "__main__":
    items = [
        {"title": "Mitgliedsbeitrag", "quantity": 1, "unit_price": 60},
        {"title": "Trikot", "quantity": 2, "unit_price": 19.5},
    ]
    invoice = create_invoice(123, "Mitgliedsbeitrag 2027", items, "invoice.pdf")
    print("Created draft", invoice["id"], "over", invoice["total_price"])

    # Finish the invoice when it is complete:
    # api.patch(f"invoice/{invoice['id']}", {"is_draft": False})
