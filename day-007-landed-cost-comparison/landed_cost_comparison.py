"""Compare quotations on landed cost instead of basic rate.

Usage: python landed_cost_comparison.py [quotes.csv QTY COST_OF_MONEY_PCT]
"""
import csv
import sys
from pathlib import Path

SAMPLE = Path(__file__).parent / "sample"


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def compare(quotes, qty, money_pct=12.0):
    """Rank quotes by effective cost per unit, cheapest first."""
    if qty <= 0:
        raise ValueError("Quantity must be more than zero")
    rows = []
    for q in quotes:
        basic = float(q["basic_rate"])
        material = basic * (1 - float(q["discount_pct"]) / 100) * qty
        taxable = material + float(q["freight_total"])
        gst = taxable * float(q["gst_pct"]) / 100
        credit = gst if q["gst_credit"].strip().lower() == "yes" else 0.0
        # value of holding on to the money until the invoice is due
        credit_benefit = (taxable + gst) * money_pct / 100 * float(q["credit_days"]) / 365
        effective = taxable + gst - credit - credit_benefit
        rows.append({"vendor": q["vendor"], "basic_rate": basic, "invoice_total": round(taxable + gst, 2),
                     "gst_credit": round(credit, 2), "credit_benefit": round(credit_benefit, 2),
                     "effective_rate": round(effective / qty, 2)})
    rows.sort(key=lambda r: r["effective_rate"])
    basic_order = sorted(r["basic_rate"] for r in rows)
    for n, r in enumerate(rows, 1):
        r["rank"], r["basic_rank"] = n, basic_order.index(r["basic_rate"]) + 1
    return rows


def main(args):
    if len(args) not in (0, 3):
        sys.exit(__doc__)
    path, qty, money = args or (SAMPLE / "quotes.csv", 25000, 12)
    qty, money = float(qty), float(money)
    rows = compare(read(path), qty, money)
    print(f"Quantity {qty:,.0f}, cost of money {money:g}% a year\n")
    print(f"{'Rank':<6}{'Vendor':<18}{'Basic':>8}{'By basic':>10}{'Invoice total':>15}{'Effective rate':>16}")
    for r in rows:
        print(f"{r['rank']:<6}{r['vendor']:<18}{r['basic_rate']:>8.2f}{r['basic_rank']:>10}"
              f"{r['invoice_total']:>15,.0f}{r['effective_rate']:>16.2f}")
    lowest = min(rows, key=lambda r: r["basic_rate"])
    saving = (lowest["effective_rate"] - rows[0]["effective_rate"]) * qty
    if saving > 0:
        print(f"\n{rows[0]['vendor']} costs Rs {saving:,.0f} less than the lowest basic rate from {lowest['vendor']}.")


if __name__ == "__main__":
    main(sys.argv[1:])
