# Portfolio Website — Task Tracker

## Phase 1: Static Frontend (Complete)

### Post-Phase Audit Fixes (2026-05-26)
- [x] Install and configure `@tailwindcss/typography` plugin for blog prose styles
- [x] Add AbortController to `useGitHubRepos` and `useMarkdown` hooks
- [x] Fix `useMarkdown` stale loading state on falsy URL
- [x] Add GitHub rate-limit detection (403) with user-friendly message
- [x] Add client-side validation and `name` attributes to contact form
- [x] Fix ThemeToggle icon semantics (moon in dark, sun in light)
- [x] Move blog posts from `public/` to `src/content/blog/` with YAML frontmatter
- [x] Use Vite `import.meta.glob` for auto-discovery of blog posts
- [x] Add language-to-color mapping in ProjectCard
- [x] Remove stale `NGROK_DOMAIN` from `.env`

### Setup
- [x] Create project directory structure
- [x] Create decisions/ folder with ADR 001
- [x] Scaffold React + Vite + Tailwind CSS project

### Design System & Layout
- [x] Set up dark/light theme context with system preference detection
- [x] Create `ThemeToggle` component
- [x] Build `Header` with navigation
- [x] Build `Footer`
- [x] Create global styles (Tailwind config, fonts, colors)

### Sections
- [x] **About** — Profile card with bio, skills, social links
- [x] **Projects** — GitHub API integration
  - [x] Create `useGitHubRepos` hook
  - [x] Build project card component
  - [x] Handle loading / error / empty states
- [x] **Blog** — Static markdown
  - [x] Create sample markdown posts in `public/content/blog/`
  - [x] Create `useMarkdown` hook
  - [x] Build blog list page
  - [x] Build blog detail page with `react-markdown`
- [x] **Contact** — Form UI
  - [x] Build contact form component
  - [x] Add client-side validation
  - [x] Placeholder for future backend submission

### Infrastructure
- [x] Create multi-stage `Dockerfile`
- [x] Create `nginx.conf` for SPA routing
- [x] Create `docker-compose.yml`
- [x] Create `ngrok.yml` with auth token
- [x] Create `.env.example` and `.gitignore`

### Known Issues
- GitHub account has **0 public repos** — Projects section shows "No projects found." until repos are created.
- Custom ngrok domain `myportfolio.ngrok.app` requires a paid plan — using random free URL instead.

---

## Phase 2: Backend (Complete ✓)

### 2a. Foundation
- [x] Choose backend framework — **FastAPI (Python)**
- [x] Choose database strategy — **SQLite (dev) → PostgreSQL (prod)**
- [x] Create ADR 004 with full architecture decisions
- [x] Scaffold `backend/` directory structure
- [x] Set up FastAPI with `uvicorn`, `pydantic-settings`, `sqlalchemy`, `alembic`
- [x] Create `config.py` with `DATABASE_URL` env var switching
- [x] Create `database.py` with SQLAlchemy engine + session
- [ ] Create initial Alembic migration *(deferred — `create_all` used for now)*
- [x] Add `/api/health` endpoint
- [x] Create `backend/Dockerfile` (Python 3.12-slim + uvicorn)
- [x] Update `docker-compose.yml` with backend service
- [x] Update `nginx.conf` to proxy `/api/` to backend

### 2b. Blog CRUD API
- [x] Create `BlogPost` ORM model (title, slug, content, date, published)
- [x] Create Pydantic schemas for blog requests/responses
- [x] Implement `GET /api/blog` (list all published posts)
- [x] Implement `GET /api/blog/{slug}` (single post)
- [x] Implement `POST /api/blog` (create post)
- [x] Implement `PUT /api/blog/{slug}` (update post)
- [x] Implement `DELETE /api/blog/{slug}` (delete post)

### 2c. Contact Form API
- [x] Create `ContactSubmission` ORM model (name, email, message, created_at)
- [x] Create Pydantic schemas for contact requests
- [x] Implement `POST /api/contact` (submit form)
- [x] Add email validation server-side
- [ ] Add rate-limiting to contact endpoint *(deferred — low traffic expected)*

### 2d. GitHub API Caching
- [x] Create `CachedRepo` ORM model (owner, repo_data json, fetched_at)
- [x] Implement `GET /api/projects` — fetches from GitHub, caches to DB, respects TTL
- [x] Add rate-limit handling on GitHub API calls

### 2e. Frontend Migration
- [x] Update `useGitHubRepos.js` → fetch from `/api/projects`
- [x] Replace `useMarkdown.js` with blog API calls
- [x] Update `Blog.jsx` list view → fetch posts from `/api/blog`
- [x] Update `Blog.jsx` detail view → fetch post from `/api/blog/{slug}`
- [x] Update `Contact.jsx` → `POST` to `/api/contact` with real submission
- [x] Migrate existing `hello-world.md` content into database
- [x] Remove unused `src/content/blog/` directory

## Phase 3: Full Integration (Future)

- [ ] Authentication (JWT / OAuth)
- [ ] Admin dashboard
- [ ] Full blog CMS
- [ ] Contact form admin panel
- [ ] CI/CD pipeline
