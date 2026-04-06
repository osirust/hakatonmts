from __future__ import annotations

import httpx

from app.core.config import Settings


class AudioService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def transcribe(self, *, filename: str, raw_bytes: bytes) -> tuple[str, str]:
        if self.settings.stt_base_url and self.settings.stt_api_key:
            with httpx.Client(timeout=120.0) as client:
                response = client.post(
                    self.settings.stt_base_url,
                    headers={"Authorization": f"Bearer {self.settings.stt_api_key}"},
                    files={"file": (filename, raw_bytes)},
                )
                response.raise_for_status()
                payload = response.json()
                return payload.get("text", ""), "remote-stt"

        text = (
            f"Mock transcription for {filename}. "
            "Connect a Whisper-compatible or OpenAI-compatible STT endpoint to replace this."
        )
        return text, "mock-stt"

