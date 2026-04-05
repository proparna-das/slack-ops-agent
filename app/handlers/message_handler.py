import time

from app.slack.responder import update_message
from app.agent.agent import run_agent


def fix_slack_format(text: str) -> str:
    lines = text.strip().split("\n")

    if lines and lines[0].strip().lower() == "python":
        code = "\n".join(lines[1:])
        return f"```python\n{code}\n```"

    cleaned_lines = []

    for line in lines:
        line = line.strip()

        while "**" in line:
            line = line.replace("**", "*", 1)

        if line.startswith("* "):
            line = "• " + line[2:]

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def handle_event(event: dict, message_ts: str):
    print(event)
    if event.get("bot_id"):
        return

    event_type = event.get("type")
    text = event.get("text", "")

    # print(event)  # debug (keep for now)

    # ✅ FILTER LOGIC (IMPORTANT)
    if event_type == "app_mention":
        pass  # always allow

    elif event_type == "message":
        # allow ONLY thread replies
        if not event.get("thread_ts"):
            return

    else:
        return

    channel = event.get("channel")

    cleaned_text = text.split(">", 1)[-1].strip()

    # ✅ memory key
    thread_ts = event.get("thread_ts") or event.get("ts")

    # Step 1 — thinking
    update_message(channel, message_ts, "Thinking...")

    try:
        result = run_agent(cleaned_text, thread_ts)

        reply = result.get("output", "")
        tool_used = result.get("tool_used")

        # Step 2 — tool usage
        if tool_used:
            update_message(channel, message_ts, f"Tool Called [{tool_used}]...")
            time.sleep(0.8)

        if not isinstance(reply, str):
            reply = str(reply)

        reply = fix_slack_format(reply)

        # Step 3 — final response
        update_message(channel, message_ts, reply)

    except Exception as e:
        update_message(channel, message_ts, f"❌ Error: {str(e)}")