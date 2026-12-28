from datetime import date

import pytest

from msme_payment_tracker import add_months, due_date, interest, track

D = date(2026, 1, 1)


def test_due_dates():
    assert due_date(D, None) == date(2026, 1, 16)
    assert due_date(D, 30) == date(2026, 1, 31)
    assert due_date(D, 90) == due_date(D, 45) == date(2026, 2, 15)


def test_interest_compounds_monthly():
    # bank rate 4% -> 12% a year -> 1% a month
    assert interest(10000, D, date(2026, 3, 1), 4) == pytest.approx(201)


def test_part_month_is_simple():
    assert interest(10000, date(2026, 4, 1), date(2026, 4, 16), 4) == pytest.approx(50)


def test_no_interest_when_on_time():
    assert interest(10000, D, D, 4) == 0


def test_month_end():
    assert add_months(date(2026, 1, 31), 1) == date(2026, 2, 28)
    assert add_months(date(2026, 12, 5), 1) == date(2027, 1, 5)


def test_statuses():
    base = dict(supplier="S", invoice_no="1", accepted_on="2026-01-01", agreed_days="", amount="100", paid_on="")
    assert track([base], 6, date(2026, 2, 1))[0]["status"] == "OVERDUE"
    assert track([base], 6, date(2026, 1, 10))[0]["status"] == "Due within 7 days"
    assert track([dict(base, paid_on="2026-01-16")], 6, date(2026, 2, 1))[0]["status"] == "Paid on time"
