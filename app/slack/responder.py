import requests
from app.config.settings import SLACK_BOT_TOKEN


def send_message(channel: str, text: str, thread_ts: str = None):
    url = "https://slack.com/api/chat.postMessage"

    headers = {
        "Authorization": f"Bearer {SLACK_BOT_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "channel": channel,
        "text": text
    }

    if thread_ts:
        payload["thread_ts"] = thread_ts

    return requests.post(url, json=payload, headers=headers).json()

def update_message(channel: str, ts: str, text: str):
    url = "https://slack.com/api/chat.update"

    headers = {
        "Authorization": f"Bearer {SLACK_BOT_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "channel": channel,
        "ts": ts,
        "text": text
    }

    return requests.post(url, json=payload, headers=headers).json()