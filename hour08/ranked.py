from random import Random
from retrieve import load, chunk_records
from retrieve import search, report
from questions import cases

rows = chunk_records(load())
mixed = rows.copy()
Random(7).shuffle(mixed)
for label, q in cases:
    if search(q, rows) != search(q, mixed):
        raise ValueError("Unstable " + label)

report("ranked_results.csv", cases, rows, 3)
for k in (1, 2, 3):
    status, hits = search(cases[9][1], rows, k)
    print(k, [h["source_id"] for h in hits])
