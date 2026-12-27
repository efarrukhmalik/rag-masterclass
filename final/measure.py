import csv
from time import perf_counter_ns
from context import ranked, cases, root
from vector_index import checked
from evaluate import key, coverage

def compatible(saved, expected):
    keys = ("model", "version", "dimensions", "corpus")
    return (saved.get("status") == "MODEL"
            and expected.get("status") == "MODEL"
            and type(expected.get("dimensions")) is int
            and expected["dimensions"] > 0
            and all(expected.get(k) and
                    saved.get(k) == expected[k] for k in keys))

def compare():
    rows, idx = checked()
    print("Active", len(rows), "Stamp", idx["stamp"])
    path = root / "comparison.csv"
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["case", "mode", "status", "ids",
                    "scores", "hit1", "all1", "all2", "ns"])
        for mode in ("keyword", "sparse", "hybrid"):
            totals = [0, 0, 0]
            count = 0
            for (label, q), (ids, _) in zip(
                    cases, key, strict=True):
                start = perf_counter_ns()
                status, hits = ranked(q, 3, mode)
                elapsed = perf_counter_ns() - start
                got = [h["source_id"] for h in hits]
                scores = [str(h["score"]) for h in hits]
                want = ["MD-" + x for x in ids.split()]
                marks = coverage(want, got)
                if want:
                    count += 1
                    totals = [a+b for a, b in
                              zip(totals, marks)]
                w.writerow([label, mode, status,
                            " ".join(got), " ".join(scores),
                            *marks, elapsed])
            print(mode, totals, "of", count)

if __name__ == "__main__":
    compare()
