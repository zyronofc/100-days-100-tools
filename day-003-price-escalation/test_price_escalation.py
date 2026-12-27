import pytest

from price_escalation import escalate

W = [dict(component="L", weight_pct=40), dict(component="M", weight_pct=60)]
I = [dict(month="m0", L=100, M=200), dict(month="m1", L=110, M=200), dict(month="m2", L=100, M=180)]


def bill(month):
    return [dict(bill="1", month=month, value=1000)]


def test_rise():
    assert escalate(W, I, bill("m1"), "m0", 15)[0]["adjustment"] == pytest.approx(34)


def test_fall_gives_a_deduction():
    assert escalate(W, I, bill("m2"), "m0", 0)[0]["adjustment"] == pytest.approx(-60)


def test_base_month_has_no_change():
    assert escalate(W, I, bill("m0"), "m0")[0]["adjustment"] == 0


def test_bad_inputs():
    with pytest.raises(ValueError):
        escalate(W[:1], I, bill("m1"), "m0")
    with pytest.raises(ValueError):
        escalate(W, I, bill("m9"), "m0")
