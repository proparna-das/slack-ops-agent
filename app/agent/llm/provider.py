from app.config.settings import LLM_BACKEND, LLM_MODEL
from app.agent.llm.ollama import generate_ollama_response
from app.agent.llm.openrouter import generate_openrouter_response


def generate_response(prompt: str) -> str:
    if LLM_BACKEND == "ollama":
        return generate_ollama_response(LLM_MODEL, prompt)

    elif LLM_BACKEND == "openrouter":
        return generate_openrouter_response(prompt)

    elif LLM_BACKEND == "openai":
        raise NotImplementedError("OpenAI not implemented")

    elif LLM_BACKEND == "gemini":
        raise NotImplementedError("Gemini not implemented")

    else:
        raise ValueError(f"Unsupported backend: {LLM_BACKEND}")