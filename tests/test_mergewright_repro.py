"""Reproduction tests for: is_weekend() returns False for Saturday.

`is_weekend()` uses `day.weekday() > SATURDAY` with SATURDAY = 5, but Saturday's
weekday() is exactly 5, so Saturdays are wrongly treated as business days.
"""

from datetime import date

from workcal import add_business_days, is_weekend

SATURDAY = date(2026, 12, 12)
SUNDAY = date(2026, 12, 13)
FRIDAY = date(2026, 12, 11)


def test_saturday_is_weekend():
    assert is_weekend(SATURDAY) is True


def test_weekend_covers_both_saturday_and_sunday():
    # Sunday already works; Saturday must be a weekend day too.
    assert [is_weekend(SATURDAY), is_weekend(SUNDAY)] == [True, True]


def test_add_one_business_day_from_friday_skips_saturday():
    assert add_business_days(FRIDAY, 1) == date(2026, 12, 14)
