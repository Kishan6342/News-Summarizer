import re
from typing import List, Dict
from datetime import datetime

def clean_text(text: str) -> str:
    if not text:
        return ""
    text = re.sub(r'\s+', ' ', text).strip()
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r'<.*?>', '', text)
    return text

def format_published_date(date_str: str) -> str:
    if not date_str:
        return "Unknown date"
    for fmt in ("%Y-%m-%dT%H:%M:%S", "%Y-%m-%d", "%a, %d %b %Y %H:%M:%S %Z"):
        try:
            dt = datetime.strptime(date_str[:19], fmt[:19])
            return dt.strftime("%B %d, %Y at %I:%M %p")
        except ValueError:
            continue
    return date_str

def validate_articles(articles: List[Dict]) -> List[Dict]:
    valid = []
    for a in articles:
        if a.get("title") and (a.get("description") or a.get("content")):
            a["title"] = clean_text(a["title"])
            a["description"] = clean_text(a["description"])
            a["content"] = clean_text(a["content"])
            valid.append(a)
    return valid

def truncate_text(text: str, max_length: int = 200) -> str:
    return text if len(text) <= max_length else text[:max_length] + "..."
