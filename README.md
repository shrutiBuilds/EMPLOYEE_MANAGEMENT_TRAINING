# Employee Management System — Training Project

A production-ready FastAPI training project built for intern onboarding.
Interns learn professional API development by studying a complete reference
module and independently implementing their own assigned module.

---

## Project Overview

| Item | Detail |
|---|---|
| Framework | FastAPI 0.115 |
| Language | Python 3.12 |
| ORM | SQLAlchemy 2.0 |
| Database | SQL Server (via pyodbc) |
| Validation | Pydantic v2 |
| Auth | JWT (python-jose + passlib/bcrypt) |
| Migrations | Alembic |

---

## Folder Structure

```
EMPLOYEE_MANAGEMENT_TRAINING/
│
├── app/
│   ├── api/                        # HTTP route handlers
│   │   ├── department_routes.py    # ✅ COMPLETE — Reference module
│   │   ├── employee_routes.py      # 🔧 Intern 1
│   │   ├── user_routes.py          # 🔧 Intern 2
│   │   ├── project_routes.py       # 🔧 Intern 3
│   │   └── designation_routes.py   # 🔧 Intern 4
│   │
│   ├── models/                     # SQLAlchemy ORM models
│   │   ├── department.py           # ✅ COMPLETE
│   │   ├── employee.py             # 🔧 Intern 1
│   │   ├── user.py                 # 🔧 Intern 2
│   │   ├── project.py              # 🔧 Intern 3
│   │   └── designation.py          # 🔧 Intern 4
│   │
│   ├── schemas/                    # Pydantic request/response schemas
│   │   ├── department_schema.py    # ✅ COMPLETE
│   │   ├── employee_schema.py      # 🔧 Intern 1
│   │   ├── user_schema.py          # 🔧 Intern 2
│   │   ├── project_schema.py       # 🔧 Intern 3
│   │   └── designation_schema.py   # 🔧 Intern 4
│   │
│   ├── repositories/               # Database access layer
│   │   ├── department_repository.py # ✅ COMPLETE
│   │   ├── employee_repository.py  # 🔧 Intern 1
│   │   ├── user_repository.py      # 🔧 Intern 2
│   │   ├── project_repository.py   # 🔧 Intern 3
│   │   └── designation_repository.py # 🔧 Intern 4
│   │
│   ├── services/                   # Business logic layer
│   │   ├── department_service.py   # ✅ COMPLETE
│   │   ├── employee_service.py     # 🔧 Intern 1
│   │   ├── user_service.py         # 🔧 Intern 2
│   │   ├── project_service.py      # 🔧 Intern 3
│   │   └── designation_service.py  # 🔧 Intern 4
│   │
│   ├── database/
│   │   ├── connection.py           # Engine creation
│   │   ├── session.py              # Session factory + get_db()
│   │   └── base.py                 # DeclarativeBase
│   │
│   ├── core/
│   │   ├── config.py               # Settings from .env
│   │   ├── security.py             # Password hashing + JWT
│   │   ├── constants.py            # App-wide string constants
│   │   └── exceptions.py           # Custom HTTP exceptions
│   │
│   ├── utils/
│   │   ├── logger.py               # Rotating file + console logger
│   │   └── response.py             # Standard API response helpers
│   │
│   └── tests/
│       ├── test_departments.py     # ✅ Reference test structure
│       └── ...                     # 🔧 Interns add their own tests
│
├── migrations/                     # Alembic migration scripts
├── main.py                         # FastAPI app entry point
├── alembic.ini                     # Alembic configuration
├── requirements.txt
├── .env.example
├── TASK_SHEET.md
└── README.md
```

---

## Architecture

```
Client Request
      │
      ▼
┌─────────────┐
│   Routes    │  ← HTTP layer. Validates input, calls service,
│  (api/)     │    returns standard response. No DB access here.
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Service   │  ← Business logic. Validates rules, orchestrates
│ (services/) │    calls to one or more repositories.
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Repository  │  ← Database access ONLY. No business logic.
│(repositories│    Returns ORM objects or None.
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Database   │  ← SQL Server via SQLAlchemy ORM + pyodbc
└─────────────┘
```

