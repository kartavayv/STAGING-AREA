import json
from .tokenizer_amps_v1 import *


import re
tok = re.compile(r"(\+?)(%?)(\\?)([A-Za-z]+)_(\d+)")
SPINOR = {"gam", "del", "eta", "eps", "alpha", "beta"}

with open("tokenizer/data/amps_sqamps.txt", "r") as fp:
        obj = json.load(fp)


amps = [a[0] for a in obj]

def kind(pct, bs, name):
    if not pct:
        return "F"
    if bs:
        return "L"
    if name in SPINOR:
        return "S"
    if len(name)==1 and name.isupper():
        return "C"
    if len(name)==1 and name.islower():
        return "A"
    
    raise ValueError(f"unknown {name} doesn't belong to any kind")


def normalize(s):
    global seen
    seen  = {}
    
    def repl_ind(m):
        plus, pct, bs, name, num =  m.groups()
        if not pct and s[m.start()-1] not in "{,":
            return m.group(0)
        k = kind(pct, bs, name)
        d = seen.setdefault(k, {})
        key = num if k=="F" else (name, num)
        if key not in d:
            d[key] = len(d) + 1
        
        return f"{plus}{pct}{k}_{d[key]}"

    return tok.sub(repl_ind, s)

# print(normalize(amps[0]))
# print(seen)

def scramble(s):
    return re.sub(r"(%\\?[A-Za-z]+_|[{,][ijkl]_)(\d+)", lambda m: m.group(1) + str(int(m.group(2))*78+89), s)

# bad = len([i for i, amp in enumerate(amps) if normalize(amp)!= normalize(scramble(amp))])
# print("scramble failures:", (bad))

# norm = [normalize(a) for a in amps]
# print("done:", len(norm), "strings, unique after normalizing:", len(set(norm)))






