from load_sources import master, book, rules, digest
from load_sources import read, fixed, json

def edition():
    docs, policy = master()
    policy["MD-02@1"].update(active=False,
                             status="archived")
    row = dict(docs[1], revision=2,
               provenance="manifest.json#MD-02@2",
               text="The equipment desk closes at 5:00 "
                    "p.m. on Saturdays. Return loan items "
                    "by then.")
    docs.append(row)
    policy["MD-02@2"] = dict(active=True, access="public",
                             status="approved",
                             sha256=digest(row))
    return docs, policy

def select(docs, policy):
    out = {}
    for d in docs:
        key = d["doc_id"]
        ref = f"{key}@{d['revision']}"
        rule = policy[ref]
        if rule["active"] is not True:
            continue
        if key in out:
            raise ValueError("Conflicting active revisions")
        if (rule["status"] != "approved"
                or rule["access"] != "public"
                or rule["sha256"] != digest(d)):
            raise ValueError("Check source")
        out[key] = dict(d, **rule)
    if len(out) != 8:
        raise ValueError("Check active count")
    return [out[k] for k in sorted(out)]

def current():
    docs, policy = read(book), read(rules)
    if digest([docs, policy]) != digest(edition()):
        raise ValueError("Check edition")
    return select(docs, policy)

if __name__ == "__main__":
    old = [read(book), read(rules)]
    if digest(old) != digest(master()):
        raise ValueError("Need original edition")
    for name, obj in zip((book, rules), edition()):
        fixed(name).write_text(json.dumps(obj, indent=2),
                               encoding="utf-8")
    print(len(read(book)), len(current()))
