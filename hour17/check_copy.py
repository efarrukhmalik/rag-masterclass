from load_sources import load, data, json
from load_sources import book

d = load()
copy = json.loads((data / book).read_text(
    encoding="utf-8"))
copy[1] = copy[0]
refs = [(r["doc_id"], r["revision"]) for r in copy]
print(len(copy), len(set(refs)))
