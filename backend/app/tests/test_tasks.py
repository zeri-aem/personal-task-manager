
def test_create_task(client):
    response = client.post(
        "/tasks",
        json={
            "title": "Learn Pytest",
            "description": "Learn automated testing"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Learn Pytest"
    assert data["description"] == "Learn automated testing"
    assert data["is_completed"] is False
    assert "id" in data
