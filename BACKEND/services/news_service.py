import feedparser


RSS_FEEDS = [
    # International
    "https://rss.cnn.com/rss/edition.rss",
    "https://feeds.bbci.co.uk/news/rss.xml",
    "https://www.aljazeera.com/xml/rss/all.xml",

    # Indian English
    "https://timesofindia.indiatimes.com/rssfeedstopstories.cms",
    "https://www.thehindu.com/news/feeder/default.rss",
    "https://indianexpress.com/feed/",

    # Regional / multilingual
    "https://www.dinamani.com/rss",
    "https://www.vikatan.com/api/v1/collections/latest-news.rss",
    "https://www.manoramaonline.com/news/latest-news.rss",
    "https://www.eenadu.net/rss/latest-news.xml"
]


def fetch_news_articles(query: str, limit: int = 20):
    results = []

    for feed_url in RSS_FEEDS:
        try:
            feed = feedparser.parse(feed_url)

            for entry in feed.entries[:limit]:
                results.append({
                    "title": entry.get("title", ""),
                    "description": entry.get("summary", ""),
                    "link": entry.get("link", ""),
                    "source": feed.feed.get("title", "Unknown")
                })
        except Exception:
            continue

    return results
