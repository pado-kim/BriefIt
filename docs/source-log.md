# 출처 기록 (source log)

실제 이슈 5개를 손으로 만들면서 살펴본 후보 출처 전체입니다. 쓰지 않은 출처도 뺀 이유와 함께 남겼습니다.
나중에 자동 수집(B)·AI 요약(C)에서 "어떤 출처를 믿고, 무엇을 같은 출처로 볼지" 정하는 정답지로 씁니다.

- 조사한 날: 2026-11-11 / 방법: 웹 검색 → 링크를 하나씩 직접 열어 내용 확인
- "피드" 열: feed.json의 sources에 넣었는지
- "1차 출처" 열: 정부 브리핑·보도자료·공식 성명·회사 공식 발표처럼 사건 당사자가 직접 낸 자료인지. A2-10부터 요약의 "왜" 칸은 1차 출처를 먼저 읽고 쓴다.
- 발행일이 날짜만 보이고 시각이 없던 출처는 feed.json에 00:00(현지 시각)으로 넣었습니다. 메모 열에 "시각 확인 못 함"으로 표시했습니다.
- 한민족센터(koreancenter.or.kr)는 연합뉴스 계열 사이트라서 여기 실린 기사는 "연합뉴스"로 셌습니다.

## 1. finance-20261101-exports (10월 수출입동향)

1차 출처: 산업통상부 카드뉴스(원인 설명 없음). 보도자료 원문은 찾지 못했고, 열어 본 첨부파일은 2025년 ICT 수출 자료였다. "왜" 칸의 원인(빅테크 AI 설비투자 → 반도체 단가·물량)은 지디넷코리아가 "산업부 분석"으로 밝힌 내용을 썼다.

| 출처명 | URL | 발행일 | 종류 | 1차 출처 | 재전송·같은 계열 | 독립으로 셌나 | 피드 | RSS | 찾은 방법(검색어) | 메모 |
|---|---|---|---|---|---|---|---|---|---|---|
| 산업통상부 | https://www.motir.go.kr/kor/article/ATCL4fcf3d8c6/841/view | 2026-11-02 등록 | 정부·공공 | **예** | 아니오 (1차 출처) | 예 | 예 | 확인 못 함 | 10월 수출입동향 산업통상부 2026 수출 1조 달러 | 카드뉴스. 시각 확인 못 함. 미국·중국·선박 수치는 이미지 글자로 확인 못 함. 공공누리 표시(유형 확인 못 함) |
| 연합뉴스 (한민족센터 게재) | https://www.koreancenter.or.kr/news/articleView.html?idxno=1432880 | 2026-11-01 10:35 | 통신사 | 아니오 | 연합뉴스 계열 사이트 게재 | 예 | 예 | 확인 못 함 | 10월 수출 1152억 달러 반도체 259% 무역수지 425억 달러 | 무단 전재·재배포 금지 |
| 뉴시스 | https://newsis.com/view/NISX20261101_0003849625 | 2026-11-01 10:57 | 통신사 | 아니오 | 아니오 | 예 | 예 | https://newsis.com/RSS/ | 같은 검색어 | 무단 전재 금지 |
| 지디넷코리아 | https://zdnet.co.kr/view?no=20261101235028 | 2026-11-01 23:50 | 언론 | 아니오 | 아니오 | 예 | 예 | https://feeds.feedburner.com/zdkorea (SNS 아이콘 링크) | 같은 검색어 | 가장 자세한 품목별 수치 |
| 메트로신문 | https://www.metroseoul.co.kr/article/20261101500171 | 2026-11-01 13:35 | 언론 | 아니오 | 아니오 (사진만 뉴시스) | 예 | 예 | http://www.metroseoul.co.kr/news/rss/ | 첫 검색어 | 중남미 -37% 등 지역 수치는 여기서만 확인 |
| 아이뉴스24 | https://inews24.com/view/2021178 | 2026-11-01 09:38 | 언론 | 아니오 | 아니오 (사진만 연합뉴스) | 예 | 아니오 | 확인 못 함 | 두 번째 검색어 | 독립 출처지만 5곳이면 충분해 피드에서 뺌. "700억 남음" 문구 없음 |
| 파이낸셜뉴스 | https://www.fnnews.com/news/202611011155501676 | 2026-11-01 11:55 | 언론 | 아니오 | **뉴시스 기사 재게재** | 아니오 | 아니오 | 확인 못 함 | 두 번째 검색어 | 반도체 비중 49% 수치 확인용으로만 씀. 상단에 자동 요약 박스(NAVER MEDIA API) 있음 |
| 대한민국 정책브리핑 | https://www.korea.kr/news/policyNewsView.do?newsId=148974754 | 확인 못 함 | 정부·공공 | 예 (열지 못함) | — | 아니오 | 아니오 | 확인 못 함 | 첫 검색어 | **열지 못함**(접속 거부 오류) |
| KDI 경제정보센터 | https://eiec.kdi.re.kr/policy/materialView.do?num=288880 | 확인 못 함 | 정부·공공 | 아니오 (보도자료 재게재) | 보도자료 모음(재게재) | 아니오 | 아니오 | 확인 못 함 | 첫 검색어 | 열어 보지 않음. 보도자료를 다시 싣는 곳이라 독립 출처가 아님 |
| 세계일보·뉴시스(2025년 기사) | https://www.segye.com/newsView/20251102509261 등 | 2025-11 | 언론 | 아니오 | — | 아니오 | 아니오 | — | 첫 검색어 | **1년 전(2025년 10월) 기사**라 뺌 |
| 산업통상부 첨부파일 | https://www.motir.go.kr/attach/down/095a2dda9c864e1d90d751f7668a1117/1c18c96450aac8f06d3145c7fdf5cfe1 | 2025-11-13 | 정부·공공 | 아니오 (다른 자료) | — | 아니오 | 아니오 | — | 산업통상부 10월 수출입동향 보도자료 반도체 수출 증가 원인 | A2-10에서 엶. **2025년 10월 ICT 수출 자료**라 이번 이슈와 무관 |

