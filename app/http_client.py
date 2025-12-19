from __future__ import annotations
import time
import requests
from app.types import UrlResult
from loguru import logger


def check_url_status(
    *,
    url: str,
    timeout: float,
    user_agent: str,
) -> UrlResult:
    start_time = time.monotonic()
    headers = {"User-Agent": user_agent}

    try:
        response = requests.head(
            url, timeout=timeout, headers=headers, allow_redirects=False
        )

        latency = round(time.monotonic() - start_time, 3)
        status_code = response.status_code

        return UrlResult(
            url=url,
            status_code=status_code,
            is_redirect=300 <= status_code < 400 and "Location" in response.headers,
            latency=latency,
        )

    except requests.RequestException as err:
        latency = round(time.monotonic() - start_time, 3)
        logger.warning(f"Status check failed: {url} | {type(err).__name__}")
        return UrlResult(
            url=url,
            status_code=None,
            is_redirect=False,
            error=str(err),
            latency=latency,
        )


def get_final_url(*, url: str, timeout: float, user_agent: str) -> str | None:
    headers = {"User-Agent": user_agent}

    try:
        response = requests.head(
            url, timeout=timeout, headers=headers, allow_redirects=True
        )
        return response.url

    except requests.RequestException:
        return None
