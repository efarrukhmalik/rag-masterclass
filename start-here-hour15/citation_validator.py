from context import reopen, json
from load_sources import unique

stops = {
    "NOT_FOUND": "Not found in the supplied handbook.",
    "NEEDS_CLARIFICATION": "Please clarify the question.",
    "HOLD_FOR_REVIEW": "Review required."
}

def require(test):
    if not test:
        raise ValueError("Hold candidate")

def fields(obj, keys):
    require(type(obj) is dict and set(obj) == set(keys))

def text(s, size):
    require(type(s) is str and 0 < len(s) <= size)
    require(s.strip() and s.isprintable())

def items(seq, size):
    require(type(seq) is list and 1 <= len(seq) <= size)

def validate(raw, snapshot):
    current = reopen(snapshot)
    require(current["status"] == "EVIDENCE_ONLY")
    allowed = {d["source_id"]: d["text"]
               for d in current["evidence"]}
    require(type(raw) is str and 0 < len(raw) <= 6000)
    obj = json.loads(raw, object_pairs_hook=unique)
    fields(obj, ["status", "claims", "message"])
    status = obj["status"]
    text(status, 32)
    if status != "CANDIDATE":
        require(status in stops and obj["claims"] == [])
        require(obj["message"] == stops[status])
        return obj
    require(obj["message"] == "")
    items(obj["claims"], 6)
    for claim in obj["claims"]:
        fields(claim, ["text", "citations"])
        text(claim["text"], 400)
        items(claim["citations"], 3)
        for c in claim["citations"]:
            fields(c, ["source_id", "quote"])
            ref, quote = c["source_id"], c["quote"]
            text(ref, 32)
            text(quote, 300)
            require(ref in allowed and quote in allowed[ref])
    return obj
