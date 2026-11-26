import os, json, random
from .tokenizer_sqamp_v2 import *
from .tokenizer_amps_v1 import *
from .n_amps import *
import matplotlib.pyplot as plt
import numpy as np
import ast
from collections import Counter

folder = "DATA/SYMBA - Test Data/SYMBA - Test Data"
files = os.listdir(folder)

pats = ["i", "_u", "m_[a-z]+", r"s_\d+", "reg_prop", r"g\^\d+", r"\^", r"\+", "-", "/", r"\*", r"\(-\d+\)", r"\(\d+\)", r"\(", r"\)", r"\d+",  r"\s+"]

reg_pat = "|".join(pats)

# pattern = re.compile(f"(?P<reg_pats>{reg_pat})|(?P<other>.)")

# pats2 = [r"L_\d+", r"S_\d+", r"F_\d+", r"C_\d+", r"A_\d+", r"g\^\d+", r"p_\d+", "b_", "_v", "_u", r"\(-\d+\)",  r"\(", r"\)", r"\{", r"\}",  r"\d+" , "%", r"\+",  ",", r"\*", r"\^", "-", "_", "/", r"\\", "T_C_10_","reg_prop",  "gamma_",  "m_[a-z]+", "[A-Za-z]+", r"\s+"]
# reg_pats2 = "|".join(pats2)





# -----------------(G7)

# amp_vocab, sqamp_vocab = {}, {}
# amp_unks = []
# sqamp_unks = []

# def appit(value, applist, appdict):
#     if isinstance(value, dict):
#         appdict.update(value)
#     elif isinstance(value, list):
#         for item in value:
#             if item not in applist:
#                 applist.append(item)
#     elif value not in applist:
#         applist.append(value)
        
    
# def fvocab():
#     global amp_vocab, sqamp_vocab

#     with open("tokenizer/data/splits.txt", "r") as f:
#         obj = json.load(f)["train"]
        
#     for amp, sqamp in obj:
#         outs = [build_vocab_amps(normalize(amp), "tokenizer/data/amp_vocab.txt"), build_vocab_sqamps(sqamp, "tokenizer/data/sqamp_vocab.txt")]
#         # outs = [build_vocab_amps(normalize(amp), "tokenizer/data/amp_vocab.txt")]
#         appit(outs[0], amp_unks, amp_vocab)
#         appit(outs[1], sqamp_unks, sqamp_vocab)
        
#     print(type(obj), len(obj))
    
# fvocab()

# # print(amp_vocab, sqamp_vocab)
# with open("tokenizer/data/rdata.txt", "w") as f:
#     serializeable = {
#         "amp_unks": amp_unks,
#         "sqamp_unks": sqamp_unks
#     }
#     json.dump(serializeable, f)

# print("done!")

#----------------------------------

# with open("tokenizer/data/splits.txt", "r") as f:
#     obj = json.load(f)
    
# val, test = obj["val"], obj["test"]

# data = [val, test]
# famps, fsqamps = [], []

# c = Counter()
# for i, d in enumerate(data):
#     for amp, sqamp in d:
#         eamp = encode_amps(normalize(amp))
#         a = decode_amps(eamp[0]) == normalize(amp)
#         b = decode_sqamps(encode_sqamps(sqamp)) == sqamp
        
#         if not (a and b):
#             if not a:
#                 famps.append(normalize(amp))
#             else:
#                 fsqamps.append(sqamp)


# print(famps)
# print(fsqamps) 
        