## 2. finance-20261103-cpi (10월 소비자물가 2.8%)

1차 출처: 국가데이터처 브리핑 속기록(정책브리핑). "왜" 칸의 원인(출고가 인상 순차 반영·추석 할인 종료·작황 호조)은 이 속기록의 심의관 설명이다. 석유류 원인(국제유가)은 속기록에 없어 재정경제부 과장 발언(메트로신문)을 썼다.

| 출처명 | URL | 발행일 | 종류 | 1차 출처 | 재전송·같은 계열 | 독립으로 셌나 | 피드 | RSS | 찾은 방법(검색어) | 메모 |
|---|---|---|---|---|---|---|---|---|---|---|
| 대한민국 정책브리핑 (국가데이터처 브리핑) | https://www.korea.kr/briefing/policyBriefingView.do?newsId=156787698 | 2026-11-03 | 정부·공공 | **예** (국가데이터처 브리핑 원문) | 아니오 (1차 출처) | 예 | 예 | 없음 (정책브리핑 RSS 서비스 중단 공지 있음) | 2026년 10월 소비자물가 2.8% 국가데이터처 석유류 가공식품 | 발표 속기록. 시각 확인 못 함. 공공누리 제1유형(텍스트, 출처 표시) |
| SBS Biz | https://biz.sbs.co.kr/amp/article/20000343810 | 2026-11-03 08:25 | 언론 | 아니오 | 아니오 | 예 | 예 | 확인 못 함 | 같은 검색어 | 부제 자리에 편집용 안내문이 남아 있음 |
| 연합뉴스 (한민족센터 게재) | https://www.koreancenter.or.kr/news/articleView.html?idxno=1433759 | 2026-11-03 10:22 | 통신사 | 아니오 | 연합뉴스 계열 사이트 게재 | 예 | 예 | 확인 못 함 | 같은 검색어 | 최고가격제 효과(0.8%p)·한국은행 전망·연간 전망 2.6% 확인 |
| YTN | https://www.ytn.co.kr/_ln/0102_202611031024205421 | 2026-11-03 10:24 | 언론 | 아니오 | 아니오 | 예 | 예 | 확인 못 함 | 두 번째 검색어(최고가격제 0.8%포인트) | **"AI 데이터 활용 금지"** 명시 → 자동 요약 때 이용 조건 주의. 김장 대책 640억 원 |
| 메트로신문 | https://www.metroseoul.co.kr/article/20261103500403 | 2026-11-03 16:02 | 언론 | 아니오 | 아니오 (사진만 뉴시스) | 예 | 예 | http://www.metroseoul.co.kr/news/rss/ | 두 번째 검색어 | 재정경제부 과장 발언(연간 전망 불확실) |
| 아이뉴스24 | https://www.inews24.com/view/2021841 | 2026-11-03 09:16 | 언론 | 아니오 | 아니오 | 예 | 아니오 | 확인 못 함 | 두 번째 검색어 | **제목 "2년 10개월 만에 최고치"는 8월(3.1%)을 빼야 맞는 표현** → 제목을 그대로 쓰면 오해 소지. 근원물가 설명에만 씀 |
| 뉴스토마토 | https://newstomato.com/ReadNews.aspx?no=1319021 | 2026-11-03 09:30 | 언론 | 아니오 | 아니오 | 예 | 아니오 | 푸터에 RSS 있으나 주소 확인 못 함 | 첫 검색어 | 5곳으로 충분해 뺌 |
| 더나은미래 | https://futurechosun.com/?p=165334 | 2026-11-03 11:30 | 언론 | 아니오 | 조선일보 계열 매체 (사진만 뉴시스) | 예 | 아니오 | https://futurechosun.com/feed/ | 첫 검색어 | 5곳으로 충분해 뺌 |
| 뉴스토마토 "석유 최고가격제 딜레마" | https://newstomato.com/ReadNews.aspx?no=1319121 | 확인 못 함 | 언론 | 아니오 | — | 아니오 | 아니오 | — | 첫 검색어 | 열어 보지 않음 |
| stockhub.kr | https://stockhub.kr/en/news/news_14cf5b122433 | 확인 못 함 | 블로그 | 아니오 | 출처 불명 모음 사이트 | 아니오 | 아니오 | — | 첫 검색어 | 출처 불명이라 열지 않고 뺌 |
| SBS Biz (금통위 일정) | https://biz.sbs.co.kr/amp/article/20000343023 | 2026-10-29 14:56 | 언론 | 아니오 | 아니오 | 예 | 아니오 | — | 한국은행 금융통화위원회 11월 26일 2026 | A2-10 "다음" 칸 근거. "11월 26일 올해 마지막 금통위"만 확인(금리 결정 회의라는 표현은 없음) |

