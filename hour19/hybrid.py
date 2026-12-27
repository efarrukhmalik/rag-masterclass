import csv
from math import fsum
from questions import cases
from vector_index import checked, sparse, root
from retrieve import search

def fuse(left, right, k=3):
    if type(k) != int or k < 1:
        raise ValueError("Check k")
    pool = {}
    for side, hits in [("lex", left), ("vec", right)]:
        for rank, hit in enumerate(hits, 1):
            key = hit["chunk_id"]
            if key not in pool:
                pool[key] = dict(hit, lex=None, vec=None)
            row = pool[key]
            if row[side] is not None:
                raise ValueError("Duplicate in list")
            row[side] = (rank, hit["score"])
    out = list(pool.values())
    for row in out:
        parts = [row["lex"], row["vec"]]
        row["score"] = fsum(1/(60+p[0])
                            for p in parts if p)
    out.sort(key=lambda r: (-r["score"], r["chunk_id"]))
    for n, row in enumerate(out[:k], 1):
        row["rank"] = n
    return out[:k]

def hybrid(q, rows, index, k=3):
    state, left = search(q, rows, k)
    other, right = sparse(q, rows, index, k)
    if state == "INVALID_QUERY":
        return state, []
    hits = fuse(left, right, k)
    return ("EVIDENCE_ONLY" if hits else "NOT_FOUND",
            hits)

if __name__ == "__main__":
    rows, idx = checked()
    path = root / "hybrid_report.csv"
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "status", "rank", "chunk",
                    "lex", "vec", "rrf"])
        for label, q in cases:
            status, hits = hybrid(q, rows, idx)
            if not hits:
                w.writerow([label, status] + [""]*5)
            for h in hits:
                w.writerow([label, status, h["rank"],
                            h["chunk_id"], h["lex"],
                            h["vec"], h["score"]])
