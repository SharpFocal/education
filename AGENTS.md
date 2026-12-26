# AGENTS.md

## What this is
Frappe **Education** — an ERPNext/Frappe school-management app. This is a **fork** of
`frappe/education` now owned in the SharpFocal GitHub space (`origin` =
`https://github.com/SharpFocal/education.git`) with the owner's custom fixes on the
`feature/sharp_focal` branch. Treat code as "upstream + customizations".

## Code research: use graphify first
- A knowledge-graph index lives in `graphify-out/` (built by the `graphify` tool, gitignored).
  For "how does X work" questions, run `graphify query "<question>"` before manual grep.
- After making code changes, refresh the index: `graphify update .` (incremental, no API cost).
- Check freshness: `graphify-out/GRAPH_REPORT.md` records the commit the index was built from
  ("Built from commit"); compare against `git rev-parse HEAD` before trusting stale results.

## Architecture (non-obvious)
- `education/` is the Frappe app root. `hooks.py` = registration + doc_events + scheduler;
  `install.py` = fixtures/custom fields/permissions on install; `patches.txt` = ordered
  data migrations; `modules.txt` = "Education".
- `education/education/doctype/` — ~100 DocTypes; each folder has `*.json` (schema),
  `*.py` (controller), `*.js` (client), `test_*.py`.
- `education/education/{api,billing,utils,test_utils}.py` — portal API, Razorpay billing,
  shared helpers, and test fixtures.
- `education/overrides/payment_entry.py` — ERPNext `Payment Entry` doc_events
  (`on_submit`/`on_cancel`/`on_update_after_submit`) wired in `hooks.py`.
- `education/patches/v{14,15,17}_0/` — data migrations; new patches must be listed in
  `patches.txt` (pre/post model_sync).
- `frontend/` — Vue 3 + Vite + frappe-ui SPA (student portal); builds to
  `education/public/frontend/`, entry copied to `education/www/student-portal.html`.
- Required app: **erpnext**. Framework target: **Frappe >=17.0.0-dev,<18.0.0**
  (`pyproject.toml`). Ignore the stale README compatibility matrix.

## Commands
- Lint/format: `pre-commit run --all-files` (ruff import-sort + ruff + ruff-format +
  flake8/bugbear + prettier). CI: `.github/workflows/linters.yml`.
- Frontend dev: `yarn dev` (Vite :8080; needs `"ignore_csrf": 1` in the site's
  `site_config.json`). Build: `yarn build` (or `npm run build` from repo root).
- Tests: `bench --site <site> run-tests --app education`; one module:
  `bench --site <site> run-tests --app education --module education.education.doctype.<name>.test_<name>`.
  Requires a bench + MariaDB + ERPNext + payments (setup: `.github/helper/install.sh`).

## Conventions & gotchas
- Python uses **tabs** + double quotes (ruff `indent-style = "tab"`, `line-length = 110`) —
  do NOT convert to 4-space indentation.
- Translation strings use positional/percent formatting; ruff `UP030/31/32` are ignored
  for this reason — don't f-string `_("...")` calls.
- `education/public/frontend` and `education/www/*.html` are **generated** and gitignored —
  don't hand-edit; rebuild instead.
- ERPNext `Sales Invoice`/`Sales Order` student fields are added at install time via
  `install.py get_custom_fields()` + patches, not via doctype JSON.
- `graphify-out/` and `node_modules` are gitignored.
- Pre-commit blocks commits to `develop`; work on a feature branch.