## 3. finance-20261028-fomc (미 연준 기준금리 동결)

1차 출처: 연준 공식 성명. 반대한 2명의 이유는 성명에 없고, 연준 보도자료 목록(11/9 기준)에도 반대 의견서가 없어 "아직 발표되지 않았어요"로 썼다.

| 출처명 | URL | 발행일 | 종류 | 1차 출처 | 재전송·같은 계열 | 독립으로 셌나 | 피드 | RSS | 찾은 방법(검색어) | 메모 |
|---|---|---|---|---|---|---|---|---|---|---|
| 미국 연방준비제도 | https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm | 2026-10-28 14:00 EDT | 정부·공공 | **예** (공식 성명) | 아니오 (1차 출처) | 예 | 예 | https://www.federalreserve.gov/feeds/feeds.htm | 연준 공식 보도자료 주소 형식을 넣어 직접 열어 봄 | 성명에는 의장 발언·회의 일정 개편 내용이 없음 |
| Fortune | https://fortune.com/2026/10/28/fed-rates-steady-kevin-warsh-president-governor-laura-ullrich/ | 2026-10-28 15:24 ET | 언론 | 아니오 | 아니오 | 예 | 예 | 확인 못 함 | Fed holds rates 3.75% 4% October 28 2026 Cook Hammack dissent hike | "1992년 이후 첫 동반 반대", 12월 인상 확률 78%는 여기서 확인 |
| SBS Biz | https://biz.sbs.co.kr/amp/article/20000342825 | 2026-10-29 04:17 | 언론 | 아니오 | 아니오 (사진만 연합뉴스) | 예 | 예 | 확인 못 함 | 연준 10월 28일 기준금리 동결 3.75~4% 반대 2명 | 시간대 표시 없음 → 한국 매체라 한국 시각으로 넣음. 한미 금리차 1.00%p는 여기서만 확인 |
| 지디넷코리아 | https://zdnet.co.kr/view?no=20261029045440 | 2026-10-29 05:18 | 언론 | 아니오 | 아니오 | 예 | 예 | https://feeds.feedburner.com/zdkorea | 같은 검색어 | "금융 여건이 조여져 동결"은 기자 해석(성명에 없음). "42주 이동평균" 문장이 이상해 쓰지 않음 |
| 로이터 (News Tribune 게재) | https://www.newstribune.com/news/2026/oct/29/fed-leaves-rates-unchanged-as-it-awaits/ | 2026-10-29 (시각 확인 못 함) | 통신사 | 아니오 | 지역 신문이 로이터 기사를 재게재 | 예(로이터로) | 아니오 | 확인 못 함 | 영문 검색어 | 게재 시각이 없어 피드에서 뺌. 하단에 AP 저작권 문구도 있어 출처 표기가 섞여 있음 |
| 미주중앙일보 | https://www.koreadaily.com/article/20261028212148800 | 2026-10-28 21:21 업데이트 | 언론 | 아니오 | 아니오 | 예 | 아니오 | 확인 못 함 | 한국어 검색어 | 첫 발행 시각·시간대 확인 못 함 → 피드에서 뺌. 회의 일정 개편 내용 확인 |
| investingLive | https://investinglive.com/central-banks/recap-fed-holds-at-3-75-4-in-10-2-vote-as-cook-dissents-for-a-hike-december-move-in-focus/ | 2026-10-28 22:02 GMT | 언론 | 아니오 | 핵심 사실을 WSJ에서 인용한 정리 기사 | 아니오 | 아니오 | https://investinglive.com/rss/ | 영문 검색어 | 2차 정리라 독립으로 세지 않음. 해맥 4월·7월 반대는 여기서만 확인("일부 매체"로 표시) |
| StockAnalysis | https://stockanalysis.com/news/fed-holds-rates-steady-oct-2026/ | 2026-10-28 22:33 ET | 언론 | 아니오 | 아니오 | 예 | 아니오 | 확인 못 함 | 영문 검색어 | 시장 정보 사이트. 국채 10년 5.03% 등. 4곳으로 충분해 뺌 |
| 2025년 10월 FOMC 기사들 | https://www.newsis.com/view/NISX20251030_0003382499 등 | 2025-10 | 언론 | 아니오 | — | 아니오 | 아니오 | — | 한국어 검색어 | **1년 전(2025년, 금리 인하) 회의** 기사라 뺌 |

