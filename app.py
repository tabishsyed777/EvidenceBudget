import argparse
import json
import sys
from pathlib import Path
from engine import answer

def main():
    parser=argparse.ArgumentParser(description="Retrieve a cited answer from a JSON corpus")
    parser.add_argument("corpus",type=Path)
    parser.add_argument("query",type=Path)
    args=parser.parse_args()
    try:
        rows,query=[json.loads(p.read_text(encoding="utf8")) for p in (args.corpus,args.query)]
        if not isinstance(rows,list) or not isinstance(query,dict): raise ValueError("Expected a list of records and a query object")
        result=answer(rows,query)
    except (OSError,ValueError,KeyError,TypeError) as exc:
        print(f"Input error: {exc}",file=sys.stderr)
        return 2
    print(json.dumps(result,indent=2,ensure_ascii=False))
    return 0

if __name__=="__main__": sys.exit(main())