# s = "1/2*i*g*(g*m_d*(T_C_10_{%A_1,%C_1,%C_2}*T_C_10_{%A_2,%C_3,%C_1}*G_{F_1,%A_2,%L_1}(p_3)^(*)*G_{F_1,%A_1,+%L_1}(p_4)^(*) + -T_C_10_{%A_1,%C_3,%C_4}*T_C_10_{%A_2,%C_4,%C_2}*G_{F_1,%A_2,%L_2}(p_3)^(*)*G_{F_1,%A_1,+%L_2}(p_4)^(*))*d_{F_2,%C_2,%S_1}(p_1)_u*d_{F_1,%C_3,%S_1}(p_2)_v^(*) + -g*m_d*(T_C_10_{%A_3,%C_5,%C_6}*T_C_10_{%A_4,%C_7,%C_5}*G_{F_1,%A_4,%L_3}(p_3)^(*)*G_{F_1,%A_3,+%L_3}(p_4)^(*) + -T_C_10_{%A_3,%C_7,%C_8}*T_C_10_{%A_4,%C_8,%C_6}*G_{F_1,%A_4,%L_4}(p_3)^(*)*G_{F_1,%A_3,+%L_4}(p_4)^(*))*d_{F_2,%C_6,%S_2}(p_1)_u*d_{F_1,%C_7,%S_2}(p_2)_v^(*) + -g*p_4_%L_5*gamma_{+%L_5,%S_3,%S_4}*(T_C_10_{%A_5,%C_9,%C_10}*T_C_10_{%A_6,%C_11,%C_9}*G_{F_1,%A_6,%L_6}(p_3)^(*)*G_{F_1,%A_5,+%L_6}(p_4)^(*) + -T_C_10_{%A_5,%C_11,%C_12}*T_C_10_{%A_6,%C_12,%C_10}*G_{F_1,%A_6,%L_7}(p_3)^(*)*G_{F_1,%A_5,+%L_7}(p_4)^(*))*d_{F_2,%C_10,%S_4}(p_1)_u*d_{F_1,%C_11,%S_3}(p_2)_v^(*) + -g*p_4_%L_5*gamma_{+%L_5,%S_5,%S_6}*(T_C_10_{%A_7,%C_13,%C_14}*T_C_10_{%A_8,%C_15,%C_13}*G_{F_1,%A_8,%L_8}(p_3)^(*)*G_{F_1,%A_7,+%L_8}(p_4)^(*) + -T_C_10_{%A_7,%C_15,%C_16}*T_C_10_{%A_8,%C_16,%C_14}*G_{F_1,%A_8,%L_9}(p_3)^(*)*G_{F_1,%A_7,+%L_9}(p_4)^(*))*d_{F_2,%C_14,%S_6}(p_1)_u*d_{F_1,%C_15,%S_5}(p_2)_v^(*) + g*p_1_%L_10*gamma_{%L_11,%S_7,%S_8}*(T_C_10_{%A_9,%C_17,%C_18}*T_C_10_{%A_10,%C_19,%C_17}*G_{F_1,%A_10,+%L_10}(p_3)^(*)*G_{F_1,%A_9,+%L_11}(p_4)^(*) + -T_C_10_{%A_9,%C_19,%C_20}*T_C_10_{%A_10,%C_20,%C_18}*G_{F_1,%A_10,+%L_10}(p_3)^(*)*G_{F_1,%A_9,+%L_11}(p_4)^(*))*d_{F_2,%C_18,%S_8}(p_1)_u*d_{F_1,%C_19,%S_7}(p_2)_v^(*) + g*p_2_%L_10*gamma_{%L_11,%S_9,%S_10}*(T_C_10_{%A_11,%C_21,%C_22}*T_C_10_{%A_12,%C_23,%C_21}*G_{F_1,%A_12,+%L_10}(p_3)^(*)*G_{F_1,%A_11,+%L_11}(p_4)^(*) + -T_C_10_{%A_11,%C_23,%C_24}*T_C_10_{%A_12,%C_24,%C_22}*G_{F_1,%A_12,+%L_10}(p_3)^(*)*G_{F_1,%A_11,+%L_11}(p_4)^(*))*d_{F_2,%C_22,%S_10}(p_1)_u*d_{F_1,%C_23,%S_9}(p_2)_v^(*) + g*p_4_%L_12*gamma_{%L_11,%S_11,%S_12}*(T_C_10_{%A_13,%C_25,%C_26}*T_C_10_{%A_14,%C_27,%C_25}*G_{F_1,%A_14,+%L_12}(p_3)^(*)*G_{F_1,%A_13,+%L_11}(p_4)^(*) + -T_C_10_{%A_13,%C_27,%C_28}*T_C_10_{%A_14,%C_28,%C_26}*G_{F_1,%A_14,+%L_12}(p_3)^(*)*G_{F_1,%A_13,+%L_11}(p_4)^(*))*d_{F_2,%C_26,%S_12}(p_1)_u*d_{F_1,%C_27,%S_11}(p_2)_v^(*) + -g*p_1_%L_11*gamma_{%L_13,%S_13,%S_14}*(T_C_10_{%A_15,%C_29,%C_30}*T_C_10_{%A_16,%C_31,%C_29}*G_{F_1,%A_16,+%L_13}(p_3)^(*)*G_{F_1,%A_15,+%L_11}(p_4)^(*) + -T_C_10_{%A_15,%C_31,%C_32}*T_C_10_{%A_16,%C_32,%C_30}*G_{F_1,%A_16,+%L_13}(p_3)^(*)*G_{F_1,%A_15,+%L_11}(p_4)^(*))*d_{F_2,%C_30,%S_14}(p_1)_u*d_{F_1,%C_31,%S_13}(p_2)_v^(*) + -g*p_2_%L_11*gamma_{%L_13,%S_15,%S_16}*(T_C_10_{%A_17,%C_33,%C_34}*T_C_10_{%A_18,%C_35,%C_33}*G_{F_1,%A_18,+%L_13}(p_3)^(*)*G_{F_1,%A_17,+%L_11}(p_4)^(*) + -T_C_10_{%A_17,%C_35,%C_36}*T_C_10_{%A_18,%C_36,%C_34}*G_{F_1,%A_18,+%L_13}(p_3)^(*)*G_{F_1,%A_17,+%L_11}(p_4)^(*))*d_{F_2,%C_34,%S_16}(p_1)_u*d_{F_1,%C_35,%S_15}(p_2)_v^(*) + -g*p_1_%L_11*gamma_{%L_13,%S_17,%S_18}*(T_C_10_{%A_19,%C_37,%C_38}*T_C_10_{%A_20,%C_39,%C_37}*G_{F_1,%A_20,+%L_13}(p_3)^(*)*G_{F_1,%A_19,+%L_11}(p_4)^(*) + -T_C_10_{%A_19,%C_39,%C_40}*T_C_10_{%A_20,%C_40,%C_38}*G_{F_1,%A_20,+%L_13}(p_3)^(*)*G_{F_1,%A_19,+%L_11}(p_4)^(*))*d_{F_2,%C_38,%S_18}(p_1)_u*d_{F_1,%C_39,%S_17}(p_2)_v^(*) + -g*p_2_%L_11*gamma_{%L_13,%S_19,%S_20}*(T_C_10_{%A_21,%C_41,%C_42}*T_C_10_{%A_22,%C_43,%C_41}*G_{F_1,%A_22,+%L_13}(p_3)^(*)*G_{F_1,%A_21,+%L_11}(p_4)^(*) + -T_C_10_{%A_21,%C_43,%C_44}*T_C_10_{%A_22,%C_44,%C_42}*G_{F_1,%A_22,+%L_13}(p_3)^(*)*G_{F_1,%A_21,+%L_11}(p_4)^(*))*d_{F_2,%C_42,%S_20}(p_1)_u*d_{F_1,%C_43,%S_19}(p_2)_v^(*) + g*p_4_%L_11*gamma_{%L_13,%S_21,%S_22}*(T_C_10_{%A_23,%C_45,%C_46}*T_C_10_{%A_24,%C_47,%C_45}*G_{F_1,%A_24,+%L_13}(p_3)^(*)*G_{F_1,%A_23,+%L_11}(p_4)^(*) + -T_C_10_{%A_23,%C_47,%C_48}*T_C_10_{%A_24,%C_48,%C_46}*G_{F_1,%A_24,+%L_13}(p_3)^(*)*G_{F_1,%A_23,+%L_11}(p_4)^(*))*d_{F_2,%C_46,%S_22}(p_1)_u*d_{F_1,%C_47,%S_21}(p_2)_v^(*))/(m_d^2 + s_12 + 1/2*reg_prop)"

