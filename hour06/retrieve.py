import re
import csv
from chunker import load, chunk_records, root

stop = set((
    "a an the is are be by to of in on at for "
    "and or then when where what does do how "
    "can should must you your it as before "
    "after least most"
).split())

def terms(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return set(words) - stop

def search(question, rows, k=3):
    if type(k) != int or k < 1:
        raise ValueError("Use a positive integer")
    if (not isinstance(question, str)
            or not question.strip()):
        return "INVALID_QUERY", []
    wanted = terms(question)
    hits = []
    for row in rows:
        score = len(wanted & terms(row["text"]))
        if score > 0:
            hits.append(dict(row, score=score))
    hits.sort(key=lambda h: (-h["score"],
                             h["source_id"]))
    for n, h in enumerate(hits[:k], 1):
        h["rank"] = n
    if hits:
        return "EVIDENCE_ONLY", hits[:k]
    return "NOT_FOUND", []

def report(name, cases, rows, k):
    keys = ["rank", "source_id", "score",
            "chunk_id", "text"]
    path = root / name
    with path.open("w", newline="",
                   encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "question", "status"] + keys)
        for label, q in cases:
            status, hits = search(q, rows, k)
            for h in hits or [{}]:
                cells = [h.get(t, "") for t in keys]
                w.writerow([label, q, status] + cells)
                print(label, status, *cells[:3])
