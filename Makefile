.PHONY: install lint test format run

install:
	uv sync

lint:
	uv run ruff check .
	uv run mypy .

format:
	uv run ruff format .

test:
	uv run pytest

run:
	uv run python -m loan_default.main