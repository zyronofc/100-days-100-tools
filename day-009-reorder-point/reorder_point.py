"""Reorder level and safety stock from daily usage and lead time history.

Usage: python reorder_point.py [usage.csv lead_times.csv stock.csv SERVICE_PCT]
"""
import csv
import math
import sys
from collections import defaultdict
from pathlib import Path
from statistics import NormalDist, mean, stdev

SAMPLE = Path(__file__).parent / "sample"


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def group(rows, value):
    out = defaultdict(list)
    for r in rows:
        out[r["material"]].append(float(r[value]))
    return out


def plan(usage, lead_times, stock, service_pct=95.0):
    """Safety stock covers the usual swings in both daily usage and lead time."""
    if not 50 <= service_pct < 100:
        raise ValueError("Service level must be from 50 to below 100")
    z = NormalDist().inv_cdf(service_pct / 100)
    use, lead = group(usage, "qty"), group(lead_times, "days")
    rows = []
    for s in stock:
        m = s["material"]
        if len(use[m]) < 2 or len(lead[m]) < 2:
            raise ValueError(f"{m} needs at least 2 usage and 2 lead time records")
        d, days = mean(use[m]), mean(lead[m])
        safety = z * math.sqrt(days * stdev(use[m]) ** 2 + d ** 2 * stdev(lead[m]) ** 2)
        level = d * days + safety
        available = float(s["on_hand"]) + float(s["on_order"])
        rows.append({"material": m, "daily_use": round(d, 2), "lead_days": round(days, 1),
                     "safety_stock": math.ceil(safety), "reorder_level": math.ceil(level),
                     "available": available, "action": "ORDER NOW" if available <= level else "OK",
                     "days_left": round(available / d, 1) if d else None})
    return rows


def main(args):
    if len(args) not in (0, 4):
        sys.exit(__doc__)
    paths = args[:3] or [SAMPLE / n for n in ("usage.csv", "lead_times.csv", "stock.csv")]
    service = float(args[3]) if args else 95.0
    print(f"Service level {service:g}%\n")
    print(f"{'Material':<12}{'Use/day':>8}{'Lead days':>11}{'Safety':>8}{'Reorder at':>12}{'Available':>11}{'Days left':>11}  Action")
    for r in plan(*(read(p) for p in paths), service):
        left = "-" if r["days_left"] is None else r["days_left"]
        print(f"{r['material']:<12}{r['daily_use']:>8.1f}{r['lead_days']:>11}{r['safety_stock']:>8,}"
              f"{r['reorder_level']:>12,}{r['available']:>11,.0f}{left:>11}  {r['action']}")


if __name__ == "__main__":
    main(sys.argv[1:])
