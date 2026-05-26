# ADR 005: Phase 2 Frontend Migration

**Status:** Accepted  
**Date:** 2026-05-26  

## Context

Phase 2 added a FastAPI backend for blog CRUD, contact form submissions, and GitHub API caching. The Phase 1 frontend was built with client-side data fetching (direct GitHub API calls, static markdown imports). Phase 2e migrates all frontend data fetching to use the new backend API endpoints.

## Decisions

### 1. Projects: Direct GitHub → Backend proxy

`useGitHubRepos.js` changed its fetch URL from `https://api.github.com/users/rimjhiimtripaathi/repos` to `/api/projects`. The backend handles caching, rate-limit errors, and fork filtering. The response schema matches the existing `ProjectCard` component props exactly, so no component changes were needed.

### 2. Blog: Static files → API

Blog.jsx was rewritten to remove `import.meta.glob` and `react-markdown` direct imports:

- **List view:** Fetches `GET /api/blog` on mount, renders post titles and dates.
- **Detail view:** When a post is selected, fetches `GET /api/blog/{slug}`, renders markdown content with `react-markdown` + `remark-gfm`.
- Both views have proper loading/error states.
- The `useMarkdown` hook and `src/content/blog/` directory were removed.

### 3. Contact: Placeholder → Real submission

Contact.jsx now:
- `POST`s to `/api/contact` with JSON body.
- Shows a loading state ("Sending...") during submission.
- Shows server-side validation errors.
- Shows success message on completion.
- Button is disabled while submitting.

### 4. Removed unused code

- `src/hooks/useMarkdown.js` — no longer needed; blog content comes from the API.
- `src/content/blog/` — static markdown files migrated to the database.

## Consequences

- Frontend no longer talks directly to external APIs — all data flows through the backend.
- Blog posts must be created via the API or database — adding a new post requires a `POST /api/blog` call.
- The frontend is fully decoupled from the data source — switching from SQLite to PostgreSQL is transparent to the UI.
- All API calls are relative (`/api/...`) and work seamlessly through the nginx proxy in both dev and production.
- No `.md` files to manage on the frontend side.
