import pytest

from bar_bending_schedule import cutting_length, schedule, unit_weight


@pytest.mark.parametrize("dia", [8, 10, 12, 16, 20, 25, 32])
def test_unit_weight_matches_site_rule(dia):
    assert unit_weight(dia) == pytest.approx(dia * dia / 162, rel=0.005)


def test_straight_bar():
    assert cutting_length(12, [6000]) == 6000


def test_bends_and_hooks():
    assert cutting_length(8, [200, 400, 200, 400], [90, 90, 90, 135, 135], 160) == 1360 - 96


def test_schedule_totals():
    bar = dict(mark="1", description="x", dia_mm="10", members="2", bars_per_member="5",
               segments_mm="1000", bends_deg="", hook_mm="")
    rows, by_dia = schedule([bar, bar])
    assert rows[0]["count"] == 10
    assert by_dia[10] == pytest.approx(20 * unit_weight(10), abs=0.01)


def test_impossible_shape():
    with pytest.raises(ValueError):
        cutting_length(32, [50], [90])
