# scripts

데이터를 모으고 가공하는 스크립트를 두는 폴더입니다.

- `fetch_news.py` — `../data/sources.json`의 RSS에서 기사 목록(제목·링크·설명 앞부분)을 모아 `../data/articles.json`으로 저장. 실행: 저장소 맨 위 폴더에서 `python scripts/fetch_news.py`. GitHub Actions가 하루 2번(한국 07:00·18:00) 자동으로 돌린다.
- `check_feed.py` — `feed.json` 검사
- `summarize.py` — 각 기사에 AI 요약 추가 (예정, 단계 C)
