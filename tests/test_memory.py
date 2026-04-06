def test_memory_extract_and_search(client):
    extract_response = client.post(
        "/memory/extract",
        json={
            "user_id": "demo",
            "project_id": "hack",
            "messages": [
                {
                    "role": "user",
                    "content": "Remember that our team prefers local models and we need a dry run by April 13.",
                }
            ],
        },
    )
    assert extract_response.status_code == 200
    items = extract_response.json()["items"]
    assert items

    search_response = client.post(
        "/memory/search",
        json={
            "user_id": "demo",
            "project_id": "hack",
            "query": "What do we prefer for the final demo?",
        },
    )
    assert search_response.status_code == 200
    hits = search_response.json()["items"]
    assert hits
    assert "local models" in hits[0]["content"]