# unks = encode_amps(normalize(s))[1]
# print(unks)

# famps, fsqamps = [], []
# faunks, fsqunks = [], []
# c = 0
# for amp, sqamp in obj:
#     eamp = encode_amps(normalize(amp))
#     a = decode_amps(eamp[0]) == normalize(amp)
#     b = decode_sqamps(encode_sqamps(sqamp)) == sqamp
    
#     if not (a and b):
#         famps.append(amp)
#         fsqamps.append(sqamp)
#         c+=1
 


# print("\n")
# print(len(famps))
# print(len(fsqamps))
# print(c)

# with open("tokenizer/data/rdata.txt", "w") as f:
#     serializeable = {
#         "famps": famps,
#         "fsqamps": fsqamps
#     }
#     json.dump(serializeable, f)



#----------------------------------

# def plothist(x, cutoff, title, xtitle, ytitle):
#     plt.hist(x, bins = 100)
#     plt.axvline(cutoff, color="red", linestyle="--")
#     plt.title(title)
#     plt.xlabel(xtitle)
#     plt.ylabel(ytitle)
#     plt.yscale("log")
#     plt.show()

# CUT_AMP, CUT_SQ = 300, 264
# def keep(amp, sqamp):
#     global amp_rejs, sqamp_rejs 
#     a, s = len(amp) <= CUT_AMP , len(sqamp) <= CUT_SQ
#     if not a: amp_rejs += 1
#     if not s: sqamp_rejs += 1
        
#     return True if (a and s) else False

# with open("tokenizer/data/splits.txt", "r") as f:
#     obj = json.load(f)

# ds = [obj["train"], obj["val"], obj["test"]]
# data_dict, names = {}, ["train", "val", "test"]

# for i, d in enumerate(ds):
#     t_count = len(d)
#     tok_amps_lens, tok_sqamps_lens = [], []
#     data, drop_count = [], 0
#     amp_rejs, sqamp_rejs = 0,0
#     for amp, sqamp in d:
#         #normalize amps
#         norm_amps = normalize(amp)
#         #tokenize amps , swamps
#         tok_amps, tok_sqamps = encode_amps(norm_amps)[0], encode_sqamps(sqamp)
#         tok_amps_lens.append(len(tok_amps))
#         tok_sqamps_lens.append(len(tok_sqamps))
#         #use cutoff to drop examples
#         if  keep(tok_amps, tok_sqamps):
#             data.append([norm_amps, sqamp])
#         else:
#             drop_count += 1    

