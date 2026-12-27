from pathlib import Path
import json
from hashlib import sha256
from cards import cards

root = Path(__file__).resolve().parent
data = root / "data"
book = "handbook.json"
rules = "manifest.json"

def fixed(name):
    p = data / name
    if (name not in (book, rules)
            or data.resolve() != data
            or p.resolve() != p):
        raise ValueError("Unexpected path")
    return p

def digest(row):
    s = json.dumps(row, sort_keys=True)
    return sha256(s.encode("utf-8")).hexdigest()

def master():
    docs, policy = [], {}
    for key, title, text in cards:
        ref = key + "@1"
        row = dict(doc_id=key, revision=1,
                   heading=title, text=text,
                   source_file=book,
                   provenance=rules + "#" + ref)
        docs.append(row)
        policy[ref] = dict(status="approved",
                           active=True,
                           access="public",
                           sha256=digest(row))
    return docs, policy

def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Repeated JSON key")
    return obj

def read(name):
    p = fixed(name)
    if not p.is_file():
        raise ValueError("Missing " + name)
    with p.open("rb") as f:
        raw = f.read(32769)
    if not 0 < len(raw) <= 32768:
        raise ValueError("Check size of " + name)
    return json.loads(raw.decode("utf-8"),
                      object_pairs_hook=unique)

def load():
    from versioning import current
    return current()

if __name__ == "__main__":
    for d in load():
        print(d["doc_id"], d["revision"], d["text"])
