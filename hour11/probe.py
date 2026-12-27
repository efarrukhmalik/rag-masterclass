from retrieve import load, chunk_records, search

rows = chunk_records(load()[:4])
for q in ("Where is the bicycle rack?", "   "):
    print(search(q, rows, 2))
