# How the workflow runs

1. **Task arrives over Telegram.** One message, plain language.
2. **Agent plans and executes.** Shell, files, web, and scheduled jobs,
   with the full session history in context — no summarization cliff.
3. **Background work continues.** Monitoring jobs run on a schedule and
   only report when something actually changes.
4. **Report with evidence.** Results come back with what was checked,
   not just a claim that it worked.
5. **Memory updated.** Decisions and outcomes are written to durable
   notes, so tomorrow's session starts from today's facts.

The 4M-token context is what makes steps 2–5 hold together over days
instead of hours.
