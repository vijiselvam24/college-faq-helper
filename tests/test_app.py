import pytest
import requests

import ai
import service
from app import app
from limiter import Limiter

LIBRARY = "When does the library open?"


@pytest.fixture
def client(monkeypatch):
    """A pretend browser. No real AI calls are made in tests."""
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("AI_PROVIDER", raising=False)
    monkeypatch.setattr(service, "limiter", Limiter(limit=100))
    return app.test_client()


def ask(client, question):
    return client.post("/api/ask", json={"question": question})


def fake_ai(monkeypatch, text):
    monkeypatch.setattr(service, "ask_model", lambda question, section: text)


def test_pages_open(client):
    assert client.get("/").status_code == 200
    assert client.get("/health").get_json() == {"status": "ok"}


def test_empty_question(client):
    assert ask(client, "   ").status_code == 400


def test_long_question(client):
    assert ask(client, "a" * 301).status_code == 400


def test_no_key_shows_faq_text(client):
    data = ask(client, LIBRARY).get_json()
    assert data["mode"] == "faq"
    assert data["source"] == "Library timings"


def test_unknown_question(client):
    data = ask(client, "Who won the cricket match?").get_json()
    assert data["answer"] == service.UNKNOWN


def test_ai_answer_is_used(client, monkeypatch):
    fake_ai(monkeypatch, "It opens at 8:30 am.")
    data = ask(client, LIBRARY).get_json()
    assert (data["mode"], data["answer"]) == ("ai", "It opens at 8:30 am.")


def test_ai_says_unknown(client, monkeypatch):
    fake_ai(monkeypatch, "UNKNOWN")
    assert ask(client, LIBRARY).get_json()["mode"] == "unknown"


def test_network_failure_shows_faq_text(client, monkeypatch):
    def broken(*args, **kwargs):
        raise requests.ConnectionError()

    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setattr(ai.requests, "post", broken)
    assert ask(client, LIBRARY).get_json()["mode"] == "faq"


def test_reading_the_api_reply():
    data = {"steps": [{"type": "model_output",
                       "content": [{"type": "text", "text": " Hello "}]}]}
    assert ai.read_text(data) == "Hello"


def test_other_ai_api(client, monkeypatch):
    class Reply:
        def raise_for_status(self):
            pass

        def json(self):
            return {"choices": [{"message": {"content": "At 8:30 am."}}]}

    monkeypatch.setenv("AI_PROVIDER", "other")
    monkeypatch.setenv("AI_API_URL", "https://example.test/chat")
    monkeypatch.setenv("AI_API_KEY", "test-key")
    monkeypatch.setenv("AI_MODEL", "test-model")
    monkeypatch.setattr(ai.requests, "post", lambda *args, **kwargs: Reply())
    data = ask(client, LIBRARY).get_json()
    assert (data["mode"], data["answer"]) == ("ai", "At 8:30 am.")


def test_page_does_not_run_typed_code(client):
    page = client.post("/", data={"question": "<script>alert(1)</script>"})
    assert b"<script>" not in page.data


def test_wrong_json_is_refused(client):
    assert client.post("/api/ask", json=[1, 2]).status_code == 400


def test_limit():
    limiter = Limiter(limit=2, seconds=60)
    assert [limiter.allow() for _ in range(3)] == [True, True, False]
