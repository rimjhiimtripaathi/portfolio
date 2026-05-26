# ADR 004: Phase 2 Backend Architecture

**Status:** Proposed  
**Date:** 2026-05-26  

## Context

Phase 1 delivered a static frontend portfolio. Phase 2 adds a backend API to power blog CRUD, contact form submissions, and GitHub API caching. The frontend currently uses client-side data fetching; Phase 2 will migrate those calls to the backend.

## Decisions

### 1. Backend Framework: FastAPI (Python)

- **FastAPI** chosen over Express (Node.js) for its async-first design, automatic OpenAPI/Swagger documentation, and Pydantic-based request/validation.
- Python is a new dependency for this project, but FastAPI's development speed and built-in docs make it worthwhile.
- Synchronous routes will be used for simplicity where async is unnecessary.

### 2. Database: SQLite (dev) → PostgreSQL (prod)

- **Development:** SQLite via SQLAlchemy — zero setup, file-based, sufficient for local testing.
- **Production:** PostgreSQL — robust, concurrent, suited for real deployment.
- SQLAlchemy with Alembic migrations provides a single ORM layer for both databases.
- The `DATABASE_URL` environment variable switches between SQLite and PostgreSQL.

### 3. Project Structure

```
portfolio/
├── backend/                   # New — FastAPI backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py            # FastAPI app instance
│   │   ├── config.py          # Settings via pydantic-settings
│   │   ├── database.py        # SQLAlchemy engine, session
│   │   ├── models/            # SQLAlchemy ORM models
│   │   │   ├── __init__.py
│   │   │   ├── blog.py
│   │   │   └── contact.py
│   │   ├── schemas/           # Pydantic request/response schemas
│   │   │   ├── __init__.py
│   │   │   ├── blog.py
│   │   │   └── contact.py
│   │   ├── routers/           # API route handlers
│   │   │   ├── __init__.py
│   │   │   ├── blog.py
│   │   │   ├── contact.py
│   │   │   └── github.py
│   │   └── services/          # Business logic
│   │       ├── __init__.py
│   │       ├── blog.py
│   │       └── github.py
│   ├── alembic/               # Database migrations
│   ├── alembic.ini
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── docker-compose.yml         # Updated — add backend + PostgreSQL services
├── ...
```

### 4. API Endpoints

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/api/health` | Health check |
| `GET` | `/api/blog` | List all posts |
| `GET` | `/api/blog/{slug}` | Get single post |
| `POST` | `/api/blog` | Create post (future admin) |
| `PUT` | `/api/blog/{slug}` | Update post (future admin) |
| `DELETE` | `/api/blog/{slug}` | Delete post (future admin) |
| `POST` | `/api/contact` | Submit contact form |
| `GET` | `/api/projects` | Cached GitHub repos |

### 5. Docker Setup

- **Backend service** (`backend/Dockerfile`) — Python 3.12-slim, FastAPI served via `uvicorn`.
- **PostgreSQL service** — Standard `postgres:16-alpine` image, only in production profile.
- **Nginx** updated to proxy `/api/` requests to the backend.

### 6. Migration Path from Phase 1

- `useGitHubRepos.js` → fetch from `/api/projects` instead of GitHub directly.
- `useMarkdown.js` → fetch from `/api/blog/{slug}` instead of static file.
- `Blog.jsx` post list → fetch from `/api/blog`.
- `Contact.jsx` form submission → `POST` to `/api/contact`.
- Static markdown files in `src/content/blog/` will be migrated to the database.

## Consequences

- Python runtime required — increases Docker image complexity.
- Frontend data fetching migrates from client-side to backend-proxied.
- Developers need Python 3.12+ locally for backend work.
- Alembic migrations manage schema changes cleanly.
- PostgreSQL requires Docker in production; SQLite keeps dev lightweight.
- Blog content moves from flat files to database — existing markdown files need a one-time migration.
