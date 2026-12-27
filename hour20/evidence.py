from security_filter import public
import argparse
import json
from retrieve import load, chunk_records, search
from load_sources import root

def packet(question, k=3):
    rows = public(chunk_records(load()))
    status, hits = search(question, rows, k)
    return dict(question=question, mode="keyword",
                status=status, top_k=k, hits=hits)

def verify(item):
    expected = packet(item["question"], item["top_k"])
    if item != expected:
        raise ValueError("Evidence changed")

def save_example():
    from questions import cases
    path = root / "evidence_q01.json"
    item = packet(cases[0][1])
    path.write_text(json.dumps(item, indent=2),
                    encoding="utf-8")
    saved = json.loads(path.read_text(encoding="utf-8"))
    verify(saved)
    return saved

if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("question", nargs="?")
    cli.add_argument("--top-k", type=int, default=3)
    args = cli.parse_args()
    if args.top_k < 1:
        cli.error("Use a positive integer")
    if args.question is None:
        item = save_example()
    else:
        item = packet(args.question, args.top_k)
    print(json.dumps(item, indent=2))
