# ADR 003: Phase 1 Audit Fixes

**Status:** Accepted  
**Date:** 2026-05-26  

## Context

A codebase audit of Phase 1 revealed several issues: a missing Tailwind plugin, missing AbortController cleanup in hooks, weak contact form validation, inverted theme toggle icons, hardcoded blog post list, hardcoded language colors in project cards, and a stale `.env` variable.

## Decisions

### 1. Install `@tailwindcss/typography`

The blog detail view uses `prose prose-gray dark:prose-invert` classes, which require the `@tailwindcss/typography` plugin. It was not installed or configured, so blog content rendered unstyled.

- Added `@tailwindcss/typography` to `devDependencies`.
- Added `require('@tailwindcss/typography')` to `tailwind.config.js` plugins.

### 2. Add AbortController to custom hooks

Both `useGitHubRepos` and `useMarkdown` fetched data without an AbortController. If the component unmounted before the fetch completed, a state update on an unmounted component would trigger a React warning.

- Each `useEffect` now creates an `AbortController`, passes `{ signal }` to `fetch`, and returns a cleanup function that calls `controller.abort()`.
- `AbortError` is caught and ignored in the `.catch` handler.

### 3. Fix `useMarkdown` falsy-URL loading state

When the `url` argument was falsy, the effect returned early but `loading` remained `true` (set before the guard). The effect now resets all states (`content`, `loading`, `error`) when `url` is falsy.

### 4. Add GitHub rate-limit detection

`useGitHubRepos` now checks for HTTP 403 and shows a user-friendly message ("GitHub API rate limit exceeded. Try again later.") instead of a generic error.

### 5. Add client-side contact form validation

The contact form had only HTML5 `required` and `type="email"` — no JavaScript-level validation, no `name` attributes, no field-level error messages.

- Added `name` and `id` attributes to all inputs.
- Added controlled state (`name`, `email`, `message`).
- Added `validate()` function with email regex, required-field checks.
- Added `errors` state with per-field error messages rendered below each input.
- Added `noValidate` on the `<form>` to disable browser-native validation popups.
- Red border (`border-red-500`) on invalid fields.

### 6. Fix ThemeToggle icon semantics

The sun icon (representing light mode) was shown when already in dark mode, and the moon icon (representing dark mode) was shown when in light mode. While functionally correct (the icon represents the *target* mode), this was semantically confusing.

- Swapped the icons: moon icon now shows in dark mode (representing current state), sun icon in light mode.

### 7. Dynamic blog post discovery

The blog post list was hardcoded in `Blog.jsx`. Adding a post required editing both the markdown file and the component.

- Moved markdown files from `public/content/blog/` to `src/content/blog/`.
- Added YAML frontmatter (`title`, `date`) to each markdown post.
- Used Vite's `import.meta.glob` with `?raw` query to auto-discover all `.md` files at build time.
- Parsed frontmatter with a simple regex-based parser.
- Blog detail view now reads the content from the bundled modules instead of fetching via `useMarkdown`.

### 8. Language-specific dot colors

The `ProjectCard` component rendered all language dots as `bg-blue-500`. Added a `languageColors` mapping object that assigns a unique Tailwind color per language (JavaScript → yellow, Python → green, Go → cyan, etc.), falling back to `bg-blue-500` for unknown languages.

### 9. Clean up stale `.env` variable

`NGROK_DOMAIN=myportfolio.ngrok.app` was set in `.env` but unused (per ADR 002, the free ngrok plan does not support static domains). Removed the variable.

## Consequences

- Blog posts must now include YAML frontmatter with at minimum a `title` field.
- Blog markdown files must reside in `src/content/blog/`, not `public/content/blog/`.
- New blog posts are auto-discovered — no need to edit `Blog.jsx`.
- All data-fetching hooks are safe against unmount race conditions.
- Contact form provides inline validation feedback.
- Language colors in project cards are visually distinct.
- The stale `NGROK_DOMAIN` variable no longer clutters `.env`.
