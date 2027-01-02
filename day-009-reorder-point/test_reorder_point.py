import math

import pytest

from reorder_point import plan


def data(use, lead, on_hand, on_order=0):
    return ([dict(material="A", qty=q) for q in use], [dict(material="A", days=x) for x in lead],
            [dict(material="A", on_hand=on_hand, on_order=on_order)])


def test_steady_usage_needs_no_safety_stock():
    r = plan(*data([10, 10], [5, 5], 60))[0]
    assert (r["safety_stock"], r["reorder_level"], r["action"], r["days_left"]) == (0, 50, "OK", 6)


def test_formula():
    # usage sd 2, lead sd 1, mean use 10, mean lead 4: variance 4*4 + 100*1 = 116
    use, lead = [8, 10, 12], [3, 4, 5]
    r = plan(*data(use, lead, 0), service_pct=97.725)[0]
    assert r["safety_stock"] == math.ceil(2 * math.sqrt(116))


def test_stock_on_order_counts():
    assert plan(*data([10, 10], [5, 5], 50))[0]["action"] == "ORDER NOW"
    assert plan(*data([10, 10], [5, 5], 50, 20))[0]["action"] == "OK"


def test_bad_inputs():
    with pytest.raises(ValueError):
        plan(*data([10], [5, 5], 1))
    with pytest.raises(ValueError):
        plan(*data([10, 10], [5, 5], 1), service_pct=100)
