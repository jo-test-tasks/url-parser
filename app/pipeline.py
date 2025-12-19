from __future__ import annotations
from concurrent.futures import ThreadPoolExecutor, as_completed
from loguru import logger

from app.types import UrlResult
from app.http_client import check_url_status, get_final_url
from app.config import settings


def run_pipeline(*, urls: list[str]) -> tuple[dict[str, int | None], dict[str, str]]:
    if not urls:
        logger.warning("No URLs to process")
        return {}, {}

    workers = min(settings.workers, len(urls))
    logger.info(f"Starting pipeline with {workers} workers for {len(urls)} URLs")

    status_dict: dict[str, int | None] = {}
    redirect_candidates: list[str] = []

    with ThreadPoolExecutor(max_workers=workers) as executor:
        future_to_url = {
            executor.submit(
                check_url_status,
                url=url,
                timeout=settings.requests_timeout,
                user_agent=settings.user_agent,
            ): url
            for url in urls
        }

        for future in as_completed(future_to_url):
            url = future_to_url[future]
            try:
                result: UrlResult = future.result()
                status_dict[url] = result.status_code

                if result.is_redirect:
                    redirect_candidates.append(url)

            except Exception as e:
                logger.error(f"Error checking status for {url}: {e}")
                status_dict[url] = None

    logger.info(
        f"Status check complete. Total statuses: {len(status_dict)}, Redirects found: {len(redirect_candidates)}"
    )

    unshorten_dict: dict[str, str] = {}
    if redirect_candidates:
        logger.info(f"Unshortening {len(redirect_candidates)} candidates...")
        with ThreadPoolExecutor(max_workers=workers) as executor:
            future_to_url = {
                executor.submit(
                    get_final_url,
                    url=url,
                    timeout=settings.requests_timeout,
                    user_agent=settings.user_agent,
                ): url
                for url in redirect_candidates
            }

            for future in as_completed(future_to_url):
                url = future_to_url[future]
                try:
                    final_url = future.result()
                    if final_url:
                        unshorten_dict[url] = final_url
                except Exception as e:
                    logger.error(f"Error unshortening {url}: {e}")

    logger.info(f"Pipeline finished. Final URLs: {len(unshorten_dict)}")
    return status_dict, unshorten_dict
