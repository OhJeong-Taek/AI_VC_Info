"""Gemini API 기반 트렌드 요약 모듈."""
from datetime import datetime

import google.generativeai as genai

from .config import GEMINI_API_KEY, GEMINI_MODEL
from .collectors import TrendArticle


def summarize_trends(articles: list[TrendArticle], max_articles: int = 30) -> str:
    """
    수집된 기사들을 Gemini로 요약.

    Args:
        articles: 수집된 기사 목록.
        max_articles: 요약에 포함할 최대 기사 수.

    Returns:
        요약 텍스트 (한국어).
    """
    if not GEMINI_API_KEY:
        return "⚠️ GEMINI_API_KEY가 설정되지 않았습니다. .env 파일에 API 키를 추가하세요."

    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel(GEMINI_MODEL)

    # 요약용 텍스트 구성
    text_parts = []
    for a in articles[:max_articles]:
        text_parts.append(
            f"[{a.source}] {a.title}\n링크: {a.link}\n요약: {a.summary[:300] if a.summary else '(없음)'}\n"
        )

    combined = "\n---\n".join(text_parts)

    today_str = datetime.now().strftime("%Y년 %m월 %d일")

    prompt = f"""다음은 {today_str} 기준, 최근 전 세계 AI 서비스 관련 뉴스/기사 목록입니다.
이를 바탕으로 오늘의 AI 트렌드 요약을 작성해 주세요.

요구사항:
- 한국어로 작성
- 핵심 트렌드 3~5개를 키워드/주제별로 묶어 정리
- 각 트렌드에 해당하는 주요 기사 1~2개와 링크 포함
- 분량: 500~800자 정도

---
{combined}
"""

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"⚠️ 요약 생성 중 오류: {e}"
