from __future__ import annotations

from fastapi import APIRouter, Depends, File, HTTPException, Query, Request, UploadFile

from app.models.schemas import (
    ChatRequest,
    ChatResponse,
    ImageIngestResponse,
    IngestResponse,
    MemoryExtractRequest,
    MemoryExtractResponse,
    MemorySearchRequest,
    MemorySearchResponse,
    TranscribeResponse,
)


router = APIRouter()


def get_services(request: Request):
    return request.app.state.services


@router.get("/health")
def healthcheck():
    return {"status": "ok"}


@router.post("/router/chat", response_model=ChatResponse)
def route_chat(payload: ChatRequest, services=Depends(get_services)):
    return services["chat_service"].chat(payload)


@router.post("/memory/extract", response_model=MemoryExtractResponse)
def extract_memory(payload: MemoryExtractRequest, services=Depends(get_services)):
    messages = [message.content for message in payload.messages if message.role == "user"]
    items = services["memory_service"].extract_and_store(
        user_id=payload.user_id,
        project_id=payload.project_id,
        session_id=payload.session_id,
        messages=messages,
    )
    return MemoryExtractResponse(items=items)


@router.post("/memory/search", response_model=MemorySearchResponse)
def search_memory(payload: MemorySearchRequest, services=Depends(get_services)):
    items = services["memory_service"].search(
        user_id=payload.user_id,
        query=payload.query,
        project_id=payload.project_id,
        top_k=payload.top_k or services["settings"].memory_top_k,
    )
    return MemorySearchResponse(items=items)


@router.post("/ingest/document", response_model=IngestResponse)
async def ingest_document(
    file: UploadFile = File(...),
    user_id: str = Query(...),
    project_id: str | None = Query(default=None),
    services=Depends(get_services),
):
    raw_bytes = await file.read()
    if not raw_bytes:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    document, chunks = services["document_service"].ingest_document(
        user_id=user_id,
        project_id=project_id,
        filename=file.filename or "uploaded.bin",
        media_type=file.content_type or "application/octet-stream",
        raw_bytes=raw_bytes,
    )
    preview = document.text_content[:240]
    return IngestResponse(
        document_id=document.id,
        filename=document.filename,
        media_type=document.media_type,
        chunk_count=len(chunks),
        preview=preview,
    )


@router.post("/ingest/image", response_model=ImageIngestResponse)
async def ingest_image(
    file: UploadFile = File(...),
    user_id: str = Query(...),
    project_id: str | None = Query(default=None),
    services=Depends(get_services),
):
    raw_bytes = await file.read()
    if not raw_bytes:
        raise HTTPException(status_code=400, detail="Uploaded image is empty.")
    document = services["document_service"].ingest_image(
        user_id=user_id,
        project_id=project_id,
        filename=file.filename or "uploaded-image.bin",
        media_type=file.content_type or "image/png",
        raw_bytes=raw_bytes,
    )
    return ImageIngestResponse(
        document_id=document.id,
        filename=document.filename,
        media_type=document.media_type,
        summary=document.text_content,
    )


@router.post("/audio/transcribe", response_model=TranscribeResponse)
async def transcribe_audio(
    file: UploadFile = File(...),
    services=Depends(get_services),
):
    raw_bytes = await file.read()
    if not raw_bytes:
        raise HTTPException(status_code=400, detail="Uploaded audio is empty.")
    text, engine = services["audio_service"].transcribe(
        filename=file.filename or "audio.wav",
        raw_bytes=raw_bytes,
    )
    return TranscribeResponse(text=text, engine=engine)


@router.get("/demo/scenarios")
def list_scenarios(services=Depends(get_services)):
    return {"items": services["demo_scenarios"]}

