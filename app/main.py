from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from . import db
from .config import BASE_DIR, LANGUAGES, SECTORS
from .fetcher import article_text

app = FastAPI(title="Daily News Digest")
db.init_db()


@app.get("/api/meta")
def meta():
    return {"date": db.latest_date(), "languages": LANGUAGES, "sectors": SECTORS}


@app.get("/api/digest/{sector}")
def digest(sector: str, lang: str = "en"):
    if sector not in SECTORS or lang not in LANGUAGES:
        raise HTTPException(404, "Unknown sector or language")
    date = db.latest_date()
    return {"date": date, "stories": db.list_stories(date, lang, sector) if date else []}


@app.get("/api/story/{story_id}/detail")
def story_detail(story_id: int):
    story = db.get_story(story_id)
    if not story:
        raise HTTPException(404, "Story not found")
    if not story["detail"]:
        try:
            text = article_text(story["url"])
        except Exception:
            text = None
        story["detail"] = text or story["description"] or story["headline"]
        db.save_detail(story_id, story["detail"])
    return {"detail": story["detail"]}


app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


@app.get("/")
def index():
    return FileResponse(BASE_DIR / "static" / "index.html")
