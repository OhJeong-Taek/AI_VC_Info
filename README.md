# AI VC Info

전 세계 AI 서비스 트렌드 수집·요약 앱 (Step 1)

## 기능

- **RSS 기반 트렌드 수집**: TechCrunch, VentureBeat, MIT Tech Review, The Verge, Ars Technica, CNET, WIRED, Engadget
- **Gemini API 요약**: 수집 기사를 한국어로 키워드별 요약

## 설치

```bash
pip install -r requirements.txt
```

## API 키 설정

1. [Google AI Studio](https://aistudio.google.com/apikey)에서 API 키 발급
2. 프로젝트 루트에 `.env` 파일 생성:

```
GEMINI_API_KEY=your_api_key_here
```

`.env.example`을 복사한 뒤 키를 채우면 됩니다.

## 실행

```bash
# Windows에서 streamlit이 PATH에 없을 때
py -m streamlit run app.py

# 또는
streamlit run app.py
```

브라우저에서 `http://localhost:8501` 접속

## 로드맵

1. ✅ 전 세계 AI 서비스 트렌드 수집·요약 (현재)
2. Physical AI 등 관심 분야 확대
3. 관련 스타트업 서치
4. 스타트업 재무 (Cretop API 도입 검토)
