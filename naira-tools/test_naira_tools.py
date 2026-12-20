from decimal import Decimal

import pytest

from naira_tools import add_vat, format_naira, parse_naira, split_bill


def test_parse_handles_symbols_and_commas():
    assert parse_naira("₦1,234.5") == Decimal("1234.50")
    assert parse_naira("NGN 25,000") == Decimal("25000.00")


def test_format_groups_thousands():
    assert format_naira(Decimal("-1234567.5")) == "-NGN 1,234,567.50"


def test_add_vat():
    assert add_vat(Decimal("10000")) == Decimal("10750.00")


def test_split_bill_adds_up_exactly():
    shares = split_bill(Decimal("100"), 3)
    assert shares == [Decimal("33.34"), Decimal("33.33"), Decimal("33.33")]
    assert sum(shares) == Decimal("100.00")


def test_split_bill_needs_people():
    with pytest.raises(ValueError):
        split_bill(Decimal("100"), 0)
