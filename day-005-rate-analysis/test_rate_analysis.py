import pytest

from rate_analysis import analyse

ITEMS = [dict(item="X", unit="cum", batch_qty=10, quoted_rate=145.2)]
RES = [dict(item="X", kind="material", resource="m", qty=5, rate=100),
       dict(item="X", kind="labour", resource="l", qty=1, rate=500)]


def test_unit_rate():
    r = analyse(RES, ITEMS, 10, 10)[0]
    assert (r["material"], r["labour"], r["machinery"]) == (50, 50, 0)
    assert r["fair_rate"] == 121 and r["gap_pct"] == 20


def test_no_margin():
    assert analyse(RES, ITEMS, 0, 0)[0]["fair_rate"] == 100


def test_bad_inputs():
    with pytest.raises(ValueError):
        analyse([], ITEMS)
    with pytest.raises(ValueError):
        analyse([dict(RES[0], item="Y")], ITEMS)
    with pytest.raises(ValueError):
        analyse([dict(RES[0], kind="fuel")], ITEMS)
