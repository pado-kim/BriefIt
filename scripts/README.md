# scripts

데이터를 모으고 가공하는 스크립트를 두는 폴더입니다.

- `fetch_news.py` — `../data/sources.json`의 RSS에서 기사 목록(제목·링크·설명 앞부분)을 모아 `../data/articles.json`으로 저장. 실행: 저장소 맨 위 폴더에서 `python scripts/fetch_news.py`. GitHub Actions가 하루 2번(한국 07:17·18:17) 자동으로 돌린다. 소스가 하나라도 실패하면 받은 기사는 저장하고 오류(빨간색)로 끝난다. `updatedAt`은 마지막으로 수집에 성공한 시각이다.
- `check_feed.py` — `feed.json` 검사
- `summarize.py` — 수집 뒤 실행. 요약 없는 새 기사(최대 30개)에 AI 요약(한국어 제목 + 소제목 문단)을 붙이고 `../docs/review/날짜.md` 검수 목록을 만든다. 모델 이름은 파일 위쪽 `MODEL` 한 곳. `ANTHROPIC_API_KEY`가 없으면 건너뛴다.
