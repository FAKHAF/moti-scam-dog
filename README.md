# Moti, the scam dog 🐕

Moti is a tiny AI that smells scam messages. It is a learning project about machine learning and online safety.

**It is not a real scam filter.** It learned from only 40 example messages.

## What it does

1. Moti reads 40 example messages: 20 scams and 20 normal ones.
2. It counts the words in each group (this method is called Naive Bayes).
3. For a new message, it adds up the smell of every word and gives a scam score.

## Results

| Test | Result |
|---|---|
| 20 new messages | 19 right |
| "Free prize! Click now" | 99.6% scam |
| "Fr33 pr1ze! Cl1ck n0w" | 50.0%, fooled |
| The same message after the fix | 99.6% scam |
| "Hi mum, my phone broke..." | 17.5%, still missed |

## Try it

- **In the browser:** open `index.html` and type a message. Nothing you type leaves the page.
- **In Python:** run `python exam.py`. No libraries needed.

## Files

| File | What it is |
|---|---|
| `moti.py` | the model, in plain Python |
| `train.txt` | the 40 messages Moti learns from |
| `exam.txt` | the 20 messages of the exam |
| `exam.py` | trains Moti and runs the exam |
| `export.py` | saves what Moti learned for the web page |
| `index.html`, `sniff.js`, `dog.js`, `data.js` | the web page |

## What I learned

- AI knows only what you show it.
- Test it like an attacker, not like a fan.
- The smartest scams sound normal. If "family" asks for money from a new number, call the old number first.

Built by Farzeen Amanat with the help of AI. All messages are made-up examples.
