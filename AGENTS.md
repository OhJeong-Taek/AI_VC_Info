# AGENTS.md

## Cursor Cloud specific instructions

### 프로젝트 개요
AI VC Info — RSS 피드에서 글로벌 AI 트렌드 기사를 수집하고, Google Gemini API로 한국어 요약을 생성하는 Streamlit 앱.

### 서비스 실행
```bash
export PATH="$HOME/.local/bin:$PATH"
streamlit run app.py --server.port 8501 --server.headless true --browser.gatherUsageStats false
```
- 포트: `8501` (`http://localhost:8501`)
- `--server.headless true` 필수 (Cloud 환경에 디스플레이 없음)

### 주의사항
- `streamlit` 바이너리가 `~/.local/bin`에 설치되므로, 실행 전 `export PATH="$HOME/.local/bin:$PATH"` 필요.
- `GEMINI_API_KEY` 없이도 RSS 기사 수집은 정상 동작. AI 요약 기능만 API 키 필요.
- 테스트 스위트 없음. 수동 테스트로 검증.
- RSS 피드 수집에 인터넷 접속 필요.
