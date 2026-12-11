"""Reproduction tests for: is_weekend() returns False for Saturday."""

from datetime import date

from workcal import add_business_days, is_weekend

SATURDAY = date(2026, 12, 12)
FRIDAY = date(2026, 12, 11)
MONDAY = date(2026, 12, 14)


def test_saturday_is_weekend():
    assert is_weekend(SATURDAY) is True


def test_add_business_days_skips_saturday():
    assert add_business_days(FRIDAY, 1) == MONDAY
