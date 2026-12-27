import csv
from context import ranked, encode, cases, root
from security_filter import current, chunk_records

def combine(question, parts, budget=1200):
    if not question.strip() or len(parts) != 2:
        raise ValueError("Supply two parts")
    if type(budget) != int or budget < 2:
        raise ValueError("Check budget")
    allowed = {r["chunk_id"]: r
               for r in chunk_records(current())}
    kept, links, gaps = {}, [], []
    for part in parts:
        state, hits = ranked(part, 1, "keyword")
        if not hits:
            gaps.append(part)
            continue
        hit = hits[0]
        cid = hit["chunk_id"]
        row = allowed[cid]
        fields = ("source_id", "chunk_id", "text")
        if any(row[k] != hit[k] for k in fields):
            raise ValueError("Source changed")
        trial = dict(kept)
        trial[cid] = {k: row[k] for k in fields}
        if len(encode(list(trial.values()))) > budget:
            gaps.append(part)
            continue
        kept = trial
        links.append([part, cid, hit["score"]])
    cards = list(kept.values())
    status = "HOLD_FOR_REVIEW" if gaps else "EVIDENCE_ONLY"
    return dict(question=question, evidence=cards,
                links=links, gaps=gaps, status=status,
                chars=len(encode(cards)))

if __name__ == "__main__":
    q = cases[9][1]
    parts = [cases[0][1], cases[2][1]]
    result = combine(q, parts)
    (root / "evidence_q10.json").write_text(
        encode(result), encoding="utf-8")
    print(result["status"], result["chars"])
    with (root / "refusal_cases.csv").open(
            "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "search", "hits", "manual"])
        for i, decision in [(8, "NOT_FOUND"),
                            (10, "NOT_FOUND"),
                            (11, "NEEDS_CLARIFICATION")]:
            label, q = cases[i]
            status, hits = ranked(q, 3, "keyword")
            w.writerow([label, status, len(hits), decision])
