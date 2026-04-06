from __future__ import annotations


def chunk_text(text: str, chunk_size: int = 700, overlap: int = 120) -> list[str]:
    cleaned = " ".join(text.split())
    if not cleaned:
        return []

    chunks: list[str] = []
    start = 0
    length = len(cleaned)

    while start < length:
        end = min(length, start + chunk_size)
        chunks.append(cleaned[start:end])
        if end == length:
            break
        start = max(0, end - overlap)

    return chunks

