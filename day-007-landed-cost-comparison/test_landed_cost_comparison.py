import pytest

from landed_cost_comparison import compare


def quote(vendor="A", basic=100, disc=0, freight=0, gst=18, credit="yes", days=0):
    return dict(vendor=vendor, basic_rate=basic, discount_pct=disc, freight_total=freight,
                gst_pct=gst, gst_credit=credit, credit_days=days)


def rate(**kw):
    return compare([quote(**kw)], 10, 10)[0]["effective_rate"]


def test_parts_of_the_cost():
    assert rate() == 100
    assert rate(credit="no") == 118
    assert rate(freight=50) == 105
    assert rate(disc=10) == 90
    assert rate(gst=0, days=365) == 90


def test_lowest_basic_rate_can_lose():
    rows = compare([quote("Cheap", 95, freight=100), quote("Better", 100)], 10)
    assert [r["vendor"] for r in rows] == ["Better", "Cheap"]
    assert rows[1]["basic_rank"] == 1


def test_zero_quantity():
    with pytest.raises(ValueError):
        compare([quote()], 0)
