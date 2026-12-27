from load_sources import (
    data, fixed, book, rules, master, json
)

data.mkdir(exist_ok=True)
for name, obj in zip((book, rules), master()):
    with fixed(name).open("x", encoding="utf-8") as f:
        json.dump(obj, f, indent=2)
