"""설정 및 상수 정의."""
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# 사용 가능한 모델: gemini-2.0-flash, gemini-pro, gemini-1.5-pro 등
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# AI 트렌드 수집 RSS 피드
RSS_FEEDS = [
    ("TechCrunch AI", "https://techcrunch.com/category/artificial-intelligence/feed/"),
    ("VentureBeat", "https://venturebeat.com/feed/"),
    ("MIT Tech Review AI", "https://www.technologyreview.com/topic/artificial-intelligence/feed"),
    ("The Verge AI", "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml"),
    ("Ars Technica", "https://feeds.arstechnica.com/arstechnica/index"),
    ("CNET AI Atlas", "https://www.cnet.com/rss/ai-atlas/"),
    ("WIRED AI", "https://www.wired.com/feed/tag/ai/latest/rss"),
    ("Engadget", "https://www.engadget.com/rss.xml"),
]
