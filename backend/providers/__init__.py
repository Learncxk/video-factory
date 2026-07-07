"""Provider factory."""

from .base import LLMProvider
from .mock import MockProvider
from .deepseek import DeepSeekProvider
from .openai_compatible import OpenAICompatibleProvider
from ..config import LLM_PROVIDER


def get_provider() -> LLMProvider:
    """Get the configured LLM provider."""
    if LLM_PROVIDER == "deepseek":
        return DeepSeekProvider()
    elif LLM_PROVIDER == "openai_compatible":
        return OpenAICompatibleProvider()
    else:
        return MockProvider()
