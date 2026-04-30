.PHONY: build up down test format check

COMPOSE = docker compose -f infra/docker-compose.yml

build:
	$(COMPOSE) build

up:
	$(COMPOSE) up --build

down:
	$(COMPOSE) down

test:
	$(COMPOSE) run --rm api-gateway pytest tests

format:
	$(COMPOSE) run --rm api-gateway ruff format app

check:
	$(COMPOSE) run --rm api-gateway sh -c "ruff format --check app && ruff check app && mypy app && pytest tests"
