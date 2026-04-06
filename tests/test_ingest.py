def test_document_ingest_and_rag_route(client):
    ingest_response = client.post(
        "/ingest/document?user_id=demo&project_id=hack",
        files={
            "file": (
                "rules.md",
                b"Registration ends on April 10 at 10:00. Solutions are due April 15 at 10:00.",
                "text/markdown",
            )
        },
    )
    assert ingest_response.status_code == 200
    payload = ingest_response.json()
    assert payload["chunk_count"] >= 1

    chat_response = client.post(
        "/router/chat",
        json={
            "user_id": "demo",
            "project_id": "hack",
            "messages": [
                {
                    "role": "user",
                    "content": "What are the main deadlines in the rules document?",
                }
            ],
        },
    )
    assert chat_response.status_code == 200
    chat_payload = chat_response.json()
    assert chat_payload["route"]["route"] == "rag"
    assert chat_payload["retrieved_chunks"]
    assert "rules.md" in chat_payload["response"]
