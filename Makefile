.PHONY: install run test test-cov docker-build docker-run docker-test clean

# --- Settings ---
IMAGE := url-parser
APP_DIR := /app
# $(CURDIR) — встроенная переменная make, работает и на Windows, и на Linux/macOS
HOST_DIR := $(CURDIR)

install:
	pip install -r requirements.txt

run:
	python main.py

test:
	pytest -q

test-cov:
	pytest --cov=app tests/

docker-build:
	docker build -t $(IMAGE) .

docker-run:
	docker run --rm -v "$(HOST_DIR):$(APP_DIR)" $(IMAGE)

docker-test:
	docker run --rm -v "$(HOST_DIR):$(APP_DIR)" $(IMAGE) pytest -q

clean:
	python -c "import shutil, pathlib; \
paths=['.pytest_cache','__pycache__','.coverage','logs']; \
[shutil.rmtree(p, ignore_errors=True) for p in paths if pathlib.Path(p).exists()]; \
[shutil.rmtree(p, ignore_errors=True) for p in pathlib.Path('.').rglob('__pycache__')]; \
[fp.unlink(missing_ok=True) for fp in pathlib.Path('logs').glob('*.log')] if pathlib.Path('logs').exists() else None"
