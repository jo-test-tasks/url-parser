from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class UrlResult:
    url: str
    status_code: int | None
    is_redirect: bool
    final_url: str | None = None
    error: str | None = None
    latency: float | None = None
    