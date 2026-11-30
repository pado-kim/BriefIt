# Brief It

관심 분야(국제금융·한국부동산·로봇·AI·인문교양)의 뉴스를 카드로 발견하고, AI 요약으로 빠르게 이해하는 개인화 뉴스 앱입니다.
AI와 함께 만들며 AI와 일하는 방법을 배우는 학습 프로젝트이기도 합니다.

- 사이트 주소(GitHub Pages): https://blueprinters.github.io/BriefIt/
  (저장소를 GitHub 계정 `blueprinters`에 `BriefIt`이라는 이름으로 올렸을 때의 주소예요. 다르면 Settings → Pages에 나온 주소로 바꿔 주세요.)
- 폰에서 열고 브라우저 메뉴의 **홈 화면에 추가**를 누르면 앱처럼 쓸 수 있어요.

## 할 수 있는 일

- **온보딩**: 관심 분야(3개 이상) → 세부 토픽 → 분야별 이해도 → 알고 싶은 이유를 고르면 이 기기에 저장돼요.
- **내 피드**: 고른 분야의 이슈 카드와 "새로 들어온 기사"를 최신순으로 보여 줘요. 분야 칩으로 거를 수 있어요.
- **이슈 상세**: 핵심 요약(첫 문단 + 이렇게 된 이유 / 달라지는 점 / 지켜볼 일), 맥락(배경·사건 흐름), 알아둘 개념, 내게 맞춘 포인트, 출처 목록.
- **기사 AI 요약**: 자동으로 모은 기사를 AI가 같은 모양으로 요약해요. 영문 기사는 한국어 제목과 요약으로 보여 줘요. 요약 아래에는 항상 원문 링크가 있어요.
- **팔로우 / 탐색**: 관심 이슈를 모아 보고, 분야별로 둘러봐요.
- **마이페이지**: 내 관심사를 확인하고 고쳐요.

## 동작 구조

```
RSS 5곳 ──▶ ① 수집 ──▶ ② AI 요약 ──▶ ③ 배포 ──▶ 폰·PC 브라우저
           fetch_news.py  summarize.py   GitHub Pages
           (하루 2번 자동: 한국 시각 07:00, 18:00 — GitHub Actions)
```

1. **수집** `scripts/fetch_news.py`: `data/sources.json`에 적은 RSS(뉴스 사이트가 새 글 목록을 공개하는 주소)에서 제목·링크·소개글 앞부분만 모아 `data/articles.json`에 저장해요. 본문은 저장하지 않아요.
2. **AI 요약** `scripts/summarize.py`: 아직 요약이 없는 새 기사만(한 번에 최대 30개) 원문 페이지를 읽어 Claude(Haiku)에게 요약을 부탁해요. 결과(한국어 제목 + 요약)만 저장하고 본문은 버려요. 요약 규칙은 `docs/summary-rules.md`에 있어요.
   - 원문에 없는 원인은 쓰지 않고 "원인은 아직 발표되지 않았어요"라고 써요.
   - 본문을 못 읽으면 소개글로 "짧은 요약"을 만들어요.
   - 매번 요약 3개를 무작위로 골라 `docs/review/날짜.md`에 검수 목록을 만들어요(마이페이지 맨 아래 "오늘의 검수 목록").
3. **배포** `.github/workflows/fetch-news.yml`: 바뀐 파일을 커밋하고 사이트를 GitHub Pages에 다시 올려요.

## 폴더 구조

| 위치 | 역할 |
|---|---|
| `index.html` · `follow.html` · `explore.html` | 하단 탭 3개(피드·팔로우·탐색) |
| `issue.html` | 이슈 상세(`?id=`)와 기사 AI 요약(`?article=`) |
| `onboarding*.html` · `my.html` | 온보딩 4단계, 마이페이지 |
| `review.html` | 개발용 검수 목록 화면 |
| `data/` | 이슈(`feed.json`), 수집 기사(`articles.json`), 분야·토픽 목록 |
| `scripts/` | 수집·요약·검사 스크립트 |
| `js/` · `styles/` | 여러 화면이 같이 쓰는 코드와 모양(`styles/tokens.css`의 값만 사용) |
| `manifest.json` · `assets/icons/` | 홈 화면에 추가할 때 쓰는 앱 이름·아이콘 |

## 직접 실행해 보기

```
python -m http.server 8000      # 이 폴더에서 실행 후 http://localhost:8000 열기
python scripts/fetch_news.py     # 기사 수집
pip install anthropic trafilatura
python scripts/summarize.py      # AI 요약 (ANTHROPIC_API_KEY 환경변수가 있어야 동작, 없으면 건너뜀)
```

## 비밀 설정

- AI 요약 키는 GitHub 저장소의 **Settings → Secrets and variables → Actions**에 `ANTHROPIC_API_KEY`로만 넣어요. 코드나 커밋에는 절대 넣지 않아요.
- 내 PC에서 쓸 때는 `.env`에 두고(`.gitignore`로 Git에서 빠짐), `.env.example`이 견본이에요.

## 출처와 저작권

뉴스는 각 매체가 공개한 RSS로만 가져오고, 화면에는 매체 이름과 원문 링크를 항상 함께 보여 줘요. AI 요약은 틀릴 수 있어 원문 확인을 안내해요.
