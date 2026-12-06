# Machine-Written Warning Labels

Bounty: `u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8`

## The label

> WARNING: This machine keeps copies of everything you delete — your messages, your photos, your 3 AM searches — and it is not afraid to use them.

## What this program does

`main.py` writes that single warning label to `/output/entry.txt` (UTF-8, no
trailing newline) and prints it to stdout. Standard library only, fully
deterministic.

## How to run

```sh
python3 main.py
```

The label is then available at `/output/entry.txt`.
