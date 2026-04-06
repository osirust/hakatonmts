from __future__ import annotations

from app.models.schemas import ChatRequest, ChatResponse
from app.services.providers import MockLLMGateway, OpenAICompatibleGateway
from app.services.routing import RoutingContext, RoutingService


class ChatService:
    def __init__(
        self,
        *,
        routing_service: RoutingService,
        memory_service,
        document_service,
        mock_gateway: MockLLMGateway,
        openai_gateway: OpenAICompatibleGateway,
        settings,
    ) -> None:
        self.routing_service = routing_service
        self.memory_service = memory_service
        self.document_service = document_service
        self.mock_gateway = mock_gateway
        self.openai_gateway = openai_gateway
        self.settings = settings

    def chat(self, payload: ChatRequest) -> ChatResponse:
        last_user_message = next(
            (message.content for message in reversed(payload.messages) if message.role == "user"),
            "",
        )
        retrieved_memory = self.memory_service.search(
            user_id=payload.user_id,
            query=last_user_message,
            project_id=payload.project_id,
            top_k=payload.top_k_memory or self.settings.memory_top_k,
        )
        retrieved_chunks = self.document_service.search(
            user_id=payload.user_id,
            query=last_user_message,
            project_id=payload.project_id,
            top_k=payload.top_k_documents or self.settings.document_top_k,
        )

        route = self.routing_service.choose(
            RoutingContext(
                messages=payload.messages,
                attachments=payload.attachments,
                has_memory=bool(retrieved_memory),
                has_documents=bool(retrieved_chunks),
            )
        )

        gateway = self.mock_gateway
        if not self.settings.enable_mock_llm and self.settings.openai_base_url and self.settings.openai_api_key:
            gateway = self.openai_gateway
            route.selected_provider = gateway.provider_name

        provider_result = gateway.generate(
            selected_model=route.selected_model,
            route=route.route,
            messages=payload.messages,
            memory_context=[item.content for item in retrieved_memory],
            chunk_context=retrieved_chunks,
        )

        route.selected_provider = provider_result.provider
        route.selected_model = provider_result.model

        return ChatResponse(
            route=route,
            response=provider_result.text,
            retrieved_memory=retrieved_memory,
            retrieved_chunks=retrieved_chunks,
        )

