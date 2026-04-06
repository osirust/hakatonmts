from __future__ import annotations

import io
import json
from pathlib import Path

from pypdf import PdfReader
from sqlalchemy import or_
from sqlalchemy.orm import sessionmaker

from app.db.models import DocumentChunkRecord, DocumentRecord
from app.models.schemas import RetrievedChunk
from app.services.chunking import chunk_text
from app.services.embeddings import SimpleEmbeddingService


class DocumentService:
    def __init__(self, session_factory: sessionmaker, embeddings: SimpleEmbeddingService) -> None:
        self.session_factory = session_factory
        self.embeddings = embeddings

    def ingest_document(
        self,
        *,
        user_id: str,
        project_id: str | None,
        filename: str,
        media_type: str,
        raw_bytes: bytes,
        source_type: str = "upload",
    ) -> tuple[DocumentRecord, list[DocumentChunkRecord]]:
        text = self._extract_text(filename, media_type, raw_bytes)
        chunks = chunk_text(text)
        metadata = {"chunk_count": len(chunks), "filename": filename}

        with self.session_factory() as session:
            document = DocumentRecord(
                user_id=user_id,
                project_id=project_id,
                filename=filename,
                media_type=media_type,
                source_type=source_type,
                text_content=text,
                metadata_json=json.dumps(metadata),
            )
            session.add(document)
            session.flush()

            records: list[DocumentChunkRecord] = []
            for chunk_index, chunk in enumerate(chunks):
                record = DocumentChunkRecord(
                    document_id=document.id,
                    chunk_index=chunk_index,
                    content=chunk,
                    source_metadata_json=json.dumps({"filename": filename, "chunk_index": chunk_index}),
                    embedding_json=json.dumps(self.embeddings.embed(chunk)),
                )
                session.add(record)
                records.append(record)

            session.commit()
            session.refresh(document)
            for record in records:
                session.refresh(record)

        return document, records

    def ingest_image(
        self,
        *,
        user_id: str,
        project_id: str | None,
        filename: str,
        media_type: str,
        raw_bytes: bytes,
    ) -> DocumentRecord:
        summary = (
            "Image uploaded for vision analysis. "
            f"Filename: {filename}. Size: {len(raw_bytes)} bytes. "
            "Attach this document_id in router requests to trigger the vision route."
        )
        document, _ = self.ingest_document(
            user_id=user_id,
            project_id=project_id,
            filename=filename,
            media_type=media_type,
            raw_bytes=summary.encode("utf-8"),
            source_type="image",
        )
        return document

    def search(
        self,
        *,
        user_id: str,
        query: str,
        project_id: str | None = None,
        top_k: int = 5,
    ) -> list[RetrievedChunk]:
        query_embedding = self.embeddings.embed(query)

        with self.session_factory() as session:
            statement = (
                session.query(DocumentChunkRecord, DocumentRecord)
                .join(DocumentRecord, DocumentChunkRecord.document_id == DocumentRecord.id)
                .filter(DocumentRecord.user_id == user_id)
            )
            if project_id is not None:
                statement = statement.filter(
                    or_(DocumentRecord.project_id == project_id, DocumentRecord.project_id.is_(None))
                )
            rows = statement.all()

        hits: list[RetrievedChunk] = []
        for chunk_record, document_record in rows:
            embedding = json.loads(chunk_record.embedding_json)
            score = self.embeddings.cosine_similarity(query_embedding, embedding)
            if score <= 0:
                continue
            hits.append(
                RetrievedChunk(
                    document_id=document_record.id,
                    chunk_index=chunk_record.chunk_index,
                    filename=document_record.filename,
                    content=chunk_record.content,
                    score=score,
                    source_metadata=json.loads(chunk_record.source_metadata_json or "{}"),
                )
            )

        hits.sort(key=lambda item: item.score, reverse=True)
        return hits[:top_k]

    @staticmethod
    def _extract_text(filename: str, media_type: str, raw_bytes: bytes) -> str:
        suffix = Path(filename).suffix.lower()
        if suffix == ".pdf" or media_type == "application/pdf":
            reader = PdfReader(io.BytesIO(raw_bytes))
            return "\n".join((page.extract_text() or "") for page in reader.pages)

        if suffix in {".md", ".txt", ".py", ".json", ".yaml", ".yml"} or media_type.startswith("text/"):
            return raw_bytes.decode("utf-8", errors="ignore")

        if media_type.startswith("image/"):
            return f"Image placeholder for {filename}. OCR is not configured in this MVP environment."

        return raw_bytes.decode("utf-8", errors="ignore")

