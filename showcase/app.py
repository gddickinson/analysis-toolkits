"""FastAPI app that serves the combined static showcase (site/) locally, so the Project Hub can run it.

Build the site first: python scripts/build_showcase.py. /api/info answers the hub's live-backend check.
"""
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
TITLE = "Analysis Toolkits"

app = FastAPI(title=TITLE)


@app.get("/api/info")
def info():
    return {"title": TITLE, "built": (SITE / "index.html").exists()}


if (SITE / "index.html").exists():
    app.mount("/", StaticFiles(directory=SITE, html=True), name="site")
else:
    @app.get("/", response_class=HTMLResponse)
    def not_built():
        return "<h1>Showcase not built</h1><p>Run <code>python scripts/build_showcase.py</code>, then restart.</p>"
