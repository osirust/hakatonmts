def test_router_prefers_code_for_api_requests(client):
    response = client.post(
        "/router/chat",
        json={
            "user_id": "demo",
            "project_id": "hack",
            "messages": [
                {
                    "role": "user",
                    "content": "Design a FastAPI endpoint and write the first unit test for it.",
                }
            ],
        },
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["route"]["route"] == "code"
    assert "code specialist" in payload["response"]


def test_router_prefers_vision_when_image_attachment_exists(client):
    response = client.post(
        "/router/chat",
        json={
            "user_id": "demo",
            "messages": [{"role": "user", "content": "What is broken in this screenshot?"}],
            "attachments": [
                {
                    "name": "screen.png",
                    "media_type": "image/png",
                    "metadata": {},
                }
            ],
        },
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["route"]["route"] == "vision"

