# RAG Masterclass • Farrukh Malik

21 Chapters. 21 Hours. 21 Challenges.

Extract this archive in a new folder. Each checkpoint runs independently with Python 3.12 and its standard library. Use fictional practice data only. No downloads or keys. All model-like replies included here are prepared fixtures. See final/MODEL.md before considering optional local inference.

- For the first lesson open hour01/hour01_evidence_log.txt.
- For each exercise start with a copy of the preceding folder. Open hourNN/README.md for the completed checkpoint and its run command. Use the preceding checkpoint if you want to reproduce a deliberate failure.
- start-here-hour08 and start-here-hour15 are complete copies after Hours 7 and 14 respectively.
- Open final/README.md for the independent local assistant. Run commands inside final, not beside the chapter folders.
- data contains two reference editions. fixtures contains independent question and answer keys, review sheet and isolated negative examples. Do not combine them with active search inputs.
- final/tests contains the complete suite. Each earlier folder has the tests introduced by that point. Reports may be regenerated in a writable practice copy.
- The package contains no model weights. Verified offline with Python 3.12.16. Windows and macOS command variants are supplied for readers. The validation environment was Linux.

## Quick start inside final

    python3 vector_index.py
    py -3 vector_index.py

    python3 -m unittest discover -s tests -v
    py -3 -m unittest discover -s tests -v

    python3 main.py ask "When does the equipment desk close on Saturdays?"
    py -3 main.py ask "When does the equipment desk close on Saturdays?"

    python3 capstone.py
    py -3 capstone.py
