import os
import streamlit as st
from dotenv import load_dotenv

from services.news_fetcher import NewsFetcher
from services.groq_summarizer import GroqSummarizer
from services.logger_config import main_logger
from config.settings import GROQ_MODELS, SUMMARY_FORMATS, APP_CONFIG, NEWS_APIS
from utils.helpers import validate_articles, format_published_date, truncate_text

# # Load env
# load_dotenv("data/.env")

st.set_page_config(
    page_title=APP_CONFIG["title"],
    page_icon="🗞️",
    layout="wide",
    initial_sidebar_state="expanded"
)

def load_api_keys():
    try:
        groq_key = st.secrets["GROQ_API_KEY"]
    except KeyError:
        st.error("❌ GROQ_API_KEY missing from secrets"); st.stop()
    
    news_keys = {
        "newsdata": st.secrets.get("NEWSDATA_API_KEY"),
        "thenewsapi": st.secrets.get("THENEWSAPI_KEY"), 
        "gnews": st.secrets.get("GNEWS_API_KEY")
    }
    apis = {k:v for k,v in news_keys.items() if v}
    if not apis:
        st.error("❌ No news API key found in secrets"); st.stop()
    return groq_key, apis


def display_api_status(news_api_keys):
    st.sidebar.subheader("🔗 API Status")
    st.sidebar.success("✅ Groq API Connected")
    for name, cfg in NEWS_APIS.items():
        if name in news_api_keys:
            st.sidebar.success(f"✅ {cfg['name']} Connected")
        else:
            st.sidebar.warning(f"⚠️ {cfg['name']} Not Connected")

def main():
    groq_key, news_api_keys = load_api_keys()
    fetcher   = NewsFetcher(news_api_keys)
    summarizer = GroqSummarizer(groq_key)

    st.sidebar.title("⚙️ Configuration")
    display_api_status(news_api_keys)
    st.sidebar.markdown("---")
    model = st.sidebar.selectbox("🤖 Choose Model", list(GROQ_MODELS.keys()), format_func=lambda x: GROQ_MODELS[x])
    fmt   = st.sidebar.selectbox("📝 Format",      list(SUMMARY_FORMATS.keys()), format_func=lambda x: x.title())
    max_n = st.sidebar.slider("📰 Articles", 1, 10, value=5)

    st.title(APP_CONFIG["title"])
    st.markdown("*Live news summaries powered by free APIs + Groq LLMs*")

    col1, col2 = st.columns([3,1])
    with col1:
        topic = st.text_input("🔍 Topic", placeholder="e.g., AI, climate", help="Enter news topic")
    with col2:
        go = st.button("🚀 Get News")

    if go:
        if not topic:
            st.warning("⚠️ Enter a topic"); return
        with st.spinner(f"🔄 Fetching news on '{topic}'..."):
            arts = fetcher.fetch_all_sources(topic, max_n)
            arts = validate_articles(arts)
        if not arts:
            st.warning("❌ No articles"); return
        st.success(f"✅ {len(arts)} articles from {len(set(a['api_source'] for a in arts))} sources")

        tab1, tab2 = st.tabs(["📋 Summary","📰 Details"])
        with tab1:
            with st.spinner("🤖 Summarizing..."):
                summary = summarizer.summarize_articles(arts, model=model, format_type=fmt)
            st.subheader(f"📝 {fmt.title()} Summary")
            st.markdown(summary)
        with tab2:
            for i,a in enumerate(arts,1):
                with st.expander(f"{i}. {truncate_text(a['title'],80)}"):
                    st.write(f"**Source**: {a['source']} | **API**: {a['api_source']}")
                    st.write(f"**Published**: {format_published_date(a['published'])}")
                    st.write(f"**Description**: {a['description']}")
                    if a["content"]:
                        st.write(truncate_text(a["content"],300))
                    if st.button(f"⚡ Quick Summary", key=i):
                        with st.spinner("🤖 Quick summary..."):
                            st.info(summarizer.get_quick_summary(a))

if __name__=="__main__":
    main()
