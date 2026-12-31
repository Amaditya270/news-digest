import datetime as dt
import json
import socket
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from .config import BASE_DIR, LANGUAGES, SECTORS
from .fetcher import fetch, in_language, short_summary

DOCS_DIR = BASE_DIR / "docs"
MIN_SECTIONS = 12


def section(key: tuple[str, str]) -> list[dict]:
    lang, sector = key
    return [
        {
            "source": item["source"],
            "url": item["url"],
            "headline": item["title"],
            "summary": short_summary(item["description"]) if in_language(item["description"], lang) else "",
            "published_ts": int(item["ts"]),
        }
        for item in fetch(lang, sector)
        if item["url"].startswith(("https://", "http://"))
    ]


def run():
    socket.setdefaulttimeout(20)
    data_file = DOCS_DIR / "data.json"
    previous = json.loads(data_file.read_text())["stories"] if data_file.exists() else {}
    keys = [(lang, sector) for lang in LANGUAGES for sector in SECTORS]
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = dict(zip(keys, pool.map(section, keys)))

    stories: dict[str, dict] = {lang: {} for lang in LANGUAGES}
    for (lang, sector), rows in results.items():
        print(f"[{lang}/{sector}] {len(rows)} stories" + ("" if rows else " (keeping previous)"))
        stories[lang][sector] = rows or previous.get(lang, {}).get(sector, [])
    if sum(bool(rows) for rows in results.values()) < MIN_SECTIONS:
        sys.exit("Too many empty sections, not publishing")

    DOCS_DIR.mkdir(exist_ok=True)
    payload = {"date": dt.date.today().isoformat(), "updated": int(time.time()), "languages": LANGUAGES, "sectors": SECTORS, "stories": stories}
    data_file.write_text(json.dumps(payload, ensure_ascii=False, indent=1))
    page = (BASE_DIR / "static" / "index.html").read_text()
    if "const STATIC = false;" not in page:
        sys.exit("STATIC flag missing from static/index.html")
    (DOCS_DIR / "index.html").write_text(page.replace("const STATIC = false;", "const STATIC = true;"))
    (DOCS_DIR / ".nojekyll").touch()


if __name__ == "__main__":
    run()
