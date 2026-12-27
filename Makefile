.PHONY: setup test
setup:
	uv sync
	pre-commit installed at .git/hooks/pre-commit
test:
	uv run pytest
