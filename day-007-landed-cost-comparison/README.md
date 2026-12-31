# Day 7: Landed Cost Comparison

The lowest basic rate is not always the lowest cost. This tool ranks quotations after discount, freight, GST credit and payment terms, and shows where the order changes.

## Run it

```bash
python landed_cost_comparison.py
python landed_cost_comparison.py quotes.csv 25000 12
```

The last two values are the order quantity and your yearly cost of money in percent.

## Sample result

```
Quantity 25,000, cost of money 12% a year

Rank  Vendor               Basic  By basic  Invoice total  Effective rate
1     Orion Metals         58.90         3      1,702,799           56.71
2     Unity Rolling        59.20         4      1,720,204           57.97
3     Beta Steel           56.80         1      1,748,760           59.28
4     Sahyadri Traders     57.50         2      1,717,490           68.02

Orion Metals costs Rs 64,250 less than the lowest basic rate from Beta Steel.
```

## How it works

Effective cost = material after discount + freight + GST − GST credit − value of the credit period

GST is applied to freight as well, which assumes the vendor bills freight on the same invoice. Mark `gst_credit` as `no` when the credit cannot be claimed.
