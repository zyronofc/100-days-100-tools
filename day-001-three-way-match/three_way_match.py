"""Three-way match: vendor invoices against purchase orders and goods receipts.

Usage: python three_way_match.py [po.csv grn.csv invoices.csv]
"""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

SAMPLE = Path(__file__).parent / "sample"


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def invoice_key(vendor, number):
    """INV-0045, inv 45 and INV/045 from one vendor are treated as the same invoice."""
    parts = re.findall(r"[A-Z]+|\d+", number.upper())
    return vendor.strip().upper(), tuple(p.lstrip("0") or "0" for p in parts)


def match(po_lines, receipts, invoices):
    """Check invoice lines in order. Returns one result per line with the payable amount."""
    po = {}
    for line in po_lines:
        key = (line["po_no"], line["item"])
        if key in po:
            raise ValueError(f"PO {key[0]} lists {key[1]} twice; combine the lines first")
        po[key] = line
    balance = defaultdict(float)  # accepted at site and not yet paid for
    for g in receipts:
        balance[g["po_no"], g["item"]] += float(g["received_qty"]) - float(g["rejected_qty"])

    seen, results = set(), []
    for inv in invoices:
        key = (inv["po_no"], inv["item"])
        qty, rate, gst = (float(inv[c]) for c in ("qty", "rate", "gst_pct"))
        claimed = qty * rate * (1 + gst / 100)
        line_id = (invoice_key(inv["vendor"], inv["invoice_no"]), key)
        issues, payable = [], 0.0

        if line_id in seen:
            issues.append("Duplicate invoice")
        elif key not in po:
            issues.append("Item not on PO")
        elif po[key]["vendor"].strip().upper() != inv["vendor"].strip().upper():
            issues.append("PO belongs to another vendor")
        else:
            order = po[key]
            po_rate, po_gst = float(order["rate"]), float(order["gst_pct"])
            if rate > po_rate:
                issues.append(f"Rate {rate:,.2f} above PO rate {po_rate:,.2f}")
            if gst != po_gst:
                issues.append(f"GST {gst:g}% but PO says {po_gst:g}%")
            available = max(balance[key], 0)
            if qty > available:
                issues.append(f"Billed {qty:g}, only {available:g} accepted and unpaid")
            pay_qty = min(qty, available)
            balance[key] -= pay_qty
            payable = pay_qty * min(rate, po_rate) * (1 + min(gst, po_gst) / 100)
        seen.add(line_id)
        results.append({
            "invoice_no": inv["invoice_no"], "vendor": inv["vendor"], "item": inv["item"],
            "claimed": round(claimed, 2), "payable": round(payable, 2),
            "hold": round(claimed - payable, 2), "issues": "; ".join(issues) or "OK",
        })
    return results


def main(args):
    if len(args) not in (0, 3):
        sys.exit(__doc__)
    paths = args or [SAMPLE / n for n in ("po.csv", "grn.csv", "invoices.csv")]
    rows = match(*(read(p) for p in paths))
    print(f"{'Invoice':<10}{'Item':<16}{'Claimed':>12}{'Payable':>12}{'Hold':>12}  Result")
    for r in rows:
        print(f"{r['invoice_no']:<10}{r['item']:<16}{r['claimed']:>12,.0f}"
              f"{r['payable']:>12,.0f}{r['hold']:>12,.0f}  {r['issues']}")
    total = {k: sum(r[k] for r in rows) for k in ("claimed", "payable", "hold")}
    print(f"\nClaimed Rs {total['claimed']:,.0f} | Pay Rs {total['payable']:,.0f} | Hold Rs {total['hold']:,.0f}")


if __name__ == "__main__":
    main(sys.argv[1:])
