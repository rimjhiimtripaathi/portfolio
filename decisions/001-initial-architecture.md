# ADR 001: Initial Architecture

**Status:** Accepted  
**Date:** 2026-05-26  
**Author:** AI-assisted planning

## Context
A portfolio website to showcase projects from GitHub. Phase 1 is a static frontend. Future phases will add a backend and database. The site runs in Docker, served by Nginx, and exposed via ngrok.

## Decision

### Frontend
- **React + Vite** for fast development and modern tooling.
- **Tailwind CSS** for utility-first styling with built-in dark mode support.
- No backend in Phase 1.

### GitHub Integration
- **Client-side GitHub REST API** (v3) via `fetch` to list public repos.
- No authentication token in Phase 1 (public repos only, subject to rate limits).
- Future: move to backend proxy with caching.

### Blog
- **Static Markdown files** stored in `/public/content/blog/`.
- Rendered client-side using `react-markdown`.
- Future: migrate to a CMS with a database backend.

### Sections
1. **About** — hardcoded profile info.
2. **Projects** — live data from GitHub API.
3. **Blog** — markdown-rendered posts.
4. **Contact** — static form UI (no backend submission in Phase 1).

### Theme
- Dark/Light mode toggle using React Context + Tailwind's `dark:` class.
- System preference detection on first visit.
- Preference persisted in `localStorage`.

### Infrastructure
- **Docker**: Multi-stage build — Node image for `vite build`, then `nginx:alpine` to serve.
- **Nginx**: Serves static assets, configured for SPA routing.
- **ngrok**: Static domain `myportfolio.ngrok.app` with auth token.
- Auth token stored in `.env` and not committed to git.

### Project Structure
```
portfolio/
├── decisions/             # Architecture Decision Records
├── public/
│   └── content/
│       └── blog/          # Markdown blog posts
├── src/
│   ├── components/        # Reusable UI components
│   ├── pages/             # Section/page components
│   ├── context/           # Theme context
│   ├── hooks/             # Custom hooks (useGitHub, useMarkdown)
│   ├── App.jsx
│   └── main.jsx
├── docker-compose.yml
├── Dockerfile
├── nginx.conf
├── ngrok.yml
├── .env.example
└── package.json
```

### Future Phases
- **Phase 2**: Backend API (Node.js/FastAPI), SQLite/PostgreSQL database.
- **Phase 3**: Authentication, admin dashboard, full blog CRUD, contact form backend, GitHub API caching.

## Consequences
- No backend dependency in Phase 1 — quick to deploy.
- GitHub API rate limits (60 req/hr unauthenticated) — acceptable for personal portfolio.
- Blog content requires manual markdown file creation.
- Smooth migration path to backend: replace client-side API calls and static files with backend endpoints.
- ngrok exposes the local Docker container publicly with a fixed domain.
