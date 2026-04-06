from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field


class Message(BaseModel):
    role: Literal["system", "user", "assistant", "tool"] = "user"
    content: str


class Attachment(BaseModel):
    name: str
    media_type: str
    document_id: int | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class RouteDecision(BaseModel):
    route: Literal["general", "code", "vision", "rag"]
    selected_provider: str
    selected_model: str
    reasoning: list[str]
    used_memory: bool = False
    used_documents: bool = False


class MemoryItemCreate(BaseModel):
    user_id: str
    project_id: str | None = None
    session_id: str | None = None
    kind: str = "fact"
    content: str
    metadata: dict[str, Any] = Field(default_factory=dict)
    pinned: bool = False


class MemoryItemView(BaseModel):
    id: int
    user_id: str
    project_id: str | None
    session_id: str | None
    kind: str
    content: str
    metadata: dict[str, Any]
    pinned: bool
    created_at: datetime
    score: float | None = None


class MemorySearchRequest(BaseModel):
    user_id: str
    query: str
    project_id: str | None = None
    top_k: int | None = None


class MemorySearchResponse(BaseModel):
    items: list[MemoryItemView]


class MemoryExtractRequest(BaseModel):
    user_id: str
    project_id: str | None = None
    session_id: str | None = None
    messages: list[Message]


class MemoryExtractResponse(BaseModel):
    items: list[MemoryItemView]


class RetrievedChunk(BaseModel):
    document_id: int
    chunk_index: int
    filename: str
    content: str
    score: float
    source_metadata: dict[str, Any] = Field(default_factory=dict)


class ChatRequest(BaseModel):
    user_id: str
    project_id: str | None = None
    session_id: str | None = None
    messages: list[Message]
    attachments: list[Attachment] = Field(default_factory=list)
    top_k_memory: int | None = None
    top_k_documents: int | None = None


class ChatResponse(BaseModel):
    route: RouteDecision
    response: str
    retrieved_memory: list[MemoryItemView] = Field(default_factory=list)
    retrieved_chunks: list[RetrievedChunk] = Field(default_factory=list)


class IngestResponse(BaseModel):
    document_id: int
    filename: str
    media_type: str
    chunk_count: int
    preview: str


class ImageIngestResponse(BaseModel):
    document_id: int
    filename: str
    media_type: str
    summary: str


class TranscribeResponse(BaseModel):
    text: str
    engine: str


class DemoScenarioResult(BaseModel):
    scenario_id: str
    title: str
    prompt: str
    expected_route: str
    notes: str

