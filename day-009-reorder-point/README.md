# Day 9: Reorder Point Planner

Says when to reorder each material, using how much the site really uses per day and how long vendors really take to deliver. Materials with uneven usage or unreliable vendors get more safety stock.

## Run it

```bash
python reorder_point.py
python reorder_point.py usage.csv lead_times.csv stock.csv 95
```

The last value is the service level: the chance of not running out while waiting for a delivery.

## Sample result

```
Service level 95%

Material     Use/day  Lead days  Safety  Reorder at  Available  Days left  Action
Cement         112.5        5.0     235         798        720        6.4  ORDER NOW
20mm agg        32.7        2.6      50         135        190        5.8  OK
Diesel         220.0        1.2     169         433        600        2.7  OK
```

## Formula

- Reorder level = average daily use × average lead time + safety stock
- Safety stock = z × √(lead time × usage variance + daily use² × lead time variance)

z comes from the service level, such as 1.64 for 95%. The formula assumes usage and lead time vary independently in a roughly normal pattern, and a short history gives a rough answer. Usage and lead time must both count the same kind of day, either calendar or working.
