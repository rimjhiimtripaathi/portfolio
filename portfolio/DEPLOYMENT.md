# Production Deployment Guide

## Architecture

```
Browser → DNS → (nginx / CDN) → Host:8080 (Docker host)
                                      ├── app (nginx:1.27-alpine)  ← serves static SPA
                                      │   └── proxies /api/* → backend:8000
                                      └── backend (uvicorn + FastAPI)
                                          ├── SQLite (dev) / PostgreSQL (prod)
                                          └── GitHub API (cached, 5-min TTL)
```

## Prerequisites

- Docker + Docker Compose
- Git
- (Optional) Domain name with DNS pointing to your host
- (Optional) GitHub token (`GITHUB_TOKEN`) with `public_repo` scope

## Quick Start (Docker Compose)

```bash
# 1. Clone and enter
cd portfolio

# 2. Configure environment
cp backend/.env.example backend/.env
# Edit backend/.env — at minimum set GITHUB_TOKEN and CORS_ORIGINS

# 3. Build and run
docker compose up -d --build

# 4. Verify
curl http://localhost:8080/api/health
# → {"status":"ok"}
```

## Environment Configuration

### `backend/.env`

| Variable | Default | Description |
|---|---|---|
| `DATABASE_URL` | `sqlite:///./data/portfolio.db` | **Dev:** SQLite path. **Prod:** PostgreSQL connection string (see below) |
| `GITHUB_TOKEN` | *(empty)* | GitHub personal access token for higher API rate limits |
| `CORS_ORIGINS` | `http://localhost:5173,http://localhost:8080` | Comma-separated allowed origins for CORS |

### `.env` (docker-compose root)

| Variable | Default | Description |
|---|---|---|
| `PORT` | `8080` | Host port mapped to the nginx container |
| `DATABASE_URL` | *(inherits from backend/.env)* | Override production DB in CI/CD pipelines |

### PostgreSQL Production Setup

```env
DATABASE_URL=postgresql://portfolio_user:strong_password@db:5432/portfolio
CORS_ORIGINS=https://yourdomain.com
```

Add a `db` service to `docker-compose.yml`:

```yaml
services:
  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: portfolio_user
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: portfolio
    volumes:
      - pgdata:/var/lib/postgresql/data
    restart: unless-stopped

  backend:
    depends_on:
      db:
        condition: service_healthy
    environment:
      - DATABASE_URL=postgresql://portfolio_user:${DB_PASSWORD}@db:5432/portfolio

volumes:
  pgdata:
```

> **Important:** When switching from SQLite to PostgreSQL, the existing data in `sqlite:///./data/portfolio.db` will NOT be migrated automatically. The `create_all()` call creates fresh tables on startup.

## SSL / HTTPS

### Option A: Reverse proxy (recommended)

Run a reverse proxy (Caddy, nginx, Traefik) on the host that terminates TLS and forwards to `localhost:8080`.

**Caddy example** (`Caddyfile`):

```
yourdomain.com {
    reverse_proxy localhost:8080
}
```

```bash
caddy run
```

### Option B: Cloudflare Tunnel (free)

```bash
cloudflared tunnel create portfolio
cloudflared tunnel route dns portfolio yourdomain.com
cloudflared tunnel run portfolio
```

Set `CORS_ORIGINS=https://yourdomain.com` in `backend/.env`.

## Production Hardening Checklist

- [ ] **PostgreSQL** instead of SQLite (concurrent write safety)
- [ ] **Strong DB password** via environment variable (never hardcoded)
- [ ] **HTTPS** — TLS termination via reverse proxy or Cloudflare Tunnel
- [ ] **CORS_ORIGINS** restricted to your actual domain
- [ ] **GITHUB_TOKEN** set to avoid API rate-limit stalls
- [ ] **Docker restart policy** `unless-stopped` (already configured)
- [ ] **Resource limits** in docker-compose:

    ```yaml
    services:
      backend:
        deploy:
          resources:
            limits:
              memory: 256M
    ```

