"""Take desktop and mobile screenshots of every page (evidence for T6/T8).
Usage: python3 tests/screenshots.py [base_url]   (default: local dist/ via a temporary HTTP server)"""
import sys, threading, http.server, functools
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tests" / "screenshots"
PAGES = ["index", "education", "portfolio", "activities", "plans", "contact"]

def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT / "dist"))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8765), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return "http://127.0.0.1:8765"

def main():
    base = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] else serve()
    only = sys.argv[2].split(",") if len(sys.argv) > 2 else None
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for name, vp in {"desktop": (1366, 900), "mobile": (375, 812)}.items():
            ctx = b.new_context(viewport={"width": vp[0], "height": vp[1]}, reduced_motion="reduce")
            pg = ctx.new_page()
            for lang in ["kk", "ru", "en"]:
                for page in PAGES:
                    key = f"{lang}-{page}-{name}"
                    if only and key not in only: continue
                    pg.goto(f"{base}/{lang}/{page}.html")
                    pg.screenshot(path=str(OUT / f"{key}.png"), full_page=True)
            ctx.close()
        b.close()
    print("screenshots in", OUT)

if __name__ == "__main__":
    main()
