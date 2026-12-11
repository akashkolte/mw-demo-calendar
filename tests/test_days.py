from datetime import date

import pytest

from workcal import add_business_days, business_days_between, is_weekend

MONDAY = date(2026, 12, 7)
SUNDAY = date(2026, 12, 13)


def test_weekdays_are_not_weekend():
    for offset in range(5):
        assert not is_weekend(date(2026, 12, 7 + offset))


def test_sunday_is_weekend():
    assert is_weekend(SUNDAY)


def test_add_zero_days_returns_the_start():
    assert add_business_days(MONDAY, 0) == MONDAY


def test_add_days_inside_one_week():
    assert add_business_days(MONDAY, 3) == date(2026, 12, 10)


def test_negative_days_are_rejected():
    with pytest.raises(ValueError):
        add_business_days(MONDAY, -1)


def test_between_the_same_day_is_zero():
    assert business_days_between(MONDAY, MONDAY) == 0


def test_end_before_start_is_rejected():
    with pytest.raises(ValueError):
        business_days_between(SUNDAY, MONDAY)
