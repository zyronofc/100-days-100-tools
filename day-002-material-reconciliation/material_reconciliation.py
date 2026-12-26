"""Site material reconciliation: actual consumption against theoretical requirement.

Usage: python material_reconciliation.py [work_done.csv stock.csv]
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

SAMPLE = Path(__file__).parent / "sample"


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def reconcile(work, stock):
    """work: material needed per unit of each item. stock: movement of each material."""
    needed = defaultdict(float)
    for w in work:
        needed[w["material"]] += float(w["work_qty"]) * float(w["per_unit"])
    unknown = set(needed) - {s["material"] for s in stock}
    if unknown:
        raise ValueError(f"No stock record for: {', '.join(sorted(unknown))}")

    rows = []
    for s in stock:
        used = float(s["opening"]) + float(s["received"]) - float(s["closing"])
        if used < 0:
            raise ValueError(f"{s['material']}: closing stock is more than opening plus received")
        theory = needed[s["material"]]
        allowed = theory * (1 + float(s["wastage_pct"]) / 100)
        excess = max(used - allowed, 0)
        if excess > 1e-9:
            status = "EXCESS USE"
        elif used < theory - 1e-9:
            status = "CHECK: used less than theory"
        else:
            status = "OK"
        rows.append({
            "material": s["material"], "unit": s["unit"], "theoretical": round(theory, 3),
            "allowed": round(allowed, 3), "used": round(used, 3), "excess": round(excess, 3),
            "wastage_pct": round((used / theory - 1) * 100, 2) if theory else None,
            "recovery": round(excess * float(s["recovery_rate"]), 2), "status": status,
        })
    return rows


def main(args):
    if len(args) not in (0, 2):
        sys.exit(__doc__)
    rows = reconcile(*(read(p) for p in (args or [SAMPLE / "work_done.csv", SAMPLE / "stock.csv"])))
    print(f"{'Material':<12}{'Unit':<6}{'Theory':>10}{'Allowed':>10}{'Used':>10}{'Waste %':>9}{'Recovery Rs':>13}  Status")
    for r in rows:
        waste = "-" if r["wastage_pct"] is None else f"{r['wastage_pct']:.1f}"
        print(f"{r['material']:<12}{r['unit']:<6}{r['theoretical']:>10,.1f}{r['allowed']:>10,.1f}"
              f"{r['used']:>10,.1f}{waste:>9}{r['recovery']:>13,.0f}  {r['status']}")
    print(f"\nTotal recovery: Rs {sum(r['recovery'] for r in rows):,.0f}")


if __name__ == "__main__":
    main(sys.argv[1:])
