.PHONY: setup up down build restart logs test lint format

setup:
	cp .env.example .env
	@echo "Edite o arquivo .env com suas credenciais TOTVS antes de rodar 'make up'"

up:
	docker compose up -d

down:
	docker compose down

build:
	docker compose build

restart:
	docker compose restart

logs:
	docker compose logs -f

logs-backend:
	docker compose logs -f backend

logs-frontend:
	docker compose logs -f frontend

test:
	docker compose exec backend pytest tests/ -v

lint:
	docker compose exec backend ruff check .

format:
	docker compose exec backend ruff format .

shell-backend:
	docker compose exec backend bash

shell-frontend:
	docker compose exec frontend sh

shell-db:
	docker compose exec postgres psql -U postgres -d syncrohub_produto