#         #save remaining examples..., check if saved...
        
#     # with open("tokenizer/data/norm_amps_sqamps_splits.txt", "w") as f:
#     # json.dump(data, f) #can be a dict like for the splits befoer...
#     data_dict[names[i]] = data
#     print(
#         f"Split {i}: dropped {drop_count}/{t_count} "
#         f"({drop_count / t_count:.2%})"
#         f"{[amp_rejs, sqamp_rejs]}"
#     )

#     plothist(tok_amps_lens, CUT_AMP,  "AMP LENGTH vs FREQ", "AMP LEN", "FREQ")
#     plothist(tok_sqamps_lens, CUT_SQ, "SQAMP LENGTH vs FREQ", "SQAMP LEN", "FREQ")

#     with open("tokenizer/data/norm_amps_sqamps_splits.txt", "w") as f:
#         json.dump(data_dict, f) #can be a dict like for the splits befoer...


# for k,v in data_dict.items():
#     print(len(data_dict[k]))
#----------------------------------



# vocab = {}
# def fvocab():
#     global vocab
    

#     with open("tokenizer/data/norm_amps.txt", "r") as f:
#         obj = json.load(f)["norm_amps"]
        
#     # for _, sqamp in obj[-3:]:
#     #     vocab = build_vocab(sqamp, "tokenizer/data/sqamp_vocab.txt")

#     print(type(obj), len(obj))
    
# fvocab()

# print(vocab)

# tok_row_lens = []
# for file in files:
#     txt = []
    
#     with open(folder+ "/" + file, "r", encoding ="utf-8") as f:
#         txt = f.read()
    
#     lines = txt.strip("\n").split("\n")
#     print(f"going through lines, total lines in this file: {len(lines)}")
#     for l in lines:
#         elems = l.rstrip("\n").split(" : ")
#         amp = encode(normalize(elems[-2]))[0]
#         tok_row_lens.append(len(amp))


# plt.hist(tok_row_lens, bins=100)
# plt.title("FREQ vs TOK_LENS")
# plt.xlabel("TOK LENS")
# plt.ylabel("FREQ")
# plt.yscale("log")
# plt.show()
# print(tok_row_lens)

# def tokenize(s):
#     return [(m.lastgroup, m.group()) for m in re.finditer(reg_pat, s)]


# catch_count = 0
# catch_token = Counter()



# with open("tokenizer/data/norm_amps.txt", "r") as f:
#     obj = json.load(f)["norm_amps"]
    

