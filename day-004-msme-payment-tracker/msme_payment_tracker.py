"""Track payments to micro and small suppliers against the MSMED Act time limit.

Usage: python msme_payment_tracker.py [invoices.csv BANK_RATE_PCT AS_OF_DATE]
"""
import calendar
import csv
import sys
from datetime import date, timedelta
from pathlib import Path

SAMPLE = Path(__file__).parent / "sample"
MAX_DAYS = 45         # longest period a written agreement can allow
NO_AGREEMENT_DAYS = 15


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def add_months(d, n):
    y, m = divmod(d.month - 1 + n, 12)
    y, m = d.year + y, m + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def due_date(accepted, agreed_days):
    """agreed_days is None when there is no written agreement."""
    days = NO_AGREEMENT_DAYS if agreed_days is None else min(agreed_days, MAX_DAYS)
    return accepted + timedelta(days=days)


def interest(amount, due, end, bank_rate_pct):
    """Three times the bank rate, compounded monthly; part months are simple interest."""
    if end <= due:
        return 0.0
    monthly = 3 * bank_rate_pct / 100 / 12
    months = 0
    while add_months(due, months + 1) <= end:
        months += 1
    start = add_months(due, months)
    part = (end - start).days / (add_months(due, months + 1) - start).days
    return round(amount * ((1 + monthly) ** months * (1 + monthly * part) - 1), 2)


def track(invoices, bank_rate_pct, as_of):
    rows = []
    for i in invoices:
        accepted = date.fromisoformat(i["accepted_on"])
        agreed = int(i["agreed_days"]) if i["agreed_days"].strip() else None
        paid = date.fromisoformat(i["paid_on"]) if i["paid_on"].strip() else None
        due, end = due_date(accepted, agreed), paid or as_of
        late = max((end - due).days, 0)
        if paid:
            status = "Paid late" if late else "Paid on time"
        elif late:
            status = "OVERDUE"
        else:
            status = "Due within 7 days" if (due - as_of).days <= 7 else "Not due"
        if agreed is not None and agreed > MAX_DAYS:
            status += f" ({agreed}-day terms cut to {MAX_DAYS})"
        rows.append({"supplier": i["supplier"], "invoice": i["invoice_no"], "amount": float(i["amount"]),
                     "due": due, "days_late": late, "status": status,
                     "interest": interest(float(i["amount"]), due, end, bank_rate_pct)})
    return sorted(rows, key=lambda r: -r["days_late"])


def main(args):
    if len(args) not in (0, 3):
        sys.exit(__doc__)
    path, rate, as_of = args or (SAMPLE / "invoices.csv", "6.0", "2026-12-15")
    rows = track(read(path), float(rate), date.fromisoformat(as_of))
    print(f"As of {as_of}, bank rate {float(rate):g}%, interest at {3 * float(rate):g}% a year\n")
    print(f"{'Supplier':<20}{'Invoice':<9}{'Amount':>10}  {'Due':<12}{'Late':>5}{'Interest':>10}  Status")
    for r in rows:
        print(f"{r['supplier']:<20}{r['invoice']:<9}{r['amount']:>10,.0f}  {r['due'].isoformat():<12}"
              f"{r['days_late']:>5}{r['interest']:>10,.0f}  {r['status']}")
    print(f"\nEstimated interest: Rs {sum(r['interest'] for r in rows):,.0f}")


if __name__ == "__main__":
    main(sys.argv[1:])
