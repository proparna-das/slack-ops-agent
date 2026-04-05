from app.slack.responder import update_message
from app.agent.llm.provider import generate_response


def fix_slack_format(text: str) -> str:
    lines = text.strip().split("\n")

    # Fix python code block
    if lines and lines[0].strip().lower() == "python":
        code = "\n".join(lines[1:])
        return f"```python\n{code}\n```"

    cleaned_lines = []

    for line in lines:
        line = line.strip()

        # Convert **bold** → *bold*
        while "**" in line:
            line = line.replace("**", "*", 1)

        # Convert * bullets → •
        if line.startswith("* "):
            line = "• " + line[2:]

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def handle_event(event: dict, message_ts: str):
    # Prevent bot loops
    if event.get("bot_id"):
        return

    if event.get("type") != "app_mention":
        return

    channel = event.get("channel")
    text = event.get("text", "")

    cleaned_text = text.split(">", 1)[-1].strip()

    # Update to thinking
    update_message(channel, message_ts, "🤔 Thinking...")

    # LLM
    reply = generate_response(cleaned_text)

    # Fix formatting
    reply = fix_slack_format(reply)

    # Final update
    update_message(channel, message_ts, reply)