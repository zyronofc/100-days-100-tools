"""Price adjustment on running bills from movement in cost indices.

Usage: python price_escalation.py [weights.csv indices.csv bills.csv BASE_MONTH FIXED_PCT]
"""
import csv
import sys
from pathlib import Path

SAMPLE = Path(__file__).parent / "sample"


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def escalate(weights, indices, bills, base_month, fixed_pct=15.0):
    """Adjustment = value x (1 - fixed) x sum(weight x (current - base) / base)."""
    share = {w["component"]: float(w["weight_pct"]) for w in weights}
    if abs(sum(share.values()) - 100) > 0.01:
        raise ValueError(f"Weights add up to {sum(share.values()):g}, not 100")
    if not 0 <= fixed_pct < 100:
        raise ValueError("Fixed part must be between 0 and 100")
    table = {row["month"]: row for row in indices}
    for month in [base_month] + [b["month"] for b in bills]:
        if month not in table:
            raise ValueError(f"No indices for {month}")

    base, rows = table[base_month], []
    for b in bills:
        now, value = table[b["month"]], float(b["value"])
        parts = {c: value * (1 - fixed_pct / 100) * pct / 100
                 * (float(now[c]) - float(base[c])) / float(base[c]) for c, pct in share.items()}
        total = sum(parts.values())
        rows.append({"bill": b["bill"], "month": b["month"], "value": value, "parts": parts,
                     "adjustment": round(total, 2), "pct": round(total / value * 100, 2) if value else 0.0})
    return rows


def main(args):
    if len(args) not in (0, 5):
        sys.exit(__doc__)
    paths = args[:3] or [SAMPLE / n for n in ("weights.csv", "indices.csv", "bills.csv")]
    base, fixed = (args[3], float(args[4])) if args else ("2025-04", 15.0)
    rows = escalate(*(read(p) for p in paths), base, fixed)
    names = list(rows[0]["parts"]) if rows else []
    print(f"Base month {base}, fixed part {fixed:g}%\n")
    print(f"{'Bill':<7}{'Month':<9}{'Value':>12}" + "".join(f"{n:>11}" for n in names) + f"{'Adjustment':>13}{'%':>7}")
    for r in rows:
        print(f"{r['bill']:<7}{r['month']:<9}{r['value']:>12,.0f}"
              + "".join(f"{v:>11,.0f}" for v in r["parts"].values())
              + f"{r['adjustment']:>13,.0f}{r['pct']:>7.2f}")
    print(f"\nTotal adjustment: Rs {sum(r['adjustment'] for r in rows):,.0f}")


if __name__ == "__main__":
    main(sys.argv[1:])
