import threading
from fastapi import APIRouter, Request
from app.handlers.message_handler import handle_event
from app.slack.responder import send_message

router = APIRouter()
processed_events = set()


@router.post("/slack/events")
async def slack_events(request: Request):
    body = await request.json()

    if body.get("type") == "url_verification":
        return {"challenge": body.get("challenge")}

    event_id = body.get("event_id")

    if event_id in processed_events:
        return {"ok": True}

    processed_events.add(event_id)

    if body.get("type") == "event_callback":
        event = body.get("event", {})

        if event.get("type") == "app_mention":
            channel = event.get("channel")
            thread_ts = event.get("ts")

            # instant response
            initial = send_message(channel, "⏳ Processing...", thread_ts=thread_ts)
            message_ts = initial.get("ts")

            # background processing
            threading.Thread(
                target=handle_event,
                args=(event, message_ts)
            ).start()

    return {"ok": True}