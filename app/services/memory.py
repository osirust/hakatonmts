from __future__ import annotations

import json
import re
from typing import Iterable

from sqlalchemy import or_, select
from sqlalchemy.orm import sessionmaker

from app.db.models import MemoryItemRecord
from app.models.schemas import MemoryItemCreate, MemoryItemView
from app.services.embeddings import SimpleEmbeddingService


FACT_PATTERNS = [
    re.compile(r"\bremember that (?P<fact>.+)", re.IGNORECASE),
    re.compile(r"\bour team (?P<fact>.+)", re.IGNORECASE),
    re.compile(r"\bwe need (?P<fact>.+)", re.IGNORECASE),
    re.compile(r"\bi prefer (?P<fact>.+)", re.IGNORECASE),
]


class MemoryService:
    def __init__(self, session_factory: sessionmaker, embeddings: SimpleEmbeddingService) -> None:
        self.session_factory = session_factory
        self.embeddings = embeddings

    def create_item(self, payload: MemoryItemCreate) -> MemoryItemView:
        with self.session_factory() as session:
            record = MemoryItemRecord(
                user_id=payload.user_id,
                project_id=payload.project_id,
                session_id=payload.session_id,
                kind=payload.kind,
                content=payload.content.strip(),
                metadata_json=json.dumps(payload.metadata),
                embedding_json=json.dumps(self.embeddings.embed(payload.content)),
                pinned=payload.pinned,
            )
            session.add(record)
            session.commit()
            session.refresh(record)
            return self._to_view(record, None)

    def extract_and_store(
        self,
        *,
        user_id: str,
        project_id: str | None,
        session_id: str | None,
        messages: Iterable[str],
    ) -> list[MemoryItemView]:
        items: list[MemoryItemView] = []
        for message in messages:
            for fact in self.extract_candidate_facts(message):
                items.append(
                    self.create_item(
                        MemoryItemCreate(
                            user_id=user_id,
                            project_id=project_id,
                            session_id=session_id,
                            content=fact,
                        )
                    )
                )
        return items

    def extract_candidate_facts(self, text: str) -> list[str]:
        facts: list[str] = []
        stripped = " ".join(text.split())
        for pattern in FACT_PATTERNS:
            match = pattern.search(stripped)
            if match:
                facts.append(match.group("fact").strip(" ."))
        return list(dict.fromkeys(facts))

    def search(
        self,
        *,
        user_id: str,
        query: str,
        project_id: str | None = None,
        top_k: int = 5,
    ) -> list[MemoryItemView]:
        query_embedding = self.embeddings.embed(query)

        with self.session_factory() as session:
            stmt = select(MemoryItemRecord).where(MemoryItemRecord.user_id == user_id)
            if project_id is not None:
                stmt = stmt.where(
                    or_(MemoryItemRecord.project_id == project_id, MemoryItemRecord.project_id.is_(None))
                )
            records = list(session.execute(stmt).scalars())

        scored: list[MemoryItemView] = []
        for record in records:
            embedding = json.loads(record.embedding_json)
            score = self.embeddings.cosine_similarity(query_embedding, embedding)
            if score > 0:
                scored.append(self._to_view(record, score))

        scored.sort(key=lambda item: ((item.pinned is False), -(item.score or 0), item.id))
        return scored[:top_k]

    @staticmethod
    def _to_view(record: MemoryItemRecord, score: float | None) -> MemoryItemView:
        return MemoryItemView(
            id=record.id,
            user_id=record.user_id,
            project_id=record.project_id,
            session_id=record.session_id,
            kind=record.kind,
            content=record.content,
            metadata=json.loads(record.metadata_json or "{}"),
            pinned=record.pinned,
            created_at=record.created_at,
            score=score,
        )

