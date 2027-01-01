# Văn Du Huế project instructions

Văn Du Huế is a mobile-first culture map of Huế, Vietnam. The web app uses React, TypeScript, Vite and Leaflet in `apps/web`. The FastAPI service in `apps/api` defaults to fixture data for P1. The team selected PostgreSQL, PostGIS and pgvector for storage and retrieval.

## Start with the requested task

1. Identify the requested package and action. Read [README.md](README.md) and the matching `docs/tasks/<package-id>.md` when available. For P1-06, use the [TV06 map brief](docs/tasks/P1-06.md). A review or planning request does not authorize implementation.
2. Run `git status --short --branch` and inspect relevant diffs and untracked files. Review the implementation and dependencies before deciding what is missing. Preserve work already in progress.
3. Check [module ownership](docs/architecture/module-ownership.md) and the relevant API contract before changing shared interfaces. Flag dependencies for their owners. If conflicting requirements would change the outcome, ask a focused question and continue independent work.
4. Implement only the gaps in the requested package. Stop at its handoff. Never start another package automatically or assume earlier packages must be redone.

## Frontend and map conventions

- Keep the existing framework, map library, package versions and TypeScript contracts. Reuse UI patterns and prefer native browser APIs before adding dependencies. Keep Vietnamese text and diacritics intact.
- Use `place.id` consistently for markers, list keys, selection and details. Names and coordinates can repeat.
- Keep the Leaflet map mounted across React renders and profile changes. Preserve zoom and center when the panel resizes. Clean up listeners, observers and map instances on unmount.
- Keep panel dragging, content scrolling and map gestures independent. Provide keyboard controls, respect reduced motion and preserve the desktop layout.
- Keep tiles configurable through `VITE_MAP_TILE_URL`. Keep OpenStreetMap and any additional provider attribution visible in every panel position. Follow the selected provider's usage requirements.

## Data and privacy

- Use the existing API client and fixture path. Show **Mô phỏng** whenever `simulated` is true. Keep unknown values and unconfirmed dates explicit. Never invent cultural details or present unreviewed data as approved.
- Never request location automatically. Keep visitor coordinates and distance calculations on the device. Exclude visitor coordinates, private messages and secrets from logs, evidence and commits. Never commit a real `.env`.

## Verification and handoff

- If branch setup is requested, follow the [decision to branch from `develop`](docs/architecture/open-questions.md). It supersedes older references to `main`. Do not silently switch branches, pull or rebase.
- Only add or run tests when requested. For requested frontend verification, use the relevant checks in the brief and existing commands in `apps/web` (`npm run typecheck`, `npm run build`). A successful build alone cannot establish touch behavior.
- Report changed files, assumptions, checks performed, actual results and anything unverified or blocked. Distinguish fixture results from acceptance using reviewed records. Only update the task board when asked and only report completion with the required evidence.
