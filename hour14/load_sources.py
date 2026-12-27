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
    docs, policy = read(book), read(rules)
    _, expected = master()
    if (len(expected) != 8 or
            digest(policy) != digest(expected)):
        raise ValueError("Check manifest")
    if type(docs) != list or len(docs) != 8:
        raise ValueError("Need eight records")
    seen = set()
    for d in docs:
        if type(d) != dict or not d.get("text"):
            raise ValueError("Missing card text")
        ref = f"{d.get('doc_id')}@{d.get('revision')}"
        if ref in seen or ref not in policy:
            raise ValueError("Duplicate or bad ID")
        seen.add(ref)
        rule = policy[ref]
        if (rule["status"] != "approved"
                or not rule["active"]
                or rule["access"] != "public"
                or digest(d) != rule["sha256"]):
            raise ValueError("Check " + ref)
        d.update(rule)
    return sorted(docs, key=lambda d: d["doc_id"])

if __name__ == "__main__":
    for d in load():
        print(d["doc_id"], d["revision"], d["text"])
