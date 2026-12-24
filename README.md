# 🚀 FastAPI CRM System

A modern, asynchronous, and lightweight Customer Relationship Management (CRM) system built for managing customers, users, and deals. Designed with a strong focus on high performance, clean architecture, and security.

## 🛠 Tech Stack

- **Backend Framework:** [FastAPI](https://fastapi.tiangolo.com/) (Asynchronous, blazing fast, auto-generated documentation)
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy 2.0 (Using the asynchronous `asyncpg` driver)
- **Database Migrations:** Alembic
- **Data Validation:** Pydantic V2
- **Authentication & Security:** JWT (JSON Web Tokens), OAuth2, Bcrypt hashing
- **Testing:** Pytest, HTTPX, aiosqlite (isolated in-memory DB for tests)
- **Package Manager:** [uv](https://github.com/astral-sh/uv)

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
├── seed_*.sql               # SQL seed scripts for initial database data
└── uv.lock                  # Locked dependency versions (uv)
```

## 🔐 Role-Based Access Control (RBAC)

Access to endpoints is restricted via custom FastAPI dependencies based on user roles:
- **Admin:** Full access to users, customers, and deals management.
- **Manager:** Can create, update, and delete customers and deals; read-only access to users.
- **User:** Read-only access to CRM entities.
