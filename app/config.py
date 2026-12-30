from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "news.db"
MAX_ITEMS_PER_SECTOR = 10
MAX_AGE_HOURS = 36
FALLBACK_AGE_HOURS = 7 * 24

LANGUAGES = {"en": "English", "kn": "ಕನ್ನಡ", "hi": "हिन्दी"}

SECTORS = {
    "top": {"en": "Top Stories", "kn": "ಪ್ರಮುಖ ಸುದ್ದಿ", "hi": "मुख्य खबरें"},
    "india": {"en": "India & Politics", "kn": "ದೇಶ & ರಾಜಕೀಯ", "hi": "देश और राजनीति"},
    "karnataka": {"en": "Karnataka & Bengaluru", "kn": "ಕರ್ನಾಟಕ & ಬೆಂಗಳೂರು", "hi": "कर्नाटक और बेंगलुरु"},
    "international": {"en": "International", "kn": "ವಿದೇಶ", "hi": "दुनिया"},
    "business": {"en": "Business", "kn": "ವಾಣಿಜ್ಯ", "hi": "कारोबार"},
    "technology": {"en": "Technology", "kn": "ತಂತ್ರಜ್ಞಾನ", "hi": "टेक्नोलॉजी"},
    "sports": {"en": "Sports", "kn": "ಕ್ರೀಡೆ", "hi": "खेल"},
    "entertainment": {"en": "Music & Entertainment", "kn": "ಮನರಂಜನೆ", "hi": "मनोरंजन"},
}

# (source name, feed url, optional keywords: keep only items whose title/text contains one)
FEEDS = {
    "en": {
        "top": [
            ("BBC News", "https://feeds.bbci.co.uk/news/rss.xml", None),
            ("The Hindu", "https://www.thehindu.com/news/feeder/default.rss", None),
        ],
        "india": [("The Hindu", "https://www.thehindu.com/news/national/feeder/default.rss", None)],
        "karnataka": [
            ("The Hindu", "https://www.thehindu.com/news/national/karnataka/feeder/default.rss", None),
            ("The Hindu Bengaluru", "https://www.thehindu.com/news/cities/bangalore/feeder/default.rss", None),
        ],
        "international": [
            ("BBC News", "https://feeds.bbci.co.uk/news/world/rss.xml", None),
            ("Al Jazeera", "https://www.aljazeera.com/xml/rss/all.xml", None),
        ],
        "business": [
            ("BBC News", "https://feeds.bbci.co.uk/news/business/rss.xml", None),
            ("The Hindu BusinessLine", "https://www.thehindubusinessline.com/feeder/default.rss", None),
        ],
        "technology": [
            ("BBC News", "https://feeds.bbci.co.uk/news/technology/rss.xml", None),
            ("The Hindu", "https://www.thehindu.com/sci-tech/technology/feeder/default.rss", None),
        ],
        "sports": [
            ("The Hindu", "https://www.thehindu.com/sport/feeder/default.rss", None),
            ("BBC Sport", "https://feeds.bbci.co.uk/sport/rss.xml", None),
        ],
        "entertainment": [
            ("The Hindu", "https://www.thehindu.com/entertainment/music/feeder/default.rss", None),
            ("BBC News", "https://feeds.bbci.co.uk/news/entertainment_and_arts/rss.xml", None),
        ],
    },
    "kn": {
        "top": [
            ("TV9 Kannada", "https://tv9kannada.com/feed", None),
            ("Oneindia Kannada", "https://kannada.oneindia.com/rss/kannada-news-fb.xml", None),
        ],
        "india": [
            ("TV9 Kannada", "https://tv9kannada.com/national/feed", None),
            ("TV9 Kannada", "https://tv9kannada.com/politics/feed", None),
        ],
        "karnataka": [
            ("TV9 Kannada", "https://tv9kannada.com/karnataka/feed", None),
            ("TV9 Kannada", "https://tv9kannada.com/bengaluru/feed", None),
            ("Oneindia Kannada", "https://kannada.oneindia.com/rss/kannada-bengaluru-fb.xml", None),
        ],
        "international": [("TV9 Kannada", "https://tv9kannada.com/world/feed", None)],
        "business": [("TV9 Kannada", "https://tv9kannada.com/business/feed", None)],
        "technology": [("Gizbot Kannada", "https://kannada.gizbot.com/rss/kannada-news-fb.xml", None)],
        "sports": [("TV9 Kannada", "https://tv9kannada.com/sports/feed", None)],
        "entertainment": [("TV9 Kannada", "https://tv9kannada.com/entertainment/feed", None)],
    },
    "hi": {
        "top": [
            ("BBC Hindi", "https://feeds.bbci.co.uk/hindi/rss.xml", None),
            ("Aaj Tak", "https://www.aajtak.in/rssfeeds/?id=home", None),
        ],
        "india": [
            ("BBC Hindi", "https://feeds.bbci.co.uk/hindi/india/rss.xml", None),
            ("Amar Ujala", "https://www.amarujala.com/rss/india-news.xml", None),
        ],
        "karnataka": [
            ("BBC Hindi", "https://feeds.bbci.co.uk/hindi/india/rss.xml", ["कर्नाटक", "बेंगलुरु", "बेंगलूरु", "बेंगलोर", "सिद्धारमैया"]),
            ("Amar Ujala", "https://www.amarujala.com/rss/india-news.xml", ["कर्नाटक", "बेंगलुरु", "बेंगलूरु", "बेंगलोर", "सिद्धारमैया"]),
            ("Aaj Tak", "https://www.aajtak.in/rssfeeds/?id=home", ["कर्नाटक", "बेंगलुरु", "बेंगलूरु", "बेंगलोर", "सिद्धारमैया"]),
        ],
        "international": [
            ("BBC Hindi", "https://feeds.bbci.co.uk/hindi/international/rss.xml", None),
            ("Amar Ujala", "https://www.amarujala.com/rss/world-news.xml", None),
        ],
        "business": [("Amar Ujala", "https://www.amarujala.com/rss/business-news.xml", None)],
        "technology": [("Amar Ujala", "https://www.amarujala.com/rss/technology-news.xml", None)],
        "sports": [
            ("BBC Hindi", "https://feeds.bbci.co.uk/hindi/sport/rss.xml", None),
            ("Amar Ujala", "https://www.amarujala.com/rss/sports-news.xml", None),
        ],
        "entertainment": [("Amar Ujala", "https://www.amarujala.com/rss/entertainment-news.xml", None)],
    },
}
