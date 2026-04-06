from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import router
from app.core.config import get_settings
from app.db.base import Base
from app.db.session import create_session_factory
from app.services.audio import AudioService
from app.services.chat import ChatService
from app.services.demo import demo_scenarios
from app.services.embeddings import SimpleEmbeddingService
from app.services.ingest import DocumentService
from app.services.memory import MemoryService
from app.services.providers import MockLLMGateway, OpenAICompatibleGateway
from app.services.routing import RoutingService


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    session_factory = create_session_factory(settings)
    engine = session_factory.kw["bind"]
    Base.metadata.create_all(bind=engine)

    embeddings = SimpleEmbeddingService(dimensions=settings.embedding_dimensions)
    memory_service = MemoryService(session_factory=session_factory, embeddings=embeddings)
    document_service = DocumentService(session_factory=session_factory, embeddings=embeddings)
    routing_service = RoutingService(settings=settings)
    audio_service = AudioService(settings=settings)
    mock_gateway = MockLLMGateway()
    openai_gateway = OpenAICompatibleGateway(settings=settings)
    chat_service = ChatService(
        routing_service=routing_service,
        memory_service=memory_service,
        document_service=document_service,
        mock_gateway=mock_gateway,
        openai_gateway=openai_gateway,
        settings=settings,
    )

    app.state.services = {
        "settings": settings,
        "memory_service": memory_service,
        "document_service": document_service,
        "routing_service": routing_service,
        "audio_service": audio_service,
        "chat_service": chat_service,
        "demo_scenarios": demo_scenarios(),
    }
    yield


app = FastAPI(title="GPTHub MVP API", version="0.1.0", lifespan=lifespan)
app.include_router(router)

