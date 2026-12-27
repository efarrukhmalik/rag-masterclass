import json
import re
from http.client import HTTPConnection, HTTPException
from similarity import norm, cosine
from vector_index import checked, sparse, root, digest

def local(route, payload=None):
    if route not in ("/api/tags", "/api/embed", "/api/chat"):
        raise ValueError("Unknown route")
    conn = HTTPConnection("127.0.0.1", 11434,
                          timeout=30)
    try:
        if payload is None:
            conn.request("GET", route)
        else:
            body = json.dumps(payload).encode()
            headers = {"Content-Type": "application/json"}
            conn.request("POST", route, body, headers)
        r = conn.getresponse()
        if r.status != 200:
            raise ValueError(f"Local HTTP {r.status}")
        data = r.read(2000001)
        if len(data) > 2000000:
            raise ValueError("Response too large")
        return json.loads(data)
    finally:
        conn.close()

def embed(name, pin, texts, send):
    if (not re.fullmatch(r"[\w./-]+:[\w.-]+", name)
            or "cloud" in name.lower()
            or not re.fullmatch("[a-f0-9]{64}", pin)):
        raise ValueError("Check local model and digest")
    if not texts or any(not t.strip() for t in texts):
        raise ValueError("Empty input")
    def match():
        items = send("/api/tags")["models"]
        found = [m for m in items if m["name"] == name]
        if (len(found) != 1 or found[0]["digest"] != pin
                or found[0].get("remote_model")
                or found[0].get("remote_host")):
            raise ValueError("Local model mismatch")
    match()
    body = dict(model=name, input=texts, truncate=False)
    reply = send("/api/embed", body)
    match()
    vs = reply["embeddings"]
    if (reply["model"] != name or type(vs) != list
            or len(vs) != len(texts)):
        raise ValueError("Wrong model or count")
    for v in vs:
        if (type(v) != list or len(v) != len(vs[0])
                or not 0 < norm(v) < float("inf")):
            raise ValueError("Bad embedding")
    return vs

def demo(name="", pin="", send=None):
    rows, idx = checked()
    q = "field glasses"
    info = dict(status="MODEL_NOT_RUN",
                corpus=digest(rows), dimensions=None,
                model=None, version=None)
    if send is None:
        print("Sparse", sparse(q, rows, idx))
    else:
        texts = [r["text"] for r in rows] + [q]
        vs = embed(name, pin, texts, send)
        scores = [(cosine(vs[-1], v), r["source_id"])
                  for v, r in zip(vs[:-1], rows,
                                  strict=True)]
        scores.sort(key=lambda x: (-x[0], x[1]))
        mode = "MODEL" if send is local else "FIXTURE"
        info.update(status=mode, model=name, version=pin,
                    dimensions=len(vs[0]), scores=scores)
    print(info["status"])
    return info

if __name__ == "__main__":
    path = root / "index_metadata.json"
    path.write_text("{}", encoding="utf-8")
    try:
        result = demo()
    except (OSError, ValueError, KeyError, TypeError,
            HTTPException, OverflowError) as err:
        print("MODEL_UNAVAILABLE", type(err).__name__)
        raise SystemExit(1)
    path.write_text(json.dumps(result, indent=2),
                    encoding="utf-8")
