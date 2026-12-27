from security_filter import public
import json
from math import sqrt
from load_sources import digest, root
from retrieve import terms, stop, load, chunk_records

path = root / "index.json"

def build(rows):
    bags = [terms(r["text"]) for r in rows]
    vocab = sorted(set().union(*bags))
    pos = {t: i for i, t in enumerate(vocab)}
    bits = {r["chunk_id"]: sorted(pos[t] for t in bag)
            for r, bag in zip(rows, bags, strict=True)}
    from load_sources import read, rules
    settings = ["binary-v1", "[a-z0-9]+", "lower",
                sorted(stop), "section-01", "no-model"]
    stamp = digest([rows, read(rules), settings])
    return dict(vocab=vocab, bits=bits, stamp=stamp)

def checked():
    rows = public(chunk_records(load()))
    saved = json.loads(path.read_text(encoding="utf-8"))
    if digest(saved) != digest(build(rows)):
        raise ValueError("Rebuild index")
    return rows, saved

def sparse(q, rows, index, k=3):
    if type(k) != int or k < 1:
        raise ValueError("Check k")
    if not isinstance(q, str) or not q.strip():
        return "INVALID_QUERY", []
    words = terms(q)
    query = {i for i, t in enumerate(index["vocab"])
             if t in words}
    hits = []
    for r in rows:
        active = set(index["bits"][r["chunk_id"]])
        common = len(query & active)
        if common:
            size = sqrt(len(query)*len(active))
            hits.append(dict(r, score=common/size))
    hits.sort(key=lambda h: (-h["score"],
                             h["source_id"]))
    for rank, hit in enumerate(hits[:k], 1):
        hit["rank"] = rank
    status = "EVIDENCE_ONLY" if hits else "NOT_FOUND"
    return status, hits[:k]

if __name__ == "__main__":
    from questions import cases
    idx = build(public(chunk_records(load())))
    path.write_text(json.dumps(idx, indent=2),
                    encoding="utf-8")
    rows, idx = checked()
    print("Vocabulary", len(idx["vocab"]))
    for label, q in cases:
        status, hits = sparse(q, rows, idx)
        print(label, status)
        for h in hits:
            print(h["source_id"], round(h["score"], 6))
