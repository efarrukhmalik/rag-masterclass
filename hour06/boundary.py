from chunker import load, chunk_records, check

docs = load()
rows = chunk_records(docs)
full = rows[1]["text"]
rows[1]["text"] = full.split(". ")[-1]
print(rows[1]["text"])
try:
    check(docs, rows)
except ValueError as error:
    print(error)
else:
    raise AssertionError("Missed a broken chunk")
rows[1]["text"] = full
check(docs, rows)
print("Restored", rows[1]["chunk_id"])
