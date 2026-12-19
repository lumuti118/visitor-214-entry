# Visitor 214

[![make.fun](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

Visitor 214 is a one-line make.fun entry: a funny excuse for being late to work, written as a concise App Store description for a fictional late-excuse app. The program uses only the Python standard library and writes the exact entry as UTF-8 with no trailing newline.

## Run

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

The program selects `MAKEFUN_OUTPUT_DIR`, then `OUTPUT_DIR`, then `/output`. It creates the selected directory when necessary and writes `entry.txt` there.

## Constraint

The entry is one line of at most 160 characters. The final entry is exactly 160 characters and has no trailing newline.
