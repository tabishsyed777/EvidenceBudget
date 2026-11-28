# EvidenceBudget

Retrieve annotated passages that jointly cover the largest number of requested facts under a word budget. Exact subset optimization breaks ties by cost, count and source IDs. Conflicts are detected across the whole corpus before selection. Returned conflict metadata sits outside the passage budget. The exponential search supports at most 15 requested facts. Claim annotations are supplied by the corpus author.

## Run locally

From this directory with Python 3.12 or 3.13:

```sh
python3 app.py example.json query.json
python3 -m unittest discover -s tests -v
```

Edit example.json to supply records and query.json to ask a different question. Output is deterministic JSON with source identifiers. The demo uses synthetic records and structured answer generation. No external model, API key, or packages are required.

Fact names are normalized for case and whitespace. Electricity maps to power. A unique single-edit match or a unique prefix of four or more characters (up to two trailing characters omitted) can resolve a variant. Output uses canonical fact names. Every returned answer carries verification = unverified because annotations have not been checked against passage text.
