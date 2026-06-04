# Intern Task Sheet — Employee Management System

> **Mentor Note:** Each intern is responsible for one complete module.
> Study the Department module as your reference implementation before starting.
> All files contain detailed TODO comments to guide you step by step.

---

## Reference Module (Study First)

Before starting your own module, read these files in order:

1. `app/models/department.py` — ORM model structure
2. `app/schemas/department_schema.py` — Pydantic schema pattern
3. `app/repositories/department_repository.py` — Database access pattern
4. `app/services/department_service.py` — Business logic pattern
5. `app/api/department_routes.py` — Route handler pattern

---

---

## INTERN 1 — Employee Module

### Objective

Build the complete Employee module following the Department module as a reference.
Employees belong to departments, so you will need to validate department existence
in your service layer.

### Files To Modify

| File | Action |
|---|---|
| `app/models/employee.py` | Implement the Employee ORM model |
| `app/schemas/employee_schema.py` | Implement Create, Update, Out schemas |
| `app/repositories/employee_repository.py` | Implement all repository methods |
| `app/services/employee_service.py` | Implement service with business rules |
| `app/api/employee_routes.py` | Implement all CRUD + pagination routes |
| `main.py` | Uncomment the employee router registration |

### Database Table

**Table name:** `employees`

| Column | Type | Constraints |
|---|---|---|
| `employee_id` | INT | PK, Auto-increment |
| `employee_code` | VARCHAR(20) | Unique, Not Null |
| `employee_name` | VARCHAR(150) | Not Null |
| `email` | VARCHAR(200) | Unique, Not Null |
| `mobile_no` | VARCHAR(15) | Nullable |
| `department_id` | INT | FK → departments, Not Null |
| `joining_date` | DATE | Not Null |
| `is_active` | BIT | Not Null, Default 1 |

### Expected APIs

| Method | URL | Description |
|---|---|---|
| GET | `/api/v1/employees/` | List employees (paginated + search) |
| GET | `/api/v1/employees/{id}` | Get employee by ID |
| POST | `/api/v1/employees/` | Create new employee |
| PUT | `/api/v1/employees/{id}` | Update employee |
| DELETE | `/api/v1/employees/{id}` | Soft-delete employee |

### Acceptance Criteria

- [ ] `employee_code` is always stored in UPPERCASE (e.g., `EMP001`)
- [ ] Email uniqueness is validated before create and update
- [ ] `department_id` references an existing, active department
- [ ] GET list supports `page`, `limit`, and `search` query parameters
- [ ] `search` filters by name, email, OR employee_code
- [ ] Soft delete sets `is_active = False` (record is NOT physically deleted)
- [ ] All responses use the standard envelope format from `response.py`
- [ ] All errors raise exceptions from `app.core.exceptions`

### Review Checklist

- [ ] Model inherits from `Base` and uses `mapped_column`
- [ ] ForeignKey to `departments.department_id` is defined
- [ ] All three schemas (Create, Update, Out) are implemented
- [ ] `EmployeeOut` has `model_config = {"from_attributes": True}`
- [ ] Repository has `get_all`, `get_count`, `get_by_id`, `get_by_email`, `get_by_code`, `create`, `update`, `soft_delete`
- [ ] Service validates email and code uniqueness
- [ ] Service validates department exists
- [ ] Routes use `Depends(get_db)` and `Depends(get_employee_service)`
- [ ] At least 5 pytest tests written

---

---

## INTERN 2 — User Authentication Module

### Objective

Build a complete JWT authentication system. Users can register, log in, and
access protected endpoints using a Bearer token. Understand password hashing,
token generation, and role-based access control.

### Files To Modify

| File | Action |
|---|---|
| `app/models/user.py` | Implement the User ORM model |
| `app/schemas/user_schema.py` | Implement Register, Login, TokenResponse, Out schemas |
| `app/repositories/user_repository.py` | Implement all repository methods |
| `app/services/user_service.py` | Implement auth logic (hash, verify, JWT) |
| `app/api/user_routes.py` | Implement auth endpoints + protected routes |
| `main.py` | Uncomment the user router registration |