# s = "1/2*i*g*(g*m_d*(T_C_10_{%A_1,%C_1,%C_2}*T_C_10_{%A_2,%C_3,%C_1}*G_{F_1,%A_2,%L_1}(p_3)^(*)*G_{F_1,%A_1,+%L_1}(p_4)^(*) + -T_C_10_{%A_1,%C_3,%C_4}*T_C_10_{%A_2,%C_4,%C_2}*G_{F_1,%A_2,%L_2}(p_3)^(*)*G_{F_1,%A_1,+%L_2}(p_4)^(*))*d_{F_2,%C_2,%S_1}(p_1)_u*d_{F_1,%C_3,%S_1}(p_2)_v^(*) + -g*m_d*(T_C_10_{%A_3,%C_5,%C_6}*T_C_10_{%A_4,%C_7,%C_5}*G_{F_1,%A_4,%L_3}(p_3)^(*)*G_{F_1,%A_3,+%L_3}(p_4)^(*) + -T_C_10_{%A_3,%C_7,%C_8}*T_C_10_{%A_4,%C_8,%C_6}*G_{F_1,%A_4,%L_4}(p_3)^(*)*G_{F_1,%A_3,+%L_4}(p_4)^(*))*d_{F_2,%C_6,%S_2}(p_1)_u*d_{F_1,%C_7,%S_2}(p_2)_v^(*) + -g*p_4_%L_5*gamma_{+%L_5,%S_3,%S_4}*(T_C_10_{%A_5,%C_9,%C_10}*T_C_10_{%A_6,%C_11,%C_9}*G_{F_1,%A_6,%L_6}(p_3)^(*)*G_{F_1,%A_5,+%L_6}(p_4)^(*) + -T_C_10_{%A_5,%C_11,%C_12}*T_C_10_{%A_6,%C_12,%C_10}*G_{F_1,%A_6,%L_7}(p_3)^(*)*G_{F_1,%A_5,+%L_7}(p_4)^(*))*d_{F_2,%C_10,%S_4}(p_1)_u*d_{F_1,%C_11,%S_3}(p_2)_v^(*) + -g*p_4_%L_5*gamma_{+%L_5,%S_5,%S_6}*(T_C_10_{%A_7,%C_13,%C_14}*T_C_10_{%A_8,%C_15,%C_13}*G_{F_1,%A_8,%L_8}(p_3)^(*)*G_{F_1,%A_7,+%L_8}(p_4)^(*) + -T_C_10_{%A_7,%C_15,%C_16}*T_C_10_{%A_8,%C_16,%C_14}*G_{F_1,%A_8,%L_9}(p_3)^(*)*G_{F_1,%A_7,+%L_9}(p_4)^(*))*d_{F_2,%C_14,%S_6}(p_1)_u*d_{F_1,%C_15,%S_5}(p_2)_v^(*) + g*p_1_%L_10*gamma_{%L_11,%S_7,%S_8}*(T_C_10_{%A_9,%C_17,%C_18}*T_C_10_{%A_10,%C_19,%C_17}*G_{F_1,%A_10,+%L_10}(p_3)^(*)*G_{F_1,%A_9,+%L_11}(p_4)^(*) + -T_C_10_{%A_9,%C_19,%C_20}*T_C_10_{%A_10,%C_20,%C_18}*G_{F_1,%A_10,+%L_10}(p_3)^(*)*G_{F_1,%A_9,+%L_11}(p_4)^(*))*d_{F_2,%C_18,%S_8}(p_1)_u*d_{F_1,%C_19,%S_7}(p_2)_v^(*) + g*p_2_%L_10*gamma_{%L_11,%S_9,%S_10}*(T_C_10_{%A_11,%C_21,%C_22}*T_C_10_{%A_12,%C_23,%C_21}*G_{F_1,%A_12,+%L_10}(p_3)^(*)*G_{F_1,%A_11,+%L_11}(p_4)^(*) + -T_C_10_{%A_11,%C_23,%C_24}*T_C_10_{%A_12,%C_24,%C_22}*G_{F_1,%A_12,+%L_10}(p_3)^(*)*G_{F_1,%A_11,+%L_11}(p_4)^(*))*d_{F_2,%C_22,%S_10}(p_1)_u*d_{F_1,%C_23,%S_9}(p_2)_v^(*) + g*p_4_%L_12*gamma_{%L_11,%S_11,%S_12}*(T_C_10_{%A_13,%C_25,%C_26}*T_C_10_{%A_14,%C_27,%C_25}*G_{F_1,%A_14,+%L_12}(p_3)^(*)*G_{F_1,%A_13,+%L_11}(p_4)^(*) + -T_C_10_{%A_13,%C_27,%C_28}*T_C_10_{%A_14,%C_28,%C_26}*G_{F_1,%A_14,+%L_12}(p_3)^(*)*G_{F_1,%A_13,+%L_11}(p_4)^(*))*d_{F_2,%C_26,%S_12}(p_1)_u*d_{F_1,%C_27,%S_11}(p_2)_v^(*) + -g*p_1_%L_11*gamma_{%L_13,%S_13,%S_14}*(T_C_10_{%A_15,%C_29,%C_30}*T_C_10_{%A_16,%C_31,%C_29}*G_{F_1,%A_16,+%L_13}(p_3)^(*)*G_{F_1,%A_15,+%L_11}(p_4)^(*) + -T_C_10_{%A_15,%C_31,%C_32}*T_C_10_{%A_16,%C_32,%C_30}*G_{F_1,%A_16,+%L_13}(p_3)^(*)*G_{F_1,%A_15,+%L_11}(p_4)^(*))*d_{F_2,%C_30,%S_14}(p_1)_u*d_{F_1,%C_31,%S_13}(p_2)_v^(*) + -g*p_2_%L_11*gamma_{%L_13,%S_15,%S_16}*(T_C_10_{%A_17,%C_33,%C_34}*T_C_10_{%A_18,%C_35,%C_33}*G_{F_1,%A_18,+%L_13}(p_3)^(*)*G_{F_1,%A_17,+%L_11}(p_4)^(*) + -T_C_10_{%A_17,%C_35,%C_36}*T_C_10_{%A_18,%C_36,%C_34}*G_{F_1,%A_18,+%L_13}(p_3)^(*)*G_{F_1,%A_17,+%L_11}(p_4)^(*))*d_{F_2,%C_34,%S_16}(p_1)_u*d_{F_1,%C_35,%S_15}(p_2)_v^(*) + -g*p_1_%L_11*gamma_{%L_13,%S_17,%S_18}*(T_C_10_{%A_19,%C_37,%C_38}*T_C_10_{%A_20,%C_39,%C_37}*G_{F_1,%A_20,+%L_13}(p_3)^(*)*G_{F_1,%A_19,+%L_11}(p_4)^(*) + -T_C_10_{%A_19,%C_39,%C_40}*T_C_10_{%A_20,%C_40,%C_38}*G_{F_1,%A_20,+%L_13}(p_3)^(*)*G_{F_1,%A_19,+%L_11}(p_4)^(*))*d_{F_2,%C_38,%S_18}(p_1)_u*d_{F_1,%C_39,%S_17}(p_2)_v^(*) + -g*p_2_%L_11*gamma_{%L_13,%S_19,%S_20}*(T_C_10_{%A_21,%C_41,%C_42}*T_C_10_{%A_22,%C_43,%C_41}*G_{F_1,%A_22,+%L_13}(p_3)^(*)*G_{F_1,%A_21,+%L_11}(p_4)^(*) + -T_C_10_{%A_21,%C_43,%C_44}*T_C_10_{%A_22,%C_44,%C_42}*G_{F_1,%A_22,+%L_13}(p_3)^(*)*G_{F_1,%A_21,+%L_11}(p_4)^(*))*d_{F_2,%C_42,%S_20}(p_1)_u*d_{F_1,%C_43,%S_19}(p_2)_v^(*) + g*p_4_%L_11*gamma_{%L_13,%S_21,%S_22}*(T_C_10_{%A_23,%C_45,%C_46}*T_C_10_{%A_24,%C_47,%C_45}*G_{F_1,%A_24,+%L_13}(p_3)^(*)*G_{F_1,%A_23,+%L_11}(p_4)^(*) + -T_C_10_{%A_23,%C_47,%C_48}*T_C_10_{%A_24,%C_48,%C_46}*G_{F_1,%A_24,+%L_13}(p_3)^(*)*G_{F_1,%A_23,+%L_11}(p_4)^(*))*d_{F_2,%C_46,%S_22}(p_1)_u*d_{F_1,%C_47,%S_21}(p_2)_v^(*))/(m_d^2 + s_12 + 1/2*reg_prop)"

