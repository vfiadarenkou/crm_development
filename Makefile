lint:
	uv run ruff check .

start-server:
	uvicorn main:app --reload
	
test:
	pytest tests

create-admin:
	uv  run python -m crm.scripts.create_admin.py

db-upgrade:
	uv run alembic upgrade head

db-migrate:
	uv run alembic revision --autogenerate -m "$(message)"

db-connect:
	psql -U postgres -d crm_db -h localhost


.PHONY: dc-up dc-down dc-build dc-ps dc-logs dc-shell dc-admin dc-migrate

dc-up:
	docker compose up -d

dc-down:
	docker compose down

dc-build:
	docker compose up -d --build

dc-ps:
	docker compose ps

dc-logs:
	docker compose logs -f api

dc-shell:
	docker compose exec api bash

dc-admin:
	docker compose run --rm api python -m crm.scripts.create_admin

dc-migrate:
	docker compose run --rm api alembic upgrade head	