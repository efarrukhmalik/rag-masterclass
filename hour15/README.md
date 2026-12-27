# Hour 15 • Update Documents Without Stale Answers

Nine records stored, eight active. Only MD-02@2 supplies the equipment deadline.

Use Python 3.12 with the standard library. Extract the archive and open a terminal inside this folder. Run only one line in each pair, the first on macOS or Linux and the second on Windows. Use a writable practice copy for scripts that rebuild reports. Ordinary search and ask read the collection.

    python3 main.py ask "When does the equipment desk close on Saturdays?"
    py -3 main.py ask "When does the equipment desk close on Saturdays?"

This is the completed checkpoint. Do not rerun prepare.py over existing data. To build a lesson by hand, start in a copy of the preceding checkpoint.

Run all available tests from here.

    python3 -m unittest discover -s tests -v
    py -3 -m unittest discover -s tests -v

Rebuild a missing or incompatible binary index with the supplied vector_index.py, after verifying the approved source pair.

    python3 vector_index.py
    py -3 vector_index.py

Try the local CLI.

    python3 main.py search "When does the equipment desk close on Saturdays?" --mode keyword --top-k 3
    py -3 main.py search "When does the equipment desk close on Saturdays?" --mode keyword --top-k 3

    python3 main.py ask "What is the parking fee?"
    py -3 main.py ask "What is the parking fee?"

This folder already uses revision 2. The one-time versioning.py installer expects the older edition. Do not run it again. Use start-here-hour15 to rehearse the update. Historical maintenance data remains private. Never serve this folder.

MODEL_NOT_RUN for actual inference. No verified local Ollama installation was available. See MODEL.md for setup and scope. All model replies in the fixtures are simulations.
