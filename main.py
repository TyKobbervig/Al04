"""
AL04 - Search Contracts and Correctness
Linear and binary search implementations for help desk tickets.
"""

from ticket_data import TICKETS
from search_support import (
    id_key,
    category_key,
    compare_values,
)


def linear_search(records, target, key=id_key):
    """
    Scan records in input order and return (position, trace).

    Trace entries:
    (position, selected_value)
    """
    if len(records) == 0:
        return (None, [])

    trace = []

    for position, record in enumerate(records):
        selected_value = key(record)
        trace.append((position, selected_value))

        if compare_values(selected_value, target) == 0:
            return (position, trace)

    return (None, trace)


def binary_search(records, target, key=id_key):
    """
    Search an already sorted list and return (position, trace).

    Trace entries:
    (low, high, middle, selected_value)
    """
    if len(records) == 0:
        return (None, [])

    low = 0
    high = len(records) - 1
    trace = []

    while low <= high:
        middle = (low + high) // 2
        selected_value = key(records[middle])

        trace.append(
            (low, high, middle, selected_value)
        )

        comparison = compare_values(
            selected_value,
            target
        )

        if comparison == 0:
            return (middle, trace)

        if comparison < 0:
            low = middle + 1
        else:
            high = middle - 1

    return (None, trace)


def show_ticket(record):
    """Simple ticket display."""

    print(f"ID: {record['id']}")
    print(f"Title: {record['title']}")
    print(f"Category: {record['category']}")
    print(f"Priority: {record['priority']}")
    print(f"Days Open: {record['days_open']}")
    print(f"Status: {record['status']}")


def main():

    print("\n=== LINEAR SEARCH T403 ===")
    position, trace = linear_search(
        TICKETS,
        "T403"
    )

    if position is not None:
        show_ticket(TICKETS[position])

    print("Trace:", trace)

    print("\n=== LINEAR SEARCH T499 ===")
    position, trace = linear_search(
        TICKETS,
        "T499"
    )

    if position is None:
        print("Ticket not found.")

    print("Trace:", trace)

    print("\n=== BINARY SEARCH T403 ===")

    id_sorted = sorted(
        TICKETS,
        key=id_key
    )

    position, trace = binary_search(
        id_sorted,
        "T403"
    )

    if position is not None:
        show_ticket(id_sorted[position])

    print("Trace:", trace)

    print("\n=== INVALID BINARY SEARCH ON UNSORTED LIST ===")

    position, trace = binary_search(
        TICKETS,
        "T401"
    )

    print("Position:", position)
    print("Trace:", trace)

    print(
        "Reason: Binary search requires the list "
        "to already be sorted by ID."
    )

    print("\n=== CATEGORY SEARCH (account) ===")

    category_sorted = sorted(
        TICKETS,
        key=category_key
    )

    position, trace = binary_search(
        category_sorted,
        "account",
        key=category_key
    )

    if position is not None:
        show_ticket(category_sorted[position])

    print("Trace:", trace)


if __name__ == "__main__":
    main()