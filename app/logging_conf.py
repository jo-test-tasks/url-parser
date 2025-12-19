from __future__ import annotations

import sys
from pathlib import Path
from loguru import logger


def setup_logging(*, logs_dir: Path, log_level: str) -> None:
    logs_dir.mkdir(exist_ok=True, parents=True)

    logger.remove()

    logger.add(sys.stderr, level=log_level.upper(), colorize=True)

    logger.add(
        logs_dir / "app_{time:YYYY-MM-DD_HH-mm}.log",
        rotation="5 minutes",
        retention="20 minutes",
        enqueue=True,
        level="DEBUG",
        backtrace=False,
        diagnose=False,
    )
