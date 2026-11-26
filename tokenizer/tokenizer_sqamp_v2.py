import re, json
from typing import Final



pats = [ r"g\^\d+", r"e\^\d+", r"s_\d+", r"m_[a-z]+\^\d+", r"-\d+/\d+", r"\d+/\d+", r"\d+", r"\(-\d+\)",  r"\(\d+\)",  "reg_prop", "i", r"\^", r"\+", "-", "/", r"\*", r"\(", r"\)", r"\s+"]

reg_pat = "|".join(pats)

closed_vocab = {
    "<BOS>": 1,
    "<EOS>": 2,
    "<PAD>" : 0,
    "<UNK>": 3,
    "i": 5,
    "reg_prop": 6,
    "+": 7,
    "-": 8,
    "*": 9,
    "/": 10  ,
    "^": 11,
    "(":12,
    ")":13
}

open_vocab = {}

vocab = closed_vocab | open_vocab


#(ITR:[], RES:[1])
def catch_counter_sqamps(s):
    pattern = re.compile(rf"(?P<expected>{reg_pat})|(?P<unexpected>.)")
    d = [(m.lastgroup, m.group()) for m in pattern.finditer(s)]
    o = []
    for g, ms in d:
        if g == "unexpected" and ms not in o:
            o.append(ms)
    
    return o
    

#(ITR:[], RES:[1])
def build_vocab_sqamps(seq, file):
    global vocab

    tokens = re.findall(reg_pat, seq)    
    complete = ("".join(seq) == seq)
    if complete:
        for t in tokens:
            if t in vocab: #can be improved syntax at least and more...
                pass
            else:
                open_vocab[t] = len(vocab) + 1  # okay leaving len(vocab) as int token
                vocab |= open_vocab
    else: 
        return catch_counter_sqamps(seq)

    with open(file, "w") as f:
        json.dump(vocab, f)

    return vocab


#the tragedy i feel about this is that i  hvae to use regex in this too
#(ITR:[], RES:[1])
def encode_sqamps(seq, fname=None):
    
    if not isinstance(seq, str):
        raise TypeError(
            f"encode() expected str, got {type(seq).__name__}: {seq!r}"
        )
    tok_seq = seq #not sure if that's a nicce name
    vocab  = {} 
    
    with open("tokenizer/data/sqamp_vocab.txt", "r") as f:
        vocab = json.load(f)
    # print(vocab, type(vocab))
    tokens, matches = [], []
    while True:
        for p in pats:
            match = re.match(p, tok_seq)
            
            # print(f"match obj: {match}")            
            if match: #synt can be improved...
                matches.append(match.group())
                tokens.append(vocab.get(match.group(), vocab.get("<UNK>")))
                tok_seq = tok_seq[match.end():]
                # print(f"tokens made {tokens} remaining tok_seq: {tok_seq}")
                break
        else:
            raise ValueError(
                f"Match is {match} for remaining seq:{tok_seq[:100]!r}\n"
                "Part of {seq[:200]!r}\n"
                f"Matches found so far: {matches}\n"
            )
        
        if len(tok_seq) == 0:
            break
        
    return tokens
        

#(ITR:[], RES:[1])       
def decode_sqamps(seq):
    out = ""
    
    with open("tokenizer/data/sqamp_vocab.txt", "r") as f:
        vocab = json.load(f)
    
    inv_vocab = {v:k for k,v in vocab.items()}
    
    for t in seq:
        out += inv_vocab[t]
    
    return out