"""Build unit rates from material, labour and machinery, and compare them with quotes.

Usage: python rate_analysis.py [resources.csv items.csv OVERHEAD_PCT PROFIT_PCT]
"""
import csv
import sys
from pathlib import Path

SAMPLE = Path(__file__).parent / "sample"
KINDS = ("material", "labour", "machinery")


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def analyse(resources, items, overhead_pct=10.0, profit_pct=10.0):
    """Resources are listed for a batch of work; the item's batch_qty converts them to a unit rate."""
    results = []
    known = {i["item"] for i in items}
    for r in resources:
        if r["item"] not in known:
            raise ValueError(f"Resource {r['resource']} belongs to unknown item {r['item']}")
        if r["kind"] not in KINDS:
            raise ValueError(f"Unknown kind: {r['kind']}")
    for i in items:
        batch, quoted = float(i["batch_qty"]), float(i["quoted_rate"])
        cost = dict.fromkeys(KINDS, 0.0)
        for r in resources:
            if r["item"] == i["item"]:
                cost[r["kind"]] += float(r["qty"]) * float(r["rate"]) / batch
        direct = sum(cost.values())
        if not direct:
            raise ValueError(f"No resources listed for {i['item']}")
        fair = direct * (1 + overhead_pct / 100) * (1 + profit_pct / 100)
        results.append({"item": i["item"], "unit": i["unit"], **{k: round(v, 2) for k, v in cost.items()},
                        "direct": round(direct, 2), "fair_rate": round(fair, 2), "quoted": quoted,
                        "gap_pct": round((quoted / fair - 1) * 100, 1)})
    return results


def main(args):
    if len(args) not in (0, 4):
        sys.exit(__doc__)
    paths = args[:2] or [SAMPLE / "resources.csv", SAMPLE / "items.csv"]
    overhead, profit = (float(a) for a in args[2:]) if args else (10.0, 10.0)
    print(f"Overhead {overhead:g}%, profit {profit:g}%\n")
    print(f"{'Item':<22}{'Unit':<6}{'Material':>10}{'Labour':>9}{'Machine':>9}{'Fair rate':>11}{'Quoted':>9}{'Gap':>8}")
    for r in analyse(*(read(p) for p in paths), overhead, profit):
        print(f"{r['item']:<22}{r['unit']:<6}{r['material']:>10,.0f}{r['labour']:>9,.0f}{r['machinery']:>9,.0f}"
              f"{r['fair_rate']:>11,.0f}{r['quoted']:>9,.0f}{r['gap_pct']:>+7.1f}%")


if __name__ == "__main__":
    main(sys.argv[1:])
