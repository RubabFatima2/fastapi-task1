# TaskFlow API

<p align="center">
  <b>A production-style RESTful Task Management API built with FastAPI, SQLite/PostgreSQL, and Supabase Auth</b>
</p>

<p align="center">
  A backend project demonstrating CRUD operations, API design, request validation, database persistence, authentication with a real Identity Provider, and a clean separation between application logic, data storage, and auth.
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?logo=fastapi)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)
![Supabase](https://img.shields.io/badge/Supabase-Auth-3ECF8E?logo=supabase)
![Pydantic](https://img.shields.io/badge/Pydantic-Validation-E92063)
![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI-black)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

</p>

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Application Architecture](#application-architecture)
- [Project Structure](#project-structure)
- [Database Design](#database-design)
- [Authentication & Protected Routes](#authentication--protected-routes)
- [Installation](#installation)
- [Environment Variables](#environment-variables)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [API Examples](#api-examples)
- [Auth Examples](#auth-examples)
- [SQL Queries Tested](#sql-queries-tested)
- [Optional Features Implemented](#optional-features-implemented)
- [Deployment & One-Command Setup](#deployment--one-command-setup)
- [Testing](#testing)
- [Key Backend Concepts Demonstrated](#key-backend-concepts-demonstrated)
- [Learning Outcomes](#learning-outcomes)
- [Future Improvements](#future-improvements)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

---

## Overview

TaskFlow API is a backend REST API built with **FastAPI** that manages tasks through a complete set of CRUD operations, and now also secures those operations behind real user authentication.

The project originally stored tasks in an in-memory Python list. The storage layer was later upgraded to **SQLite**, so tasks persist across application restarts, and the project was further extended to support a **Dockerized PostgreSQL** backend for production-style deployment. Most recently, the API was secured end-to-end with **Supabase Auth**: users can sign up, log in, log out, and only authenticated users can reach protected routes. Throughout all of these changes, the core API contract stayed stable — only the underlying storage and security layers changed.

This project illustrates two core backend principles:

> The API defines what the application does.
> The database defines where the application stores its data.
> The Identity Provider defines who is allowed to ask.

---

## Features

### Core Features

- Create new tasks
- Retrieve all tasks
- Retrieve a task by ID
- Update existing tasks
- Delete tasks
- Persistent SQLite database storage
- Automatic database initialization and table creation
- Sample data seeding on first run
- Request validation using Pydantic models
- Interactive Swagger API documentation

### Authentication Features

- User sign up, log in, and log out via **Supabase Auth**
- JSON Web Token (JWT) issuance and verification
- Bearer-token protected routes (`Authorization: Bearer <token>`)
- Reusable authentication dependency (FastAPI `Depends`) guarding multiple routes
- Public vs. protected route separation
- Swagger UI "Authorize" padlock for testing authenticated routes directly in the browser
- Correct status codes for auth failures (`400`, `401`) alongside the existing CRUD codes

### Additional Features

- Health check endpoint
- Task statistics endpoint
- Endpoint for resetting test data
- Search and filtering via SQL queries
- Alphabetical task sorting
- PostgreSQL-backed persistent storage
- Environment variable configuration with `.env`
- Dockerized PostgreSQL database
- One-command startup with Docker Compose
- Repository pattern with an interchangeable storage layer
- SQL-based CRUD operations using Psycopg

---

## Tech Stack

| Technology | Usage |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API framework |
| Pydantic | Data validation and schemas |
| Supabase Auth | Identity Provider — accounts, password hashing, JWT issuing/verification |
| Docker | Containerization platform |
| Docker Compose | Multi-container application orchestration |
| python-dotenv | Environment variable management |
| SQL | Database queries |
| Uvicorn | Application server |
| Swagger UI | API testing and documentation, including bearer-token authorization |

---

## Application Architecture

The application follows a layered backend structure, now with an added auth layer sitting in front of protected routes:

```
                     Client
                       |
                       |
                HTTP Requests
             (Authorization: Bearer <token>)
                       |
                       |
                FastAPI Backend
                  (main.py)
                       |
                       |
          API Routes + Pydantic Models
                       |
          Auth Dependency (security guard)
             verifies JWT with Supabase
                       |
                       |
             Database Access Layer
                (tasks.py / auth_repository.py)
                       |
                       |
         PostgreSQL Database   +   Supabase Auth
                       |
                       |
                Docker Container
```

### Before Auth Integration

```
Client
  |
API  (wide open — anyone can call any route)
  |
Database
```

### After Auth Integration

```
                Client
                  |
                  |
          HTTP Requests / Responses
                  |
                  |
          FastAPI Application
              (main.py)
                  |
                  |
          Route & Validation Layer
      (API Endpoints + Pydantic Models)
                  |
                  |
        Auth Dependency (Depends(security))
     extracts token → verifies with Supabase
                  |
         ┌────────┴────────┐
         |                 |
   Public Routes     Protected Routes
   (no token)        (valid token required)
                  |
                  |
          Database Access Layer
              (tasks.py)
                  |
                  |
          SQLite / PostgreSQL Database
```

Requests to protected routes now only reach business logic after the token has been verified with Supabase — an invalid, missing, or tampered token is rejected with `401` before any database work happens.

### Docker View

```
task-manager-api
│
├── API Container
│       |
│       └── FastAPI + Python + Auth Dependency
│
└── Database Container
        |
        └── PostgreSQL
            |
            └── Volume
                |
                └── Persistent Data
```

---

## Project Structure

```
TaskFlow2/
│
├── main.py
│   └── FastAPI app setup and router registration
│
├── tasks.py
│   └── PostgreSQL database operations
│
├── app/
│   ├── routers/
│   │   ├── auth_router.py       # /auth/signup, /auth/login, /auth/logout
│   │   └── protected_router.py  # /protected/profile, /public/info
│   │
│   ├── services/
│   │   └── auth_service.py      # register / login / logout / get_profile logic
│   │
│   ├── repository/
│   │   └── auth_repository.py   # direct Supabase Auth SDK calls
│   │
│   ├── schemas/
│   │   └── auth.py              # LoginRequest, SignupRequest, TokenResponse, LogoutRequest, UserResponse
│   │
│   ├── dependencies/
│   │   ├── security.py          # HTTPBearer scheme (Swagger padlock)
│   │   └── auth.py              # get_current_user dependency (the guard)
│   │
│   └── supabase.py              # Supabase client initialization
│
├── images/
│   ├── database.png
│   └── swagger-auth.png         # Swagger screenshot with bearer padlock
│
├── pyproject.toml
│   └── Project dependencies
│
├── .env                        # Local secrets (NOT committed)
├── .env.example                # Template for others
├── .gitignore                  # Ignores .env, venv, cache
├── uv.lock
│   └── Dependency lock file
│
├── requirements.txt            # Python dependencies
└── README.md
```

> **Note:** Screenshots referenced in the [Testing](#testing) section (`1.png`, `2.png`, `3.png`, `swagger-auth.png`) should live in the `images/` folder alongside `database.png`. Keep this structure in sync with what's actually committed to the repo so the links don't break. Never commit real tokens in a screenshot — blur or redact the `access_token`/`refresh_token` values before adding them here.

---

## Database Design

### Database Choice

PostgreSQL was selected as the production database because it:

- Is a powerful relational database system used in real-world backend applications
- Supports advanced SQL queries and reliable data management
- Offers better scalability than file-based databases
- Runs as an independent database server inside a Docker container
- Supports persistent storage through Docker volumes
- Integrates efficiently with FastAPI applications

### Database Technology

**Database:** PostgreSQL
**Deployment:** Docker container
**Connection:** Environment-based connection string (`DATABASE_URL`)

Example:

```
postgres://postgres:dev@db:5432/tasks
```

### Database Schema

The application uses a `tasks` table:

| Column | Type | Description |
|---|---|---|
| id | SERIAL PRIMARY KEY | Unique task identifier |
| title | TEXT | Task description |
| done | BOOLEAN | Completion status |

> User accounts, password hashes, and sessions are **not** stored in this database at all — that data lives entirely inside Supabase Auth. This app never touches or stores a password.

### Database Initialization

On application startup, the system automatically:

- Connects to PostgreSQL using the `DATABASE_URL` environment variable
- Creates the `tasks` table if it does not already exist
- Inserts initial sample tasks only when the table is empty
- Preserves existing data using a Docker volume

### Data Persistence

PostgreSQL data is stored using a Docker volume:

```
PostgreSQL Container
        |
        ↓
  Docker Volume
        |
        ↓
Persistent Task Data
```

This ensures tasks remain available even after stopping and restarting the Docker containers.

---

## Authentication & Protected Routes

Authentication is handled entirely by **Supabase Auth**, acting as the Identity Provider. This app never hashes a password or signs a token itself — it only ever forwards credentials to Supabase and verifies the tokens Supabase hands back.

### The trust triangle

| Step | Who does it | What happens |
|---|---|---|
| 1. Sign up / Log in | Client → Supabase (via this API) | Client sends email + password; this API forwards them to Supabase Auth |
| 2. Token issued | Supabase → Client | Supabase validates the credentials and returns an `access_token` (JWT) and `refresh_token` |
| 3. Authenticated request | Client → this API | Client calls a protected route with `Authorization: Bearer <access_token>` |
| 4. Verification | This API → Supabase | The API asks Supabase whether the token is genuine before running the route logic |

### Auth routes

| Method | Route | Purpose | Auth required |
|---|---|---|---|
| POST | `/auth/signup` | Create a new user account | None |
| POST | `/auth/login` | Authenticate and return an access + refresh token | None |
| POST | `/auth/logout` | End the current session (revokes it with Supabase) | Bearer token |
| GET | `/protected/profile` | Return the authenticated user's own profile data | Bearer token |
| GET | `/public/info` | Open, unauthenticated informational route | None |

### How a protected route is guarded

1. `HTTPBearer` (configured in `dependencies/security.py`) tells FastAPI — and Swagger — that a route expects an `Authorization: Bearer <token>` header. This is also what makes the padlock icon appear in `/docs`.
2. A reusable dependency (`dependencies/auth.py`) extracts the token from that header and calls `supabase.auth.get_user(token)`, which makes a real network call to Supabase to confirm the token is genuine and not expired or tampered with.
3. If the token is missing, malformed, or invalid → the dependency raises `401 Unauthorized` before the route body ever runs.
4. If valid, the verified user is injected into the route, and the route's own logic runs.

Because this check lives in one dependency instead of being copy-pasted into every route, adding a new protected route is as simple as adding `Depends(get_current_user)` — no new auth code required.

### Logout and token pairs

Supabase issues **two** tokens at login:

- `access_token` — a short-lived JWT sent as the bearer token on every request.
- `refresh_token` — a longer-lived token used to obtain a new access token without logging in again.

`/auth/logout` requires **both**: the access_token from the `Authorization` header, and the refresh_token in the request body. Internally it calls `supabase.auth.set_session(access_token, refresh_token)` followed by `supabase.auth.sign_out()`, which revokes the session server-side. A successful logout returns `204 No Content`.

### Status codes used by auth routes

| Code | Meaning | When it happens |
|---|---|---|
| 201 | Created | Successful signup |
| 200 | OK | Successful login |
| 204 | No Content | Successful logout |
| 400 | Bad Request | Missing email/password on signup or login |
| 401 | Unauthorized | Missing, malformed, invalid, or expired token |

### Security notes

- The Supabase **anon key** is used in this app — it's safe for client-side/app use. The **service_role key** is never used here, since it bypasses all Row Level Security and must stay server-side and secret in any context that does use it.
- `.env` holds `SUPABASE_URL` and `SUPABASE_KEY` and is git-ignored; only `.env.example` with placeholder values is committed.
- Real tokens are never committed to the repo, logged in commit messages, or left un-redacted in screenshots.

---

## Installation

### Clone the Repository

```bash
git clone <repository-url>
cd TaskFlow2
```

### Create a Virtual Environment

```bash
uv venv
```

Activate the environment:

**Windows**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
uv sync
```

or:

```bash
uv add fastapi "uvicorn[standard]" supabase python-dotenv
```

---

## Environment Variables

Create a `.env` file (never committed — see `.gitignore`) based on `.env.example`:

```env
SUPABASE_URL=your_project_url
SUPABASE_KEY=your_anon_key
DATABASE_URL=postgres://postgres:dev@db:5432/tasks
PORT=8000
```

| Variable | Description |
|---|---|
| `SUPABASE_URL` | Your Supabase project URL (Project Settings → API) |
| `SUPABASE_KEY` | Your Supabase **anon** key — never the `service_role` key |
| `DATABASE_URL` | PostgreSQL connection string for the tasks database |
| `PORT` | Local port the API runs on |

⚠️ **Security note:** In Supabase, under Authentication → Sign In / Providers → Email, "Confirm email" was turned off for local development so a fresh signup can log in immediately. In a real production setup this should stay **on**.

---

## Running the Application

Start the server:

```bash
uv run uvicorn main:app --reload
```

The application runs at:

```
http://127.0.0.1:8000
```

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

---

## API Endpoints

| Method | Endpoint | Description | Success Code | Error Codes | Auth |
|-|-|-|-|-|-|
| GET | / | API information | 200 | — | None |
| GET | /health | Health check | 200 | — | None |
| GET | /public/info | Public, open info route | 200 | — | None |
| POST | /auth/signup | Create a new user account | 201 | 400 (missing fields) | None |
| POST | /auth/login | Log in and receive access + refresh tokens | 200 | 400 (missing fields), 401 (bad credentials) | None |
| POST | /auth/logout | End the current session | 204 | 401 (invalid/missing token) | Bearer token |
| GET | /protected/profile | Return the authenticated user's profile | 200 | 401 (invalid/missing token) | Bearer token |
| GET | /tasks | Get all tasks | 200 | 422 (invalid query param) | None |
| GET | /tasks/{id} | Get task by ID | 200 | 404 (task not found) | None |
| POST | /tasks | Create task | 201 | 422 (validation error) | None |
| PUT | /tasks/{id} | Update task | 200 | 404 (task not found), 422 (validation error) | None |
| DELETE | /tasks/{id} | Delete task | 200 | 404 (task not found) | None |
| GET | /stats | Task statistics | 200 | — | None |
| POST | /reset | Reset tasks | 200 | — | None |

### Example Error Response

```json
{
  "detail": "Task with id 42 not found"
}
```

### Example Validation Error Response (422)

```json
{
  "detail": [
    {
      "loc": ["body", "title"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

---

## API Examples

### Create Task

**Request**

```
POST /tasks
```

Body:

```json
{
  "title": "Complete backend assignment"
}
```

**Response** (`201 Created`):

```json
{
  "id": 4,
  "title": "Complete backend assignment",
  "done": false
}
```

### Update Task

```
PUT /tasks/4
```

Body:

```json
{
  "title": "Complete SQLite integration",
  "done": true
}
```

Response: `200 OK`, or `404 Not Found` if the ID doesn't exist.

### Delete Task

```
DELETE /tasks/4
```

**Response** (`200 OK`):

```json
{
  "status": "Task deleted"
}
```

---

## Auth Examples

### Sign Up

```
POST /auth/signup
```

Body:

```json
{
  "email": "test@example.com",
  "password": "password123"
}
```

**Response** (`201 Created`):

```json
{
  "id": "5f13760f-9a4b-4900-bd08-945523c6cbdc",
  "email": "test@example.com"
}
```

### Log In

```
POST /auth/login
```

Body:

```json
{
  "email": "test@example.com",
  "password": "password123"
}
```

**Response** (`200 OK`):

```json
{
  "access_token": "<jwt>",
  "refresh_token": "<refresh_token>"
}
```

### Access a Protected Route

```
GET /protected/profile
Authorization: Bearer <access_token>
```

**Response** (`200 OK`): the authenticated user's safe profile fields (id, email, created date).

Missing or invalid token → `401 Unauthorized`:

```json
{
  "detail": "Invalid or expired token"
}
```

### Log Out

```
POST /auth/logout
Authorization: Bearer <access_token>
```

Body:

```json
{
  "refresh_token": "<refresh_token>"
}
```

**Response**: `204 No Content`

---

## SQL Queries Tested

**Fetch all tasks**

```sql
SELECT * FROM tasks;
```

**Fetch completed tasks**

```sql
SELECT *
FROM tasks
WHERE done = 1;
```

**Count tasks**

```sql
SELECT COUNT(*)
FROM tasks;
```

**Update tasks**

```sql
UPDATE tasks
SET done = 1;
```

**Delete completed tasks**

```sql
DELETE FROM tasks
WHERE done = 1;
```

---

## Optional Features Implemented

In addition to the core CRUD requirements, the following optional features have been implemented using SQL queries.

### 🔍 Search Tasks

Search tasks by title using SQL's `LIKE` operator.

**Endpoint**

```http
GET /tasks?search=milk
```

**Example**

```http
GET /tasks?search=learn
```

**SQL Query**

```sql
SELECT * FROM tasks
WHERE title LIKE '%learn%'
ORDER BY title ASC;
```

**Example Response**

```json
[
  {
    "id": 1,
    "title": "Learn FastAPI",
    "done": false,
    "created_at": "2026-07-23 15:10:20",
    "updated_at": "2026-07-23 15:10:20"
  }
]
```

### ✅ Filter Tasks by Completion Status

Retrieve only completed or pending tasks.

**Endpoint**

```http
GET /tasks?done=true
```

or

```http
GET /tasks?done=false
```

**SQL Query**

```sql
SELECT * FROM tasks
WHERE done = ?
ORDER BY title ASC;
```

**Example Response**

```json
[
  {
    "id": 2,
    "title": "Learn SQLite",
    "done": true
  }
]
```

### 🔤 Alphabetical Sorting

All task lists are automatically sorted alphabetically by title.

**SQL Query**

```sql
SELECT * FROM tasks
ORDER BY title ASC;
```

### 📊 Task Statistics

Retrieve summary statistics directly from SQLite using SQL aggregate functions.

**Endpoint**

```http
GET /stats
```

**SQL Queries**

```sql
SELECT COUNT(*) FROM tasks;
```

```sql
SELECT COUNT(*) FROM tasks
WHERE done = 1;
```

```sql
SELECT COUNT(*) FROM tasks
WHERE done = 0;
```

**Example Response**

```json
{
  "total": 8,
  "completed": 3,
  "pending": 5
}
```

### 🕒 Automatic Timestamps

Each task stores creation and last-updated timestamps.

**Database Schema**

```sql
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
```

**Update Query**

Whenever a task is updated, the `updated_at` column is refreshed automatically:

```sql
UPDATE tasks
SET
    title = %s,
    done = %s,
    updated_at = CURRENT_TIMESTAMP
WHERE id = %s;
```

### 💾 SQL Features Used

| Feature | SQL Statement |
|---------|---------------|
| Search | `LIKE` |
| Filtering | `WHERE` |
| Sorting | `ORDER BY` |
| Statistics | `COUNT(*)` |
| Insert | `INSERT INTO` |
| Update | `UPDATE` |
| Delete | `DELETE` |
| Retrieve | `SELECT` |
| Parameterized Queries | `?` placeholders |

### 📌 Sample API Requests

**Get all tasks**

```http
GET /tasks
```

**Search tasks**

```http
GET /tasks?search=sqlite
```

**Filter completed tasks**

```http
GET /tasks?done=true
```

**Filter pending tasks**

```http
GET /tasks?done=false
```

**Get task statistics**

```http
GET /stats
```

### 🚀 Key Improvements

- Persistent storage using SQLite
- SQL-based CRUD operations
- Parameterized queries to prevent SQL injection
- Search functionality using `LIKE`
- Filtering using SQL `WHERE`
- Automatic alphabetical sorting
- SQL aggregate functions (`COUNT`)
- Automatic timestamps (`created_at`, `updated_at`)
- Clean RESTful API built with FastAPI
- Real authentication and protected routes via Supabase Auth

### Database

![Task.db](images/3.png)
*Accessed through SQL / DB Browser for SQLite*

---
Here's a professional **README.md** section you can directly paste under **"Optional Extras"** or **"Bonus Features"**.

````md
# ⭐ Optional Extras

In addition to the required assignment features, the following optional enhancements were implemented to improve reliability, demonstrate Docker best practices, and prepare the project for future scalability.

---

## 1. Database Persistence Experiment (Mortality Experiment)

To understand why Docker volumes are important, a persistence experiment was performed.

### Experiment

1. Started the PostgreSQL container **without a Docker volume**.
2. Created several tasks in the database.
3. Removed the PostgreSQL container.
4. Started a fresh PostgreSQL container.

### Observation

All previously stored tasks disappeared because the database files were stored only inside the container.

### Why Docker Volumes Exist

Docker containers are **ephemeral**, meaning they can be removed and recreated at any time. A Docker volume stores database files outside the container so that application data survives container deletion, upgrades, and restarts.

---

## 2. Real Database Health Check

A production-style health check endpoint was implemented.

### Endpoint

```
GET /health
```

### Behaviour

The endpoint performs a simple database query:

```sql
SELECT 1;
```

If the query succeeds, the API returns:

```json
{
  "status": "ok",
  "db": "ok"
}
```

If the database cannot be reached:

```json
{
  "status": "error",
  "db": "failed"
}
```

### Why This Matters

Many production systems use health endpoints to determine whether an application is ready to receive traffic. Load balancers, Kubernetes, Docker Compose, and cloud platforms often rely on these checks before routing requests to an application.

---

## 3. Redis Integration

Redis was added as an additional service using Docker Compose.

```yaml
redis:
  image: redis:latest
```

The application connects to Redis during startup and sends a **PING** request to verify connectivity.

Successful startup confirms that:

- Redis container is running.
- Docker networking is configured correctly.
- FastAPI can communicate with Redis.

### Manual Verification

Redis CLI was used to verify the connection.

```bash
docker exec -it task1-redis-1 redis-cli
```

```text
PING
```

Output:

```text
PONG
```

Additional Redis commands tested:

```text
SET name Rubab
GET name
KEYS *
DEL name
```

Redis has been successfully integrated and is ready for future features such as:

- Response caching
- Rate limiting
- Session storage
- Background job queues

---

## 4. PostgreSQL Health Check in Docker Compose

During development, the API occasionally started before PostgreSQL had finished initializing, causing connection failures.

To solve this, a Docker health check was added.

```yaml
healthcheck:
  test: ["CMD-SHELL", "pg_isready -U postgres -d tasks"]
  interval: 5s
  timeout: 5s
  retries: 5
```

The API service waits until PostgreSQL reports itself as healthy before starting.

```yaml
depends_on:
  db:
    condition: service_healthy
```

This prevents startup race conditions and ensures reliable application initialization.

---

## 5. Docker Networking

The application consists of three containers connected through Docker Compose:

- FastAPI API
- PostgreSQL Database
- Redis

Docker automatically creates an internal network where services communicate using their service names.

```
FastAPI  --->  db:5432
FastAPI  --->  redis:6379
```

No IP addresses need to be hardcoded because Docker provides built-in service discovery.

---

## 6. Lessons Learned

Implementing these optional features provided practical experience with:

- Docker volumes and persistent storage
- Container lifecycle management
- PostgreSQL initialization
- Docker networking
- Service discovery
- Health checks
- Startup dependencies
- Redis integration
- Debugging Docker Compose applications
- Production-ready container orchestration

---

## Extras Implemented

| Feature | Status |
|---------|:------:|
| Database Persistence Experiment | ✅ |
| Real Database Health Check (`SELECT 1`) | ✅ |
| Redis Integration | ✅ |
| Redis Startup PING | ✅ |
| PostgreSQL Docker Health Check | ✅ |
| Docker Service Dependencies | ✅ |
| Docker Networking Demonstration | ✅ |
| Multi-stage Dockerfile | ❌ Not Implemented |
| Database Index + EXPLAIN ANALYZE | ❌ Not Implemented |

---

These optional enhancements make the application more reliable, closer to production standards, and provide a stronger understanding of Docker, PostgreSQL, and distributed application architecture.
````
---
## Testing

The API was tested using:

- Swagger UI
- curl
- Postman

### Swagger UI (CRUD)

![Swagger UI](images/1.png)

### Swagger UI (Authentication)

`/docs` shows a lock icon next to protected routes (`/auth/logout`, `/protected/profile`). Clicking **Authorize** and pasting an access token lets you run **Try it out** on those routes directly from the browser, with no curl needed.

![Swagger UI Auth](images/swagger-auth.png)

> Token values in the screenshot above are blurred/redacted — never commit or screenshot a real, unredacted `access_token` or `refresh_token`.

### Sample curl Commands — Tasks

```bash
# Get all tasks
curl -X GET http://127.0.0.1:8000/tasks

# Create a task
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Complete backend assignment"}'

# Update a task
curl -X PUT http://127.0.0.1:8000/tasks/4 \
  -H "Content-Type: application/json" \
  -d '{"title": "Complete SQLite integration", "done": true}'

# Delete a task
curl -X DELETE http://127.0.0.1:8000/tasks/4
```

### Sample curl Commands — Auth

```bash
# Sign up
curl -i -X POST http://127.0.0.1:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Log in
curl -i -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Call a protected route with the access_token from login
curl -i http://127.0.0.1:8000/protected/profile \
  -H "Authorization: Bearer <access_token>"

# Log out with the access_token (header) and refresh_token (body)
curl -i -X POST http://127.0.0.1:8000/auth/logout \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"refresh_token": "<refresh_token>"}'
```

Expected results:

- Signup with a missing password → `400`
- Login with valid credentials → `200` with `access_token` and `refresh_token`
- `/protected/profile` with a valid token → `200`; with a tampered/expired token → `401`
- `/auth/logout` with valid tokens → `204`; reusing the same access_token afterward on `/protected/profile` → `401`, confirming the session was actually revoked server-side

### Persistence Testing

1. Created tasks through the API
2. Restarted the FastAPI server
3. Called `GET /tasks`
4. Verified the data remained available

---

## Key Backend Concepts Demonstrated

### API Layer

Responsible for:

- Receiving requests
- Validating input
- Returning responses

### Database Layer

Responsible for:

- Executing SQL queries
- Saving data
- Updating records

### Pydantic Models

Responsible for:

- Defining request schemas
- Enforcing type validation
- Handling data conversion

### Auth Layer

Responsible for:

- Forwarding credentials to Supabase Auth (never storing or hashing passwords itself)
- Verifying bearer tokens on protected routes via a reusable dependency
- Returning correct status codes (`400` / `401`) on auth failures
- Ending sessions cleanly on logout, including server-side revocation

---

## Deployment & One-Command Setup

This project is designed so that any developer can clone the repository and run the complete application stack with a single command.

The stack includes:

- FastAPI backend application
- PostgreSQL database
- Supabase Auth (external, cloud-hosted — no container needed)
- Docker containerization
- Docker Compose orchestration
- Persistent database storage using Docker volumes

### 1. Clone the Repository

```bash
git clone <repository-url>
cd task-manager-api
```

### 2. Configure Environment Variables

Create your local environment file from the provided template:

```bash
cp .env.example .env
```

The `.env` file contains the database and Supabase configuration, for example:

```env
DATABASE_URL=postgres://postgres:dev@db:5432/tasks
SUPABASE_URL=your_project_url
SUPABASE_KEY=your_anon_key
```

⚠️ **Security Note:** The `.env` file contains sensitive configuration and is excluded from Git via `.gitignore`. Only `.env.example`, with placeholder values, is committed. Supabase keys must never reach GitHub — bots scrape newly exposed keys within minutes.

### 3. Run the Application

Start the complete backend stack:

```bash
docker compose up
```

Docker Compose automatically starts:

```
FastAPI Application Container
            |
            |
            ↓
PostgreSQL Database Container
```

The application then automatically:

- Starts the FastAPI server
- Connects to PostgreSQL
- Connects to Supabase Auth using the configured URL/key
- Creates the `tasks` table if it does not exist
- Inserts initial seed tasks only when the database is empty
- Keeps data persistent using Docker volumes

### 4. Verify the API

Once the containers are running, test the API:

```bash
curl -i http://localhost:8000/tasks
```

Example response:

```http
HTTP/1.1 200 OK
Content-Type: application/json
```

```json
[
  {
    "id": 1,
    "title": "Learn FastAPI",
    "done": false
  },
  {
    "id": 2,
    "title": "Learn PostgreSQL",
    "done": false
  }
]
```

Then verify auth is wired up:

```bash
curl -i -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'
```

Expect a `200` with an `access_token` in the response.

### 5. Verify the Database

The PostgreSQL database can be accessed inside the running container:

```bash
docker exec -it taskdb psql -U postgres -d tasks
```

View available tables:

```sql
\dt
```

Check stored task data:

```sql
SELECT * FROM tasks;
```

Example output:

```
 id | title              | done
----|--------------------|------
 1  | Learn FastAPI      | false
 2  | Learn PostgreSQL   | false
 3  | Build Task API     | false
```

### Clean Installation Test

The project was verified using a fresh environment:

```bash
cp .env.example .env
docker compose up
```

Expected result:

- ✅ Application starts successfully
- ✅ PostgreSQL connects automatically
- ✅ Supabase Auth connects successfully
- ✅ Database tables are created automatically
- ✅ Seed data is inserted only on first run
- ✅ API endpoints work without manual database setup
- ✅ Signup/login/logout work end to end
- ✅ Protected routes reject invalid tokens and accept valid ones
- ✅ Data remains available after restarting containers

### Database Screenshot

The PostgreSQL database state is captured below:

```
screenshots/postgres-data.png
```

The screenshot includes:

- PostgreSQL table listing (`\dt`)
- Task records from `SELECT * FROM tasks`
- Running database container verification

### Deployment Commit History

```
Stage 0: setup server and supabase client
Stage 1: signup and login routes working
Stage 2: public route and unverified protected route
Stage 3: profile route token verification
Stage 4: auth middleware and logout endpoint
Stage 5: Swagger UI documentation with bearer auth
Stage 6: publish to GitHub and write README
```

The repository now allows any developer to clone, configure, and run the complete, authenticated application stack using Docker Compose.

---

## Learning Outcomes

Through this project, I learned:

- Designing REST APIs with FastAPI
- Working with request bodies
- Using Pydantic schemas
- Performing SQL CRUD operations
- Connecting applications to databases
- Separating routes from database logic
- Understanding data persistence
- Integrating a real Identity Provider (Supabase Auth) instead of rolling custom auth
- The difference between an `access_token` and a `refresh_token`, and why they're handled differently
- Building a reusable auth dependency instead of duplicating token checks per route
- Configuring Swagger's bearer security scheme so protected routes are testable from the browser
- Writing professional backend documentation

---

## Future Improvements

Possible improvements include:

- Role-based authorization (e.g. a `403 Forbidden` admin-only route)
- A dedicated refresh-token endpoint to exchange a refresh token for a new access token
- Rate-limiting `/auth/login` to slow brute-force attempts
- Automated testing
- Database migrations
- Pagination
- Async database operations

---

## Contributing

This is a personal learning project built to practice backend engineering and API design. It's not currently set up to accept external contributions, but feedback, suggestions, and issue reports are welcome — feel free to open an issue if you spot a bug or have an idea for improvement.

---

## License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

You are free to use, copy, modify, and distribute this code for educational or personal purposes, provided the original copyright notice is retained.

---

## Author

**Rubab Fatima**
GitHub: [RubabFatima2](https://github.com/RubabFatima2)