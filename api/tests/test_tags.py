def test_create_prompt_with_tags(client):
    response = client.post(
        "/prompts",
        json={
            "title": "Test Prompt",
            "body": "Test Content",
            "category": "Test Category",
            "tags": ["tag1", "tag2"],
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Prompt"
    assert {tag["name"] for tag in data["tags"]} == {"tag1", "tag2"}


def test_filter_by_tag(client):
    client.post(
        "/prompts",
        json={
            "title": "Prompt 1",
            "body": "Content 1",
            "category": "Category 1",
            "tags": ["tag1"],
        },
    )
    client.post(
        "/prompts",
        json={
            "title": "Prompt 2",
            "body": "Content 2",
            "category": "Category 2",
            "tags": ["tag2"],
        },
    )
    response = client.get("/prompts", params={"tag": "tag1"})
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert {tag["name"] for tag in data[0]["tags"]} == {"tag1"}


def test_update_tags(client):
    response = client.post(
        "/prompts",
        json={
            "title": "Prompt 1",
            "body": "Content 1",
            "category": "Category 1",
            "tags": ["tag1"],
        },
    )
    assert response.status_code == 201
    prompt_id = response.json()["id"]

    response = client.patch(
        f"/prompts/{prompt_id}",
        json={"tags": ["tag2", "tag3"]},
    )
    assert response.status_code == 200
    data = response.json()
    assert {tag["name"] for tag in data["tags"]} == {"tag2", "tag3"}


def test_update_without_tags_keeps_them(client):
    response = client.post(
        "/prompts",
        json={
            "title": "Prompt 1",
            "body": "Content 1",
            "category": "Category 1",
            "tags": ["tag1"],
        },
    )
    assert response.status_code == 201
    prompt_id = response.json()["id"]

    response = client.patch(
        f"/prompts/{prompt_id}",
        json={"title": "Updated Prompt 1"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Prompt 1"
    assert {tag["name"] for tag in data["tags"]} == {"tag1"}


def test_duplicate_tags(client):
    response = client.post(
        "/prompts",
        json={
            "title": "Prompt 1",
            "body": "Content 1",
            "category": "Category 1",
            "tags": ["python", " python ", "", "ai"],
        },
    )
    assert response.status_code == 201
    assert {tag["name"] for tag in response.json()["tags"]} == {"python", "ai"}
    assert len(response.json()["tags"]) == 2


def test_existing_tag_is_reused(client):
    first = client.post(
        "/prompts",
        json={
            "title": "Prompt 1",
            "body": "Content 1",
            "category": "Category 1",
            "tags": ["python"],
        },
    )
    second = client.post(
        "/prompts",
        json={
            "title": "Prompt 2",
            "body": "Content 2",
            "category": "Category 1",
            "tags": ["python"],
        },
    )
    assert first.json()["tags"][0]["id"] == second.json()["tags"][0]["id"]


def test_delete_prompt_keeps_shared_tag(client):
    first = client.post(
        "/prompts",
        json={
            "title": "Prompt 1",
            "body": "Content 1",
            "category": "Category 1",
            "tags": ["python"],
        },
    )
    second = client.post(
        "/prompts",
        json={
            "title": "Prompt 2",
            "body": "Content 2",
            "category": "Category 1",
            "tags": ["python"],
        },
    )
    response = client.delete(f"/prompts/{second.json()['id']}")
    assert response.status_code == 204

    response = client.get("/prompts", params={"tag": "python"})
    data = response.json()
    assert len(data) == 1
    assert data[0]["id"] == first.json()["id"]


def test_tag_too_long(client):
    response = client.post(
        "/prompts",
        json={
            "title": "Prompt 1",
            "body": "Content 1",
            "category": "Category 1",
            "tags": ["a" * 51],
        },
    )
    assert response.status_code == 422

    response = client.post(
        "/prompts",
        json={
            "title": "Prompt 1",
            "body": "Content 1",
            "category": "Category 1",
            "tags": ["a" * 50],
        },
    )
    assert response.status_code == 201
    prompt_id = response.json()["id"]

    response = client.patch(f"/prompts/{prompt_id}", json={"tags": ["b" * 51]})
    assert response.status_code == 422
