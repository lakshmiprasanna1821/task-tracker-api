import os

os.environ["TASKS_DB"] = "test_tasks.db"
if os.path.exists("test_tasks.db"):
    os.remove("test_tasks.db")

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_get_task():
    created = client.post("/tasks", json={"title": "Write tests"})
    assert created.status_code == 201
    task_id = created.json()["id"]
    fetched = client.get(f"/tasks/{task_id}")
    assert fetched.status_code == 200
    assert fetched.json()["title"] == "Write tests"


def test_list_tasks():
    client.post("/tasks", json={"title": "Another task"})
    response = client.get("/tasks")
    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_update_task():
    task_id = client.post("/tasks", json={"title": "Old"}).json()["id"]
    response = client.put(f"/tasks/{task_id}", json={"title": "New", "done": True})
    assert response.status_code == 200
    assert response.json()["done"] is True


def test_delete_task():
    task_id = client.post("/tasks", json={"title": "Delete me"}).json()["id"]
    assert client.delete(f"/tasks/{task_id}").status_code == 204
    assert client.get(f"/tasks/{task_id}").status_code == 404


def test_missing_task_returns_404():
    assert client.get("/tasks/99999").status_code == 404