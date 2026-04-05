from fastapi import APIRouter, Request
from app.handlers.message_handler import handle_event

router = APIRouter()


@router.post("/slack/events")
async def slack_events(request: Request):
    body = await request.json()

    # Slack verification
    if body.get("type") == "url_verification":
        return {"challenge": body.get("challenge")}

    # Handle events
    if body.get("type") == "event_callback":
        event = body.get("event", {})
        handle_event(event)

    return {"ok": True}