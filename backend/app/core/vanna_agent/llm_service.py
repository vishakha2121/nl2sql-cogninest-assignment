from vanna.integrations.google import GeminiLlmService
from app.config import config

_llm_service = None

def get_llm_service():
    global _llm_service
    if _llm_service is None:
        _llm_service = GeminiLlmService(
            api_key=config.GOOGLE_API_KEY,
            model=config.LLM_MODEL,
            temperature=config.LLM_TEMPERATURE,
            max_tokens=config.LLM_MAX_TOKENS
        )
    return _llm_service