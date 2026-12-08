"""fetch_news.py가 AI 요약("ai" 칸)이 있는 기사를 개수 제한 때문에 지우지 않는지 확인한다.

실행: 프로젝트 폴더에서  python -m unittest tests/test_fetch_news.py
- 진짜 인터넷에서 RSS를 받지 않는다. 가짜 RSS를 돌려주게 바꿔서, 언제 돌려도 같은 결과가 나오게 한다.
- 진짜 data/ 파일을 건드리지 않는다. 임시 폴더에 가짜 sources.json·articles.json을 만들어 쓴다.
"""
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import fetch_news  # noqa: E402


def rss(items):
    # 최소한의 RSS 2.0 문서. items: (제목, 링크, 발행 시각) 목록
    body = "".join(
        f"<item><title>{t}</title><link>{l}</link>"
        f"<pubDate>{d.strftime('%a, %d %b %Y %H:%M:%S +0900')}</pubDate><description>설명</description></item>"
        for t, l, d in items
    )
    return f"<?xml version='1.0'?><rss><channel>{body}</channel></rss>".encode("utf-8")


class KeepAiArticlesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        tmp = Path(self.tmp.name)
        self.sources_path = tmp / "sources.json"
        self.articles_path = tmp / "articles.json"
        self.now = datetime.now(fetch_news.KST)

    def tearDown(self):
        self.tmp.cleanup()

    def run_fetch(self, sources, old_articles, feeds):
        self.sources_path.write_text(json.dumps({"sources": sources}, ensure_ascii=False), encoding="utf-8")
        self.articles_path.write_text(json.dumps({"articles": old_articles}, ensure_ascii=False), encoding="utf-8")
        with mock.patch.object(fetch_news, "SOURCES_PATH", self.sources_path), \
             mock.patch.object(fetch_news, "ARTICLES_PATH", self.articles_path), \
             mock.patch.object(fetch_news, "fetch", lambda url: feeds[url]), \
             mock.patch.object(fetch_news, "log", lambda msg: None):
            fetch_news.main()
        return json.loads(self.articles_path.read_text(encoding="utf-8"))["articles"]

    def old_article(self, src, link, hours_ago, ai=True):
        a = {
            "id": fetch_news.article_id(link), "title": "옛 기사", "link": link,
            "source": src["name"], "sourceId": src["id"], "field": src["field"], "lang": "ko",
            "publishedAt": (self.now - timedelta(hours=hours_ago)).isoformat(timespec="seconds"),
            "summary": "", "imageUrl": None,
        }
        if ai:
            a["ai"] = {"title": "요약 제목", "brief": []}
        return a

    def test_ai_article_survives_per_source_limit(self):
        # 한 소스에 새 기사 30개 → 소스별 20개 제한. 가장 오래된(3일 전) AI 요약 기사는 21번째 이후라 원래는 밀려난다
        src = {"id": "s1", "name": "매체1", "field": "finance", "rssUrl": "u1"}
        feed = rss([(f"새 기사 {i}", f"https://ex.com/s1/{i}", self.now - timedelta(minutes=i)) for i in range(30)])
        ai_old = self.old_article(src, "https://ex.com/s1/ai", hours_ago=72)
        plain_old = self.old_article(src, "https://ex.com/s1/plain", hours_ago=72, ai=False)
        kept = self.run_fetch([src], [ai_old, plain_old], {"u1": feed})
        ids = {a["id"] for a in kept}
        self.assertIn(ai_old["id"], ids)          # AI 요약 기사는 남는다
        self.assertNotIn(plain_old["id"], ids)    # 요약 없는 옛 기사는 예전처럼 밀려난다
        self.assertEqual(len(kept), 21)           # 20개 + AI 요약 1개
        kept_ai = next(a for a in kept if a["id"] == ai_old["id"])
        self.assertEqual(kept_ai["ai"], ai_old["ai"])   # 요약 내용도 그대로

    def test_ai_article_survives_total_limit(self):
        # 6개 소스 × 20개 = 120개 → 전체 100개 제한. AI 요약 기사 2개(가장 오래됨)는 그래도 남는다
        sources, feeds, olds = [], {}, []
        for s in range(6):
            src = {"id": f"s{s}", "name": f"매체{s}", "field": f"f{s % 3}", "rssUrl": f"u{s}"}
            sources.append(src)
            feeds[src["rssUrl"]] = rss([(f"기사 {s}-{i}", f"https://ex.com/{s}/{i}", self.now - timedelta(minutes=i))
                                        for i in range(20)])
        olds.append(self.old_article(sources[0], "https://ex.com/ai/0", hours_ago=100))
        olds.append(self.old_article(sources[5], "https://ex.com/ai/5", hours_ago=120))
        kept = self.run_fetch(sources, olds, feeds)
        ids = {a["id"] for a in kept}
        for a in olds:
            self.assertIn(a["id"], ids)
        self.assertEqual(len(kept), 102)   # 100개 + AI 요약 2개 (조금 넘어도 된다)

    def test_ai_article_still_expires_after_7_days(self):
        # 7일 규칙은 그대로: 8일 지난 AI 요약 기사는 지운다
        src = {"id": "s1", "name": "매체1", "field": "finance", "rssUrl": "u1"}
        feed = rss([("새 기사", "https://ex.com/s1/new", self.now)])
        expired = self.old_article(src, "https://ex.com/s1/old-ai", hours_ago=24 * 8)
        kept = self.run_fetch([src], [expired], {"u1": feed})
        self.assertNotIn(expired["id"], {a["id"] for a in kept})


if __name__ == "__main__":
    unittest.main()
