# AGENTS.md

## Project: Portfolio Website

Personal portfolio for **rimjhiimtripaathi** — showcases GitHub projects, blog, about, and contact sections.

- **Language:** JavaScript (React 18 + Vite)
- **Styling:** Tailwind CSS 3 (dark/light mode)
- **Infra:** Docker (multi-stage build + nginx-alpine), ngrok (free plan, random URL)

## Commands

### Development

| Command | Purpose |
|---|---|
| `npm install` | Install dependencies |
| `npm run dev` | Start Vite dev server (localhost:5173) |
| `npm run build` | Production build |

### Docker Deployment

| Command | Purpose |
|---|---|
| `docker compose up -d --build` | Build & run (app on port 8080, backend on 8000) |
| `docker compose logs -f` | Tail logs from all services |
| `docker compose logs -f backend` | Tail backend logs only |
| `docker compose down` | Stop containers |
| `docker compose down -v` | Stop + destroy volumes (including database) |

### Preview / Public Access

| Command | Purpose |
|---|---|
| `ngrok http 8080` | Expose Docker container via random ngrok URL |
| `caddy run` | Local TLS termination (alternative to ngrok) |

### Backend (direct, without Docker)

| Command | Purpose |
|---|---|
| `cd backend && pip install -r requirements.txt` | Install Python deps |
| `cd backend && uvicorn app.main:app --reload` | Dev server (localhost:8000) |
| `curl http://localhost:8000/api/health` | Health check |

## See Also

- `portfolio/DEPLOYMENT.md` — comprehensive production deployment guide

## Conventions

- **Components:** `src/components/`, PascalCase filenames
- **Pages:** `src/pages/`, PascalCase filenames
- **Hooks:** `src/hooks/`, camelCase filenames, prefix with `use`
- **Context:** `src/context/`, PascalCase filenames
- **Blog posts:** Stored in database via FastAPI CRUD API (`/api/blog`)
- **Backend:** `backend/` — FastAPI (Python), SQLAlchemy + Alembic, SQLite (dev) / PostgreSQL (prod)
- **Decisions:** `portfolio/decisions/` — ADR files (architecture decision records)
- **No comments** in code unless necessary
- **Dark mode:** Tailwind `dark:` class, managed by `ThemeContext`
