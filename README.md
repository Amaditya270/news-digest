# Daily News Digest

Daily news in English, Kannada and Hindi, by sector, straight from each publisher's free RSS feed. No AI and no API key.

- Summary: the publisher's own short description of the story
- Tell me more: the full article text, fetched from the source page on first click and then cached
- Source name, time and a link to the original on every story

## Setup

```bash
cd /Users/adityaam/Documents/personal-project/news-digest
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

## Run

```bash
.venv/bin/python -m app.pipeline              # fetch today's news (run once a day)
.venv/bin/uvicorn app.main:app --reload       # open http://localhost:8000
```

`--lang kn` or `--sector sports` refreshes one part only.

## Daily schedule (cron)

```
0 7 * * * cd /Users/adityaam/Documents/personal-project/news-digest && .venv/bin/python -m app.pipeline
```

## Public site (GitHub Pages)

`.github/workflows/daily.yml` runs `python -m app.export` on an hourly schedule (GitHub often skips runs, so expect gaps of several hours), commits `docs/` and republishes the page. The public page shows headlines, short summaries and source links only; "Tell me more" works in the local app. **Refresh** loads the newest published news; **Fetch now** starts the job and loads the result; it needs a fine-grained GitHub key (this repo only, Actions: Read and write), saved only in that browser.

## Sources

- English: BBC, The Hindu, The Hindu BusinessLine, Al Jazeera
- Kannada: TV9 Kannada, Oneindia Kannada, Gizbot Kannada
- Hindi: BBC Hindi, Amar Ujala, Aaj Tak

Feeds are set in `app/config.py`. If a feed stops updating, swap its URL there.