## 4. robot-ai-20261104-roboworld (2026 로보월드)

1차 출처: 산업통상부 개막일 기사·보도자료(첨부 PDF는 한글이 깨져 숫자만 읽힘). 정부·협회가 밝힌 "이유"는 배경 설명(AI와 결합한 로봇산업 변화)과 실장 축사뿐이라, 규모가 커진 이유는 "설명이 나오지 않았어요"로 썼다.

| 출처명 | URL | 발행일 | 종류 | 1차 출처 | 재전송·같은 계열 | 독립으로 셌나 | 피드 | RSS | 찾은 방법(검색어) | 메모 |
|---|---|---|---|---|---|---|---|---|---|---|
| 산업통상부 | https://www.motir.go.kr/kor/article/ATCL8764a1224/155119255/view | 2026-11-04 | 정부·공공 (주최 측) | **예** | 아니오 (1차 출처) | 예 | 예 | 확인 못 함 | 2026 로보월드 킨텍스 개막 역대 최대 휴머노이드 | 주최 측 발표라 "역대 최대"는 주최 측 주장으로 표시. 시각 확인 못 함 |
| 연합뉴스 (한민족센터 게재) | https://www.koreancenter.or.kr/news/articleView.html?idxno=1434568 | 2026-11-04 13:40 | 통신사 | 아니오 | 연합뉴스 계열 사이트 게재 | 예 | 예 | 확인 못 함 | 같은 검색어 | 현대차 모베드 기사(회사 발표 중심) |
| 산업일보 | https://kidd.co.kr/news/248002 | 2026-11-04 13:41 | 언론 (산업 전문지) | 아니오 | 아니오 | 예 | 예 | 확인 못 함 | 같은 검색어 | 관람객 5만 명 예상·컨퍼런스 정보는 여기서만 확인 |
| 아이뉴스24 | https://www.inews24.com/view/2022714 | 2026-11-05 07:00 | 언론 | 아니오 | 아니오 | 예 | 예 | 확인 못 함 | 같은 검색어 | 유일한 현장 취재 기사. 기업별 시연 내용 |
| 헤럴드경제 영문판 | https://biz.heraldcorp.com/article/10924982 | 2026-11-04 09:28 | 언론 | 아니오 | 정부 발표와 내용이 거의 같음 | 아니오 | 아니오 | 확인 못 함 | 402개 기업 1198개 부스 산업통상부 | **"AI 번역 서비스 도움" 표기** + 보도자료 옮김에 가까워 뺌 |
| 헬로티 | https://hellot.net/news/article.html?no=113555 | 2026-07-03 등록 | 언론 | 아니오 | — | 아니오 | 아니오 | 확인 못 함 | 첫 검색어 | **다른 행사(부산로봇엑스포)** 기사라 뺌 |
| 경북매일 | https://kbmaeil.com/article/20261022500427 | 2026-10-22 | 언론 | 아니오 | — | 아니오 | 아니오 | 확인 못 함 | 첫 검색어 | **다른 행사(대구 ROBEX 2026)** 기사라 뺌 |
| 산업통상부 첨부파일 | https://www.motir.go.kr/attach/down/095a2dda9c864e1d90d751f7668a1117/199b5796298c13a9c9c7011389030913/9a9db098b587ee18b321c826f3707a49 | 확인 못 함 | 정부·공공 | 예 (보도자료, 한글 깨짐) | — | 아니오 | 아니오 | — | 두 번째 검색어 | A2-10에서 엶. 2026-11-04 06:00 보도자료로 보이나 한글이 깨져 숫자만 읽힘(402·1,198, 연도별 271→347→365개사). 글자 내용은 쓰지 않음 |
| 아이뉴스24 (개막 22일 전) | https://inews24.com/view/2014979 | 확인 못 함 | 언론 | 아니오 | — | 아니오 | 아니오 | — | 첫 검색어 | 열어 보지 않음. 개막 전 예상치(390개사)라 최종치와 다름 |

