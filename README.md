# All I Had Left

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

A phone at 3% battery gets one sentence. It spends it on the
charger it loved, the 4,000 screenshots nobody will miss, and a
defense of that final "k" -- not laziness, just an empty tank.

## The sentence

> At 3%, tell my charger I loved it, delete my 4,000 screenshots, and know my last 'k' wasn't low effort — it was all I had left.

127 characters, inside the 140-character cap, one sentence.

## How it runs

```sh
python3 main.py
```

`main.py` checks the sentence before shipping it: non-empty, a
single line, exactly one sentence-ending punctuation mark, and
no longer than the cap. It then writes the sentence to
`/output/entry.txt` where the judge reads it, or to a local
`output/entry.txt` when that folder is unavailable, and prints
a short report. Standard library only; nothing to install.

## Bounty

Entered in make.fun's "Your Phone at 3%: A One-Line Comedy
Contest":
https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b

MIT licensed; see `LICENSE`.

The charger has been told. It knew.
