import json, os
from .tokenizer_amps_v1 import *
from .n_amps import *
from .tokenizer_sqamp_v2 import *

folder = "DATA/SYMBA - Test Data/SYMBA - Test Data"
files = os.listdir(folder)


# # -----------------(G:6)
# import re
# tok = re.compile(r"(\+?)(%?)(\\?)([A-Za-z]+)_(\d+)")
# SPINOR = {"gam", "del", "eta", "eps", "alpha", "beta"}

# with open("tokenizer/data/amps_sqamps.txt", "r") as fp:
#         obj = json.load(fp)


# amps = [a[0] for a in obj]

# def kind(pct, bs, name):
#     if not pct:
#         return "F"
#     if bs:
#         return "L"
#     if name in SPINOR:
#         return "S"
#     if len(name)==1 and name.isupper():
#         return "C"
#     if len(name)==1 and name.islower():
#         return "A"
    
#     raise ValueError(f"unknown {name} doesn't belong to any kind")


# def normalize(s):
#     global seen
#     seen  = {}
    
#     def repl_ind(m):
#         plus, pct, bs, name, num =  m.groups()
#         if not pct and s[m.start()-1] not in "{,":
#             return m.group(0)
#         k = kind(pct, bs, name)
#         d = seen.setdefault(k, {})
#         key = num if k=="F" else (name, num)
#         if key not in d:
#             d[key] = len(d) + 1
        
#         return f"{plus}{pct}{k}_{d[key]}"

#     return tok.sub(repl_ind, s)

# # print(normalize(amps[0]))
# # print(seen)

# def scramble(s):
#     return re.sub(r"(%\\?[A-Za-z]+_|[{,][ijkl]_)(\d+)", lambda m: m.group(1) + str(int(m.group(2))*78+89), s)

# # bad = len([i for i, amp in enumerate(amps) if normalize(amp)!= normalize(scramble(amp))])
# # print("scramble failures:", (bad))

# # norm = [normalize(a) for a in amps]
# # print("done:", len(norm), "strings, unique after normalizing:", len(set(norm)))


# # -----------------(G:7)

# with open("tokenizer/data/amps_sqamps.txt", "r") as f:
#     obj = json.load(f)
    
# CUT_AMP, CUT_SQ = 300, 264


# # def cutoff(value, data):
# #     count = 0
# #     for x in data:
# #         if len(encode(x[-1])) > value:
# #             count+=1
    
# #     return count / len(data), count
# for amp , sqamp in obj[:3]:
#     print(amp)
#     print("\n")
#     print(sqamp)
#     print("\n\n")


# def keep(amp, sqamp):
#     return True if len(amp) <= CUT_AMP and len(sqamp) <= CUT_SQ else False

# count = 0 
# data = []
# for amp , sqamp in obj:
#     print(f"went in for : {count}")
#     tok_amp, tok_sqamp = encode_amps(amp), encode_sqamps(sqamp)
    
#     if keep(tok_amp, tok_sqamp):
#         namp = normalize(amp)
#         data.append([namp, sqamp])

#     count += 1
# with open("tokenizer/data/normamps_sqamps.txt", "r") as f:
#     json.dump(data, f)
    
# print(len(data))

# #make the 80-10-10 split...

#------------------catch all count on entire dataset (will be better after dedup and split and then can run ag)

# with open("tokenizer/data/amps_sqamps.txt", "r") as f:
#     obj = json.load(f)


# count = 0 
# for amp , _ in obj:
#     o= catch_counter(normalize(amp))
#     if o:
#         conut += 1


# print(count)





#-------------------------------------(final checks before declaraing g7 complete)


# with open("tokenizer/data/amp_vocab.txt", "r") as f:
#     avocab = json.load(f)

# with open("tokenizer/data/sqamp_vocab.txt", "r") as f:
#     sqavocab = json.load(f)

# def check_vocab(stoi):
#     ids = sorted(stoi.values())
#     print(stoi["<PAD>"] == 0,                  # PAD at index 0
#           ids == list(range(len(ids))))        # contiguous, no gaps

# # check_vocab(avocab)
# # check_vocab(sqavocab)

# def reindex(stoi):
#     # keep specials first, in a fixed order, then everything else in current id order
#     specials = ["<PAD>", "<UNK>", "<BOS>", "<EOS>"]
#     rest = [t for t, _ in sorted(stoi.items(), key=lambda kv: kv[1]) if t not in specials]
#     itos = specials + rest
#     return {t: i for i, t in enumerate(itos)}, itos

# stoi_amp, itos_amp = reindex(avocab)
# stoi_sq,  itos_sq  = reindex(sqavocab)
# check_vocab(stoi_amp); check_vocab(stoi_sq)    # want True True twice
# print(len(stoi_amp), len(stoi_sq))             # 94, 71



# # save (overwrite the old vocab files)
# json.dump(stoi_amp, open("tokenizer/data/amp_vocab.txt", "w"), indent=0)
# json.dump(stoi_sq,  open("tokenizer/data/sqamp_vocab.txt",  "w"), indent=0)

# # load helper: gives you stoi and itos from the file
# def load_vocab(path):
#     stoi = json.load(open(path))
#     itos = [None] * len(stoi)
#     for t, i in stoi.items():
#         itos[i] = t
#     return stoi, itos

