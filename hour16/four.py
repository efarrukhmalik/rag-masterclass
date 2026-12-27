from retrieve import load, chunk_records, report

cases = [
  ("Q01",
    "When does the equipment desk close on "
    "Saturdays?"),
  ("Q03",
    "How many people can the group room hold?"),
  ("Q09",
    "What is the parking fee?"),
]

rows = chunk_records(load()[:4])
report("hour04_results.csv", cases, rows, 2)
