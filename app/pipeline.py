import argparse
import datetime as dt

from . import db
from .config import LANGUAGES, SECTORS
from .fetcher import fetch, in_language, short_summary


def run(langs: list[str], sectors: list[str]):
    db.init_db()
    date = dt.date.today().isoformat()
    for lang in langs:
        for sector in sectors:
            items = fetch(lang, sector)
            rows = [
                {
                    "digest_date": date,
                    "lang": lang,
                    "sector": sector,
                    "position": pos,
                    "source": item["source"],
                    "url": item["url"],
                    "headline": item["title"],
                    "summary": short_summary(item["description"]) if in_language(item["description"], lang) else "",
                    "description": item["description"] if in_language(item["description"], lang) else "",
                    "published_ts": int(item["ts"]),
                }
                for pos, item in enumerate(items)
            ]
            db.replace_section(date, lang, sector, rows)
            print(f"[{lang}/{sector}] {len(rows)} stories")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build today's news digest")
    parser.add_argument("--lang", choices=list(LANGUAGES))
    parser.add_argument("--sector", choices=list(SECTORS))
    args = parser.parse_args()
    run([args.lang] if args.lang else list(LANGUAGES), [args.sector] if args.sector else list(SECTORS))
