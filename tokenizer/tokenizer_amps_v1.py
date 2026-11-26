import re, json
from collections import Counter


closed_vocab = {
    "<PAD>":0,
    "<UNK>":1,
    "<EOS>": 2,
    "<BOS>": 3,
    "+": 4,
    "-": 5,
    "*": 6,
    "/": 7,
    "^": 8,
    "(":9,
    ")":10,
    ",": 11,
    "_v": 12, 
    "_u":13,
    "{":14,
    "}":15,
    "%":16,
    "_":17,
    "/":18,
    "\\":19, 
    "T_C_10_":20,
    "reg_prop":21,
    "gamma_": 22
    
}


open_vocab = {}

vocab = closed_vocab | open_vocab


pats2 = [r"L_\d+", r"S_\d+", r"F_\d+", r"C_\d+", r"A_\d+", r"g\^\d+",  r"s_\d+", r"p_\d+", r"e\^\d+", r"m_[a-z]+\^\d+", r"m_[a-z]+", r"-\d+/\d+", r"\d+/\d+",  r"\d+" , r"\(-\d+\)", r"\(\d+\)", "T_C_10_", "gamma_", "reg_prop", "[A-Za-z]+_",  "i", "g" ,"_v", "_u", r"\(", r"\)", r"\{", r"\}", "%", r"\+",  ",", r"\*", r"\^", "-", "_", "/", r"\\",   r"\s+"]
reg_pats2 = "|".join(pats2)


#(ITR:[], RES:[1])
def catch_counter_amps(s):
    pattern = re.compile(rf"(?P<expected>{reg_pats2})|(?P<unexpected>.)", re.DOTALL)
    d = [(m.lastgroup, m.group()) for m in pattern.finditer(s)]
    o = []
    for g, ms in d:
        if g == "unexpected":
            o.append(ms)
    
    return o


#(ITR:[], RES:[1])
def build_vocab_amps(s, file):
    global vocab
    
    seq = re.findall(reg_pats2, s)
    complete = ("".join(seq) == s)
    if complete:
        for e in seq:
            if e not in vocab.keys():
                open_vocab[e] = len(vocab) + 1
                vocab |= open_vocab
    else: 
        return catch_counter_amps(s)
    
    with open(file, 'w') as f:
        json.dump(vocab, f)
    
    return vocab


#(ITR:[], RES:[1])
def encode_amps(seq):
    if not isinstance(seq, str):
        raise TypeError(
            f"encode() expected str, got {type(seq).__name__}: {seq!r}"
        )
    s = seq
    tokens, matches = [], []
    
    vocab = {}    
    with open("tokenizer/data/amp_vocab.txt", "r") as f:
        vocab = json.load(f)
    unks = []
    while True:
        for p in pats2:
            match = re.match(p, s)
            
            if match:
                matches.append([match.group()])
                t = vocab.get(match.group())
                if t:
                    tokens.append(t)
                else:
                    t = vocab.get("<UNK>")
                    unks.append((p, match.group()))
                    tokens.append(t)
                s = s[match.end():]
                break
            
        else:
            raise ValueError(
                f"match is {match} for remaining seq:{s[:100]!r} \n"
                f"Part of {seq[:200]!r} \n"
                f"Matches found so far: {matches} \n <UNK>s encountered so far: {unks}"
            )
        
        if len(s) == 0:
            break
        
    
    return tokens, unks


#(ITR:[], RES:[1])
def decode_amps(tseq):
    s = ""
    vocab = {}    
    with open("tokenizer/data/amp_vocab.txt", "r") as f:
        vocab = json.load(f)
    inv_vocab = {v:k for k,v in vocab.items()}
    
    for id in tseq:
        token = inv_vocab[id]
        s+=token
    
    return s
    
