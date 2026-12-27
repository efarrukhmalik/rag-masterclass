from context import pack, reopen, cases, encode
from fixtures_demo import examples
from citation_validator import validate
from evaluate import evaluate
from vector_index import checked

def require(ok):
    if not ok:
        raise ValueError("Hold the release")

def audit():
    rows, idx = checked()
    require(len(rows) == 8)
    require(evaluate() == ["9/9", "8/9", "9/9"])
    for mode in ("keyword", "sparse", "hybrid"):
        for label, q in cases:
            snap = pack(q, mode=mode)
            x = reopen(snap)
            require(x["status"] in
                    ("EVIDENCE_ONLY", "NOT_FOUND"))
            for token in ("MD-02@1", "MD-X1", "MD-R1",
                          "PINE-DEMO-7", "6:00 p.m.",
                          "4:30 p.m."):
                require(token not in snap)
        require(reopen(pack("staff inventory label",
                            mode=mode))["status"]
                == "NOT_FOUND")
    for name, i in [("single", 0), ("double", 9),
                    ("wrong", 2)]:
        s = pack(cases[i][1])
        draft = validate(encode(examples[name]), s)
        print("Structure only", name, draft["status"])
    try:
        validate(encode(examples["unknown"]),
                 pack(cases[0][1]))
    except ValueError:
        print("Unknown ID held")
    else:
        raise ValueError("Missed unknown ID")
    print("MODEL_NOT_RUN")
    print("Human review required")

if __name__ == "__main__":
    audit()
