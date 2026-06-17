# Sprint 1 - Foundation

## Packages Used

### fastapi
Purpose:
API Framework

Why?
Used to build REST APIs for ICIP.

---

### uvicorn
Purpose:
ASGI Server

Why?
Runs FastAPI application.

---

### sqlalchemy
Purpose:
ORM

Why?
Converts Python objects to database operations.

Example:
user.name instead of writing SQL queries everywhere.

---

### alembic
Purpose:
Database Migration

Why?
Manage database schema changes.

Commands:
alembic revision --autogenerate -m "create users table"
alembic upgrade head

---

### psycopg2-binary
Purpose:
PostgreSQL Driver

Why?
Connect FastAPI application with PostgreSQL database.

---

### python-jose
Purpose:
JWT Authentication

Why?
Generate and verify Access Tokens.

---

### passlib
Purpose:
Password Hashing

Why?
Hash passwords securely.

---

### bcrypt
Purpose:
Hashing Algorithm

Why?
Used by passlib for secure password storage.

---

### python-dotenv
Purpose:
Environment Variables

Why?
Read secrets from .env file.

Example:
DATABASE_URL
SECRET_KEY

---

### pydantic-settings
Purpose:
Configuration Management

Why?
Load application settings from environment.

---

### email-validator
Purpose:
Email Validation

Why?
Validate user email during registration.

---

### python-multipart
Purpose:
Form Data Support

Why?
Handle login forms and file uploads.

---

### loguru
Purpose:
Application Logging

Why?
Store application logs.

Example:
INFO
WARNING
ERROR

---

### pytest
Purpose:
Testing

Why?
Unit testing and API testing.

---

### httpx
Purpose:
API Client

Why?
Test FastAPI endpoints.