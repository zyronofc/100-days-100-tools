# Day 5: Rate Analysis Builder

Builds a fair unit rate from material, labour and machinery, adds overhead and profit, and shows how far a contractor's quote is above or below it.

## Run it

```bash
python rate_analysis.py
python rate_analysis.py resources.csv items.csv 10 10
```

The last two values are overhead and profit percentages. Profit is applied after overhead.

## Sample result

```
Overhead 10%, profit 10%

Item                  Unit    Material   Labour  Machine  Fair rate   Quoted     Gap
M25 concrete          cum        4,725      922      240      7,124    8,450  +18.6%
Brick masonry 230mm   cum        5,289    1,540        0      8,263    7,950   -3.8%
```

## Input

List the resources needed for a batch of work, such as 10 cum of concrete, and put that batch size in `items.csv`. The tool converts everything to one unit.

The sample quantities and rates are illustrative, not from a schedule of rates. Costs such as transport, formwork, water and tax count only if you list them.
