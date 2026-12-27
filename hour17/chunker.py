import json
from load_sources import load, root

def chunk_records(docs):
    out = []
    for d in docs:
        key = d["doc_id"]
        ref = f"{key}@{d['revision']}"
        out.append(dict(d, source_id=ref,
                        chunk_id=ref + "#01"))
    return out

def check(docs, rows):
    if len({x["chunk_id"] for x in rows}) != 8:
        raise ValueError("Check chunk IDs")
    for d, x in zip(docs, rows, strict=True):
        ref = d["doc_id"] + "@" + str(d["revision"])
        if (x["source_id"] != ref or
                x["chunk_id"] != ref + "#01" or
                any(x[k] != d[k] for k in d)):
            raise ValueError("Boundary " + ref)

if __name__ == "__main__":
    docs = load()
    rows = chunk_records(docs)
    check(docs, rows)
    p = root / "chunks.json"
    p.write_text(json.dumps(rows, indent=2),
                 encoding="utf-8")
    saved = json.loads(p.read_text(encoding="utf-8"))
    check(docs, saved)
    for x in saved:
        print(x["chunk_id"], x["text"])
