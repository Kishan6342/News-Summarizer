from groq import Groq
from typing import List, Dict, Optional
from services.logger_config import summarizer_logger
from config.settings import SUMMARY_FORMATS

class GroqSummarizer:
    """Handles text summarization using Groq API"""

    def __init__(self, api_key: str):
        self.client = Groq(api_key=api_key)

    def create_prompt(self, articles: List[Dict], format_type: str) -> str:
        combined = "\n\n".join([
            f"**{a.get('title','')}**\n"
            f"Source: {a.get('source','')} ({a.get('api_source','')})\n"
            f"Description: {a.get('description','')}\n"
            f"Content: {a.get('content','')[:500]}..."
            for a in articles
        ])
        instruction = SUMMARY_FORMATS.get(format_type, "Write a coherent paragraph summary")
        return f"""
You are an expert news analyst. Please analyze the following news articles and provide a comprehensive summary.

{instruction}

Requirements:
- Focus on most important info
- Maintain factual accuracy
- Include key details
- Keep engaging
- If bullet points: use 5-8 concise points
- If paragraph: write 2-3 well-structured paragraphs

NEWS ARTICLES:
{combined}

SUMMARY:
""".strip()

    def summarize_articles(self, articles: List[Dict], model: str, format_type: str) -> Optional[str]:
        if not articles:
            return "No articles to summarize."
        try:
            prompt = self.create_prompt(articles, format_type)
            resp = self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are a professional news summarizer."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1000,
                temperature=0.3
            )
            summary = resp.choices[0].message.content.strip()
            summarizer_logger.info(f"Summarized {len(articles)} articles with {model}")
            return summary
        except Exception as e:
            summarizer_logger.error(f"Groq API error: {e}")
            return f"Error: {e}"

    def get_quick_summary(self, article: Dict, model: str = "llama-3.1-8b-instant") -> str:
        try:
            prompt = f"Summarize in 2-3 sentences:\nTitle: {article.get('title','')}\nContent: {article.get('description','')} {article.get('content','')[:300]}"
            resp = self.client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=150,
                temperature=0.2
            )
            return resp.choices[0].message.content.strip()
        except Exception as e:
            return f"Error: {e}"
