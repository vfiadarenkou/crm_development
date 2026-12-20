# 🚀 FastAPI CRM System

A modern, asynchronous, and lightweight Customer Relationship Management (CRM) system built for managing clients, users, and deals. Designed with a strong focus on high performance, clean architecture, and security.

## 🛠 Tech Stack

- **Backend Framework:** [FastAPI](https://fastapi.tiangolo.com/) (Asynchronous, blazing fast, auto-generated documentation)
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy 2.0 (Using the asynchronous `asyncpg` driver)
- **Database Migrations:** Alembic
- **Data Validation:** Pydantic V2
- **Authentication & Security:** JWT (JSON Web Tokens), OAuth2, Bcrypt hashing
<!-- <<<<<<< feature/docker -->
- **Testing:** Pytest, HTTPX, aiosqlite (isolated in-memory DB for tests)
=======
- **Testing:** Pytest, HTTPX, aiosqlite (isolated in-memory DB for tests)
- **Package Manager:** [uv](https://github.com/astral-sh/uv)

## 📄 Pagination & Filtering

All list endpoints (`/clients`, `/users`, `/deals`) support offset pagination and flexible filtering. Filters are applied **before** pagination, so `total` always reflects the filtered dataset.

## 📁 Project Structure

The project follows a modular architecture where each business domain is isolated with its own models, schemas, CRUD operations, and routers:

ASCII
crm/
├── common/          # Shared enums (UserRole, UserDepartment, DealStage) and utilities
├── core/            # App configuration, database setup, and security (JWT)
├── modules/
│   ├── users/       # User, role, and department management
│   ├── customers/   # Customer records management and filtering
│   └── deals/       # Deal tracking and pipeline stages
└── main.py          # FastAPI application entry point
