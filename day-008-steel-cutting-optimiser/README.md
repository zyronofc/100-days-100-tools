# Day 8: Steel Cutting Optimiser

Turns a list of cutting lengths into a cutting plan for 12 m bars, so offcuts are smaller and fewer bars are ordered. It works well after the [bar bending schedule](../day-006-bar-bending-schedule/) from Day 6.

## Run it

```bash
python steel_cutting_optimiser.py
python steel_cutting_optimiser.py cuts.csv 12000 5
```

The last two values are the stock length and the length lost at each cut, in millimetres.

## Sample result

```
Stock bar 12,000 mm, 5 mm lost per cut

16 mm: 22 bars, 5.01% waste (cannot be done in fewer than 21)
   12 x [2 x 5736]  (offcut 528 mm)
    6 x [3 x 3950]  (offcut 150 mm)
    4 x [5 x 2100]  (offcut 1,500 mm)

20 mm: 19 bars, 2.81% waste (cannot be done in fewer than 19)
   16 x [1 x 4200 + 2 x 3860]  (offcut 80 mm)
    2 x [3 x 3860]  (offcut 420 mm)
    1 x [2 x 3860]  (offcut 4,280 mm)
```

## How it works

The tool tries two methods and keeps the plan with fewer bars. One fills each bar as completely as it can before moving on. The other places the longest pieces first. This is quick and usually close to the best plan, but it does not promise the best one. The minimum shown is total length divided by stock length, which may not be reachable. Different diameters are never mixed.
