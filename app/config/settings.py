from dotenv import load_dotenv
import os

load_dotenv()

# Slack
SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
SLACK_SIGNING_SECRET = os.getenv("SLACK_SIGNING_SECRET")

# LLM backend selector
LLM_BACKEND = os.getenv("LLM_BACKEND", "ollama")
LLM_MODEL = os.getenv("LLM_MODEL", "gemma4:e4b")

# OpenRouter
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "")

# OpenAI (future)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "")

# Gemini (future)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "")


def validate_settings():
    missing = []

    # Required always
    if not SLACK_BOT_TOKEN:
        missing.append("SLACK_BOT_TOKEN")

    if not SLACK_SIGNING_SECRET:
        missing.append("SLACK_SIGNING_SECRET")

    # Backend-specific validation
    if LLM_BACKEND == "openrouter":
        if not OPENROUTER_API_KEY:
            missing.append("OPENROUTER_API_KEY")
        if not OPENROUTER_MODEL:
            missing.append("OPENROUTER_MODEL")

    if LLM_BACKEND == "openai":
        if not OPENAI_API_KEY:
            missing.append("OPENAI_API_KEY")
        if not OPENAI_MODEL:
            missing.append("OPENAI_MODEL")

    if LLM_BACKEND == "gemini":
        if not GEMINI_API_KEY:
            missing.append("GEMINI_API_KEY")
        if not GEMINI_MODEL:
            missing.append("GEMINI_MODEL")

    if missing:
        raise ValueError(f"Missing required env variables: {', '.join(missing)}")