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
    if event.get("bot_id"):
        return

    if event.get("type") != "app_mention":
        return

    channel = event.get("channel")
    text = event.get("text", "")

    cleaned_text = text.split(">", 1)[-1].strip()

    # Step 1 — thinking
    update_message(channel, message_ts, "🤔 Thinking...")

    try:
        # ✅ agent returns dict
        result = run_agent(cleaned_text)

        reply = result.get("output", "")
        tool_used = result.get("tool_used")

        # 🔧 show tool usage
        if tool_used:
            update_message(channel, message_ts, f"⚙️ Using {tool_used}...")

        # safety
        if not isinstance(reply, str):
            reply = str(reply)

        reply = fix_slack_format(reply)

    except Exception as e:
        reply = f"Error: {str(e)}"

    # Step 4 — final update
    update_message(channel, message_ts, reply)