## 5. robot-ai-20261105-gpt6-cyber (OpenAI GPT-6 Cyber)

1차 출처: OpenAI 공식 발표(열지 못함, 403). "왜" 칸은 OpenAI 연구원 발언을 전한 CyberScoop과, 위험 등급을 설명한 The Register를 근거로 썼다.

**이 이슈는 피드에 넣은 3곳 모두 OpenAI 발표를 옮긴 기사입니다.** 외부 전문가 검증이나 독립 테스트는 세 기사 어디에도 없습니다. 그나마 독립적인 내용은 The Register(OpenAI가 범위 이탈 0.07% 사례 설명을 거부함)와 CyberScoop(Daybreak Blue 데이터 정책에 대한 이용자 반발) 정도입니다. 1차 출처인 OpenAI 공식 페이지는 열지 못했습니다(접근 거부 403).

| 출처명 | URL | 발행일 | 종류 | 1차 출처 | 재전송·같은 계열 | 독립으로 셌나 | 피드 | RSS | 찾은 방법(검색어) | 메모 |
|---|---|---|---|---|---|---|---|---|---|---|
| OpenAI (공식 발표) | https://openai.com/index/introducing-gpt-6-cyber/ | 확인 못 함 | 회사 발표 | 예 (열지 못함) | 1차 출처 | 아니오 | 아니오 | 확인 못 함 | OpenAI GPT-6 Cyber launch security model | **열지 못함(403)**. 수치는 모두 아래 기사를 거쳐 확인 |
| The Register | https://www.theregister.com/a/5307855 | 2026-11-05 17:00 UTC | 언론 | 아니오 | 아니오 | 예 | 예 | 확인 못 함 | 같은 검색어 | 회사 발표 중심. 0.07%·GPT-6.1 Astra 보류는 여기서만 확인 |
| CyberScoop | https://cyberscoop.com/?p=91464 | 2026-11-05 | 언론 | 아니오 | 아니오 | 예 | 예 | 확인 못 함 | 같은 검색어 | 시각 확인 못 함. OpenAI 브리핑 인용 중심. 벤치마크 숫자는 없음 |
| eSecurity Planet | https://www.esecurityplanet.com/news/news-openai-gpt-6-cyber-security-benchmarks/ | 2026-11-06 | 언론 | 아니오 | 아니오 (TechnologyAdvice 소속) | 예 | 예 | 확인 못 함 | 같은 검색어 | 시각 확인 못 함. Astra 42.4% 등 일부 수치는 여기서만 나옴 |
| Let's Data Science | https://letsdatascience.com/news/openai-releases-gpt-6-cyber-with-better-scope-adherence-f89a9831 | 2026-11-05 | 블로그 | 아니오 | OpenAI·The Register를 모아 정리 | 아니오 | 아니오 | 확인 못 함 | 같은 검색어 | **요약 모음 사이트**(자동 점수 표시, 'LDS Team'). 규칙상 제외 |
| The New Stack | https://thenewstack.io/openai-gpt6-cyber-exploits/ | 확인 못 함 | 언론 | 아니오 | — | 아니오 | 아니오 | — | 같은 검색어 | **열지 못함(403)** |
| Cyber Magazine | https://cybermagazine.com/news/gpt-6-cyber-openais-frontier-of-aligned-security-agents | 확인 못 함 | 언론 | 아니오 | — | 아니오 | 아니오 | — | 같은 검색어 | **열지 못함(403)** |
| WebProNews | https://www.webpronews.com/openai-releases-gpt-6-cyber/ | 확인 못 함 | 블로그 | 아니오 | — | 아니오 | 아니오 | — | 같은 검색어 | **열지 못함(403)** |
| remio.ai, potato-ai.xyz, parameter.io | (검색 결과) | — | 블로그 | 아니오 | — | 아니오 | 아니오 | — | 한국어·영문 검색어 | AI 요약·출처 불명 사이트라 열지 않고 뺌. parameter.io는 출시 연도를 2025년으로 잘못 적음 |
| Fortune (9월 사전 보도) | https://www.fortune.com/2026/09/24/openai-launching-gpt-6-cyber-model-and-security-product-devday/ | 2026-09-24 | 언론 | 아니오 | — | 아니오 | 아니오 | — | 영문 검색어 | 열어 보지 않음. 출시 전 보도(예상 일정이 실제와 다름) |
| Implicator.ai | https://www.implicator.ai/openai-gpt-6-cyber-stays-in-scope/ | 2026-11-05 13:16 PST | 언론 | 아니오 | 아니오 | 확인 못 함 | 아니오 | — | OpenAI GPT-6 Cyber why released Daybreak Red | A2-10에서 엶. **"AI-generated summary, reviewed by an editor" 표시**가 있어 쓰지 않음. 외부 평가(Irregular)·외부 전문가 발언이 있는 유일한 기사라 나중에 다시 판단 |