### Database Table

**Table name:** `users`

| Column | Type | Constraints |
|---|---|---|
| `user_id` | INT | PK, Auto-increment |
| `username` | VARCHAR(80) | Unique, Not Null |
| `email` | VARCHAR(200) | Unique, Not Null |
| `password_hash` | VARCHAR(255) | Not Null |
| `role` | VARCHAR(20) | Not Null, Default 'user' |
| `is_active` | BIT | Not Null, Default 1 |
| `created_at` | DATETIME | Not Null |

### Expected APIs

| Method | URL | Auth | Description |
|---|---|---|---|
| POST | `/api/v1/auth/register` | Public | Register a new user |
| POST | `/api/v1/auth/login` | Public | Login and get JWT |
| GET | `/api/v1/auth/me` | Protected | Get current user profile |
| GET | `/api/v1/auth/users` | Admin only | List all users |
| DELETE | `/api/v1/auth/users/{id}` | Admin only | Deactivate a user |

### Acceptance Criteria

- [ ] Passwords are NEVER stored in plain text — only bcrypt hash
- [ ] `verify_password()` from `app.core.security` is used for login
- [ ] JWT token is generated using `create_access_token()` from `app.core.security`
- [ ] Protected routes return 401 when no/invalid token is provided
- [ ] Admin-only routes return 403 when accessed by non-admin users
- [ ] `UserOut` schema does NOT contain `password` or `password_hash`
- [ ] Username uniqueness is validated on registration
- [ ] Email uniqueness is validated on registration

### Review Checklist

- [ ] `password_hash` column stores bcrypt output (starts with `$2b$`)
- [ ] `UserRegister` schema has password validation (min 8 chars, contains digit)
- [ ] `TokenResponse` schema is returned on successful login
- [ ] `get_current_user_dep` dependency extracts user from JWT
- [ ] `require_admin` dependency raises `ForbiddenException` for non-admins
- [ ] `decode_access_token` JWTError is caught and raises `UnauthorizedException`
- [ ] At least 5 pytest tests written (registration, login, invalid login, protected route)

---

---

## INTERN 3 — Project Module

### Objective

Build the complete Project module with CRUD operations, search, pagination,
and a dedicated status update endpoint (PATCH). Learn to enforce status
transition rules in the service layer.

### Files To Modify

| File | Action |
|---|---|
| `app/models/project.py` | Implement the Project ORM model |
| `app/schemas/project_schema.py` | Implement Create, Update, StatusUpdate, Out schemas |
| `app/repositories/project_repository.py` | Implement all repository methods |
| `app/services/project_service.py` | Implement service with business rules |
| `app/api/project_routes.py` | Implement all CRUD + PATCH status routes |
| `main.py` | Uncomment the project router registration |

### Database Table

**Table name:** `projects`

| Column | Type | Constraints |
|---|---|---|
| `project_id` | INT | PK, Auto-increment |
| `project_name` | VARCHAR(150) | Unique, Not Null |
| `project_description` | TEXT | Nullable |
| `start_date` | DATE | Not Null |
| `end_date` | DATE | Nullable |
| `status` | VARCHAR(20) | Not Null, Default 'pending' |
| `created_at` | DATETIME | Not Null |

### Expected APIs

| Method | URL | Description |
|---|---|---|
| GET | `/api/v1/projects/` | List projects (filter + paginate) |
| GET | `/api/v1/projects/{id}` | Get project by ID |
| POST | `/api/v1/projects/` | Create new project |
| PUT | `/api/v1/projects/{id}` | Update project |
| PATCH | `/api/v1/projects/{id}/status` | Update status only |
| DELETE | `/api/v1/projects/{id}` | Hard-delete project |

### Acceptance Criteria

