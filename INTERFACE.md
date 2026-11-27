# INTERFACE: navigation map

| Path | Purpose |
|---|---|
| `toolkits.json` | The toolkits shown (folder = sibling folder and GitHub repo name, package, field, local port), in order |
| `scripts/build_showcase.py` | `load_list`, `build_one` (runs a toolkit's own `scripts/build_static.py` into `site/<folder>/`, reads its api/info, tools, workflows), `build(out, only, src_dir)` (all + index + `site/toolkits.json`) |
| `showcase/static/` | `index.html` (page), `showcase.js` (cards, field filter, role finder, all-tools table from `toolkits.json`), `showcase.css`, `style.css` (shared kit, unchanged), `icon.svg` |
| `showcase/app.py` | FastAPI: `/api/info` (hub health check) and the built `site/` served at `/` |
| `run_web.py` | Starts the app on 127.0.0.1:8279 |
| `app.sh`, `start.sh`, `stop.sh`, `Start.command`, `Stop.command` | Start/stop the web app in the background (`./app.sh start\|stop\|status\|restart [--port N] [--open]`; pid, port and log in `.run/`, git-ignored); first start creates `.venv` if needed; the `.command` files are the macOS double-click versions |
| `.github/workflows/pages.yml` | Clones every toolkit, builds, publishes to GitHub Pages (skipped while private) |
| `tests/test_showcase.py` | List validity, one real build, app info |
| `docs/img/showcase.png` | README screenshot |

Data flow: sibling toolkits -> their `build_static.py` -> `site/<folder>/` -> `api/*.json` summarised into
`site/toolkits.json` -> `showcase.js`.
