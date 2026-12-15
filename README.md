# dnlebsa — 24/7 Telegram Agent on SubQ Savant

A personal agent that runs around the clock on a small VPS and is reachable over Telegram, with SubQ Savant (`subq-savant-latest`) as its primary model since December 6, 2026.

## Why Savant

- **4M-token context.** Long, multi-day working sessions stay coherent without forced summarization or restarting. The agent keeps the full thread of a task in view and just keeps working.
- **Cheap enough to leave on.** At $0.10 per 1M input tokens, an always-on agent is economically viable on a small VPS: 14.6M tokens of earlier usage cost about $0.28.
- **Fast enough to chat with.** Replies feel conversational, not batch-processed.

## Setup

- Runtime: Hermes agent on a 4GB VPS
- Primary model: `subq-savant-latest` via the SubQ API
- Interface: Telegram bot (private, single user)
- The agent handles daily tasks end to end — research, monitoring, follow-ups, reminders — and reports back over Telegram

## Entry

Built for the SubQ Contextmaxxing Competition, Best Agent Workflow category.
X post: https://x.com/Mencarialasan3/status/2132656375767683092
#BuiltWithSavant