# p , u = encode(s)
# q,u = encode("".join(re.findall(reg_pats2, s)[:300]))
# print(encode(s))

# namps = [namp for namp in obj]
# print(len(namps))
# o  = []
# for namp in namps:
#     p , u = encode(namp)

# print(q)
# print(u)

# norm_amps = nor


# import re
# from collections import Counter


# closed_vocab = {
#     "<PAD>":0,
#     "<UNK>":1,
#     "<EOS>":9
    
# }

# pattern = re.compile(f"(?P<general_pats>{reg_pats2})|(?P<other>.)")


# with open("tokenizer/data/norm_amps.txt", "r") as fp:
#         obj = json.load(fp)


# def tokenize(s):
#     return [(m.lastgroup, m.group()) for m in pattern.finditer(s)]


# catch_count = 0
# catch_chars = Counter()
# amps = [a[0] for a in obj]
# for amp in amps: 
#     for kind, tok in tokenize(amp):
#         if kind == "other":
#             catch_count += 1
#             catch_chars[tok] += 1
            
# print(catch_count)
# print(catch_chars.most_common(20))
    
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


# with open("tokenizer/data/norm_amps.txt", "w") as fp:
#     norm_amps = [normalize(amp) for amp in amps]
#     serializeable = {
#         kind: {f"{name}_{num}":count for (name, num), count in mapping.items()} 
#         if kind!="F" else mapping 
#         for kind, mapping in seen.items()
#         }
#     obj = {
#         "norm_amps": norm_amps,
#         "seen_str": str(seen)
#     }
    
#     json.dump(obj, fp)







# -----------------(Gredoing)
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

# print(normalize(amps[0]))
# print(seen)

# def scramble(s):
#     return re.sub(r"(%\\?[A-Za-z]+_|[{,][ijkl]_)(\d+)", lambda m: m.group(1) + str(int(m.group(2))*78+89), s)

# bad = len([i for i, amp in enumerate(amps) if normalize(amp)!= normalize(scramble(amp))])
# print("scramble failures:", (bad))

# norm = [normalize(a) for a in amps]
# print("done:", len(norm), "strings, unique after normalizing:", len(set(norm)))

# -----------------(G6)

# import re
# from collections import Counter

# tok = re.compile(
#     r"(\+?)(%?)(\\?)([A-Za-z]+)_(\d+)"
# )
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
#     if len(name) == 1 and name.isupper():
#         return "C"
#     if len(name) == 1 and name.islower():
#         return "A"
#     raise ValueError(f"Unknown index prefix {name}")


# def normalize(s):
#     global seen 
#     seen = {}
    
#     def repl_index(m):
#         plus, pct, bs, name, num = m.groups()
#         if not pct and s[m.start() - 1] not in "{,":
#             return m.group(0)    
#         k = kind(pct, bs, name)
#         d = seen.setdefault(k, {})
#         key = num if k == "F" else (name, num) 
#         if key not in d:
#             d[key] = len(d) + 1
        
