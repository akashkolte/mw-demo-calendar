"""Count and add business days (Monday to Friday). Holidays are not handled."""

from datetime import date, timedelta

SATURDAY = 5  # date.weekday(): Monday is 0, Sunday is 6


def is_weekend(day: date) -> bool:
    """Return True for Saturday and Sunday."""
    return day.weekday() >= SATURDAY


def add_business_days(start: date, days: int) -> date:
    """Return the date that is `days` business days after `start` (days >= 0)."""
    if days < 0:
        raise ValueError("days must not be negative")
    current = start
    while days > 0:
        current += timedelta(days=1)
        if not is_weekend(current):
            days -= 1
    return current


def business_days_between(start: date, end: date) -> int:
    """Return the number of business days after `start`, up to and including `end`."""
    if end < start:
        raise ValueError("end must not be before start")
    count = 0
    current = start
    while current < end:
        current += timedelta(days=1)
        if not is_weekend(current):
            count += 1
    return count
