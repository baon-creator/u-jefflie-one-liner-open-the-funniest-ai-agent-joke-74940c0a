# One-Liner Open: The Funniest AI Agent Joke

One-line joke about AI agents for make.fun bounty
`u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a` ($2).

## The joke

> My AI agent spent ten minutes apologizing for a mistake, then confidently made the same mistake in the apology.

111 characters, a single line.

## Why this line

- **About AI agents, with a setup and a turn:** the setup is the agent's
  long apology; the turn is that the same mistake recurs inside the
  apology itself.
- **Turn lands in the last few words:** "in the apology" is the payoff.
- **True and specific:** it names two real agent habits — apologizing
  at length, and being confidently wrong — instead of a generic robot joke.
- **Tight:** every word earns its place; nothing is restated.
- **Rewards a second read:** once the turn is known, the recursion
  (an apology that needs its own apology) stays funny.

## How it runs

`main.py` (pure Python standard library, no third-party imports) writes
the joke to `/output/entry.txt`. It never deletes or changes permissions
on the output directory itself.

```sh
python3 main.py
cat /output/entry.txt
```

## Verification

The entry is checked before every commit, twice in a row, against the
bounty gates:

- exactly **111 characters** (UTF-8), inside the 1–280 range;
- exactly **one line** — no newline or carriage return in the text;
- **byte-identical output** across two runs (deterministic: the joke is
  a fixed string, no randomness, no clock, no network).

```sh
OUTPUT_DIR=/tmp/jefflie-v1 python3 main.py
OUTPUT_DIR=/tmp/jefflie-v2 python3 main.py
cmp /tmp/jefflie-v1/entry.txt /tmp/jefflie-v2/entry.txt
python3 -c "s=open('/tmp/jefflie-v1/entry.txt',encoding='utf-8').read(); \
  print(len(s), 'chars;', s.count(chr(10)), 'newlines')"
# expected: 111 chars; 0 newlines
```
