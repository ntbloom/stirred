.PHONY:lint
lint:
	uv run ty check

.PHONY:build-database
build-database:
	./build_drinkbase.sh

.PHONY:test-python
test-python: build-database
	uv run pytest --cov-report term-missing --cov=src test/ --exitfirst