#         return f"{plus}{pct}{k}_{d[key]}"
    
    
#     return tok.sub(repl_index, s)
 


# # 1. look at one result
# print(normalize(amps[0]))

# # 2. scramble every number consistently, then normalize both
# def scramble(s):
#     return re.sub(r"(%\\?[A-Za-z]+_|[{,][ijkl]_)(\d+)",
#                   lambda m: m.group(1) + str(int(m.group(2)) * 7 + 3), s)

# bad = [i for i, a in enumerate(amps) if normalize(a) != normalize(scramble(a))]
# print("scramble failures:", len(bad))

# # 3. no errors across the whole dataset
# norm = [normalize(a) for a in amps]
# print("done:", len(norm), "strings, unique after normalizing:", len(set(norm)))


# print(seen)

# def normalize(amp):
#     counts = {}


    
# -----------------(G5)

# for f in files:
#     with open(folder + "/" + f, "r") as fp:
#         txt = fp.read()
#         lines = txt.strip("\n").split("\n")
#         for i, l in enumerate(lines):
#             sqamp = str(l.split(" : ")[-1])
#             print(f"{fp.name.split('/')[-1]} : {i+1} :: {len(encode(sqamp))}")
    

# with open("tokenizer/data/splits.txt", "r") as f:
#     data = json.load(f)


# tok_row_lens = {}
# for name, d in data.items():
#     # print(f"working with: {name}")
#     tok_row_lens[name]  = []
#     for t in d:
#         tok_row_lens[name].append(len(encode(t[-1])))
        
# # print(len(tok_row_lens))        

# row_lens = tok_row_lens["train"]

# def cutoff(value, data):
#     count = 0
#     for x in data:
#         if len(encode(x[-1])) > value:
#             count+=1
    
#     return count / len(data), count


# cutoff_vals = [264, 350, 400, 800]
# splits = ["train", "val", "test"]

# for s in splits:
#     for i in cutoff_vals:
#         info = cutoff(i, data[s])
#         print(f"In {s} for cutoff value: {i} drop rate is: {info[0]} with count {info[1]} ")
    
# print(len(row_lens))
# print(row_lens)

# plt.hist(row_lens, bins=100)
# plt.xlabel("tok seq lens")
# plt.ylabel("counts")
# plt.title("TOKEN SEQ LENGTH DISTRIBUTION")
# # plt.yscale("log")
# plt.show()


# -----------------(building vocab from train split, and other G4 stuff)
# with open("tokenizer/data/splits.txt", "r") as f:
#     train_data = json.load(f)["train"]
    
# for t in train_data:
#     build_vocab(t[-1],"tokenizer/data/vocab.txt" )
# print("vocab built!")

# with open("tokenizer/data/splits.txt", "r") as f:
#     data = json.load(f)
#     print(type(data["val"]), len(data["val"]))
#     print(data["val"][-1])

# with open("tokenizer/data/splits.txt", "r") as f:
#     data = json.load(f)
#     val_data = data["val"]
#     test_data = data["test"]

# sfiles  = ["tokenizer/data/val_unks.txt" , "tokenizer/data/test_unks.txt"]
# vdata = []
# for t in val_data:
#     tokens  = encode(t[-1])
#     vdata.append(tokens)

# with open(sfiles[0], "w") as f:
#     json.dump(
#         vdata, f
#     )
#     print("val data encoded")

# with open(sfiles[0], "r") as f:
#     data = json.load(f)
#     print(len(data))

# tdata = []
# for t in test_data:
#     tokens  = encode(t[-1])
#     tdata.append(tokens)

# with open(sfiles[1], "w") as f:
#     json.dump(
#         tdata, f
#     )
#     print("test data encoded")
    

info = {}
# for f in sfiles:
#     file = f.split("/")[-1]
#     count = 0
#     print("in the loop")
#     with open(f, "r") as f:
#         data = json.load(f)
    
#     for l in data:
#         c = l.count(vocab["<UNK>"])
#         count += c

#     info[file] = count

# o =  encode("theman is here the man is where")
# print(o)
# p  = o.count(vocab["<UNK>"])

# print(p)





# -----------------(dedup and split!)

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

# with open("tokenizer/data/amps_sqamps.txt", "w") as f:
#     json.dump(data, f)


# with open("tokenizer/data/amps_sqamps.txt", "r") as f:
#     data = json.load(f)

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

# train, val, test = obj["train"], obj["val"], obj["test"]
# print("\n\n")
# print(len(train), len(val), len(test))
# print(type(train), type(val), type(test))

# train_set, val_set, test_set = {tuple(x) for x in train}, {tuple(x) for x in val}, {tuple(x) for x in test}

