# Current state

Snapshot of the running system, December 15, 2026.

## Runtime

- Host: small VPS, 4GB RAM, always on
- Agent: Hermes, Telegram gateway connected
- Primary model: `subq-savant-latest` since December 6, 2026
- Authorized user: single private user over Telegram

## What is running

- Daily task handling over Telegram: research, drafting, follow-ups
- Scheduled background checks that report only on change
- Durable memory notes updated by the agent itself
- Long sessions held in one context instead of being summarized away

## Usage observed

- Early usage block: 14.6M tokens, about $0.28 at $0.10/1M input
- Free launch period ended December 14, 2026; the agent keeps running
  on paid credit because the per-token cost stays in cents

## Known limits

- Single user by design; not a multi-tenant service
- No public demo endpoint; the Telegram bot is private
- If the VPS restarts, the gateway supervisor must be relaunched
