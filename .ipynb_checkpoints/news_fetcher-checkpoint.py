import requests
from typing import Dict, List
from services.logger_config import api_logger
from config.settings import NEWS_APIS

class NewsFetcher:
    """Handles fetching news from multiple APIs"""

    def __init__(self, api_keys: Dict[str, str]):
        self.api_keys = api_keys

    def fetch_newsdata_io(self, topic, max_articles=5) -> List[Dict]:
        if "newsdata" not in self.api_keys:
            return []
        
        params = {
            "apikey": self.api_keys["newsdata"],
            "q": topic,
            "language": "en",
            "size": min(max_articles, 10)
        }
        
        try:
            r = requests.get(NEWS_APIS["newsdata"]["base_url"], params=params, timeout=10)
            data = r.json()
            
            if data.get("status") == "success":
                return [{
                    "title": a.get("title", ""),
                    "description": a.get("description", ""),
                    "content": a.get("content", ""),
                    "url": a.get("link", ""),
                    "source": a.get("source_id", ""),
                    "published": a.get("pubDate", ""),
                    "api_source": "NewsData.io"
                } for a in data.get("results", [])]
        except Exception as e:
            api_logger.error(f"NewsData.io error: {e}")
        return []

    def fetch_thenewsapi(self, topic, max_articles=5) -> List[Dict]:
        if "thenewsapi" not in self.api_keys:
            return []
            
        params = {
            "api_token": self.api_keys["thenewsapi"],
            "search": topic,
            "language": "en",
            "limit": min(max_articles, 3)
        }
        
        try:
            r = requests.get(NEWS_APIS["thenewsapi"]["base_url"], params=params, timeout=10)
            data = r.json()
            
            return [{
                "title": a.get("title", ""),
                "description": a.get("description", ""),
                "content": a.get("snippet", ""),
                "url": a.get("url", ""),
                "source": a.get("source", ""),
                "published": a.get("published_at", ""),
                "api_source": "TheNewsAPI.com"
            } for a in data.get("data", [])]
        except Exception as e:
            api_logger.error(f"TheNewsAPI error: {e}")
        return []

    def fetch_gnews(self, topic, max_articles=5) -> List[Dict]:
        if "gnews" not in self.api_keys:
            return []
            
        params = {
            "token": self.api_keys["gnews"],
            "q": topic,
            "lang": "en",
            "max": min(max_articles, 10)
        }
        
        try:
            r = requests.get(NEWS_APIS["gnews"]["base_url"], params=params, timeout=10)
            data = r.json()
            
            return [{
                "title": a.get("title", ""),
                "description": a.get("description", ""),
                "content": a.get("content", ""),
                "url": a.get("url", ""),
                "source": a.get("source", {}).get("name", ""),
                "published": a.get("publishedAt", ""),
                "api_source": "GNews API"
            } for a in data.get("articles", [])]
        except Exception as e:
            api_logger.error(f"GNews error: {e}")
        return []

    def fetch_all_sources(self, topic, max_articles=5) -> List[Dict]:
        all_articles = []
        all_articles.extend(self.fetch_newsdata_io(topic, max_articles))
        all_articles.extend(self.fetch_thenewsapi(topic, max_articles))
        all_articles.extend(self.fetch_gnews(topic, max_articles))
        
        # Remove duplicates by title
        seen = set()
        unique = []
        for art in all_articles:
            t = art.get("title", "").lower()
            if t and t not in seen:
                seen.add(t)
                unique.append(art)
        return unique[:max_articles]
# class NewsFetcher:
#     def __init__(self):
#         pass
