# Portfolio Website

Personal portfolio for **rimjhiimtripaathi** — showcases GitHub projects, blog, about, and contact sections.

Built with React 18 + Vite (frontend), FastAPI (backend), Docker + nginx (deployment), and PostgreSQL/SQLite (database).

## Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | React 18, Vite 6, Tailwind CSS 3 |
| **Backend** | FastAPI (Python 3.12), SQLAlchemy, Alembic |
| **Database** | SQLite (dev) / PostgreSQL (prod) |
| **Infrastructure** | Docker Compose, nginx-alpine, ngrok / Caddy |

## Quick Start

```bash
# Prerequisites: Docker + Docker Compose

# 1. Clone
git clone https://github.com/rimjhiimtripaathi/portfolio.git
cd portfolio

# 2. Configure environment
cp backend/.env.example backend/.env
# Edit backend/.env — set GITHUB_TOKEN and CORS_ORIGINS

# 3. Build and run
docker compose up -d --build

# 4. Open http://localhost:8080
```

## Project Structure

```
.
├── src/                    # React frontend
│   ├── components/         # Reusable UI components
│   ├── context/            # React context providers
│   ├── hooks/              # Custom React hooks
│   └── pages/              # Page components
├── backend/                # FastAPI backend
│   ├── app/
│   │   ├── models/         # SQLAlchemy ORM models
│   │   ├── routers/        # API route handlers
│   │   ├── schemas/        # Pydantic request/response schemas
│   │   └── services/       # Business logic layer
│   └── alembic/            # Database migrations
├── decisions/              # Architecture Decision Records (ADRs)
├── Dockerfile              # Frontend Docker build
├── docker-compose.yml      # Multi-service orchestration
├── nginx.conf              # Reverse proxy configuration
└── DEPLOYMENT.md           # Production deployment guide
```

## API Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/api/health` | Health check |
| `GET` | `/api/blog` | List all blog posts |
| `GET` | `/api/blog/:slug` | Get single blog post |
| `POST` | `/api/blog` | Create blog post |
| `PUT` | `/api/blog/:id` | Update blog post |
| `DELETE` | `/api/blog/:id` | Delete blog post |
| `GET` | `/api/projects` | List GitHub projects (cached) |
| `POST` | `/api/contact` | Submit contact form |

## Commands

```bash
npm run dev           # Frontend dev server (localhost:5173)
npm run build         # Production build
docker compose up -d  # Full stack with Docker
docker compose logs -f backend  # Tail backend logs
```

## Deployment

See [DEPLOYMENT.md](./DEPLOYMENT.md) for:

- Production hardening checklist
- PostgreSQL setup
- SSL / HTTPS (Caddy, Cloudflare Tunnel)
- CI/CD pipeline (GitHub Actions)
- VPS deployment guide
- Troubleshooting

## License

MIT
