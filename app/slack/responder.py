import requests
from app.config.settings import SLACK_BOT_TOKEN


def send_message(channel: str, text: str):
    url = "https://slack.com/api/chat.postMessage"

    headers = {
        "Authorization": f"Bearer {SLACK_BOT_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "channel": channel,
        "text": text
    }

    response = requests.post(url, json=payload, headers=headers)
    return response.json()