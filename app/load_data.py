
from __future__ import annotations


import pickle
from pathlib import Path
from typing import Any

from loguru import logger

from app.exceptions import DataLoadError

def load_data(*, data_path: Path) -> list[str]:
    try:
        with data_path.open("rb") as file:
            data: Any = pickle.load(file)
    except FileNotFoundError as err:
        raise DataLoadError(f"Input file {data_path} not found") from err
    except pickle.UnpicklingError as err:
        raise DataLoadError(f"Failed to unpickle file {data_path}") from err
    except Exception as err:
        raise DataLoadError(f"Unexpected error while reading {data_path}") from err


    logger.info("Pickle loaded. type={}", type(data).__name__)
    

    if isinstance(data, list):
        messages = [str(item) for item in data]
    elif isinstance(data, str):
        messages = [data]
    elif isinstance(data, dict):
        messages = [str(item) for item in data.values()] 
    else:
        messages = [str(data)]

    return messages