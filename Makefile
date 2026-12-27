.PHONY: setup test lint format
setup:
	uv sync
	uv run pre-commit install
test:
	uv run pytest
lint:
	uv run ruff check .
format:
	uv run ruff format .
