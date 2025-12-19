from __future__ import annotations

from loguru import logger
from urlextract import URLExtract


from app.exceptions import UrlExtractError


def extract_urls(*, messages: list[str]) -> list[str]:
    extractor = URLExtract()
    all_urls: list[str] = []

    try:
        for msg in messages:
            found_urls = extractor.find_urls(msg)
            if found_urls:
                normalized = [
                    u
                    if (u.startswith("http://") or u.startswith("https://"))
                    else f"https://{u}"
                    for u in found_urls
                ]
                all_urls.extend(normalized)

    except Exception as err:
        logger.error("URLExtract internal error: {}", err)
        raise UrlExtractError("Failed to extract urls") from err

    unique_set = set(all_urls)
    result = sorted(list(unique_set))

    logger.info(
        "URLs extraction complete. Total found: {}, Unique: {}",
        len(all_urls),
        len(result),
    )
    logger.debug("Unique URLs list: {}", result)

    return result
