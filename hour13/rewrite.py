import json
from evidence import packet
from load_sources import root

aliases = {"field glasses": "binoculars"}

def compare(q):
    key = " ".join(q.lower().split())
    changed = aliases.get(key, q)
    return dict(original=q, rewritten=changed,
                before=packet(q), after=packet(changed))

if __name__ == "__main__":
    pair = compare("field glasses")
    path = root / "rewrite_log.json"
    path.write_text(json.dumps(pair, indent=2),
                    encoding="utf-8")
    print(pair["before"]["status"])
    for hit in pair["after"]["hits"]:
        print(hit["source_id"], hit["score"])
