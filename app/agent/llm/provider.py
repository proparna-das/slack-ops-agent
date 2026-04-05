from app.config.settings import LLM_BACKEND, LLM_MODEL
from app.agent.llm.ollama import generate_ollama_response
from app.agent.llm.openrouter import generate_openrouter_response
# future
# from app.agent.llm.openrouter import generate_openrouter_response
# from app.agent.llm.openai import generate_openai_response
# from app.agent.llm.gemini import generate_gemini_response


def generate_response(prompt: str) -> str:
    if LLM_BACKEND == "ollama":
        return generate_ollama_response(LLM_MODEL, prompt)

    elif LLM_BACKEND == "openrouter":
        return generate_openrouter_response(prompt)

    elif LLM_BACKEND == "openai":
        raise NotImplementedError()

    elif LLM_BACKEND == "gemini":
        raise NotImplementedError()

    else:
        raise ValueError(f"Unsupported backend: {LLM_BACKEND}")