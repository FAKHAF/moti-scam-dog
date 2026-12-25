"""Writes the real results of moti.py into data.js for the video and the try page."""
import json
from moti import *
A=Moti().train(load("train.txt")); B=Moti(True).train(load("train.txt"))
ex=load("exam.txt"); T=["Free prize! Click now","Fr33 pr1ze! Cl1ck n0w","Hi mum, my phone broke. This is my new number. I need money for rent"]
d=dict(exam=[dict(label=l,text=t,score=round(A.sniff(t),4),scoreB=round(B.sniff(t),4)) for l,t in ex],
 tricks=[dict(text=t,before=A.sniff(t),after=B.sniff(t),smell=[(w,round(B.smell(w),2)) for w in words(t,True)]) for t in T],
 smell={w:round(A.smell(w),2) for w in sorted(A.vocab)}, count={k:dict(v) for k,v in B.count.items()})
open("data.js","w",encoding="utf8").write("window.MOTI="+json.dumps(d)+";\n")
for t in d["tricks"]: print(round(t["before"],3),round(t["after"],3),t["text"])
print([(w,d["smell"].get(w)) for w in "claim verify click cash home tomorrow night good class dinner".split()])
print("A right",sum((e["score"]>.5)==(e["label"]=="scam") for e in d["exam"]),"B right",sum((e["scoreB"]>.5)==(e["label"]=="scam") for e in d["exam"]))
