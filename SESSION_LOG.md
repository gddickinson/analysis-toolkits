# Session log

## 2026-11-27: start/stop scripts
- `Start.command` / `Stop.command`: double-click in Finder (macOS); tested through `open` (Terminal), first run built `.venv`.
- `./start.sh`, `./stop.sh` and `./app.sh start|stop|status|restart` (background server, `.run/` pid/port/log,
  first start creates `.venv` if no Python has the requirements). Checked: start, already-running, custom port,
  port held by another program (refuses, never stops it), stopping a server started outside the script, fresh `.venv`.

## 2026-11-27: published
- Public repo + GitHub Pages for all ten. First showcase run failed: `--out site` was relative while each toolkit's
  build runs in its own folder; `build()` now resolves `out`/`src_dir`. Live: 9 toolkits, 191 tools.

## 2026-11-27: nine toolkits and the showcase
- Wrote a shared toolkit template (tool registry -> CLI, FastAPI web app with auto-generated tool pages, tooltips and
  help panels, static demo export, contract tests, Playwright smoke test) and scaffolded nine toolkits from it in
  sibling folders; each was then built out (tools, synthetic demos with ground truth, tests, docs).
- Totals: 191 tools (120 routine, 71 advanced), 54 workflows, 1,242 tests passing; ruff clean; no file >= 500 lines.
- This repo: `scripts/build_showcase.py` (all nine built into one 24.6 MB site), `showcase/` page + local app
  (port 8279), Pages workflow, tests (3 pass). Browser check: index, four toolkit pages, phone width: no errors.
- Nothing committed or pushed; no GitHub repositories created (George's call, including which go public).
