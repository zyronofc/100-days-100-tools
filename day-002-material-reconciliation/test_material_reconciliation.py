import pytest

from material_reconciliation import reconcile


def run(received, per_unit=5, waste=10):
    work = [dict(material="Cement", work_qty=20, per_unit=per_unit)]
    stock = [dict(material="Cement", unit="bag", opening=10, received=received, closing=10,
                  wastage_pct=waste, recovery_rate=400)]
    return reconcile(work, stock)[0]


def test_within_allowance():
    r = run(108)
    assert r["status"] == "OK" and r["recovery"] == 0 and r["wastage_pct"] == 8


def test_exactly_at_allowance():
    assert run(110)["status"] == "OK"


def test_excess_is_priced_beyond_allowance_only():
    r = run(120)
    assert r["excess"] == 10 and r["recovery"] == 4000


def test_low_use_is_flagged():
    assert run(90)["status"].startswith("CHECK")


def test_material_with_no_work():
    r = run(5, per_unit=0)
    assert r["wastage_pct"] is None and r["excess"] == 5


def test_bad_inputs():
    with pytest.raises(ValueError):
        run(-20)
    with pytest.raises(ValueError):
        reconcile([dict(material="Steel", work_qty=1, per_unit=1)], [])
