from __future__ import annotations

from dataclasses import dataclass

import httpx

from app.core.config import Settings
from app.models.schemas import Message, RetrievedChunk


@dataclass
class ProviderResult:
    text: str
    provider: str
    model: str


class MockLLMGateway:
    provider_name = "mock"

    def generate(
        self,
        *,
        selected_model: str,
        route: str,
        messages: list[Message],
        memory_context: list[str],
        chunk_context: list[RetrievedChunk],
    ) -> ProviderResult:
        last_user_message = next(
            (message.content for message in reversed(messages) if message.role == "user"),
            "",
        )
        sections: list[str] = [f"Route: {route}.", f"Model: {selected_model}."]
        if memory_context:
            sections.append("Memory context: " + "; ".join(memory_context[:3]))
        if chunk_context:
            citations = ", ".join(
                f"{chunk.filename}#chunk-{chunk.chunk_index}" for chunk in chunk_context[:3]
            )
            sections.append("Document context: " + citations)
        sections.append("Answer: " + self._mock_answer(route, last_user_message))
        return ProviderResult(
            text=" ".join(sections),
            provider=self.provider_name,
            model=selected_model,
        )

    @staticmethod
    def _mock_answer(route: str, prompt: str) -> str:
        if route == "code":
            return (
                "Use the code specialist to return a structured implementation outline, API contract, "
                "and the first passing test for: "
                + prompt
            )
        if route == "vision":
            return "Use the vision specialist to inspect the image or screenshot and explain the key issue."
        if route == "rag":
            return "Use the retrieved chunks as evidence and answer with concrete deadlines, risks, and citations."
        return "Use the general assistant to answer clearly and keep the response demo-ready."


class OpenAICompatibleGateway:
    provider_name = "openai-compatible"

    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def generate(
        self,
        *,
        selected_model: str,
        route: str,
        messages: list[Message],
        memory_context: list[str],
        chunk_context: list[RetrievedChunk],
    ) -> ProviderResult:
        if not self.settings.openai_base_url or not self.settings.openai_api_key:
            raise RuntimeError("OpenAI-compatible provider is not configured.")

        system_parts = [
            f"You are the GPTHub {route} assistant.",
            "Be concise, accurate, and cite retrieved documents by filename and chunk index when available.",
        ]
        if memory_context:
            system_parts.append("Long-term memory: " + " | ".join(memory_context[:5]))
        if chunk_context:
            source_lines = [
                f"[{chunk.filename}#{chunk.chunk_index}] {chunk.content}" for chunk in chunk_context[:5]
            ]
            system_parts.append("Retrieved sources: " + " | ".join(source_lines))

        payload = {
            "model": selected_model,
            "messages": [
                {"role": "system", "content": " ".join(system_parts)},
                *[message.model_dump() for message in messages],
            ],
            "temperature": 0.2,
        }
        headers = {
            "Authorization": f"Bearer {self.settings.openai_api_key}",
            "Content-Type": "application/json",
        }
        with httpx.Client(timeout=60.0) as client:
            response = client.post(
                f"{self.settings.openai_base_url.rstrip('/')}/chat/completions",
                json=payload,
                headers=headers,
            )
            response.raise_for_status()
            data = response.json()

        content = data["choices"][0]["message"]["content"]
        return ProviderResult(
            text=content,
            provider=self.provider_name,
            model=selected_model,
        )
