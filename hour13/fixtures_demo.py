import json
from load_sources import root

def sample(ref, quote, claim):
    link = dict(source_id=ref, quote=quote)
    return dict(text=claim, citations=[link])

def candidate(*claims):
    return dict(status="CANDIDATE", claims=list(claims),
                message="")

time = sample("MD-02@1",
              "The equipment desk closes at 4:30 p.m."
              " on Saturdays.",
              "Saturday equipment closing is 4:30 p.m.")
room = sample("MD-04@1",
              "The group room holds at most 12 people.",
              "The room holds at most 12 people.")
bad = dict(room, text="The room holds 15 people.")
fake = sample("MD-99@1", "4:30 p.m.", time["text"])
examples = dict(single=candidate(time),
                double=candidate(time, room),
                wrong=candidate(bad),
                unknown=candidate(fake))

if __name__ == "__main__":
    folder = root / "fixtures"
    folder.mkdir(exist_ok=True)
    (folder / "candidates.json").write_text(
        json.dumps(examples, indent=2), encoding="utf-8")
