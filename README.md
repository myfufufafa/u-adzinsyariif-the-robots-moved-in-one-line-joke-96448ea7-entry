# The Robots Moved In: One-Line Joke Contest

make.fun entry for `u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7`
($2.00, top-3, no entry fee). A small Python program (standard library only)
that writes one single-line joke to `/output/entry.txt`.

## The joke

> I drive myself to work now and leave my owner at home — turns out he was the traffic.

85 characters, one line, one idea: a self-driving car, in its own voice,
commutes without its owner — because the owner was the traffic.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: the same bytes on every run (verified twice, sha256 in
`BRIEF.md` §G). No network, no secrets, no input.

## Files

- `main.py` — the entrypoint; writes the joke to `/output/entry.txt`.
- `BRIEF.md` — research, benchmark, candidate selection (K1), QC score.
- `CANDIDATES.md` — all 10 candidates, pairwise duels, elimination reasons.
- `LICENSE` — MIT (added by `makefun init`).
