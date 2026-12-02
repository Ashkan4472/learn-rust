#!/usr/bin/env python3
"""Build _site/data.json from plan.json + the book submodules' SUMMARY.md files.

Fails loudly if plan.json references a chapter/part that no longer exists upstream.
Usage: python3 site/build.py [out_dir]   (default: _site)
"""
import json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOKS_DIR = ROOT / "books"
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "_site")

# id: (title, online base URL)
BOOKS = {
    "book": ("The Rust Programming Language", "https://doc.rust-lang.org/book/"),
    "rust-by-example": ("Rust by Example", "https://doc.rust-lang.org/rust-by-example/"),
    "comprehensive-rust": ("Comprehensive Rust", "https://google.github.io/comprehensive-rust/"),
    "cli-book": ("Command Line Apps in Rust", "https://rust-cli.github.io/book/"),
    "async-book": ("Asynchronous Programming in Rust", "https://rust-lang.github.io/async-book/"),
    "nomicon": ("The Rustonomicon", "https://doc.rust-lang.org/nomicon/"),
    "godot-rust-book": ("The godot-rust Book", "https://godot-rust.github.io/book/"),
    "tokio": ("Tokio Tutorial", "https://tokio.rs/tokio/tutorial"),
    "rust-blog": ("Common Rust Lifetime Misconceptions",
                  "https://github.com/pretzelhammer/rust-blog/blob/master/posts/common-rust-lifetime-misconceptions.md"),
}
TOKIO_ORDER = ["index", "setup", "hello-tokio", "spawning", "shared-state", "channels",
               "io", "framing", "async", "select", "streams"]

ITEM = re.compile(r"^(\s*)[-*] \[(.+?)\]\((.*?)\)")
PREFIX = re.compile(r"^\[(.+?)\]\((.+?)\)")


def html_url(base, path):
    path = path.removeprefix("./")
    path = re.sub(r"(^|/)README\.md$", r"\1index.md", path)
    return base + path[:-3] + ".html"


def parse_mdbook(book_id):
    """Return list of units: {path, title, part, subs:[{title,url}]} (top-level SUMMARY entries)."""
    base = BOOKS[book_id][1]
    text = (BOOKS_DIR / book_id / "src" / "SUMMARY.md").read_text()
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    units, part, cur = [], "", None
    for line in text.splitlines():
        if line.startswith("# "):
            part, cur = line[2:].strip(), None
            continue
        m = ITEM.match(line)
        if m:
            indent, title, path = m.groups()
        elif (p := PREFIX.match(line)):
            indent, (title, path) = "", p.groups()
        else:
            continue
        if not indent:
            cur = {"path": path.removeprefix("./"), "title": title, "part": part,
                   "url": html_url(base, path), "subs": []} if path else None
            if cur:
                units.append(cur)
        elif cur and path:
            cur["subs"].append({"title": title, "url": html_url(base, path)})
    return units


def parse_tokio():
    d = BOOKS_DIR / "tokio-website" / "content" / "tokio" / "tutorial"
    files = {f.stem for f in d.glob("*.md")}
    missing = files - set(TOKIO_ORDER)
    if missing:
        sys.exit(f"tokio: new tutorial pages not in TOKIO_ORDER: {missing}")
    units = []
    for name in TOKIO_ORDER:
        title = re.search(r'^title: "(.+)"', (d / f"{name}.md").read_text(), re.M).group(1)
        url = BOOKS["tokio"][1] + ("" if name == "index" else f"/{name}")
        units.append({"path": name, "title": "Overview" if name == "index" else title,
                      "part": "", "url": url, "subs": []})
    return units


def units_for(book_id):
    if book_id == "tokio":
        return parse_tokio()
    if book_id == "rust-blog":
        return [{"path": "lifetime-misconceptions", "title": BOOKS["rust-blog"][0],
                 "part": "", "url": BOOKS["rust-blog"][1], "subs": []}]
    return parse_mdbook(book_id)


def select(sel, cache):
    book = sel["book"]
    units = cache.setdefault(book, units_for(book))
    if "parts" in sel:
        known = {u["part"] for u in units}
        bad = [p for p in sel["parts"] if p not in known]
        if bad:
            sys.exit(f"{book}: unknown parts {bad}")
        return [u for u in units if u["part"] in sel["parts"]]
    if "from" in sel:
        paths = [u["path"] for u in units]
        for k in ("from", "to"):
            if sel[k] not in paths:
                sys.exit(f"{book}: unknown chapter {sel[k]}")
        return units[paths.index(sel["from"]):paths.index(sel["to"]) + 1]
    return units


def main():
    plan = json.loads((ROOT / "site" / "plan.json").read_text())
    cache, phases = {}, []
    for ph in plan:
        steps = []
        for st in ph["steps"]:
            items = [{"id": f"{s['book']}:{u['path']}", "book": s["book"], "title": u["title"],
                      "url": u["url"], "subs": u["subs"]}
                     for s in st.get("read", []) for u in select(s, cache)]
            tasks = []
            for t in st.get("tasks", []):
                t = {"text": t} if isinstance(t, str) else t
                tasks.append({"id": "task:" + t["text"], **t})
            steps.append({"title": st["title"], "note": st.get("note", ""), "items": items, "tasks": tasks})
        phases.append({"title": ph["phase"], "steps": steps})

    OUT.mkdir(parents=True, exist_ok=True)
    dl = OUT / "dl"
    books = {}
    for bid, (title, home) in BOOKS.items():
        files = {ext: f"dl/{bid}.{ext}" for ext in ("epub", "pdf") if (dl / f"{bid}.{ext}").exists()}
        books[bid] = {"title": title, "home": home, "dl": files}
    (OUT / "data.json").write_text(json.dumps({"books": books, "phases": phases}, ensure_ascii=False))
    shutil.copy(ROOT / "site" / "index.html", OUT / "index.html")
    n = sum(len(s["items"]) + len(s["tasks"]) for p in phases for s in p["steps"])
    print(f"wrote {OUT}/data.json: {len(phases)} phases, {n} checkable items")


if __name__ == "__main__":
    main()
