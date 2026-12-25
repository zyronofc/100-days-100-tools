import pytest

from three_way_match import invoice_key, match

PO = [dict(po_no="P1", vendor="V", item="A", qty="10", rate="100", gst_pct="18")]


def grn(received, rejected=0):
    return [dict(po_no="P1", item="A", received_qty=received, rejected_qty=rejected)]


def inv(qty, rate=100, gst=18, number="INV-1", item="A", vendor="V"):
    return dict(invoice_no=number, vendor=vendor, po_no="P1", item=item, qty=qty, rate=rate, gst_pct=gst)


def test_clean_invoice_is_paid_in_full():
    r = match(PO, grn(10), [inv(10)])[0]
    assert r["issues"] == "OK" and r["payable"] == 1180 and r["hold"] == 0


def test_rejected_quantity_is_not_paid():
    assert match(PO, grn(10, 2), [inv(10)])[0]["payable"] == 944


def test_higher_rate_is_cut_to_po_rate():
    r = match(PO, grn(10), [inv(10, rate=110)])[0]
    assert r["payable"] == 1180 and "above PO rate" in r["issues"]


def test_wrong_gst_is_held():
    r = match(PO, grn(10), [inv(10, gst=28)])[0]
    assert r["payable"] == 1180 and r["hold"] == 100


def test_reformatted_number_is_a_duplicate():
    rows = match(PO, grn(20), [inv(5, number="INV-007"), inv(5, number="inv/7")])
    assert rows[1]["issues"] == "Duplicate invoice" and rows[1]["payable"] == 0


def test_second_invoice_only_gets_the_balance():
    rows = match(PO, grn(10), [inv(6), inv(6, number="INV-2")])
    assert [r["payable"] for r in rows] == [708, 472]


def test_item_or_vendor_not_on_po():
    rows = match(PO, grn(10), [inv(1, item="B"), inv(1, vendor="W")])
    assert [r["payable"] for r in rows] == [0, 0]


def test_different_numbers_stay_different():
    assert invoice_key("V", "A1-23") != invoice_key("V", "A12-3")


def test_repeated_po_line_is_an_error():
    with pytest.raises(ValueError):
        match(PO * 2, [], [])