- [ ] **Health checks** in docker-compose:

    ```yaml
    services:
      backend:
        healthcheck:
          test: curl -f http://localhost:8000/api/health || exit 1
          interval: 30s
          timeout: 10s
          retries: 3
    ```

- [ ] **Log rotation** — Docker's built-in json-file logger with max-size:

    ```yaml
    logging:
      driver: json-file
      options:
        max-size: 10m
        max-file: 3
    ```

## Database Migrations (Alembic)

Currently tables are created via `Base.metadata.create_all()` on startup. When Alembic migrations are introduced:

```bash
cd backend
alembic revision --autogenerate -m "description"
alembic upgrade head
```

## VPS Deployment (example: Ubuntu + Docker)

```bash
ssh user@your-vps

# Install Docker
curl -fsSL https://get.docker.com | sh

# Clone
git clone https://github.com/rimjhiimtripaathi/portfolio.git
cd portfolio

# Configure
cp backend/.env.example backend/.env
nano backend/.env  # fill in secrets

# Deploy
docker compose up -d --build

# Firewall
ufw allow 22/tcp
ufw allow 80/tcp
ufw allow 443/tcp
ufw enable
```

Add a cron job to auto-pull and restart on git push:

```bash
# /etc/cron.d/portfolio-deploy
*/5 * * * * root cd /home/user/portfolio && git pull -q && docker compose up -d --build -q
```

Or use a GitHub Actions CI/CD pipeline (see CI/CD section below).

## CI/CD Pipeline (GitHub Actions)

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy
on:
  push:
    branches: [main]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Build Docker images
        run: docker compose build
      - name: Push to registry (optional)
        run: |
          docker tag portfolio-app:latest ghcr.io/rimjhiimtripaathi/portfolio-app:latest
          docker push ghcr.io/rimjhiimtripaathi/portfolio-app:latest
      - name: Deploy via SSH
        uses: appleboy/ssh-action@v1.0.3
        with:
          host: ${{ secrets.HOST }}
          username: ${{ secrets.USER }}
          key: ${{ secrets.SSH_KEY }}
          script: |
            cd portfolio
            git pull
            docker compose up -d --build
```

## ngrok (Preview / Testing)

```bash
# Set your auth token
set NGROK_AUTH_TOKEN=your_token_here

# Start tunnel
ngrok http 8080
```

ngrok gives a random public URL each time on the free plan. A static domain requires a paid subscription.

## Monitoring

### Health check endpoint

```
GET /api/health → {"status":"ok"}
```

### Logs

```bash
docker compose logs -f          # all services
docker compose logs -f backend  # backend only
```

### Uptime monitoring (free)

- [UptimeRobot](https://uptimerobot.com) — ping `https://yourdomain.com/api/health` every 5 minutes
- [BetterStack](https://betterstack.com) — free SSL monitoring + status page

## Troubleshooting

| Symptom | Likely Cause | Fix |
|---|---|---|
| `502 Bad Gateway` on `/api/*` | Backend not ready or crashed | `docker compose logs backend` |
| `CORS error` in browser | `CORS_ORIGINS` mismatch | Must include the exact origin (protocol + domain + port) |
| Blog posts return empty list | Database table not created | Check backend logs for DB connection errors |
| Contact form sends but nothing saved | SQLite file-permissions in volume | `docker compose exec backend chmod 777 /app/data` |
| GitHub projects stale / 0 repos | Rate limit hit; no `GITHUB_TOKEN` | Set `GITHUB_TOKEN` in `backend/.env` and restart |
| Frontend shows blank page | Build error or wrong `base` | Check `docker compose logs app` |

## Rollback

```bash
# Revert to previous Docker image
docker compose up -d --build --no-cache
# Or use specific tag if using a registry
docker compose up -d
```

To fully reset:

```bash
docker compose down -v     # destroys volumes (including DB)
docker compose up -d --build
```
