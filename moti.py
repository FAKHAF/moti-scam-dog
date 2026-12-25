"""Moti: a tiny scam sniffer. Plain Python, no libraries.
It is a Naive Bayes classifier: it counts words, then compares."""
import math, re
from collections import Counter

LOOKALIKES = str.maketrans("013457@$", "oieastas")

def words(text, clean=False):
    out = []
    for w in re.findall(r"[a-z0-9@$]+", text.lower()):
        if clean and re.search("[a-z]", w):    # fr33 becomes free
            w = w.translate(LOOKALIKES)
        out.append(w)
    return out

def load(*files):
    return [line.strip().split("|", 1) for f in files for line in open(f, encoding="utf8") if "|" in line]

class Moti:
    def __init__(self, clean=False):
        self.clean, self.count = clean, {"scam": Counter(), "safe": Counter()}

    def train(self, rows):
        for label, text in rows:
            self.count[label].update(words(text, self.clean))
        self.vocab = set(self.count["scam"]) | set(self.count["safe"])
        return self

    def smell(self, w):                        # above 0 smells like a scam
        if w not in self.vocab: return 0.0     # never seen it, no opinion
        chance = lambda k: (self.count[k][w] + 1) / (sum(self.count[k].values()) + len(self.vocab))
        return math.log(chance("scam") / chance("safe"))

    def sniff(self, text):
        score = sum(self.smell(w) for w in words(text, self.clean))
        return 1 / (1 + math.exp(-score))      # 0 = safe, 1 = scam

ASKS = re.compile(r"\b(money|rent|loan|transfer|password|pin|otp|bank details|card details|(send|share|tell)( me)?( the| your)? code)\b", re.I)

def check(moti, text):
    """The word score first, then one simple rule for messages that sound normal."""
    score = moti.sniff(text)
    if score > .6: return "scam", score
    if ASKS.search(text): return "call first", score
    return ("not sure" if score > .4 else "no scam words"), score
