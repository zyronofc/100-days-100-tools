# Day 3: Price Escalation Calculator

Works out the price adjustment on running bills when labour, cement, steel and fuel indices move after the base month. It shows which component caused the change, and gives a deduction when prices fall.

## Run it

```bash
python price_escalation.py
python price_escalation.py weights.csv indices.csv bills.csv 2025-04 15
```

The last two values are the base month and the fixed percentage that gets no adjustment.

## Sample result

```
Base month 2025-04, fixed part 15%

Bill   Month           Value     Labour     Cement      Steel       Fuel      Other   Adjustment      %
RA-1   2025-08     6,500,000     33,150     19,125    -31,571     11,050     13,631       45,384   0.70
RA-2   2025-12     9,200,000     82,110      9,023     33,514     31,280     38,586      194,513   2.11
RA-3   2026-04    11,800,000    180,540     69,438    128,957     26,747     82,484      488,166   4.14

Total adjustment: Rs 728,063
```

## Formula

Adjustment = bill value × (1 − fixed part) × Σ [weight × (current index − base index) ÷ base index]

Component weights apply to the adjustable part and must add up to 100. Contracts differ on the fixed part, the weights, the index series, and whether advances or materials supplied by the client are removed from the bill value first. Take all of these from your contract. The sample indices are made up.
