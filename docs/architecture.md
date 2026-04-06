# Architecture

## MVP shape

- `Open WebUI` stays the main chat interface.
- `FastAPI` is the orchestration layer for routing, long-term memory, document retrieval, and audio entry points.
- `Postgres + pgvector` is the target deployment database.
- `SQLite + deterministic local embeddings` is the local development fallback used in this repository so the MVP can run without extra infrastructure.

## Core flows

### 1. Router chat

1. Open WebUI or another client calls `POST /router/chat`.
2. The backend searches memory and ingested document chunks.
3. The router selects one of `general`, `code`, `vision`, or `rag`.
4. The backend calls either the mock provider or an OpenAI-compatible provider.
5. The response returns the chosen model, the reasoning, and retrieved context.

### 2. Long-term memory

1. Client sends a conversation to `POST /memory/extract`.
2. The backend extracts durable facts with lightweight heuristics.
3. Facts are embedded and stored.
4. Future router calls retrieve the closest memory items and inject them into context.

### 3. Document ingestion

1. Upload PDF, markdown, text, or source files to `POST /ingest/document`.
2. The backend extracts text, chunks it, embeds it, and stores chunk metadata.
3. Router calls query the chunk store and cite the best matches.

### 4. Image and audio

- `POST /ingest/image` creates a document placeholder that can drive the vision route.
- `POST /audio/transcribe` is mock-ready now and can be pointed to a Whisper-compatible endpoint later.

## Where to extend next

- Replace deterministic embeddings with a local embedding model.
- Replace heuristic memory extraction with LLM-powered structured extraction.
- Add true pgvector columns and migrations when Postgres becomes the default runtime.
- Add streaming responses for the Open WebUI pipe.

