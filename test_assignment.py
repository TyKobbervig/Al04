from copy import deepcopy

from ticket_data import TICKETS
from search_support import id_key
from search_support import category_key

from main import linear_search
from main import binary_search


def test_linear_found():
    position, trace = linear_search(
        TICKETS,
        "T403"
    )

    assert position == 0
    assert len(trace) > 0


def test_linear_missing():
    position, trace = linear_search(
        TICKETS,
        "T499"
    )

    assert position is None


def test_empty_list():
    assert linear_search([], "T403") == (None, [])
    assert binary_search([], "T403") == (None, [])


def test_singleton_found():
    data = [TICKETS[0]]

    position, trace = linear_search(
        data,
        "T403"
    )

    assert position == 0


def test_first_id():
    records = sorted(
        TICKETS,
        key=id_key
    )

    position, trace = binary_search(
        records,
        "T401"
    )

    assert position is not None


def test_last_id():
    records = sorted(
        TICKETS,
        key=id_key
    )

    position, trace = binary_search(
        records,
        "T406"
    )

    assert position is not None


def test_missing_below_range():
    records = sorted(
        TICKETS,
        key=id_key
    )

    position, trace = binary_search(
        records,
        "T400"
    )

    assert position is None


def test_missing_between_values():
    records = sorted(
        TICKETS,
        key=id_key
    )

    position, trace = binary_search(
        records,
        "T403A"
    )

    assert position is None


def test_missing_above_range():
    records = sorted(
        TICKETS,
        key=id_key
    )

    position, trace = binary_search(
        records,
        "T499"
    )

    assert position is None


def test_duplicate_category():
    category_records = sorted(
        TICKETS,
        key=category_key
    )

    position, trace = binary_search(
        category_records,
        "account",
        key=category_key
    )

    assert position is not None


def test_records_unchanged():
    original = deepcopy(TICKETS)

    linear_search(TICKETS, "T403")
    binary_search(
        sorted(TICKETS, key=id_key),
        "T403"
    )

    assert TICKETS == original