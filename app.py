"""AI VC Info - 전 세계 AI 서비스 트렌드 수집·요약 앱."""
import streamlit as st

from src.collectors import collect_articles, TrendArticle
from src.summarizer import summarize_trends

st.set_page_config(
    page_title="AI VC Info",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 커스텀 스타일
st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%); }
    h1 { color: #00d9ff; font-weight: 700; }
    .trend-card {
        background: rgba(255,255,255,0.05);
        border-radius: 12px;
        padding: 1.2rem;
        margin: 0.8rem 0;
        border-left: 4px solid #00d9ff;
    }
    .source-tag { color: #7dd3fc; font-size: 0.85rem; }
    a { color: #38bdf8; }
</style>
""", unsafe_allow_html=True)

st.title("🤖 AI VC Info")
st.caption("전 세계 AI 서비스 트렌드 수집 · 요약")

# 사이드바 설정
with st.sidebar:
    st.header("⚙️ 설정")
    limit_articles = st.slider("피드당 수집 기사 수", 3, 20, 8)
    max_for_summary = st.slider("요약에 사용할 최대 기사 수", 10, 50, 25)
    st.divider()
    st.caption("RSS 소스: TechCrunch, VentureBeat, MIT TR, The Verge, Ars, CNET, WIRED, Engadget")

# 메인 영역
col1, col2 = st.columns([1, 1])

with col1:
    if st.button("📥 트렌드 수집", use_container_width=True):
        with st.spinner("RSS 피드에서 기사 수집 중..."):
            articles = collect_articles(limit_per_feed=limit_articles)
            st.session_state["articles"] = articles
            st.session_state["summary"] = None
        st.success(f"{len(articles)}개 기사 수집 완료")

with col2:
    if st.button("📝 AI 요약 생성", use_container_width=True):
        articles = st.session_state.get("articles", [])
        if not articles:
            st.warning("먼저 '트렌드 수집'을 실행하세요.")
        else:
            with st.spinner("Gemini가 요약 생성 중..."):
                summary = summarize_trends(articles, max_articles=max_for_summary)
                st.session_state["summary"] = summary
            st.success("요약 생성 완료")

st.divider()

# 수집된 기사 목록 표시
articles: list[TrendArticle] = st.session_state.get("articles", [])

if articles:
    st.subheader("📰 수집된 기사")
    for a in articles[:30]:
        with st.container():
            st.markdown(f"**{a.title}**")
            st.markdown(f'<span class="source-tag">{a.source}</span> · [기사 보기]({a.link})', unsafe_allow_html=True)
            if a.summary:
                st.caption(a.summary[:200] + "..." if len(a.summary) > 200 else a.summary)
            st.divider()

# 요약 표시
summary = st.session_state.get("summary")
if summary:
    st.subheader("📋 오늘의 AI 트렌드 요약")
    st.markdown(summary)
else:
    st.info("'트렌드 수집' 후 'AI 요약 생성'을 눌러 요약을 확인하세요.")
