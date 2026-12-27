import argparse
from context import pack, reopen, ranked, encode
from generator import attempt
from citation_validator import validate

def run(a):
    q = a.question
    if len(q) > 500 or not q.isprintable():
        return dict(status="INVALID_QUERY")
    mode, k = a.mode, a.top_k
    state, hits = ranked(q, k, mode)
    fields = ("rank", "score", "source_id",
              "chunk_id", "text")
    shown = [{t: h[t] for t in fields} for h in hits]
    out = dict(question=q, mode=mode, status=state,
               hits=shown, origin="LOCAL")
    if a.action == "search" or not hits:
        return out
    snap = pack(q, k=k, mode=mode)
    context = reopen(snap)
    out["context"] = context
    state, raw = attempt(snap, a.model, a.pin)
    out["status"] = state
    if raw is None:
        return out
    out["origin"] = "MODEL"
    try:
        draft = validate(raw, snap)
    except (ValueError, RecursionError):
        out["status"] = "HOLD_FOR_REVIEW"
        return out
    out["status"] = "REVIEW_REQUIRED"
    if a.review:
        out["private_candidate"] = draft
    return out

def show(out):
    print(out["status"], out.get("origin", ""))
    if "question" in out:
        print(out["mode"], out["question"])
    for h in out.get("hits", []):
        print(h["rank"], "[" + h["source_id"] + "]",
              h["chunk_id"], round(h["score"], 6))
        print(h["text"])
    if "context" in out:
        print("Evidence characters", out["context"]["chars"])
    if "private_candidate" in out:
        print("UNVERIFIED", encode(out["private_candidate"]))

def cli():
    p = argparse.ArgumentParser(
        description="Read the Maple Dune handbook")
    p.add_argument("action", choices=["search", "ask"])
    p.add_argument("question", help="One quoted question")
    p.add_argument("--mode", default="keyword",
                   choices=["keyword", "sparse", "hybrid"])
    p.add_argument("--top-k", type=int, default=3)
    p.add_argument("--model", default="", help="Local tag")
    p.add_argument("--pin", default="", help="Full digest")
    p.add_argument("--review", action="store_true",
                   help="Private local draft inspection")
    a = p.parse_args()
    if not 1 <= a.top_k <= 8:
        p.error("Choose a limit from 1 to 8")
    if (bool(a.model) != bool(a.pin)
            or (a.model and a.action != "ask")
            or (a.review and not a.model)):
        p.error("Check ask, model, pin and review")
    try:
        out = run(a)
    except (OSError, ValueError, KeyError, TypeError,
            AttributeError, RecursionError, OverflowError):
        print("HOLD_FOR_REVIEW")
        return 1
    show(out)
    return int(out["status"] in (
        "HOLD_FOR_REVIEW", "MODEL_UNAVAILABLE",
        "INVALID_QUERY"))

if __name__ == "__main__":
    raise SystemExit(cli())
