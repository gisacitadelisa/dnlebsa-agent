# Demo harness

A minimal, runnable version of the dnlebsa workflow: one growing
context, tool calls (`remember`, `report`), and a final report —
the same shape the real 24/7 agent uses, small enough to read in
one sitting.

## Run

Dry-run (no key needed, prints the exact API requests):

    python3 harness/agent.py "Plan a 3-day monitoring task"

Live against SubQ Savant:

    SUBQ_API_KEY=... python3 harness/agent.py "Your task here"

The design point is the context: with Savant's 4M-token window the
message list simply keeps growing across steps and days. There is
no summarization step, no context-reset ritual — the failure mode
that breaks most always-on agents is designed out.

## Pieces

- `agent.py` — the loop: growing context, tool calls, final report
- `memory.py` — durable markdown notes, loaded whole at session start
- `schedule.py` — background checks that report only on change
- `../examples/demo-transcript.md` — an illustrative multi-day session
