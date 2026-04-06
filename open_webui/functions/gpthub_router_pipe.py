"""
title: GPTHub Router Pipe
author: Codex
version: 0.1.0
required_open_webui_version: 0.5.0
"""

from __future__ import annotations

from typing import Any

import requests
from pydantic import BaseModel, Field


class Pipe:
    class Valves(BaseModel):
        BACKEND_URL: str = Field(
            default="http://host.docker.internal:8000",
            description="Base URL for the GPTHub FastAPI backend.",
        )
        USER_ID_FALLBACK: str = Field(
            default="open-webui-user",
            description="Fallback user id when Open WebUI does not pass one through.",
        )
        PROJECT_ID: str = Field(
            default="hackathon-demo",
            description="Default project id used for memory and RAG search.",
        )

    def __init__(self) -> None:
        self.valves = self.Valves()

    def pipes(self):
        return [
            {
                "id": "gpthub.router",
                "name": "GPTHub Router",
            }
        ]

    def pipe(self, body: dict[str, Any], __user__: dict | None = None):
        user_id = self.valves.USER_ID_FALLBACK
        if __user__:
            user_id = __user__.get("id") or __user__.get("email") or user_id

        attachments = []
        for item in body.get("files", []):
            attachments.append(
                {
                    "name": item.get("name", "attachment"),
                    "media_type": item.get("type", "application/octet-stream"),
                    "document_id": item.get("document_id"),
                    "metadata": {},
                }
            )

        payload = {
            "user_id": user_id,
            "project_id": self.valves.PROJECT_ID,
            "messages": body.get("messages", []),
            "attachments": attachments,
        }

        response = requests.post(
            f"{self.valves.BACKEND_URL.rstrip('/')}/router/chat",
            json=payload,
            timeout=120,
        )
        response.raise_for_status()
        result = response.json()
        return result["response"]
