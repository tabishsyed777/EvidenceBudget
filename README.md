# EvidenceBudget

Which passages should you keep when the answer has to fit into four words of evidence? EvidenceBudget selects a set of annotated passages that covers as many requested facts as possible under a word budget. Each returned value carries the IDs of the selected passages that support it.

## A four-word example

From the repository root with Python 3.12 or 3.13, run:

```sh
python3 app.py example.json query.json
```

The [query](query.json) requests `power` and `water`. The [corpus](example.json) gives the selector three options.

| Source ID | Passage | Cost |
| --- | --- | ---: |
| `ops` | Power is on. Water is off. | 6 words |
| `meter` | Power on. | 2 words |
| `valve` | Water off. | 2 words |

The result selects `["meter", "valve"]`, uses all four words and returns `power=on` and `water=off`, each with its own source ID. Both values carry `"verification": "unverified"`. The engine reads author-supplied claim annotations and leaves checking those annotations against the prose to the reader.

## Use your own corpus

Supply two UTF-8 JSON files. The first is a list of records with a unique string `id`, passage `text` and a `claims` object mapping fact names to string values. The second is an object such as `{"facts": ["power", "water"], "budget": 4}`. Request 1–15 distinct facts and a nonnegative integer budget. Costs count whitespace-separated words in each selected passage.

The [engine](engine.py) scans the whole corpus for disagreements before selecting passages. A disputed fact appears in `conflicts` with each value and its source IDs, even if those passages exceed the budget. The passage budget excludes that metadata. Unanswered, undisputed facts appear in `missing`.

For the remaining facts, a dynamic program tracks which combinations can be covered. It maximizes coverage, then favors fewer words, fewer passages and finally lexicographically smaller source IDs. The [name matcher](matching.py) folds case, maps aliases such as `electricity` to `power`, and accepts unambiguous short spelling variants.

## Reproduce the checks

```sh
python3 -m unittest discover -s tests -v
python3 evaluate.py
```

The [tests](tests/test_engine.py) compare the selector with exhaustive enumeration on 50 seeded cases. The [evaluation cases](evaluation.json) exercise retrieval and abstention on the bundled synthetic corpus. Both commands use only the Python standard library.

---

## Architecture & Repository Map

```mermaid
flowchart TD
    root["EvidenceBudget"]
    root --> n0["tests/ (3 files): Automated tests"]
    root --> n1["app.py: Application entrypoint"]
    root --> n2["engine.py: Python source module"]
    root --> n3["evaluate.py: Python source module"]
    root --> n4["evaluation.json: Structured JSON data / confi"]
    root --> n5["example.json: Structured JSON data / confi"]
```
