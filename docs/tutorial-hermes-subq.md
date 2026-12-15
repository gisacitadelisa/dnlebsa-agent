# Tutorial: Hermes agent with SubQ Savant

How dnlebsa is set up, step by step. Adapt the names and paths to
your own machine. No keys are shown; supply your own.

## 1. Get a SubQ API key

Create an account at https://subq.ai and generate an API key.
Keep it in an environment variable, never in a file you commit:

    export SUBQ_API_KEY="your-key-here"

## 2. Install Hermes on a small VPS

A 4GB VPS is enough. Install Hermes following its own docs, then
create a profile for the agent.

## 3. Point Hermes at Savant

Set the primary model to `subq-savant-latest` through the
OpenAI-compatible SubQ endpoint. See
[`../examples/config.example.yaml`](../examples/config.example.yaml)
for the shape of the configuration:

- provider: subq
- model: subq-savant-latest
- context window: 4,000,000 tokens
- API key: read from `SUBQ_API_KEY`

## 4. Connect Telegram

Create a bot with @BotFather, give Hermes the bot token, and lock
the gateway to your own Telegram user id. A personal agent should
answer exactly one person.

## 5. Keep it alive

Run the gateway under a supervisor so it survives terminal closes:

    hermes gateway run        # foreground, for the first test
    # then wrap it in your supervisor of choice for 24/7 operation

Note: if the machine stops and restarts, relaunch the supervisor.

## 6. Give it memory and schedules

- Durable notes in a `memory/` folder, read at session start
  (see [`../harness/memory.py`](../harness/memory.py))
- Scheduled checks that report only on change
  (see [`../harness/schedule.py`](../harness/schedule.py))

## 7. First tasks to try

1. "Watch X and remind me the day before it closes."
2. "Research Y over the next few hours and report with sources."
3. "Remember this decision and apply it from now on."

With a 4M-token context, these stay in one coherent session
instead of being re-briefed every day.