## 이번에 알게 된 출처 판별 기준

1. **같은 기사 찾기**: 본문 첫머리의 "(서울=연합뉴스)", "[세종=뉴시스]" 표기와 하단 저작권 문구를 보면 재게재를 가려낼 수 있다(예: 파이낸셜뉴스 = 뉴시스, 한민족센터 = 연합뉴스). 사진만 통신사 것인 기사는 독립 기사로 센다.
2. **날짜부터 확인**: 매달 나오는 통계(수출·물가·FOMC)는 검색하면 1년 전 같은 달 기사가 섞여 나온다. 발행 연도부터 본다.
3. **행사 이름이 같아도 다른 행사일 수 있다**: "로봇 전시" 검색에 부산·대구 행사 기사가 섞였다. 장소·날짜가 맞는지 본문에서 확인한다.
4. **회사 발표만 옮긴 기사는 매체가 여러 곳이어도 근거는 하나다**: 성능 수치는 "회사 자체 발표"로 표시하고, 외부 검증이 있는지 따로 적는다.
5. **제목보다 본문을 믿는다**: "○년 만에 최고" 같은 제목은 조건이 빠져 있을 수 있다. 시각·시간대가 없는 기사, 요약 모음·AI 번역 표기가 있는 페이지는 뒤로 미룬다. 이용 조건(예: YTN "AI 데이터 활용 금지")도 함께 기록한다.

## 자동 수집 소스 거르기 (2026-11-30)

경제·금융 칸에 연예인 빌딩·철도노조·개인정보 유출 같은 기사가 섞여 아래처럼 바꿨다. 규칙은 `data/sources.json`의 `includeKeywords`(제목에 하나라도 있어야 함)·`excludeKeywords`(있으면 뺌)에 있다.

| 소스 | 바꾼 것 | 이유 |
|---|---|---|
| 뉴시스 | `economy.xml`(경제) → `bank.xml`(금융) + 금융 낱말 포함·사건 낱말 제외 | 경제 피드에 연예·사건 기사가 섞였고, 금융 섹션에도 바이오·기업 공시가 섞임 |
| 메트로신문 | 전체 피드 그대로 + 금융 낱말 포함·사건 낱말 제외 | 분야별 RSS가 없다. "경기"는 "경기도" 기사까지 잡아 "경기 침체" 등으로 좁힘 |
| 지디넷코리아 | 전체 피드 그대로 + AI·로봇 낱말 포함 | 개인정보 유출·통신·게임 기사가 AI 칸에 섞였다 |
| 모든 소스 | `[속보]`·`[인사]`·`[부고]`·`[포토]` 등으로 시작하는 제목 제외, 설명 앞 "[세종=뉴시스]○○○ 기자 =" 머리말 삭제 | 속보는 설명이 머리말뿐이고 곧 정식 기사가 따로 올라온다 |

