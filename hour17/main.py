import argparse
from generator import pack, attempt, reopen, encode
from context import ranked

def run(a):
    if a.action == "search":
        state, hits = ranked(a.question, a.top_k, a.mode)
        return dict(question=a.question, status=state,
                    mode=a.mode, hits=hits)
    snap = pack(a.question, k=a.top_k, mode=a.mode)
    state, raw = attempt(snap, a.model, a.pin)
    result = dict(status=state, evidence=reopen(snap),
                  origin="LOCAL", reply_received=False)
    if raw is not None:
        result.update(origin="MODEL", reply_received=True)
        from citation_validator import validate
        try:
            obj = validate(raw, snap)
        except (ValueError, RecursionError):
            result["status"] = "HOLD_FOR_REVIEW"
        else:
            result["status"] = "REVIEW_REQUIRED"
            result["review"] = "Private review required"
    return result

if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("action", choices=["search", "ask"])
    cli.add_argument("question")
    cli.add_argument("--top-k", type=int, default=3)
    cli.add_argument("--mode", default="keyword",
                     choices=["keyword", "sparse", "hybrid"])
    cli.add_argument("--model", default="")
    cli.add_argument("--pin", default="")
    a = cli.parse_args()
    if (a.top_k < 1 or bool(a.model) != bool(a.pin)
            or (a.action == "search" and a.model)):
        cli.error("Check k and paired ask options")
    try:
        print(encode(run(a)))
    except (OSError, ValueError, KeyError, TypeError,
            RecursionError, AttributeError):
        print("HOLD_FOR_REVIEW")
        raise SystemExit(1)
