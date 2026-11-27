"""Showcase build: the toolkit list is valid, and (when the sibling toolkits are present) one builds into the site."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_showcase  # noqa: E402


def test_toolkit_list():
    kits = build_showcase.load_list()
    assert len(kits) >= 9
    assert len({k["folder"] for k in kits}) == len(kits)
    assert len({k["port"] for k in kits}) == len(kits)


@pytest.mark.skipif(not (ROOT.parent / "fluorescence-toolkit").exists(), reason="sibling toolkits not checked out")
def test_build_one(tmp_path):
    done = build_showcase.build(tmp_path, only=["fluorescence-toolkit"])
    assert done[0]["n_tools"] > 0 and done[0]["tools"]
    data = json.loads((tmp_path / "toolkits.json").read_text())
    assert data["toolkits"][0]["folder"] == "fluorescence-toolkit"
    for f in ("index.html", "showcase.js", "style.css", "fluorescence-toolkit/index.html"):
        assert (tmp_path / f).exists()


def test_app_answers_info():
    from fastapi.testclient import TestClient
    sys.path.insert(0, str(ROOT))
    from showcase.app import app
    assert TestClient(app).get("/api/info").json()["title"] == "Analysis Toolkits"
