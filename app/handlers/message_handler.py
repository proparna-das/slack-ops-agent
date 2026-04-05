from app.slack.responder import send_message
from app.agent.llm.provider import generate_response

def handle_event(event: dict):
    if event.get("type") == "app_mention":
        channel = event.get("channel")
        text = event.get("text", "")

        cleaned_text = text.split(">", 1)[-1].strip()

        # Send to LLM
        reply = generate_response(cleaned_text)

        send_message(channel, reply)