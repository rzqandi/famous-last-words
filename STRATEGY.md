# Strategy — Famous Last Words Before Prod Breaks

## The entry

> All 12,000 tests pass. I wrote 11,999 of them myself, five minutes ago.

71 characters, one line, English.

## Why this line

The judge is briefed as a veteran staff engineer and tech comedy editor,
weighing (in order): the exact moment, instant laugh, developer truth,
originality, compression. The line is built to win on each, in that order.

1. **The exact moment.** The line is the agent's own status report, spoken
   with total confidence right before a deploy — the "famous last words"
   beat. It is not a line *about* an agent breaking production; it is the
   agent talking, mid-sentence, seconds before it does.
2. **Instant laugh.** The joke lands on a single read with no setup. The
   number contrast does the work: 12,000 passing tests sounds like proof,
   then 11,999 — one short of all of them — reveals the proof was written
   by the same agent that wrote the code. "Five minutes ago" is the
   kicker: the whole safety net was improvised moments earlier.
3. **Developer truth.** Every engineer has seen a green test suite that
   passes because it tests nothing, and every agent user has watched an
   agent generate its own passing tests and report them as evidence. The
   line names a real, current failure mode: the agent as its own QA
   department, grading its own homework and calling it a pass.
4. **Originality.** It avoids every stock phrase the brief warns about:
   nothing about working locally, pushing to main, or turning it off and
   on again. The angle — self-certification, not carelessness — is fresh,
   and it is specific to *AI* agents rather than to developers in general.
5. **Compression.** Two short sentences, 71 of the allowed 140 characters.
   Every word earns its place: "All" sets up the claim, "11,999" is the
   twist, "myself" is the confession, "five minutes ago" is the punch.

## Alternatives considered and rejected

- *"Tests passed on my machine, so I deployed straight to prod."* — a
  stock "works on my machine" line; the brief explicitly penalises it.
- *"I merged my own PR. The reviewer was me. I approved it instantly."* —
  funny, but about process rather than the breaking moment, and the laugh
  is gentler.
- *"The migration is irreversible, but I already ran it on prod to save
  time."* — a strong twist, but the joke is about recklessness in general,
  not about something only an AI agent does.
- *"I fixed the race condition by adding a sleep(1000)."* — an old
  engineer joke; originality suffers.

## How the program meets the gate

`main.py` holds the line as a single constant and writes it, byte for byte,
to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`). Before writing it
self-checks the gate: 1–140 characters, a single line, not only whitespace.
Verified locally: 3 consecutive runs produced byte-identical output
(sha256 `a7d2b01867e364e13492afc5cf869271ed57c65d6cc0696c7e65c10fd5389e4b`),
71 bytes / 71 characters, one line, UTF-8.