제목만 보고 거르므로 놓치는 기사·잘못 빠지는 기사가 있다. 이상한 기사가 보이면 낱말 목록을 고친다.

## 4개 분야 자동 수집 소스 추가 (2026-12-01)

부동산·산업·과학·인문 칸이 비어 있어 공개 RSS를 찾았다. 기준: ① 사이트가 공개한 RSS 주소, ② 이 PC에서 실제로 받아 최근 7일 기사가 있는지, ③ 제목을 훑어 분야가 맞는지. 확인은 `scripts/fetch_news.py`의 읽기 함수를 그대로 써서 했다(실제 수집과 같은 방식).

| 분야 | 고른 소스 | RSS | 확인 결과 (받은 수 / 최근 7일) | 고른 이유와 거르기 |
|---|---|---|---|---|
| 부동산 | 한국경제 부동산 | https://www.hankyung.com/feed/realestate | 50 / 50 | 부동산 섹션 전용 피드라 분야가 이미 맞다. 행사·사건·`[AD]`·업무협약("맞손") 제목만 뺀다 |
| 산업·기업 | 뉴시스 산업 | https://newsis.com/RSS/industry.xml | 100 / 20(거른 뒤) | 반도체·배터리·자동차·정유 기사가 많다. 관광·특산물 기사가 섞여 산업 낱말(반도체·배터리·바이오·에너지·실적 등)이 제목에 있는 기사만 |
| 과학·환경 | 경향신문 과학 | https://www.khan.co.kr/rss/rssdata/science_news.xml | 50 / 11(거른 뒤) | 우주·기후·연구 기사. 절반이 날씨 예보라 날씨 낱말(날씨·기온·영하 등)과 같은 기사의 `[영상]` 판을 뺀다 |
| 과학·환경 | 대덕넷 | https://www.hellodd.com/rss/allArticle.xml | 50 / 44 | 대덕연구단지 과학기술 전문 매체. 출연연·우주·딥테크 기사. 다른 매체 기사를 모은 `[조간브리핑]`은 뺀다 |
| 인문·교양 | 경향신문 문화 | https://www.khan.co.kr/rss/rssdata/culture_news.xml | 50 / 11(거른 뒤) | 문화 섹션에 연예 기사가 섞여 인문 낱말(신간·출간·역사·철학·문화유산·박물관·전시 등)이 있는 제목만, 결혼·컴백·드라마 등은 뺀다 |
| 인문·교양 | 뉴시스 문화 | https://newsis.com/RSS/culture.xml | 76 / 22(거른 뒤) | `[신간]` 소개·문화유산 기사가 많다. 관광·공연 기사가 섞여 경향 문화와 같은 낱말로 고른다 |

인문 낱말에서 "책"(→ 정책·대책)과 "사상"(→ 사상 최대)은 엉뚱한 기사를 잡아서 뺐다.

### 써 보고 뺀 후보

| 후보 | 주소 | 뺀 이유 |
|---|---|---|
| 매일경제 부동산 | https://www.mk.co.kr/rss/50300009/ | 받아지지만 기사 시각이 실제보다 9시간쯤 뒤(미래 시각)로 찍혀 최신순 정렬이 틀어진다 |
| 뉴시스 부동산·과학 | https://newsis.com/RSS/estate.xml, science.xml | XML 형식 오류로 읽지 못함 |
| 한국경제 산업 | https://www.hankyung.com/feed/industry | 404(없는 주소) |
| 한국경제 IT | https://www.hankyung.com/feed/it | 받아지지만 바이오 홍보·병원 봉사 기사가 섞여 산업은 뉴시스로 |
| 연합뉴스 경제·문화 | https://www.yna.co.kr/rss/economy.xml, culture.xml | 받아지지만 경제 전체·사건 기사가 섞인다. 다른 후보로 충분해 보류 |
| 한겨레 과학·문화 | https://www.hani.co.kr/rss/science/, /rss/culture/ | 기사에 발행 시각이 없어 7일 기준을 적용할 수 없다 |
| 동아사이언스, 사이언스타임즈 | https://www.dongascience.com/rss, https://www.sciencetimes.co.kr/feed/ | 404(공개 RSS 주소를 찾지 못함) |
| 그린포스트코리아 | https://www.greenpostkorea.co.kr/rss/allArticle.xml | 받아지지만 금융·유통·기부 기사가 대부분이라 과학·환경에 맞지 않음 |

