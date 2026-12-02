#!/usr/bin/env python3
"""Make phone-friendly EPUB + PDF of each book into <out>/dl/. Needs pandoc and Chrome.

mdBooks: grab the official one-page print.html (already rendered online).
PDF = Chrome prints it; EPUB = pandoc converts its <main> with links/images made absolute.
A failing book is logged and skipped; the site just won't show its download link.
Usage: python3 site/downloads.py [out_dir]   (CHROME env var = chrome binary)
"""
import os, re, subprocess, sys, tempfile, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin

sys.path.insert(0, str(Path(__file__).parent))
from build import BOOKS, BOOKS_DIR, ROOT, TOKIO_ORDER  # noqa: E402

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "_site") / "dl"
CHROME = os.environ.get("CHROME", "google-chrome")
TMP = Path(tempfile.mkdtemp())
MDBOOKS = ["book", "rust-by-example", "comprehensive-rust", "cli-book", "async-book", "nomicon", "godot-rust-book"]


def run(*cmd):
    subprocess.run(cmd, check=True, capture_output=True, timeout=900)


def chrome_pdf(src, dest):
    run(CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
        "--blink-settings=preferredColorScheme=1", f"--user-data-dir={TMP / ('chrome-' + Path(dest).stem)}",
        f"--print-to-pdf={dest}", src)


def absolutize(html, base):
    return re.sub(r'(src|href)="(?!#|https?:|mailto:|data:)([^"]*)"',
                  lambda m: f'{m[1]}="{urljoin(base, m[2])}"', html)


def mdbook(bid):
    title, base = BOOKS[bid]
    print_url = base + "print.html"
    chrome_pdf(print_url, OUT / f"{bid}.pdf")
    html = urllib.request.urlopen(print_url, timeout=120).read().decode()
    main = re.search(r"<main>(.*)</main>", html, re.S).group(1)
    src = TMP / f"{bid}.html"
    src.write_text(f"<html><body>{absolutize(main, print_url)}</body></html>")
    run("pandoc", str(src), "-f", "html", "-t", "epub3", "--toc", "--toc-depth=1",
        "--split-level=1", "--metadata", f"title={title}", "-o", str(OUT / f"{bid}.epub"))


def from_markdown(bid, parts):
    """parts: list of (heading, markdown text) -> epub + pdf via pandoc (+ Chrome for pdf)."""
    title = BOOKS[bid][0]
    md = TMP / f"{bid}.md"
    body = "\n\n".join(f"# {h}\n\n{re.sub(r'(?s)^---.*?---', '', t, count=1)}" for h, t in parts)
    md.write_text(body)
    meta = ["--metadata", f"title={title}"]
    run("pandoc", str(md), "-f", "gfm", "-t", "epub3", "--toc", "--toc-depth=1", "--split-level=1",
        *meta, "-o", str(OUT / f"{bid}.epub"))
    html = TMP / f"{bid}.page.html"
    run("pandoc", str(md), "-f", "gfm", "-s", "--toc", *meta, "-o", str(html))
    chrome_pdf(html.as_uri(), OUT / f"{bid}.pdf")


def tokio():
    d = BOOKS_DIR / "tokio-website" / "content" / "tokio" / "tutorial"
    parts = []
    for name in TOKIO_ORDER:
        t = (d / f"{name}.md").read_text()
        h = re.search(r'^title: "(.+)"', t, re.M).group(1)
        parts.append(("Overview" if name == "index" else h, t))
    from_markdown("tokio", parts)


def rust_blog():
    t = (BOOKS_DIR / "rust-blog" / "posts" / "common-rust-lifetime-misconceptions.md").read_text()
    # post starts with its own "# Title" heading; drop it, from_markdown adds one
    from_markdown("rust-blog", [(BOOKS["rust-blog"][0], re.sub(r"^# .*\n", "", t, count=1))])


def attempt(name, fn):
    try:
        fn()
        print(f"ok   {name}")
    except Exception as e:  # keep going: one broken book shouldn't block the site
        err = getattr(e, "stderr", b"") or b""
        print(f"FAIL {name}: {e} {err.decode(errors='ignore')[-500:]}")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = [(b, lambda b=b: mdbook(b)) for b in MDBOOKS] + [("tokio", tokio), ("rust-blog", rust_blog)]
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda j: attempt(*j), jobs))
    for f in sorted(OUT.iterdir()):
        print(f"{f.stat().st_size / 1e6:7.1f} MB  {f.name}")
