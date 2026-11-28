"""Replay the published labels against the bundled corpus."""
import json
import math
from pathlib import Path
from statistics import mean
from engine import answer

root = Path(__file__).resolve().parent
def read(name):
    return json.loads((root / name).read_text())

if __name__ == "__main__":
    corpus, query = read("example.json"), read("query.json")
    scores = []
    negatives = []
    for case in read("evaluation.json"):
        output = answer(corpus, query | case["overrides"])
        ids = output.get("sources", [row["id"] for row in output.get("evidence", [])])[:2]
        gold = case["relevant"]
        if not gold:
            negatives.append(not ids)
            continue
        hits = [int(i in gold) for i in ids]
        gain = sum(h / math.log2(i+2) for i,h in enumerate(hits))
        ideal = sum(1 / math.log2(i+2) for i in range(min(2,len(gold))))
        scores.append((sum(hits)/2, sum(hits)/len(gold), next((1/(i+1) for i,h in enumerate(hits) if h),0), gain/ideal))
    for label, rows in [("Original six",scores[:6]),("All answerable",scores)]:
        print(label, dict(zip(["Precision@2","Recall@2","MRR@2","nDCG@2"],map(mean,zip(*rows)))))
    print("Correct abstentions",sum(negatives),"of",len(negatives))
