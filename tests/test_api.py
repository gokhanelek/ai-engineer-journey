import pytest
from api import app
from fastapi.testclient import TestClient


@pytest.fixture
def client(setup_clean_db) -> TestClient:
    return TestClient(app)


def test_create_note_returns_201(client):
    payload = {"text": "Süt al"}
    response = client.post("/notes", json=payload)
    assert response.status_code == 201

    body = response.json()

    assert body["text"] == "Süt al"
    assert "id" in body
    assert body["id"] > 0


def test_created_note_appears_in_list(client):
    created = client.post("/notes", json={"text": "Süt al"}).json()
    notes = client.get("/notes").json()
    ids = [note["id"] for note in notes]
    assert created["id"] in ids


def test_create_note_text_empty_return_status_code_422(client):
    payload = {"text": ""}
    response = client.post("/notes", json=payload)
    assert response.status_code == 422


def test_delete_note_when_getting_404_error(client):
    response = client.delete("/notes/999")
    assert response.status_code == 404


def test_get_notes_returns_empty_list_at_start(client):
    response = client.get("/notes")
    assert response.status_code == 200
    assert response.json() == []


def test_get_note_returns_created_note(client):
    created = client.post("/notes", json={"text": "Süt al"}).json()
    response = client.get(f"/notes/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created


def test_get_note_returns_404_when_missing(client):
    response = client.get("/notes/999")
    assert response.status_code == 404
