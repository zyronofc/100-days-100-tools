"""Plan reinforcement cuts from stock bars with little waste.

Usage: python steel_cutting_optimiser.py [cuts.csv STOCK_MM CUT_LOSS_MM]
"""
import csv
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

SAMPLE = Path(__file__).parent / "sample"


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def longest_first(pieces, stock_mm, loss_mm):
    """Place the longest pieces first, each in the bar that leaves the least room."""
    bars = []  # [space left, [pieces]], where every piece also takes one cut
    for piece in sorted(pieces, reverse=True):
        need = piece + loss_mm
        fits = [b for b in bars if b[0] >= need]
        if fits:
            bar = min(fits, key=lambda b: b[0])
        else:
            bar = [stock_mm + loss_mm, []]  # the last piece needs no cut after it
            bars.append(bar)
        bar[0] -= need
        bar[1].append(piece)
    return [b[1] for b in bars]


def fullest_bar(left, stock_mm, loss_mm):
    """The combination of remaining pieces that fills one bar best."""
    room = stock_mm + loss_mm
    reach = {0: ()}  # space used -> pieces
    for piece, count in sorted(left.items(), reverse=True):
        for used, chosen in list(reach.items()):
            for n in range(1, count + 1):
                total = used + n * (piece + loss_mm)
                if total > room:
                    break
                reach.setdefault(total, chosen + (piece,) * n)
    return reach[max(reach)]


def fill_each_bar(pieces, stock_mm, loss_mm):
    """Cut the fullest possible bar, repeat it while pieces last, then find the next."""
    left, bars = Counter(pieces), []
    while left:
        pattern = fullest_bar(left, stock_mm, loss_mm)
        need = Counter(pattern)
        times = min(left[p] // n for p, n in need.items())
        bars += [list(pattern)] * times
        left = +Counter({p: c - times * need[p] for p, c in left.items()})
    return bars


def plan_cuts(pieces, stock_mm=12000, loss_mm=0):
    """Try both methods and keep the plan with fewer bars. loss_mm is lost at every cut."""
    for piece in pieces:
        if piece <= 0 or piece > stock_mm:
            raise ValueError(f"A {piece} mm piece cannot be cut from a {stock_mm} mm bar")
    return min((method(pieces, stock_mm, loss_mm) for method in (fill_each_bar, longest_first)), key=len)


def summarise(rows, stock_mm=12000, loss_mm=0):
    by_dia = defaultdict(list)
    for r in rows:
        by_dia[int(r["dia_mm"])] += [int(r["length_mm"])] * int(r["count"])
    result = {}
    for dia, pieces in sorted(by_dia.items()):
        bars = plan_cuts(pieces, stock_mm, loss_mm)
        used = sum(pieces)
        result[dia] = {"patterns": Counter(tuple(b) for b in bars), "bars": len(bars),
                       "minimum": math.ceil(used / stock_mm),
                       "waste_pct": round(100 * (1 - used / (len(bars) * stock_mm)), 2)}
    return result


def main(args):
    if len(args) not in (0, 3):
        sys.exit(__doc__)
    path, stock, loss = args or (SAMPLE / "cuts.csv", 12000, 5)
    stock, loss = int(stock), int(loss)
    print(f"Stock bar {stock:,} mm, {loss} mm lost per cut")
    for dia, r in summarise(read(path), stock, loss).items():
        print(f"\n{dia} mm: {r['bars']} bars, {r['waste_pct']}% waste (cannot be done in fewer than {r['minimum']})")
        for pattern, times in r["patterns"].most_common():
            cuts = " + ".join(f"{n} x {length}" for length, n in Counter(pattern).items())
            print(f"  {times:>3} x [{cuts}]  (offcut {stock - sum(pattern):,} mm)")


if __name__ == "__main__":
    main(sys.argv[1:])
