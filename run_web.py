"""Start the Analysis Toolkits showcase on http://127.0.0.1:8279 (local only).

Usage: python run_web.py [--port 8279]   (build first: python scripts/build_showcase.py)
"""
import argparse

import uvicorn


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--port", type=int, default=8279)
    a = ap.parse_args()
    uvicorn.run("showcase.app:app", host="127.0.0.1", port=a.port)


if __name__ == "__main__":
    main()
