from app.types import UrlResult
from app.pipeline import run_pipeline


def test_run_pipeline_builds_dicts_and_unshortens_only_redirects(monkeypatch):
    import app.pipeline as pipeline_module

    monkeypatch.setattr(pipeline_module.settings, "workers", 4)
    monkeypatch.setattr(pipeline_module.settings, "requests_timeout", 1.0)
    monkeypatch.setattr(pipeline_module.settings, "user_agent", "test-agent")

    urls = ["u1", "u2", "u3"]

    def fake_check_url_status(
        *, url: str, timeout: float, user_agent: str
    ) -> UrlResult:
        if url == "u1":
            return UrlResult(url=url, status_code=200, is_redirect=False)
        if url == "u2":
            return UrlResult(url=url, status_code=301, is_redirect=True)
        if url == "u3":
            return UrlResult(
                url=url, status_code=None, is_redirect=False, error="timeout"
            )
        raise AssertionError("unexpected url")

    calls = []

    def fake_get_final_url(*, url: str, timeout: float, user_agent: str) -> str | None:
        calls.append(url)
        return "final_u2" if url == "u2" else None

    monkeypatch.setattr(pipeline_module, "check_url_status", fake_check_url_status)
    monkeypatch.setattr(pipeline_module, "get_final_url", fake_get_final_url)

    status_dict, unshorten_dict = run_pipeline(urls=urls)

    assert status_dict == {"u1": 200, "u2": 301, "u3": None}

    assert unshorten_dict == {"u2": "final_u2"}

    assert calls == ["u2"]
