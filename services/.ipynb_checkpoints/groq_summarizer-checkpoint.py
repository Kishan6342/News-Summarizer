from groq import Groq
from typing import List, Dict, Optional
from services.logger_config import summarizer_logger
from config.settings import SUMMARY_FORMATS

class GroqSummarizer:
    """Handles text summarization using Groq API"""

    def __init__(self, api_key: str):
        self.client = Groq(api_key=api_key)

    def create_prompt(self, articles: List[Dict], format_type: str) -> str:
        """Create summarization prompt based on format"""
        combined_text = "\n\n".join([
            f"**{article.get('title', '')}**\n"
            f"Source: {article.get('source', '')} ({article.get('api_source', '')})\n"
            f"Description: {article.get('description', '')}\n"
            f"Content: {article.get('content', '')[:500]}..."
            for article in articles
        ])
        
        format_instruction = SUMMARY_FORMATS.get(format_type, "Write a coherent paragraph summary")
        
        prompt = f"""
You are an expert news analyst. Please analyze the following news articles and provide a comprehensive summary.

{format_instruction}

Requirements:
- Focus on the most important information
- Maintain factual accuracy
- Include key details and context
- Keep it engaging and informative
- If bullet points: use 5-8 concise points
- If paragraph: write 2-3 well-structured paragraphs

NEWS ARTICLES:
{combined_text}

SUMMARY:
"""
        return prompt.strip()

    def summarize_articles(self, articles: List[Dict], model: str = "llama-3.3-70b-versatile", format_type: str = "paragraph") -> Optional[str]:
        """Summarize articles using Groq API"""
        if not articles:
            return "No articles found to summarize."
        
        try:
            prompt = self.create_prompt(articles, format_type)
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are a professional news summarizer that creates clear, accurate, and engaging summaries."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1000,
                temperature=0.3
            )
            
            summary = response.choices[0].message.content.strip()
            summarizer_logger.info(f"Successfully summarized {len(articles)} articles using {model}")
            return summary
        except Exception as e:
            summarizer_logger.error(f"Groq API error: {e}")
            return f"Error generating summary: {e}"

    def get_quick_summary(self, article: Dict, model: str = "llama-3.1-8b-instant") -> str:
        """Generate a quick summary of a single article"""
        try:
            prompt = f"""
Summarize this news article in 2-3 sentences:

Title: {article.get('title', '')}
Content: {article.get('description', '')} {article.get('content', '')[:300]}
"""
            
            response = self.client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=150,
                temperature=0.2
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error: {e}"
