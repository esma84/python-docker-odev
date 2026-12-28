import importlib.util

import pytest
from fastapi.testclient import TestClient

import main

client = TestClient(main.app)


# Görevler global listede tutulduğu için her test boş listeyle başlar
@pytest.fixture(autouse=True)
def reset_tasks():
    main.tasks.clear()
    main.next_id = 1


# main.py dosyasını baştan yükler; APP_ENV yalnızca yüklenirken okunur
def load_fresh_app():
    spec = importlib.util.spec_from_file_location("fresh_main", main.__file__)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.app


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Görev Yönetim API'si çalışıyor"}


def test_health_default_environment(monkeypatch):
    monkeypatch.delenv("APP_ENV", raising=False)
    response = TestClient(load_fresh_app()).get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "environment": "development"}


def test_health_custom_environment(monkeypatch):
    monkeypatch.setenv("APP_ENV", "production")
    response = TestClient(load_fresh_app()).get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "environment": "production"}


def test_list_tasks_empty():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == []


def test_create_task():
    response = client.post("/tasks", json={"title": "Süt al"})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "title": "Süt al"}
    assert client.get("/tasks").json() == [{"id": 1, "title": "Süt al"}]


def test_create_task_without_title():
    response = client.post("/tasks", json={})
    assert response.status_code == 422
    assert client.get("/tasks").json() == []


def test_delete_task():
    client.post("/tasks", json={"title": "A"})
    client.post("/tasks", json={"title": "B"})
    response = client.delete("/tasks/1")
    assert response.status_code == 200
    assert response.json() == {"message": "Görev silindi"}
    assert client.get("/tasks").json() == [{"id": 2, "title": "B"}]


def test_delete_missing_task():
    client.post("/tasks", json={"title": "A"})
    response = client.delete("/tasks/99")
    assert response.status_code == 404
    assert response.json() == {"detail": "Görev bulunamadı"}
    assert client.get("/tasks").json() == [{"id": 1, "title": "A"}]


def test_delete_task_with_invalid_id():
    response = client.delete("/tasks/abc")
    assert response.status_code == 422


def test_deleted_id_is_not_reused():
    client.post("/tasks", json={"title": "A"})
    client.delete("/tasks/1")
    response = client.post("/tasks", json={"title": "B"})
    assert response.json() == {"id": 2, "title": "B"}


@pytest.mark.parametrize(
    "title",
    ["", "   ", "a" * 201],
    ids=["empty", "only_spaces", "201_characters"],
)
def test_create_task_rejects_invalid_title(title):
    response = client.post("/tasks", json={"title": title})
    assert response.status_code == 422
    assert client.get("/tasks").json() == []


@pytest.mark.parametrize("title", ["a", "a" * 200], ids=["1_character", "200_characters"])
def test_create_task_accepts_title_at_limits(title):
    response = client.post("/tasks", json={"title": title})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "title": title}


def test_create_task_strips_title():
    response = client.post("/tasks", json={"title": "  Süt al  "})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "title": "Süt al"}
    assert client.get("/tasks").json() == [{"id": 1, "title": "Süt al"}]
