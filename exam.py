"""Trains Moti, gives the exam, then plays the hacker."""
from moti import Moti, load

moti = Moti().train(load("train.txt"))
fixed = Moti(clean=True).train(load("train.txt"))
exam = load("exam.txt")
missed = [text for label, text in exam if (moti.sniff(text) > 0.5) != (label == "scam")]

print("Trained on", len(load("train.txt")), "messages")
print("Exam:", len(exam) - len(missed), "/", len(exam), "right")
for text in missed: print("Missed:", text[:22] + "...")
print()
for text in ("Free prize! Click now", "Fr33 pr1ze! Cl1ck n0w"):
    print(text, f"{moti.sniff(text):6.1%}")
print("After the fix        ", f"{fixed.sniff(text):6.1%}")
