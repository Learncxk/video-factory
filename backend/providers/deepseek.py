"""DeepSeek LLM provider."""

import json
import httpx

from .base import LLMProvider
from ..config import DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL


class DeepSeekProvider(LLMProvider):
    """LLM provider using DeepSeek API."""

    def __init__(self):
        self.api_key = DEEPSEEK_API_KEY
        self.base_url = DEEPSEEK_BASE_URL
        self.model = "deepseek-chat"

    async def _call_api(self, system_prompt: str, user_prompt: str) -> str:
        """Call DeepSeek chat API."""
        if not self.api_key:
            raise ValueError("DEEPSEEK_API_KEY is not set")

        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(
                f"{self.base_url}/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": self.model,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                    "temperature": 0.8,
                    "max_tokens": 4096,
                },
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]

    async def generate_text(self, system_prompt: str, user_prompt: str) -> str:
        return await self._call_api(system_prompt, user_prompt)

    async def generate_json(self, system_prompt: str, user_prompt: str) -> dict:
        json_prompt = (
            "你只能输出严格的JSON，不要包含任何markdown标记、代码块标记或额外的解释。\n"
            + user_prompt
        )
        result = await self._call_api(system_prompt, json_prompt)
        # Clean potential markdown fences
        result = result.strip()
        if result.startswith("```"):
            result = result.split("\n", 1)[-1]
        if result.endswith("```"):
            result = result.rsplit("```", 1)[0]
        return json.loads(result.strip())
