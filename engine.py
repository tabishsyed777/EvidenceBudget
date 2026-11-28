"""Exact maximum fact coverage with a word budget and corpus-wide conflict checks."""
from matching import tokens, resolve

def answer(rows, query):
    facts=query["facts"]
    budget=query["budget"]
    if type(budget) is not int or budget<0: raise ValueError("Budget must be a nonnegative integer")
    if not isinstance(facts,list) or not 1<=len(facts)<=15 or any(not isinstance(k,str) or not k.strip() for k in facts) or len(set(facts))!=len(facts):
        raise ValueError("Expected 1 to 15 unique fact names")
    # Canonicalize both query and annotations so conflicting aliases stay visible.
    vocab = set()
    canonical_rows = []
    for row in rows:
        if not isinstance(row["claims"], dict):
            raise ValueError("Expected claim annotations")
        annotations = {}
        for raw, value in row["claims"].items():
            key = " ".join(tokens(raw))
            if not key or key in annotations:
                raise ValueError("Empty or duplicate normalized annotation")
            annotations[key] = value
            vocab.update(key.split())
        canonical_rows.append(dict(row, claims=annotations))
    rows = canonical_rows
    normalized = []
    for fact in facts:
        words = tokens(fact)
        normalized.append(" ".join(resolve(w, vocab) or w for w in words) or fact.strip())
    facts = list(dict.fromkeys(normalized))
    postings={k:{} for k in facts}
    documents={}
    for row in rows:
        ident=row["id"]
        if not isinstance(ident,str) or not ident or ident in documents: raise ValueError("Invalid or duplicate source ID")
        if not isinstance(row["text"],str) or not row["text"].strip() or not isinstance(row["claims"],dict): raise ValueError("Invalid passage")
        documents[ident]=row
        for k in postings.keys() & row["claims"].keys():
            value=row["claims"][k]
            if not isinstance(value,str) or not value.strip(): raise ValueError("Invalid claim value")
            postings[k].setdefault(value,[]).append(ident)
    conflicts=sorted(k for k,p in postings.items() if len(p)>1)
    bits={k:1<<i for i,k in enumerate(facts) if len(postings[k])==1}
    # For equal coverage keep least cost, then fewest sources, then smallest IDs.
    states={0:(0,0,())}
    for ident,row in sorted(documents.items()):
        mask=sum(bit for k,bit in bits.items() if k in row["claims"])
        if not mask: continue
        words=len(row["text"].split())
        for old,(cost,count,ids) in list(states.items()):
            new=old|mask
            if new==old or cost+words>budget: continue
            candidate=(cost+words,count+1,ids+(ident,))
            if new not in states or candidate<states[new]: states[new]=candidate
    mask=min(states,key=lambda m:(-m.bit_count(),states[m]))
    cost,_,sources=states[mask]
    claims={k:{"verification":"unverified","value":next(iter(postings[k])),"sources":[i for i in sources if k in documents[i]["claims"]]} for k,b in bits.items() if mask&b}
    return dict(answer=claims,sources=list(sources),words=cost,missing=[k for k in facts if k not in claims and k not in conflicts],conflicts={k:{v:sorted(ids) for v,ids in postings[k].items()} for k in conflicts})
