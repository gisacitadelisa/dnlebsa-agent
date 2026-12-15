# dnlebsa — 24/7 Telegram Agent on SubQ Savant

A personal agent that runs around the clock on a small VPS and is reachable over Telegram, with SubQ Savant (`subq-savant-latest`) as its primary model since December 6, 2026.

This is not a demo built for a hackathon weekend. It is a working agent used every day: it takes tasks over Telegram, works on them for hours or days, monitors things in the background, and reports back with verified results.

## Why Savant

- **4M-token context.** Long, multi-day working sessions stay coherent without forced summarization or restarting. The agent keeps the full thread of a task in view — instructions, tool results, corrections, decisions — and just keeps working. Context rot is the usual failure mode of always-on agents; a 4M window removes it from the daily experience.
- **Cheap enough to leave on.** At $0.10 per 1M input tokens, an always-on agent is economically viable on a small VPS: 14.6M tokens of earlier usage cost about $0.28.
- **Fast enough to chat with.** Replies feel conversational, not batch-processed.

## Architecture

```mermaid
flowchart LR
    U[User on Telegram] -->|task| H[Hermes agent<br/>4GB VPS, 24/7]
    H -->|primary model| S[SubQ Savant<br/>subq-savant-latest<br/>4M-token context]
    H --> M[(Memory notes)]
    H --> J[Scheduled checks]
    J -->|report on change| U
    H -->|report with evidence| U
```


```
Telegram (phone) ──► Hermes agent (4GB VPS, 24/7)
                          │
                          ├─ primary model: subq-savant-latest (SubQ API)
                          ├─ tools: shell, files, web, scheduled jobs
                          ├─ memory: persistent notes across sessions
                          └─ reports back over Telegram with evidence
```

- **Runtime:** Hermes agent on a 4GB VPS
- **Primary model:** `subq-savant-latest` via the SubQ API (OpenAI-compatible)
- **Interface:** Telegram bot, private, single authorized user
- **Memory:** durable notes the agent reads and updates itself, so decisions survive restarts

## What it does daily

- Research and monitoring tasks that run for hours, with progress reports
- Scheduled checks (prices, deadlines, service health) that only speak up when something changes
- Long document and code work where the full history matters
- Follow-ups across days: the agent remembers what was decided and why

## Demo harness

[`harness/agent.py`](harness/agent.py) is a minimal runnable version of the workflow — one growing context, tool calls, memory notes, final report. See [`harness/README.md`](harness/README.md). Dry-run needs no key; live mode reads `SUBQ_API_KEY` from the environment.

## Example configuration

See [`examples/config.example.yaml`](examples/config.example.yaml). No keys are included; the API key is supplied through an environment variable.

## Tutorial

[`docs/tutorial-hermes-subq.md`](docs/tutorial-hermes-subq.md) walks through setting up a Hermes agent on SubQ Savant, step by step.

## Current state

See [`docs/status.md`](docs/status.md) for a snapshot of the running system as of December 15, 2026.

## Cost notes

See [`docs/cost.md`](docs/cost.md) for the usage math behind leaving the agent on all day.

## Entry

Built for the SubQ Contextmaxxing Competition, Best Agent Workflow category.
X post: https://x.com/Mencarialasan3/status/2132656375767683092
#BuiltWithSavant

## FAQ

**Why does a 4M-token context matter for an agent?**
Always-on agents fail by forgetting: instructions, tool results and
decisions fall out of a small window and get summarized away. With
4M tokens, a multi-day session simply stays in view.

**What does it cost to leave running?**
At $0.10 per 1M input tokens, observed usage of 14.6M tokens cost
about $0.28. The bill is cents, not dollars per task.

**Is it safe?**
The Telegram gateway answers exactly one authorized user. API keys
live in environment variables, never in this repo.

**Can I run the demo without a key?**
Yes. `python3 harness/agent.py` runs in dry-run mode and prints the
exact requests it would send.
