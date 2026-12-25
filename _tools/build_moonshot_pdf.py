"""Rebuild the Moonshot 1000 PDF from projects/moonshot-1000/index.html.

Usage: python _tools/build_moonshot_pdf.py
Needs Google Chrome, Chromium or Microsoft Edge. No Python packages.
"""
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

page = pathlib.Path(__file__).resolve().parent.parent / "projects" / "moonshot-1000"
pdf = page / "moonshot-1000-operating-manual.pdf"

candidates = [shutil.which(n) for n in ("google-chrome", "chromium", "chrome", "msedge")]
for root in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
    base = os.environ.get(root)
    if base:
        candidates += [
            os.path.join(base, "Google", "Chrome", "Application", "chrome.exe"),
            os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe"),
        ]
candidates.append("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
browser = next((c for c in candidates if c and os.path.exists(c)), None)
if not browser:
    sys.exit("Chrome, Chromium or Edge not found.")

with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    out = pathlib.Path(tmp) / "manual.pdf"
    args = [browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
            f"--user-data-dir={tmp}/profile", f"--print-to-pdf={out}"]
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        args.append("--no-sandbox")
    subprocess.run(args + [(page / "index.html").as_uri()], check=True, timeout=120)
    if not out.exists():
        sys.exit("The browser did not write a PDF.")
    shutil.copyfile(out, pdf)
print(f"Wrote {pdf} ({pdf.stat().st_size:,} bytes)")
