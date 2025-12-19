from __future__ import annotations
import time
from loguru import logger

from app.config import settings
from app.logging_conf import setup_logging
from app.load_data import load_data
from app.extract_urls import extract_urls
from app.pipeline import run_pipeline


def main():
    setup_logging(logs_dir=settings.logs, log_level=settings.log_level)
    logger.info("Starting URL Parser...")

    start_time = time.perf_counter()

    try:
        logger.info(f"Loading data from {settings.data_file}...")
        messages = load_data(data_path=settings.data_file)

        urls = extract_urls(messages=messages)

        if not urls:
            logger.warning("No URLs found to check.")
            return

        status_dict, unshorten_dict = run_pipeline(urls=urls)

        end_time = time.perf_counter()
        total_time = round(end_time - start_time, 2)

        print("\n" + "=" * 50)
        print(f"ПРОГРАМА ВИКОНАНА ЗА: {total_time} сек.")
        print(f"Кількість посилань у словнику статусів: {len(status_dict)}")
        print(
            f"Кількість посилань у словнику редиректів (unshorten): {len(unshorten_dict)}"
        )
        print("=" * 50 + "\n")

        logger.info(f"Finished. Total time: {total_time}s. Results saved in logs.")

    except Exception as e:
        logger.exception(f"Critical error in main: {e}")
        print(f"Виникла критична помилка: {e}")


if __name__ == "__main__":
    main()
