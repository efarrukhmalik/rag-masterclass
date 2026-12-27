# Maple Dune • Final handbook assistant

Use Python 3.12 with the standard library. Extract the archive and open a terminal inside this folder. Run only one line in each pair, the first on macOS or Linux and the second on Windows. Use a writable practice copy for scripts that rebuild reports. Ordinary search and ask read the collection.

    python3 vector_index.py
    py -3 vector_index.py

    python3 -m unittest discover -s tests -v
    py -3 -m unittest discover -s tests -v

    python3 main.py ask "When does the equipment desk close on Saturdays and how many people can the group room hold?" --mode hybrid --top-k 2
    py -3 main.py ask "When does the equipment desk close on Saturdays and how many people can the group room hold?" --mode hybrid --top-k 2

    python3 measure.py
    py -3 measure.py

    python3 capstone.py
    py -3 capstone.py

## Verify independently

Use review_sheet.csv first. Compare against fixtures/questions.json only after your review. The expected baseline comes from the independent printed key. Compare the score columns in comparison.csv, not the timing column. Eight eligible cards, 36 method rows and nine answerable cases give 9/9 Hit@1, 8/9 All@1 and 9/9 All@2 in all three local modes. Expect 28 tests. Rebuild and measurement commands write files. The application reads evidence without changing the collection. The CLI returns 0 for an ordinary miss, 1 for a hold or invalid question, 2 for invalid options. Read the status in every case.

## Scope

Read MODEL.md before optional inference. No live inference has been measured. Local-only training project, fixed English fixtures, no real authorization system, no automatic semantic judgment or production guarantee. The private project includes the archived edition and isolated synthetic records for tests. Never expose the folder as a service. Generated results are examples. Recheck all answers manually.
