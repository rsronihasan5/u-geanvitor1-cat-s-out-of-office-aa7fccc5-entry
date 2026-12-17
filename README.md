# Cat's Out-of-Office

![make.fun](https://img.shields.io/badge/make.fun-bounty-f97316)
![Python](https://img.shields.io/badge/python-3-stdlib_only-3776ab)
![License](https://img.shields.io/badge/license-MIT-green)

Entry for the make.fun bounty **Cat's Out-of-Office**:
https://make.fun/c/u-geanvitor1-cat-s-out-of-office-aa7fccc5

The funniest one-line out-of-office email auto-reply a cat leaves while
its owner is away on vacation:

> Auto-reply: My human returns Sunday. I reviewed your email from his
> warm laptop, found no tuna attached, marked it read with one paw, and
> scheduled it for deletion by sitting on Delete.

## Run

```sh
python3 main.py
```

Writes the line (185 characters, UTF-8, within the 1–200 character gate)
to `$OUTPUT_DIR/entry.txt`, or `/output/entry.txt` when `OUTPUT_DIR` is
unset. Standard library only; the output directory is created if missing
and never removed.

See [NOTES.md](NOTES.md) for the candidate lines and the judging bracket.
