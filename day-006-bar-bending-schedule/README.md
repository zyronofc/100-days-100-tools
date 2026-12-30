# Day 6: Bar Bending Schedule

Turns bar shapes into cutting lengths, counts and steel weight, with a total for each diameter that can go straight into a steel order.

## Run it

```bash
python bar_bending_schedule.py
python bar_bending_schedule.py bars.csv
```

## Sample result

```
Mark  Description            Dia   Nos  Cut mm  Weight kg
B1    Beam bottom bar         16    24   5,736      217.3
B2    Beam top bar            12    16   5,652       80.3
B3    Beam stirrup             8   280   1,224      135.2
C1    Column main bar         20    96   3,860      913.9
C2    Column tie               8   288   1,344      152.7

By diameter: 8 mm = 288.0 kg, 12 mm = 80.3 kg, 16 mm = 217.3 kg, 20 mm = 913.9 kg
Total steel: 1,499.4 kg
```

## How it works

- Cutting length = outside segment lengths + total hook length − bend deductions
- Bend deduction = 1d for 45°, 2d for 90° and 3d for 135°, where d is the bar diameter
- Weight uses a steel density of 7,850 kg/m³, which matches the d²/162 site rule within 0.5%

Write segments and bends with plus signs, such as `300+5200+300` and `90+90`. `hook_mm` is the total for both ends. Laps and wastage are not added. Bend deductions are a common site convention, so follow the drawing or your bending code where it differs.
