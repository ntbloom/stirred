.PHONY:install-backend
install-backend:
	uv sync

.PHONY:lint-backend
lint-backend:
	uv run ty check
	uv run pre-commit run --all-files

.PHONY:_build-backend
_build-backend:
	./build_drinkbase.sh

.PHONY:test-backend
test-backend: _build-backend
	uv run pytest --cov-report term-missing --cov=src test/ --exitfirst
