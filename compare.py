"""Compare saved corpus scores within each direction and test."""
import csv
from pathlib import Path
from decimal import Decimal

with Path(__file__).with_name("metrics.csv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 14
for test, size, count, base in [
    ("general", "510", 3, "Pretrained NLLB"),
    ("maternal", "229", 4, "Marian bilingual"),
]:
    for direction in ("eng-lug", "lug-eng"):
        group = [r for r in rows if (r["test"], r["direction"]) == (test, direction)]
        assert len(group) == len({r["model"] for r in group}) == count
        assert all(r["pairs"] == size for r in group)
        ref = next(r for r in group if r["model"] == base)
        print(test, direction, "relative to", base)
        for row in group:
            if row is ref:
                continue
            changes = [Decimal(row[k]) - Decimal(ref[k]) for k in ("bleu", "chrf_pp")]
            print(f"  {row['model']}: BLEU {changes[0]:+.2f}, chrF++ {changes[1]:+.2f}")
