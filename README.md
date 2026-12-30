# 🚀 FastAPI CRM System

A modern, asynchronous, and lightweight Customer Relationship Management (CRM) system built for managing customers, users, and deals. Designed with a strong focus on high performance, clean architecture, and security.

## 🛠 Tech Stack

- **Language:** Python 3.13
- **Framework:** [FastAPI](https://fastapi.tiangolo.com/)
- **Database:** PostgreSQL 16
- **ORM & Migrations:** SQLAlchemy 2.0 (Async, `asyncpg`), Alembic
- **Validation:** Pydantic v2
- **Auth & Security:** OAuth2 Password Bearer, JWT (`PyJWT`), `bcrypt`
- **Testing & Quality:** `pytest`, `pytest-asyncio`, `httpx`, `aiosqlite` (in-memory), `ruff`
- **Infrastructure:** Docker (multi-stage build, non-root user), Docker Compose, `uv`

## ⚡ Quick Start (Docker)

1. Copy the environment template and adjust values if needed:

```bash
cp .env.example .env
```

2. Build and start the stack (PostgreSQL -> Alembic migrations -> FastAPI):

```bash
docker compose up --build -d
```

3. Open interactive API documentation:
   - **Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)
   - **ReDoc:** [http://localhost:8000/redoc](http://localhost:8000/redoc)

## 💻 Local Development & Testing

Install dependencies using `uv`:

```bash
uv sync
```

Apply database migrations:

```bash
uv run alembic upgrade head
```

Run the test suite (isolated in-memory SQLite with foreign key enforcement):

```bash
make test
# or: uv run pytest
```

Run linter checks:

```bash
make lint
# or: uv run ruff check .
```

## 🔧 Environment Variables

| Variable | Description | Example |
| :--- | :--- | :--- |
| `POSTGRES_USER` | PostgreSQL username | `postgres` |
| `POSTGRES_PASSWORD` | PostgreSQL password | `postgres` |
| `POSTGRES_DB` | PostgreSQL database name | `crm_db` |
| `DATABASE_URL` | Async SQLAlchemy connection string | `postgresql+asyncpg://postgres:postgres@localhost:5432/crm_db` |
| `SECRET_KEY` | Secret key for signing JWT tokens | `change_me_in_production` |

## 📌 API Endpoints Overview

| Resource | Method | Endpoint | Access |
| :--- | :--- | :--- | :--- |
| **Auth** | `POST` | `/login` | Public (OAuth2 token) |
| **Users** | `POST` | `/users` | Public (registration) |
| **Users** | `GET` | `/users`, `/users/{user_id}` | Admin, Manager, User |
| **Users** | `PATCH`, `DELETE` | `/users/{user_id}` | Account Owner or Admin |
| **Users** | `PATCH` | `/users/{user_id}/role` | Admin only |
| **Customers** | `GET` | `/customers`, `/customers/{customer_id}` | Admin, Manager, User |
| **Customers** | `POST`, `PATCH`, `DELETE` | `/customers`, `/customers/{customer_id}` | Admin, Manager |
| **Deals** | `GET` | `/deals`, `/deals/{deal_id}` | Admin, Manager, User |
| **Deals** | `POST`, `PATCH`, `DELETE` | `/deals`, `/deals/{deal_id}` | Admin, Manager |

## 📄 Pagination & Filtering

All list endpoints (`/customers`, `/users`, `/deals`) support offset pagination and flexible filtering. Filters are applied **before** pagination, so `total` always reflects the filtered dataset.

## 📁 Project Structure

The project follows a modular architecture where each business domain is isolated with its own models, schemas, CRUD operations, and routers:

```text
.
├── alembic/                 # Database migrations (Alembic)
├── crm/
│   ├── common/              # Shared enums (UserRole, UserDepartment, DealStage) and utilities
│   ├── core/                # App configuration, database setup, and security (JWT)
│   ├── modules/             # Domain modules (users, customers, deals)
│   └── scripts/             # CLI utility scripts (e.g., admin creation)
├── tests/                   # Async test suite (Pytest, HTTPX)
├── alembic.ini              # Alembic configuration
├── docker-compose.yml       # Multi-container Docker setup
├── Dockerfile               # Application container image
├── main.py                  # FastAPI application entry point
├── Makefile                 # Shortcut commands for testing and running
├── pyproject.toml           # Project metadata and dependencies
└── uv.lock                  # Locked dependency versions (uv)
```

## 🔐 Role-Based Access Control (RBAC)

Access to endpoints is restricted via custom FastAPI dependencies based on user roles:
- **Admin:** Full access to users, customers, and deals management.
- **Manager:** Can create, update, and delete customers and deals; read-only access to users.
- **User:** Read-only access to CRM entities.
