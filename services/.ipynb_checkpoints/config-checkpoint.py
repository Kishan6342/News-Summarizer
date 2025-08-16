import os
from typing import Dict, List

# Groq Models Available (Free)
GROQ_MODELS = {
    "llama-3.3-70b-versatile": "LLaMA 3.3 70B (Best Quality)",
    "llama-3.1-8b-instant": "LLaMA 3.1 8B (Fastest)",
    "mixtral-8x7b-32768": "Mixtral 8x7B (Balanced)",
    "gemma2-9b-it": "Gemma2 9B (Creative)"
}

# Summary Formats
SUMMARY_FORMATS = {
    "paragraph": "Write a coherent paragraph summary",
    "bullets": "Create a bullet-point list summary"
}

# News API Configurations
NEWS_APIS = {
    "newsdata": {
        "name": "NewsData.io",
        "base_url": "https://newsdata.io/api/1/news",
        "free_limit": "200/day",
        "params_key": "apikey"
    },
    "thenewsapi": {
        "name": "TheNewsAPI.com", 
        "base_url": "https://api.thenewsapi.com/v1/news/headlines",
        "free_limit": "100/day",
        "params_key": "api_token"
    },
    "gnews": {
        "name": "GNews API",
        "base_url": "https://gnews.io/api/v4/search",
        "free_limit": "100/day", 
        "params_key": "token"
    }
}

# App Configuration
APP_CONFIG = {
    "title": "🗞️ AI News Summarizer",
    "max_articles": 5,
    "default_model": "llama-3.3-70b-versatile",
    "default_format": "paragraph"
}
