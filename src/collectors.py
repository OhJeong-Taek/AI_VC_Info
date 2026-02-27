"""AI 트렌드 뉴스 수집 모듈."""
from dataclasses import dataclass
from datetime import datetime, timedelta

import feedparser

from .config import RSS_FEEDS


@dataclass
class TrendArticle:
    """수집된 트렌드 기사."""

    title: str
    link: str
    summary: str
    source: str
    published: datetime | None


def _parse_date(entry) -> datetime | None:
    """RSS 엔트리의 발행일 파싱."""
    parsed = getattr(entry, "published_parsed", None)
    if parsed:
        try:
            return datetime(*parsed[:6])
        except (TypeError, ValueError):
            pass
    return None


def collect_articles(limit_per_feed: int = 10, days: int = 7) -> list[TrendArticle]:
    """
    RSS 피드에서 AI 트렌드 기사 수집.

    Args:
        limit_per_feed: 피드당 최대 기사 수.
        days: 최근 N일 이내 기사만 사용.

    Returns:
        수집된 기사 목록 (발행일 최신순, 최근 N일 이내).
    """
    articles: list[TrendArticle] = []

    for source_name, feed_url in RSS_FEEDS:
        try:
            feed = feedparser.parse(feed_url, request_headers={"User-Agent": "AI_VC_Info/1.0"})

            if feed.bozo and not feed.entries:
                continue

            for entry in feed.entries[:limit_per_feed]:
                summary = getattr(entry, "summary", "") or getattr(entry, "description", "")
                # HTML 태그 제거 (간단히)
                if "<" in summary:
                    summary = summary.split("<")[0].strip() or summary[:500]

                articles.append(
                    TrendArticle(
                        title=entry.get("title", ""),
                        link=entry.get("link", ""),
                        summary=summary[:1000] if summary else "",
                        source=source_name,
                        published=_parse_date(entry),
                    )
                )
        except Exception:
            continue

    # 발행일 최신순 정렬
    articles.sort(key=lambda a: a.published or datetime.min, reverse=True)

    # 최근 N일 이내 기사만 필터링 (발행일이 없는 경우는 포함)
    cutoff = datetime.utcnow() - timedelta(days=days)
    recent_articles = [
        a for a in articles if a.published is None or a.published >= cutoff
    ]
    return recent_articles
