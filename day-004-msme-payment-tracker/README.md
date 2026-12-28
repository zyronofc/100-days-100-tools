# Day 4: MSME Payment Tracker

Lists invoices from micro and small suppliers by how late they are, and estimates the interest due under India's MSMED Act, 2006.

## Run it

```bash
python msme_payment_tracker.py
python msme_payment_tracker.py invoices.csv BANK_RATE 2026-12-15
```

Enter the current RBI bank rate yourself, because it changes. The 6% in the sample is only an example.

## Sample result

```
As of 2026-12-15, bank rate 6%, interest at 18% a year

Supplier            Invoice      Amount  Due          Late  Interest  Status
Sri Fabricators     SF-88       640,000  2026-10-04     72    22,853  OVERDUE (60-day terms cut to 45)
Kaveri Formwork     KF-41       275,000  2026-10-10     49     6,637  Paid late
Nandi Hardware      NH-310       85,000  2026-11-20     25     1,062  OVERDUE
Metro Electricals   ME-77       148,000  2026-12-19      0         0  Due within 7 days
Deccan Paints       DP-12        92,000  2027-01-15      0         0  Not due
Lakshmi Tools       LT-205       56,000  2026-11-14      0         0  Paid on time

Estimated interest: Rs 30,553
```

## Rules used

- With a written agreement, payment is due on the agreed date, up to 45 days from acceptance. Longer terms are cut to 45 days. Some advisers read the Act more strictly and apply the 15-day limit when terms exceed 45 days, so check which view your auditor takes.
- Without one, it is due within 15 days of acceptance.
- `accepted_on` is the acceptance date. If the buyer raises no written objection within 15 days of delivery, the delivery date counts as acceptance.
- Interest is three times the bank rate, compounded monthly. For a part month, this tool uses simple interest by days, and one bank rate for the whole period.

This is a planning estimate, not legal advice. Confirm that the supplier is registered and covered, and check the current law before paying or claiming interest.
