lint:
	uv run ruff check .

start-server:
	uvicorn main:app --reload
	
test:
	pytest tests

create-admin:
	uv  run python -m scripts.create_admin.py
