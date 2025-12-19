import requests

from app.http_client import check_url_status, get_final_url


class DummyResp:
    def __init__(self, status_code=200, headers=None, url=None, history=None):
        self.status_code = status_code
        self.headers = headers or {}
        self.url = url or "https://final.example"
        self.history = history or []


def test_check_url_status_redirect(monkeypatch):
    def fake_head(*args, **kwargs):
        return DummyResp(status_code=301, headers={"Location": "https://x.com"})

    monkeypatch.setattr(requests, "head", fake_head)

    r = check_url_status(url="https://short", timeout=1, user_agent="ua")
    assert r.status_code == 301
    assert r.is_redirect is True


def test_get_final_url_returns_response_url(monkeypatch):
    def fake_head(*args, **kwargs):
        return DummyResp(
            status_code=200, url="https://final.site/page", history=[object()]
        )

    monkeypatch.setattr(requests, "head", fake_head)

    final = get_final_url(url="https://short", timeout=1, user_agent="ua")
    assert final == "https://final.site/page"
