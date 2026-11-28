"""Resolve conservative token variants against the corpus vocabulary."""
import re

ALIASES = {"northern": "north", "southern": "south", "electricity": "power"}

def tokens(text):
    words = re.findall(r"\w+", text.casefold())
    return tuple(ALIASES.get(word, word) for word in words)

def one_edit(a, b):
    if len(a) > len(b):
        return one_edit(b, a)
    if len(b) - len(a) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) <= 1
    i = next((i for i in range(len(a)) if a[i] != b[i]), len(a))
    return a[i:] == b[i+1:]

def resolve(word, vocabulary):
    if word in vocabulary:
        return word
    if len(word) < 3:
        return None
    candidates = [v for v in vocabulary if one_edit(word,v) or
                  (len(word) >= 4 and v.startswith(word) and len(v)-len(word)<=2)]
    return candidates[0] if len(candidates)==1 else None
