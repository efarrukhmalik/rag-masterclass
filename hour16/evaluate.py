import csv
import json
from questions import cases
from evidence import packet
from load_sources import root

key = [
    ("02@2", "Saturday equipment close 5:00 p.m."),
    ("03@1", "At least one day before a guided walk"),
    ("04@1", "Group room at most 12 people"),
    ("05@1", "Visitor desk 15 minutes before departure"),
    ("06@1", "At least 24 hours before the booking"),
    ("07@1", "Water at the visitor desk"),
    ("08@1", "Equipment desk before leaving"),
    ("01@1", "Visitor opens Saturday 9:00 a.m."),
    ("", "NOT_FOUND"),
    ("02@2 04@1", "Saturday 5:00 p.m. and at most 12"),
    ("", "NOT_FOUND"),
    ("", "NEEDS_CLARIFICATION")
]

def coverage(want, got):
    if not want:
        return ["NA"]*3
    required = set(want)
    return [int(bool(required.intersection(got[:1]))),
            int(required.issubset(got[:1])),
            int(required.issubset(got[:2]))]

def ratio(n, d):
    return f"{n}/{d}" if d else "NA"

def score(outcomes):
    answered = [x for x in outcomes if x[0]]
    good = sum(x[1] for x in answered)
    right = sum(x[2] for x in outcomes)
    return (ratio(good, len(answered)),
            ratio(right, len(outcomes)))

def evaluate():
    total = [0, 0, 0]
    count, expected, report = 0, [], []
    if len(cases) != 12 or len(key) != 12:
        raise ValueError("Incomplete suite")
    for i, ((label, q), (ids, target)) in enumerate(
            zip(cases, key, strict=True), 1):
        if label != f"Q{i:02}" or not q.strip():
            raise ValueError("Check cases")
        want = ["MD-" + s for s in ids.split()]
        expected.append(dict(id=label, question=q,
                             sources=want, target=target))
        result = packet(q)
        got = [h["source_id"] for h in result["hits"]]
        marks = coverage(want, got)
        if want:
            count += 1
            total = [a+b for a, b in zip(total, marks)]
        report.append([label, q, " ".join(want), target,
                       " ".join(got), result["status"],
                       *marks, "MODEL_NOT_RUN"])
    (root / "eval_cases.json").write_text(
        json.dumps(expected, indent=2), encoding="utf-8")
    path = root / "run_result.csv"
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "question", "required", "target",
                    "ranked", "keyword_status", "hit1",
                    "all1", "all2", "generation"])
        w.writerows(report)
    return [ratio(x, count) for x in total]

if __name__ == "__main__":
    print(evaluate())
    before = [(1,1,1), (1,1,1), (1,0,0), (0,0,1)]
    print("Fixture", score(before))
    after = before.copy()
    after[2] = (1,1,1)
    print("Repaired fixture", score(after))
