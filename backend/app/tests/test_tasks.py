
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

def test_get_task(client):
    # Create a task first
    create_response = client.post(
        "/tasks/",
        json={
            "title": "Learn FastAPI",
            "description": "Something that is Fast"
        }
    )

    task_id = create_response.json()["id"]

    # Retrieve the task
    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["title"] == "Learn FastAPI"
    assert response.json()["description"] == "Something that is Fast"


def test_get_task(client):
    # Create a task first
    create_response = client.post(
        "/tasks/",
        json={
            "title": "Learn FastAPI",
            "description": "Something that is Fast"
        }
    )

    task_id = create_response.json()["id"]

    # Update the task
    response = client.patch(
        f"/tasks/{task_id}",
        json={"title": "Learn Python"}
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Learn Python"
    assert response.json()["description"] == "Something that is Fast"

def test_delete_task(client):
    # Create a task 
    create_response = client.post(
        "/tasks/",
        json={
            "title": "Learn FastAPI",
            "description": "Something that is Fast"
        }
    )

    task_id = create_response.json()["id"]

    # Delete the response
    response = client.delete(
        f"/tasks/{task_id}"
    )

    assert response.status_code == 204

    # Verify that the task no longer exists
    get_response = client.get(f"/tasks/{task_id}")

    assert get_response.status_code == 404