# assert not (train_set & val_set)
# assert not (train_set & test_set)
# assert not (val_set & test_set)



#------------------------- (build vocab)


# def fvocab():
#     for file in files:
#         txt = ""
#         with open(folder + "/" + file, "r") as f:
#             txt = f.read()
            
#         lines = txt.strip("\n").split("\n")
#         for l in lines:
#             sqamp = l.split(" : ")[-1]
#             build_vocab(sqamp)

#     return vocab

# vocab = fvocab()
# print(vocab)

# with open("tokenizer/data/vocab.txt", "w") as f:
#     f.write(f"{vocab}")





# #-------------------------------------------
# # pats = ["i", "_u", "m_[a-z]+", r"s_\d+", "reg_prop", r"g\^\d+", r"\^2",  r"\^4", r"\^", r"\+", "-", "/", r"\*", r"\(-\d+\)", r"\(\d+\)", r"\d*"]

# # pats = 


# # s = """-1/144*g^4*((-16)*m_d^2*m_u^2 + (-8)*m_d^2*s_12 + (-8)*s_14*s_23 + (-8)*s_13*s_24 + (-8)*m_u^2*s_34)*(m_u^2 + s_12 + 1/2*reg_prop)^(-2) + 1/16*i*g^2*(i*g^2*((-16)*m_d^2*m_u^2 + (-8)*m_d^2*s_12 + (-8)*s_14*s_23 + (-8)*s_13*s_24 + (-8)*m_u^2*s_34)/(m_u^2 + s_12 + 1/2*reg_prop) + 32/9*i*g^2*(m_d^2*m_u^2 + 1/2*m_d^2*s_12 + 1/2*s_14*s_23 + 1/2*s_13*s_24 + 1/2*m_u^2*s_34)/(m_u^2 + s_12 + 1/2*reg_prop))/(m_u^2 + s_12 + 1/2*reg_prop)"""


# # PAT = r""""""






# #------------------------------------
# # txt = ""

# # with open(folder + "/" + file, "r", encoding="utf-8") as f:
# #     txt = f.read()

# # lines = txt.strip("\n").split("\n")

# # sqamp = []
# # for l in lines:
# #     elems = l.split(" : ")
# #     sqamp.append(elems[-1])


# # print(sqamp)



# #-------------------------------------
# # for file in files:
# #     txt = []
    
# #     with open(folder+ "/" + file, "r", encoding ="utf-8") as f:
# #         txt = f.read()
    
# #     lines = txt.strip("\n").split("\n")
# #     data = {file: len(lines)}

# #     for l in lines:
# #         elems = l.rstrip("\n").split(" : ")
# #         if len(elems) != 4:
# #            data |= { "No 4 fields": lines.index(l) } 


# #     info.append(data)
    
# # # print(info)
# # for i in info:
# #     if len(i) > 1:
# #         print(i)



# #----------
# # file = "QCD-2-to-2-diag-TreeLevel-0.txt"
# # with open(folder+ "/" + file, "r", encoding ="utf-8") as f:
# #     txt = f.read()
    
# # lines = txt.strip("\n").split("\n")
# # a = []

# # for l in lines:
# #     line = l.strip("\n").split(" : ")
# #     a.append(len(line))
    
# # print(min(a))

# import json

# with open("tokenizer/data/vocab.txt", "w") as f:
#     obj ={'<BOS>': 1, '<EOS>': 2, '<PAD>': 0, '<UNK>': 3, 'g': 4, 'i': 5, 'reg_prop': 6, '\\+': 7, '-': 8, '\\*': 9, '/': 10, '^': 11, '\\(': 12, '\\)': 13, '1': 15, '144': 16, '*': 17, 'g^4': 18, '(': 19, '(-16)': 20, 'm_d': 21, '2': 22, 'm_u': 23, ' + ': 24, '(-8)': 25, 's_12': 26, 's_14': 27, 's_23': 28, 's_13': 29, 's_24': 30, 's_34': 31, ')': 32, '(-2)': 33, '16': 34, 'g^2': 35, '32': 36, '9': 37, 'm_s': 38, 'm_t': 39, 'm_c': 40, 'm_b': 41, '27': 42, '1728': 43, '128': 44, '64': 45, '960': 46, '864': 47, '(-128)': 48, '(-4)': 49, '(-2048)': 50, '1024': 51, '512': 52, '480': 53, '(-1024)': 54, '(-64)': 55, '8': 56, '2304': 57, '(-224)': 58, '576': 59, '4': 60, '7': 61, '18': 62, '448': 63, '112': 64, '224': 65, '17': 66, '896': 67, '288': 68, '3': 69, '256': 70, '6': 71, '12': 72, '96': 73, '48': 74, '192': 75, '5': 76, '24': 77, '640': 78}
#     json.dump(obj, f)