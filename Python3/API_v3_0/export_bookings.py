"""Export the bookings of a year as a CSV file.

`__gt` and `__lt` after the name of a filter mean greater than and less than.

Documentation: https://docs.easyverein.com/api/basics#filtern
"""

import csv

import api

FIELDS = ["date", "amount", "receiver", "description"]


def get_bookings(year):
    return api.get_all(
        "booking",
        date__gt=f"{year - 1}-12-31",
        date__lt=f"{year + 1}-01-01",
        # Without the id, bookings of the same day could move between two pages
        ordering="date,id",
        query="{" + ",".join(FIELDS) + "}",
    )


if __name__ == "__main__":
    bookings = get_bookings(2026)
    with open("bookings.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, FIELDS)
        writer.writeheader()
        writer.writerows(bookings)
    print("Saved", len(bookings), "bookings to bookings.csv")
