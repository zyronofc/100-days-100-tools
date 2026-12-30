"""Bar bending schedule: cutting length and weight of reinforcement.

Usage: python bar_bending_schedule.py [bars.csv]
"""
import csv
import math
import sys
from collections import defaultdict
from pathlib import Path

SAMPLE = Path(__file__).parent / "sample"
STEEL_DENSITY = 7850  # kg per cubic metre
BEND_DEDUCTION = {45: 1, 90: 2, 135: 3}  # multiples of bar diameter


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def unit_weight(dia_mm):
    """kg per metre, close to the d*d/162 site rule."""
    return math.pi / 4 * (dia_mm / 1000) ** 2 * STEEL_DENSITY


def cutting_length(dia_mm, segments_mm, bends=(), hook_mm=0):
    """Outside segment lengths plus total hook length, less the bend deductions."""
    deduction = sum(BEND_DEDUCTION[b] * dia_mm for b in bends)
    length = sum(segments_mm) + hook_mm - deduction
    if length <= 0:
        raise ValueError("Cutting length is not positive")
    return length


def numbers(text):
    return [int(x) for x in text.split("+") if x.strip()]


def schedule(bars):
    rows, by_dia = [], defaultdict(float)
    for b in bars:
        dia, count = int(b["dia_mm"]), int(b["members"]) * int(b["bars_per_member"])
        length = cutting_length(dia, numbers(b["segments_mm"]), numbers(b["bends_deg"]), float(b["hook_mm"] or 0))
        weight = length / 1000 * count * unit_weight(dia)
        by_dia[dia] += weight
        rows.append({"mark": b["mark"], "description": b["description"], "dia": dia,
                     "count": count, "cut_mm": length, "weight_kg": round(weight, 2)})
    return rows, {d: round(w, 2) for d, w in sorted(by_dia.items())}


def main(args):
    if len(args) > 1:
        sys.exit(__doc__)
    rows, by_dia = schedule(read(args[0] if args else SAMPLE / "bars.csv"))
    print(f"{'Mark':<6}{'Description':<22}{'Dia':>4}{'Nos':>6}{'Cut mm':>8}{'Weight kg':>11}")
    for r in rows:
        print(f"{r['mark']:<6}{r['description']:<22}{r['dia']:>4}{r['count']:>6}{r['cut_mm']:>8,.0f}{r['weight_kg']:>11,.1f}")
    print("\nBy diameter: " + ", ".join(f"{d} mm = {w:,.1f} kg" for d, w in by_dia.items()))
    print(f"Total steel: {sum(by_dia.values()):,.1f} kg")


if __name__ == "__main__":
    main(sys.argv[1:])
