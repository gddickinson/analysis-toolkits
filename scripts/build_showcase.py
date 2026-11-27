"""Build the combined static showcase: every toolkit's static demo site under one index page.

For each toolkit in toolkits.json (a sibling folder of this repo), run its own `scripts/build_static.py` into
site/<folder>/, then write site/index.html (the showcase page) and site/toolkits.json (titles, taglines, areas and
tool lists read from each built site's api/info.json and api/tools.json).

Run: python scripts/build_showcase.py [--out site] [--only folder ...] [--src DIR]
The Python running this needs each toolkit's requirements-web.txt (they are the same pinned set).
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "showcase" / "static"


def load_list() -> list[dict]:
    return json.loads((ROOT / "toolkits.json").read_text())["toolkits"]


def build_one(entry: dict, out: Path, src_dir: Path) -> dict:
    src = src_dir / entry["folder"]
    dest = out / entry["folder"]
    if not (src / "scripts" / "build_static.py").exists():
        raise FileNotFoundError(f"{src} has no scripts/build_static.py")
    subprocess.run([sys.executable, "scripts/build_static.py", "--out", str(dest)], cwd=src, check=True,
                   capture_output=True, text=True)
    info = json.loads((dest / "api" / "info.json").read_text())
    tools = json.loads((dest / "api" / "tools.json").read_text())
    wf = json.loads((dest / "api" / "workflows.json").read_text()) if (dest / "api" / "workflows.json").exists() else []
    roles = sorted({r for w in wf for r in w.get("roles", [])})
    return {**entry, "title": info["title"], "tagline": info["tagline"], "areas": info["areas"], "repo": info["repo"],
            "n_tools": info["n_tools"], "n_routine": info["n_routine"], "n_advanced": info["n_advanced"],
            "roles": roles, "workflows": [w["title"] for w in wf],
            "tools": [{"id": t["id"], "title": t["title"], "area": t["area"], "level": t["level"],
                       "summary": t["summary"]} for t in tools]}


def build(out: Path, only: list[str] | None = None, src_dir: Path = ROOT.parent) -> list[dict]:
    out, src_dir = Path(out).resolve(), Path(src_dir).resolve()  # each toolkit's build runs in its own folder
    out.mkdir(parents=True, exist_ok=True)
    done, failed = [], []
    for e in load_list():
        if only and e["folder"] not in only:
            continue
        try:
            done.append(build_one(e, out, src_dir))
            print(f"ok   {e['folder']}: {done[-1]['n_tools']} tools")
        except (FileNotFoundError, subprocess.CalledProcessError, KeyError, json.JSONDecodeError) as err:
            msg = getattr(err, "stderr", "") or str(err)
            failed.append(e["folder"])
            print(f"FAIL {e['folder']}: {msg.strip()[-400:]}")
    for name in ("style.css", "showcase.css", "showcase.js", "icon.svg"):
        shutil.copy2(STATIC / name, out / name)
    shutil.copy2(STATIC / "index.html", out / "index.html")
    (out / "toolkits.json").write_text(json.dumps({"toolkits": done}, ensure_ascii=False, separators=(",", ":")))
    (out / ".nojekyll").write_text("")
    if failed:
        raise SystemExit(f"{len(failed)} toolkit(s) failed: {', '.join(failed)}")
    return done


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "site"))
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--src", default=str(ROOT.parent), help="folder holding the toolkit checkouts")
    a = ap.parse_args()
    out = Path(a.out)
    done = build(out, a.only, Path(a.src))
    size = sum(f.stat().st_size for f in out.rglob("*") if f.is_file()) / 1e6
    print(f"showcase: {len(done)} toolkits, {sum(d['n_tools'] for d in done)} tools, {size:.1f} MB in {out}")


if __name__ == "__main__":
    main()