# stoi_amp, itos_amp = load_vocab("tokenizer/data/amp_vocab.txt")
# stoi_sq,  itos_sq  = load_vocab("tokenizer/data/sqamp_vocab.txt")

# # sanity checks
# print(stoi_amp["/"], stoi_sq["<BOS>"])               # want 17 and 2
# print(len(stoi_amp), len(stoi_sq))                   # want 93 70
# print(None not in itos_amp, None not in itos_sq)     # want True True (no gaps)

#-------------------------------------(testing roundtripping)

# with open("tokenizer/data/norm_amps_sqamps_splits.txt", "r") as f:
#     data = json.load(f)["test"]


# famps, fsqamps = [], []
# faunks, fsqunks = [], []
# c = 0
# for amp, sqamp in data:
#     a = decode_amps(encode_amps(amp)[0]) == amp
#     b = decode_sqamps(encode_sqamps(sqamp)) == sqamp
    
#     if not (a and b):
#         famps.append(amp)
#         fsqamps.append(sqamp)
#         c+=1


# print(c)
# print(famps)
# print(fsqamps)





#-------------------------------------(val and test unk rate)

# def appit(value, applist):
#     if isinstance(value, list):
#         for item in value:
#             if item not in applist:
#                 applist.append(item)
#     elif value not in applist:
#         applist.append(value)


# with open("tokenizer/data/norm_amps_sqamps_splits.txt", "r") as f:
#     data = json.load(f)


# ds = [data["train"] , data["val"], data["test"]]

# unk_rate = {}
# amp_unks= []

# for i, d in enumerate(ds):
#     unk_count = [0,0]
#     for amp, sqamp in d:
#         j = encode_amps(amp)
#         a = j[0].count(1)
#         u = j[1]
#         appit(u, amp_unks)
#         b = encode_sqamps(sqamp).count(3)
        
#         unk_count[0] += a
#         unk_count[1] += b
    
#     unk_rate[i] = unk_count

# print(unk_rate)
# print(amp_unks)
# with open("tokenizer/data/rdata.txt", "w") as f:
#     json.dump(amp_unks, f)



#-------------------------------------(building a new vocab from the new splits)


# with open("tokenizer/data/norm_amps_sqamps_splits.txt", "r") as f:
#     data = json.load(f)["train"]

# amp_vocab, sqamp_vocab = {}, {}
# for amp, sqamp in data:
#     amp_vocab |= build_vocab_amps(amp, "tokenizer/data/amp_vocab.txt")
#     sqamp_vocab |= build_vocab_sqamps(sqamp, "tokenizer/data/sqamp_vocab.txt")

# print(amp_vocab)
# print("\n\n")
# print(sqamp_vocab)
# -----------------(dedup and split again!)

# data = []

# for file in files:
#     txt = []
    
#     with open(folder+ "/" + file, "r", encoding ="utf-8") as f:
#         txt = f.read()
    
#     lines = txt.strip("\n").split("\n")
#     print(f"going through lines, total lines in this file: {len(lines)}")
#     for l in lines:
#         elems = l.rstrip("\n").split(" : ")
#         sqamp = elems[-1]
#         amp = elems[-2]
#         data.append((amp, sqamp))


# for i in range(len(data) - 1):
#     if data[i] == data[i+1]:
#         print(f"duplicate found: {data[i]} instances found: {data.count(data[i])}")
        
# data = list(set(data))
# print(data[-1][-1], data[-1][-2], len(data) )

#--------------------------------------------------------

# def appit(value, applist):
#     if isinstance(value, list):
#         for item in value:
#             if item not in applist:
#                 applist.append(item)
#     elif value not in applist:
#         applist.append(value)
        


# with open("tokenizer/data/norm_amps_sqamps_splits.txt", "r") as f:
#     data = json.load(f)
    
# a, b = [], []
# for k,v in data.items():
#     print(f"Catch all count for {k}:")
#     camps, csqamps = 0, 0
#     for namps, sqamps in v:
#         outs = [catch_counter_amps(namps), catch_counter_sqamps(sqamps)]
#         camps += len(outs[0])
#         csqamps += len(outs[1])
#         appit(outs[0], a)
#         appit(outs[1], b)
#     print(f"\t AMPS: {camps}")
#     print(f"\t SQAMPS: {csqamps}")
    
# with open("tokenizer/data/rdata.txt", "w") as f:
#     s = {
#         "namps": a,
#         "nsqamps": b
#     }
#     json.dump(s, f)


# #shuffling it!
# rng = random.Random(45)
# rng.shuffle(data) #inplace shuffle

# #making splits
# idx1 = int(len(data) * 0.8)
# idx2 = idx1 + int(len(data) * 0.1)

# print(idx1, idx2)

# train = data[:idx1]
# val = data[idx1:idx2]
# test = data[idx2:]

# with open("tokenizer/data/splits.txt", "r") as f: #loading the data from the file itself
#     obj =  json.load(f)

# train, val, test = data["train"], data["val"], data["test"]
# print("\n\n")
# print(len(train), len(val), len(test))
# print(type(train), type(val), type(test))

# train_set, val_set, test_set = {tuple(x) for x in train}, {tuple(x) for x in val}, {tuple(x) for x in test}

# assert not (train_set & val_set)
# assert not (train_set & test_set)
# assert not (val_set & test_set)


