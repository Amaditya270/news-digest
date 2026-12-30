import calendar
import html
import re
import time

import feedparser
import trafilatura

from .config import FALLBACK_AGE_HOURS, FEEDS, MAX_AGE_HOURS, MAX_ITEMS_PER_SECTOR

USER_AGENT = "Mozilla/5.0 (Macintosh) NewsDigest/1.0"
TAG_RE = re.compile(r"<[^>]+>")
POST_FOOTER_RE = re.compile(r"\s*The post .* appeared first on .*$")
SENTENCE_RE = re.compile(r"(?<=[.!?।])\s+")


def clean(text: str) -> str:
    text = re.sub(r"\s+", " ", html.unescape(TAG_RE.sub(" ", text or ""))).strip()
    return POST_FOOTER_RE.sub("", text).strip()


SCRIPT_RE = {"kn": re.compile(r"[ಀ-೿]"), "hi": re.compile(r"[ऀ-ॿ]")}


def in_language(text: str, lang: str) -> bool:
    return lang not in SCRIPT_RE or bool(SCRIPT_RE[lang].search(text))


def short_summary(text: str, limit: int = 280) -> str:
    out = ""
    for sentence in SENTENCE_RE.split(text):
        if out and len(out) + len(sentence) > limit:
            break
        out = f"{out} {sentence}".strip()
    return out if len(out) <= limit + 40 else out[:limit].rsplit(" ", 1)[0] + "…"


def fetch(lang: str, sector: str) -> list[dict]:
    items = _collect(lang, sector, MAX_AGE_HOURS)
    return items if len(items) >= 3 else _collect(lang, sector, FALLBACK_AGE_HOURS)


def _collect(lang: str, sector: str, max_age_hours: int) -> list[dict]:
    cutoff = time.time() - max_age_hours * 3600
    by_source: dict[str, list[dict]] = {}
    seen: set[str] = set()
    for source, url, keywords in FEEDS[lang][sector]:
        try:
            feed = feedparser.parse(url, agent=USER_AGENT)
        except Exception:
            continue
        for entry in feed.entries:
            link, title = entry.get("link"), clean(entry.get("title", ""))
            if not link or not title or link in seen or title in seen:
                continue
            description = clean(entry.get("summary", ""))
            if keywords and not any(k in f"{title} {description}" for k in keywords):
                continue
            published = entry.get("published_parsed") or entry.get("updated_parsed")
            ts = calendar.timegm(published) if published else time.time()
            if ts < cutoff:
                continue
            seen.update((link, title))
            by_source.setdefault(source, []).append(
                {"source": source, "title": title, "description": description, "url": link, "ts": ts}
            )
    for items in by_source.values():
        items.sort(key=lambda i: i["ts"], reverse=True)
    picked: list[dict] = []
    while len(picked) < MAX_ITEMS_PER_SECTOR and any(by_source.values()):
        for items in by_source.values():
            if items and len(picked) < MAX_ITEMS_PER_SECTOR:
                picked.append(items.pop(0))
    return picked


def article_text(url: str) -> str | None:
    downloaded = trafilatura.fetch_url(url)
    if not downloaded:
        return None
    text = trafilatura.extract(downloaded, include_comments=False, include_tables=False)
    if not text:
        return None
    lines = [l.strip() for l in text.splitlines() if l.strip() and not l.lstrip().startswith(("{", "[", "- "))]
    text = "\n\n".join(lines)
    return text if len(text) >= 300 else None
