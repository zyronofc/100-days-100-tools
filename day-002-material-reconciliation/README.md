# Day 2: Site Material Reconciliation

Compares the cement, steel and sand actually used on site with the quantity the completed work should have needed. Anything beyond the allowed wastage is priced for recovery.

It also flags use *below* the theoretical quantity, because that can mean thin concrete, missed receipts or a wrong stock count.

## Run it

```bash
python material_reconciliation.py
python material_reconciliation.py work_done.csv stock.csv
```

## Sample result

```
Material    Unit      Theory   Allowed      Used  Waste %  Recovery Rs  Status
Cement      bag      3,064.0   3,155.9   3,295.0      7.5       54,241  EXCESS USE
TMT steel   kg      39,900.0  41,496.0  40,800.0      2.3            0  OK
Sand        cum        233.8     257.2     211.0     -9.8            0  CHECK: used less than theory

Total recovery: Rs 54,241
```

## How it works

- Used = opening + received − closing
- Theoretical = work done × material per unit, added up across items
- Recovery = (used − theoretical with wastage) × recovery rate

The coefficients, wastage limits and rates in the sample are illustrative. Use the mix design and contract values for real work.
