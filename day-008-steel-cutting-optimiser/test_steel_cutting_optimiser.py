from collections import Counter

import pytest

from steel_cutting_optimiser import plan_cuts, summarise


def test_pieces_share_bars():
    assert len(plan_cuts([6000, 6000, 4000, 4000, 4000])) == 2


def test_every_piece_is_cut_once_and_fits():
    pieces = [5736] * 24 + [3950] * 18 + [2100] * 20
    bars = plan_cuts(pieces, 12000, 5)
    assert Counter(p for b in bars for p in b) == Counter(pieces)
    assert all(sum(b) + 5 * (len(b) - 1) <= 12000 for b in bars)


def test_cut_loss_can_need_another_bar():
    assert len(plan_cuts([6000, 6000], loss_mm=0)) == 1
    assert len(plan_cuts([6000, 6000], loss_mm=5)) == 2


def test_mixed_lengths_reach_the_minimum():
    # 4200 + 3860 + 3860 fills a bar, which placing the longest first misses
    assert len(plan_cuts([4200] * 16 + [3860] * 40, 12000, 5)) == 19


def test_waste():
    r = summarise([dict(dia_mm="12", length_mm="9000", count="2")])[12]
    assert r["bars"] == 2 and r["waste_pct"] == 25


def test_piece_longer_than_stock():
    with pytest.raises(ValueError):
        plan_cuts([12500])
