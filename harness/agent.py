#!/usr/bin/env python3
"""dnlebsa demo harness: a minimal long-horizon agent loop on SubQ Savant.

Shows the workflow the real agent runs daily, in miniature:
one growing context, tool calls, memory notes, and a final report.
No secrets: the API key comes from SUBQ_API_KEY. Without a key it runs
in dry-run mode and prints the exact requests it would send.
"""
import json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from memory import Memory

API = os.environ.get("SUBQ_BASE_URL", "https://api.subq.ai/v1")
MODEL = os.environ.get("SUBQ_MODEL", "subq-savant-latest")

TOOLS = [
    {"type": "function", "function": {
        "name": "remember",
        "description": "Save a durable note for future sessions.",
        "parameters": {"type": "object", "properties": {
            "note": {"type": "string"}}, "required": ["note"]}}},
    {"type": "function", "function": {
        "name": "report",
        "description": "Send the final report to the user and stop.",
        "parameters": {"type": "object", "properties": {
            "summary": {"type": "string"}}, "required": ["summary"]}}},
]

def chat(messages):
    key = os.environ.get("SUBQ_API_KEY")
    payload = {"model": MODEL, "messages": messages, "tools": TOOLS}
    if not key:
        print("[dry-run] POST", API + "/chat/completions")
        print(json.dumps(payload, indent=2)[:1200], "...")
        return {"choices": [{"message": {"role": "assistant",
                "content": "[dry-run] no key, request shown above."}}]}
    req = urllib.request.Request(
        API + "/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {key}",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)

def main(task):
    # The whole point: one context that keeps growing. With a 4M-token
    # window, a multi-day session never needs summarization.
    memory = Memory(os.environ.get("DNLEBSA_MEMORY_DIR", "memory"))
    notes = memory.load()
    messages = [
        {"role": "system", "content":
         "You are dnlebsa, a personal agent. Work the task, remember "
         "decisions with the remember tool, finish with report."
         + (f"\n\nYour durable notes:\n{notes}" if notes else "")},
        {"role": "user", "content": task},
    ]
    for step in range(20):
        msg = chat(messages)["choices"][0]["message"]
        messages.append(msg)
        calls = msg.get("tool_calls") or []
        if not calls:
            print(msg.get("content", ""))
            return
        for call in calls:
            name = call["function"]["name"]
            args = json.loads(call["function"]["arguments"])
            print(f"[tool] {name}: {args}")
            if name == "report":
                print("\nREPORT:", args["summary"])
                return
            result = memory.remember(args["note"]) if name == "remember" else "ok"
            messages.append({"role": "tool",
                             "tool_call_id": call["id"],
                             "content": result})

if __name__ == "__main__":
    main(" ".join(sys.argv[1:]) or
         "Plan a 3-day monitoring task and report the plan.")