- [ ] `end_date` must be after `start_date` when both are provided
- [ ] `status` must be one of: `pending`, `active`, `on_hold`, `completed`, `cancelled`
- [ ] GET list supports `status` (filter) and `search` (name filter) query params
- [ ] PATCH `/status` only changes the status field — other fields are untouched
- [ ] Project name uniqueness is validated before create and update
- [ ] DELETE is a hard delete (physical removal from database)
- [ ] (Bonus) Enforce status transition rules (e.g., `completed → pending` is invalid)

### Review Checklist

- [ ] `ProjectCreate` schema has `@model_validator` for date range validation
- [ ] `ProjectStatusUpdate` schema validates against `ProjectStatus.ALL`
- [ ] Repository has `update_status` as a separate, focused method
- [ ] PATCH route is defined BEFORE GET `/{project_id}` to avoid routing conflict
- [ ] Service enforces project name uniqueness
- [ ] At least 5 pytest tests written

---

---

## INTERN 4 — Designation Module

### Objective

Build the complete Designation module. Designations are job titles that belong
to departments. Learn to enforce composite uniqueness constraints (name + department)
and implement hard delete with dependency checks.

### Files To Modify

| File | Action |
|---|---|
| `app/models/designation.py` | Implement the Designation ORM model |
| `app/schemas/designation_schema.py` | Implement Create, Update, Out schemas |
| `app/repositories/designation_repository.py` | Implement all repository methods |
| `app/services/designation_service.py` | Implement service with business rules |
| `app/api/designation_routes.py` | Implement all CRUD routes |
| `main.py` | Uncomment the designation router registration |

### Database Table

**Table name:** `designations`

| Column | Type | Constraints |
|---|---|---|
| `designation_id` | INT | PK, Auto-increment |
| `designation_name` | VARCHAR(100) | Not Null |
| `department_id` | INT | FK → departments, Not Null |
| `description` | TEXT | Nullable |

**Composite Unique Constraint:** `(designation_name, department_id)` must be unique.

### Expected APIs

| Method | URL | Description |
|---|---|---|
| GET | `/api/v1/designations/` | List all designations (optional dept filter) |
| GET | `/api/v1/designations/{id}` | Get designation by ID |
| POST | `/api/v1/designations/` | Create new designation |
| PUT | `/api/v1/designations/{id}` | Update designation |
| DELETE | `/api/v1/designations/{id}` | Hard-delete designation |

### Acceptance Criteria

- [ ] `designation_name` is stored in Title Case (e.g., `Senior Engineer`)
- [ ] `department_id` references an existing, active department
- [ ] `(designation_name, department_id)` combination is unique
- [ ] GET list supports optional `department_id` query parameter
- [ ] DELETE is a hard delete — physically removes the record
- [ ] Before hard delete, check if any employees use this designation (raise `BadRequestException` if yes)
- [ ] Updating `department_id` re-validates uniqueness against the new department

### Review Checklist

- [ ] ForeignKey to `departments.department_id` is defined
- [ ] `DesignationCreate` has `@field_validator` for title-casing the name
- [ ] Repository has `get_by_name_and_department` for uniqueness checks
- [ ] Service uses `DepartmentRepository` to validate department existence
- [ ] `delete_designation` service method checks for employee dependencies
- [ ] At least 5 pytest tests written

---

## General Checklist (All Interns)

- [ ] My module's router is registered in `main.py`
- [ ] My Alembic migration is generated and tested: `alembic revision --autogenerate -m "..."`
- [ ] Running `alembic upgrade head` creates my table correctly
- [ ] All my endpoints appear in Swagger at `/docs`
- [ ] Swagger examples are accurate (not the default `string` placeholders)
- [ ] No hardcoded connection strings or credentials
- [ ] No unused imports in my files
- [ ] Code passes `ruff check .` with no errors
- [ ] Code is formatted with `black .`
- [ ] I have created a pull request for mentor review

---

## Mentor Review Criteria

| Criterion | Weight |
|---|---|
| Correct architecture (Route → Service → Repository) | 30% |
| Business rule validation | 25% |
| Code quality and readability | 20% |
| Test coverage | 15% |
| API design and Swagger documentation | 10% |
