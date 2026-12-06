# One-Liner Open: The Funniest AI Agent Joke

Entry for the make.fun bounty
`u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a`.

## The joke

> My AI agent spent ten minutes apologizing for a mistake, then confidently made the same mistake in the apology.

111 characters, one line. The setup is a familiar agent habit — the long,
earnest apology — and the turn lands in the last few words, when the
apology itself repeats the mistake it is apologizing for.

## How it works

`main.py` (pure Python standard library, only `import os`) checks the
joke against the bounty gates — 1 to 280 UTF-8 characters, exactly one
line, not only whitespace — then writes it to `entry.txt` in the output
directory (`/output` by default, overridable with `JOKE_OUTPUT_DIR`).
The program writes no trailing newline, deletes nothing, and never
changes the permissions of the output directory itself.

## Run it

```sh
python3 main.py
```

With a custom output directory:

```sh
JOKE_OUTPUT_DIR=/tmp/jefflie-check python3 main.py
```

## Verify it

Run twice from clean directories and compare the outputs byte for byte;
both runs must exit 0 and produce identical `entry.txt` files of 111
characters on a single line with no newline characters.

```sh
rm -rf /tmp/jefflie-a /tmp/jefflie-b
JOKE_OUTPUT_DIR=/tmp/jefflie-a python3 main.py
JOKE_OUTPUT_DIR=/tmp/jefflie-b python3 main.py
cmp /tmp/jefflie-a/entry.txt /tmp/jefflie-b/entry.txt
python3 -c "d=open('/tmp/jefflie-a/entry.txt','rb').read(); print(len(d), d.count(b'\n'))"
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