### Key Rules

- Routes **never** import `Session` or query the database directly.
- Services **never** return raw ORM objects to routes — always Pydantic schemas.
- Repositories **never** raise `HTTPException` — only plain Python exceptions.
- All endpoints return the standard envelope:
  ```json
  {
    "success": true,
    "message": "...",
    "data": {...},
    "errors": null
  }
  ```

---

## How To Run

### 1. Prerequisites

- Python 3.12+
- SQL Server (local or remote)
- ODBC Driver 17 for SQL Server installed
- Git

### 2. Clone and Setup

```bash
git clone <repository-url>
cd EMPLOYEE_MANAGEMENT_TRAINING

# Create virtual environment
python -m venv venv

# Activate (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
# Copy the example env file
cp .env.example .env

# Edit .env with your SQL Server credentials
# Generate a secret key:
python -c "import secrets; print(secrets.token_hex(32))"
```

### 4. Run Migrations

```bash
# Create tables in the database
alembic upgrade head
```

### 5. Start the Server

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 6. Access the API

| URL | Description |
|---|---|
| `http://localhost:8000/docs` | Swagger UI (interactive) |
| `http://localhost:8000/redoc` | ReDoc documentation |
| `http://localhost:8000/health` | Health check |
| `http://localhost:8000/api/v1/departments/` | Department endpoints |

---

## Intern Task Allocation

| Intern | Module | Files |
|---|---|---|
| Intern 1 | Employee Module | `employee.py`, `employee_schema.py`, `employee_repository.py`, `employee_service.py`, `employee_routes.py` |
| Intern 2 | User Auth Module | `user.py`, `user_schema.py`, `user_repository.py`, `user_service.py`, `user_routes.py` |
| Intern 3 | Project Module | `project.py`, `project_schema.py`, `project_repository.py`, `project_service.py`, `project_routes.py` |
| Intern 4 | Designation Module | `designation.py`, `designation_schema.py`, `designation_repository.py`, `designation_service.py`, `designation_routes.py` |

See `TASK_SHEET.md` for detailed per-intern instructions.

---

## Expected Deliverables

Each intern must deliver:

- [ ] Fully implemented model file
- [ ] Pydantic schemas (Create, Update, Out)
- [ ] Repository with all CRUD methods
- [ ] Service with business logic and validation
- [ ] Route file with all required endpoints
- [ ] Router registered in `main.py`
- [ ] Alembic migration for the new table
- [ ] At least 5 pytest test cases

---

## Coding Standards

### Naming Conventions

| Type | Convention | Example |
|---|---|---|
| Files | `snake_case.py` | `employee_service.py` |
| Classes | `PascalCase` | `EmployeeService` |
| Functions | `snake_case` | `get_employee_by_id` |
| Constants | `UPPER_SNAKE_CASE` | `DEPARTMENT_NOT_FOUND` |
| Variables | `snake_case` | `department_id` |

### Code Quality

- No `print()` statements — use `logger.info()` / `logger.error()`
- No raw SQL — use SQLAlchemy ORM only
- All functions must have docstrings
- Handle all exceptions using custom exception classes
- Never commit `.env` or credentials

### Response Format

Always use the helpers from `app.utils.response`:

```python
# Success
return success_response(message="...", data=result.model_dump())

# Paginated
return paginated_response(message="...", data=items, total=total, page=page, limit=limit)

# Error (let exceptions bubble to global handler — no manual error_response in routes)
raise NotFoundException("Department not found.")
```

---

## Git Workflow

```bash
# 1. Create a feature branch for your module
git checkout -b feature/intern1-employee-module

# 2. Commit frequently with meaningful messages
git commit -m "feat: add Employee SQLAlchemy model"
git commit -m "feat: add EmployeeRepository CRUD methods"
git commit -m "feat: add EmployeeService with validation"
git commit -m "feat: add Employee API routes"
git commit -m "test: add Employee endpoint tests"

# 3. Push and open a Pull Request
git push origin feature/intern1-employee-module

# 4. Request code review from your mentor before merging
```

### Commit Message Format

```
<type>: <short description>

Types: feat | fix | refactor | test | docs | chore
```
