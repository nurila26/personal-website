#!/usr/bin/env python3
"""Assemble docs/*.md into 01_Report.pdf (pandoc → HTML → headless Chrome)."""
import subprocess
import sys
import tempfile
from pathlib import Path

DOCS = Path(__file__).resolve().parent
AI_MODE = len(sys.argv) > 1 and sys.argv[1] == "ai"
ARGS = sys.argv[2:] if AI_MODE else sys.argv[1:]
OUT = Path(ARGS[0]) if ARGS else DOCS.parent / ("03_AI_Evidence.pdf" if AI_MODE else "01_Report.pdf")
PARTS = ["01_requirements.md", "02_content_privacy_ethics.md", "03_design.md", "04_implementation.md",
         "05_multilingual_accessibility.md", "06_testing.md", "07_ai_workflow_review.md", "08_launch.md"]

CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
body { font-family: "DejaVu Sans", sans-serif; font-size: 9.6pt; line-height: 1.45; color: #14213d; }
h1 { font-family: "DejaVu Serif", serif; font-size: 18pt; color: #14213d; border-bottom: 2px solid #0b6e5f;
     padding-bottom: 4px; margin-top: 0; page-break-before: always; }
h2 { font-family: "DejaVu Serif", serif; font-size: 12.5pt; color: #0b6e5f; margin-top: 16px; page-break-after: avoid; }
h3 { font-size: 10.5pt; margin-top: 12px; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 6px 0 10px; font-size: 8.4pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #cfc8b8; padding: 3px 5px; vertical-align: top; text-align: left; }
th { background: #efebe2; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 8.2pt; background: #f3f0e8; padding: 0 2px; }
pre { background: #f7f5f0; border: 1px solid #e0dbcf; padding: 6px 8px; font-size: 7.6pt; line-height: 1.25;
      white-space: pre; overflow: hidden; page-break-inside: avoid; }
pre code { background: none; }
blockquote { border-left: 3px solid #0b6e5f; margin: 6px 0; padding: 2px 10px; color: #3a4460; background: #f7f5f0; }
img { max-width: 100%; max-height: 150mm; display: block; margin: 6px auto; border: 1px solid #ddd; }
figure { margin: 8px 0; page-break-inside: avoid; }
figcaption { text-align: center; font-size: 8.4pt; color: #46506a; }
.title { page-break-after: always; padding-top: 55mm; }
.title h1 { page-break-before: avoid; border: none; font-size: 26pt; }
.title p { font-size: 11pt; margin: 4px 0; }
.title .kicker { color: #0b6e5f; font-weight: bold; letter-spacing: .05em; }
nav#TOC { page-break-after: always; }
nav#TOC ul { list-style: none; padding-left: 14px; }
nav#TOC > ul { padding-left: 0; }
nav#TOC a { color: #14213d; text-decoration: none; }
a { color: #0b6e5f; }
body > h1:first-of-type, header + h1 { page-break-before: avoid; }
h2 { page-break-before: auto; }
"""


def main() -> None:
    if AI_MODE:
        meta = ""
        body = (DOCS / "ai_evidence.md").read_text(encoding="utf-8")
    else:
        meta = (DOCS / "report_title.md").read_text(encoding="utf-8")
        body = "\n\n".join((DOCS / p).read_text(encoding="utf-8") for p in PARTS)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "r.css").write_text(CSS, encoding="utf-8")
        md = tmp / "report.md"
        import re
        pending = sorted(set(re.findall(r"PENDING_[A-Z0-9]+", body)))
        if pending:
            print("WARNING: not yet filled:", ", ".join(pending))
        body = re.sub(r"PENDING_[A-Z0-9]+", "*(to be completed)*", body)
        md.write_text(body, encoding="utf-8")
        title_html = subprocess.run(["pandoc", "-f", "markdown", "-t", "html5"], input=meta,
                                    capture_output=True, text=True, check=True).stdout
        (tmp / "before.html").write_text(f'<div class="title">{title_html}</div>' if meta else "", encoding="utf-8")
        html = DOCS / "_report.html"
        toc = [] if AI_MODE else ["--toc", "--toc-depth=2"]
        subprocess.run(["pandoc", str(md), "-s", *toc, "-c", str(tmp / "r.css"),
                        "--embed-resources", "--resource-path", str(DOCS),
                        "-B", str(tmp / "before.html"), "--metadata", "title=TSIS #01 Report",
                        "--metadata", "lang=en", "-V", "title=", "-o", str(html)], check=True)
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", f"--print-to-pdf={OUT}", html.as_uri()],
                       check=True, capture_output=True)
        html.unlink()
    print("written", OUT)


if __name__ == "__main__":
    main()
