import re
from typing import List, Dict
from datetime import datetime

def clean_text(text: str) -> str:
    """Clean and format text content"""
    if not text:
        return ""
    
    # Remove extra whitespace and newlines
    text = re.sub(r'\s+', ' ', text).strip()
    
    # Remove common unwanted patterns
    text = re.sub(r'\[.*?\]', '', text)  # Remove [brackets]
    text = re.sub(r'<.*?>', '', text)    # Remove HTML tags
    return text

def format_published_date(date_str: str) -> str:
    """Format published date for display"""
    if not date_str:
        return "Unknown date"
    
    try:
        formats = ["%Y-%m-%dT%H:%M:%S", "%Y-%m-%d", "%a, %d %b %Y %H:%M:%S %Z"]
        for fmt in formats:
            try:
                dt = datetime.strptime(date_str[:19], fmt[:19])
                return dt.strftime("%B %d, %Y at %I:%M %p")
            except ValueError:
                continue
        return date_str
    except Exception:
        return date_str

def validate_articles(articles: List[Dict]) -> List[Dict]:
    """Validate and clean article data"""
    valid_articles = []
    for article in articles:
        # Check if article has required fields
        if article.get("title") and (article.get("description") or article.get("content")):
            # Clean text fields
            article["title"] = clean_text(article.get("title", ""))
            article["description"] = clean_text(article.get("description", ""))
            article["content"] = clean_text(article.get("content", ""))
            valid_articles.append(article)
    return valid_articles

def truncate_text(text: str, max_length: int = 200) -> str:
    """Truncate text to specified length"""
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."