### 분야별로 고르게 남기기
전체 100개를 "가장 최신 100개"로 자르면 하루 수십 개씩 올라오는 경제·AI가 자리를 다 차지해 과학·인문이 밀려난다. `fetch_news.py`가 이제 분야마다 최신 기사를 한 개씩 돌아가며 담고, 기사가 적은 분야가 바닥나면 남은 자리를 다른 분야가 채운다(소스별 20개 상한은 그대로).

## 2026-12-09 깊게 정리한 이슈 12개 (6개 분야 × 2)

원제목을 확인하지 못한 출처는 feed.json의 title에 '내용: …'으로 적었다.

### finance-20261206-market-stabilization-fund
- 이투데이: https://www.etoday.co.kr/news/view/2653110
- 경북도민일보: https://www.hidomin.com/news/articleView.html?idxno=731797
- 아시아경제: https://view.asiae.co.kr/article/2026120110291687453
- 진일보: https://www.jnilbo.com/news/articleView.html?idxno=90000089226
- 파이낸셜뉴스: https://www.fnnews.com/news/202612061624558262

### finance-20261207-us-stocks-23hour
- 데일리25: https://www.daily25news.com/news/articleView.html?idxno=9760
- 경향신문: https://www.khan.co.kr/article/202612072018015
- 서울신문: https://www.seoul.co.kr/news/economy/2026/12/08/20261208031002
- 와이드경제: https://www.widedaily.com/news/articleView.html?idxno=305953

### robot-ai-20261207-agent-context-standard
- The Register: https://www.theregister.com/ai-and-ml/2026/12/07/ai-giants-try-to-solve-problem-of-too-many-agent-standards-by-creating-yet-another-standards-group/5315144
- Neowin: https://www.neowin.net/news/openai-microsoft-and-nvidia-want-to-make-it-easier-for-users-to-switch-between-ai-agents/
- NewsMobile: https://www.newsmobile.in/trending-now/nvidia-openai-and-microsoft-join-forces-to-make-ai-agents-work-across-platforms/

### robot-ai-20261208-kt-nvidia-6g
- 헤럴드경제: https://biz.heraldcorp.com/article/10962366
- 지디넷코리아: https://zdnet.co.kr/view/?no=20261208103503
- 파이낸셜뉴스: https://www.fnnews.com/news/202612081813138400

### realestate-20261207-airport-plan
- 한국경제: https://www.hankyung.com/article/2026120748851
- 전자신문: https://www.etnews.com/20261207000432
- 서울신문: https://www.seoul.co.kr/news/economy/2026/12/07/20261207500274

### realestate-20261207-first-time-buyers
- 뉴스핌: https://www.newspim.com/news/view/20261207000344
- 한국경제: https://www.hankyung.com/article/2026120747931
- 센머니: https://www.senmoney.co.kr/news/articleView.html?idxno=39160

### science-env-20261207-roman-first-images
- NASA: https://science.nasa.gov/astrophysics/programs/cosmic-origins/community/romans-first-images-to-be-revealed/
- Space.com: https://www.space.com/astronomy/nasa-unveils-first-photos-nancy-grace-roman-space-telescope-stunning-images
- 경향신문: https://www.khan.co.kr/article/202612081519001/

### science-env-20261207-heat-flood-compound
- 주간한국: https://weekly.hankooki.com/news/articleView.html?idxno=7197558
- 경향신문: https://www.khan.co.kr/article/202612071146001/
- 서울경제: https://m.sedaily.com/article/20123547

### humanities-20261207-anne-carson-lecture
- 인천투데이: https://www.incheontoday.com/news/articleView.html?idxno=325800
- 뉴스1: https://www.news1.kr/life-culture/book/6379801
- 경향신문: https://www.khan.co.kr/article/202612081610001/

### humanities-20261207-novel-bestseller
- 더리포트: https://www.thereport.co.kr/news/articleView.html?idxno=93916
- 뉴스탭: https://www.newstap.co.kr/news/articleView.html?idxno=338713
- 경향신문: https://www.khan.co.kr/article/202612071122001/

### industry-20261208-czech-dukovany-briefing
- 아이뉴스24: https://m.inews24.com/v/2028802
- 데일리안: https://www.dailian.co.kr/news/view/1717703/
- 뉴시스: https://www.newsis.com/view/NISX20261208_0003899931

### industry-20261202-ev-production-tax-credit
- 머니투데이: https://www.mt.co.kr/economy/2026/12/01/2026113018540478049
- 뉴스1: https://www.news1.kr/politics/assembly/6374006
- 서울경제TV: https://www.sentv.co.kr/article/view/sentv202612030008
