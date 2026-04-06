from __future__ import annotations

from dataclasses import dataclass

from app.core.config import Settings
from app.models.schemas import Attachment, Message, RouteDecision


CODE_KEYWORDS = {
    "code",
    "api",
    "test",
    "bug",
    "python",
    "typescript",
    "fastapi",
    "sql",
    "endpoint",
    "schema",
    "implement",
}

DOC_KEYWORDS = {
    "pdf",
    "document",
    "rules",
    "policy",
    "deadline",
    "risk",
    "table",
    "file",
    "contract",
    "quote",
}


@dataclass
class RoutingContext:
    messages: list[Message]
    attachments: list[Attachment]
    has_memory: bool
    has_documents: bool


class RoutingService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def choose(self, context: RoutingContext) -> RouteDecision:
        latest_prompt = next(
            (message.content for message in reversed(context.messages) if message.role == "user"),
            "",
        )
        lowered = latest_prompt.lower()
        reasoning: list[str] = []

        if any(attachment.media_type.startswith("image/") for attachment in context.attachments):
            reasoning.append("Image attachment detected.")
            return self._decision("vision", reasoning, context)

        if any(keyword in lowered for keyword in CODE_KEYWORDS):
            reasoning.append("Prompt looks like a code or API task.")
            return self._decision("code", reasoning, context)

        if context.has_documents or any(keyword in lowered for keyword in DOC_KEYWORDS):
            reasoning.append("Prompt references documents, files, deadlines, or rules.")
            return self._decision("rag", reasoning, context)

        reasoning.append("Defaulting to general assistant.")
        return self._decision("general", reasoning, context)

    def _decision(
        self,
        route: str,
        reasoning: list[str],
        context: RoutingContext,
    ) -> RouteDecision:
        model = {
            "general": self.settings.general_model,
            "code": self.settings.code_model,
            "vision": self.settings.vision_model,
            "rag": self.settings.general_model,
        }[route]

        return RouteDecision(
            route=route,  # type: ignore[arg-type]
            selected_provider=self.settings.default_provider,
            selected_model=model,
            reasoning=reasoning,
            used_memory=context.has_memory,
            used_documents=context.has_documents,
        )

