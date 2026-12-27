# RAG Masterclass

The companion to Farrukh Malik’s *RAG Masterclass* includes 21 chapter checkpoints and an offline browser app for the fictional Maple Dune handbook. Ask a question, switch between keyword, sparse vector, and hybrid search, and inspect the ranked source passages and revision IDs.

## Download and run

1. Install [Python](https://www.python.org/downloads/) 3.12 or newer.
2. On GitHub, choose **Code → Download ZIP** and extract the entire ZIP.
3. On Windows, double-click **Start-Masterclass.bat**. On macOS or Linux, open a terminal in the extracted folder and run `python3 -B app.py`.
4. Select a sample question or enter one of your own. Choose **Chapters** for the checkpoints and exact commands.

If the browser does not open automatically, open the local address printed in the terminal. Press **Ctrl+C** to stop the app. The browser lab works offline using Python’s standard library and the supplied handbook. It shows source passages for readers to check.

## Chapter checkpoints

| Hour | Chapter |
| --- | --- |
| 01 | [Your First RAG Answer](hour01/README.md) |
| 02 | [Build Your Handbook Collection](hour02/README.md) |
| 03 | [Split Text Without Losing Meaning](hour03/README.md) |
| 04 | [Build a Keyword Retriever](hour04/README.md) |
| 05 | [Retrieve the Best Evidence](hour05/README.md) |
| 06 | [Keep an Evidence Trail](hour06/README.md) |
| 07 | [Improve Questions and Test Baseline](hour07/README.md) |
| 08 | [Understand Vectors and Similarity](hour08/README.md) |
| 09 | [Search a Real Sparse Vector Index](hour09/README.md) |
| 10 | [Explore Learned Embeddings](hour10/README.md) |
| 11 | [Combine Signals with Hybrid Search](hour11/README.md) |
| 12 | [Assemble Context That Preserves Evidence](hour12/README.md) |
| 13 | [Connect a Language Model Safely](hour13/README.md) |
| 14 | [Verify Claims and Citations](hour14/README.md) |
| 15 | [Update Documents Without Stale Answers](hour15/README.md) |
| 16 | [Evaluate Retrieval and Answer Quality Separately](hour16/README.md) |
| 17 | [Keep Untrusted and Restricted Content Out](hour17/README.md) |
| 18 | [Make Multi-Part Answers and Refusals Reliable](hour18/README.md) |
| 19 | [Build the Local Handbook Assistant](hour19/README.md) |
| 20 | [Package, Reproduce and Measure](hour20/README.md) |
| 21 | [Complete the Maple Dune RAG Challenge](hour21/README.md) |

Start with the [Hour 01 evidence log](hour01/hour01_evidence_log.txt), or pick up at the [Hour 08](start-here-hour08/README.md) or [Hour 15](start-here-hour15/README.md) checkpoint. The [original package guide](PACKAGE.md) explains the workbook files and practice workflow.

## Run the final assistant and verify the exercises

See the [final assistant guide](final/README.md) for its CLI, evaluation, and capstone. Run the following from the extracted top-level folder to test the browser lab and every checkpoint with a test suite. On Windows, use `py -3` in place of `python3`.

```sh
python3 -B -m unittest discover -s companion -v
python3 -B companion/check_chapters.py
```

The package models retrieval and review on fictional data. Included model replies are fixtures. [Optional local model exercises](final/MODEL.md) require separate setup and are outside the tested offline path.
