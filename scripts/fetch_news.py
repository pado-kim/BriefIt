"""RSS에서 기사 목록(제목·링크·짧은 설명)을 모아 data/articles.json에 저장한다.

실행: python scripts/fetch_news.py   (저장소 맨 위 폴더에서)

- 파이썬 기본 기능만 쓴다. GitHub Actions에서 따로 설치할 것이 없어 실패할 곳이 줄어든다.
- 원문 본문은 저장하지 않는다. RSS 설명도 앞부분만 남긴다(일부 매체는 설명란에 본문을 통째로 넣기 때문).
- 소스 하나가 실패해도 나머지는 계속 모아 저장한다. 다만 끝날 때 오류(종료 코드 1)로 끝내서 Actions에 빨간색으로 보이게 한다.
- 모든 소스가 실패하면 기존 파일을 지키고 오류로 끝낸다.
- updatedAt은 "마지막으로 수집에 성공한 시각"이다. 새 기사가 없어도 수집이 돌았으면 바꾼다.
"""
import hashlib
import html
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES_PATH = ROOT / "data" / "sources.json"
ARTICLES_PATH = ROOT / "data" / "articles.json"

KST = timezone(timedelta(hours=9))
KEEP_DAYS = 7          # 최근 7일 기사만 남긴다
MAX_TOTAL = 50         # 전체 최대 개수. 보여 주기에 알맞게 줄였다 (AI 요약이 있는 기사는 이 제한에 밀리지 않아 조금 넘을 수 있다)
# 한 소스가 하루 80개씩 올리면 전체 목록을 혼자 다 채운다. 분야·매체가 고르게 보이도록 소스별 상한을 둔다
MAX_PER_SOURCE = 20
SUMMARY_LIMIT = 150    # 설명은 이 글자 수까지만. 본문 복제를 막는 선
TIMEOUT = 20           # 초. 응답 없는 서버 하나 때문에 전체가 멈추지 않게
# 사람 이름·연락처를 넣지 않은 일반 이름. 일부 서버는 User-Agent가 비어 있으면 거절한다
USER_AGENT = "Mozilla/5.0 (compatible; BriefIt-RSS/1.0)"

ATOM = "{http://www.w3.org/2005/Atom}"
MEDIA = "{http://search.yahoo.com/mrss/}"
CONTENT = "{http://purl.org/rss/1.0/modules/content/}"

# GitHub Actions 화면은 UTF-8이고, Windows 콘솔은 cp949라 일부 글자에서 멈출 수 있어 바꿀 수 없는 글자는 ?로 찍는다
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def log(msg):
    print(msg, flush=True)


def warn(msg):
    # "::warning::"으로 시작하면 GitHub Actions 결과 화면에 노란 경고로 따로 보인다
    print(f"::warning::{msg}", flush=True)


def normalize_link(link):
    # 같은 기사가 주소 끝 #이나 공백 차이로 두 번 들어오지 않게 다듬는다
    link = (link or "").strip()
    return link.split("#", 1)[0]


def article_id(link):
    # 링크가 같으면 언제 모아도 같은 id가 나온다 → 중복 판단과 화면 키로 쓴다
    return hashlib.sha1(link.encode("utf-8")).hexdigest()[:12]


def clean_text(raw):
    # HTML 태그를 지우고 &amp; 같은 표기를 글자로 되돌린 뒤 공백을 한 칸으로
    text = re.sub(r"<[^>]+>", " ", raw or "")
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


# 기사 맨 앞의 "[세종=뉴시스]홍길동 기자 =" 같은 머리말. 내용이 아니라 지운다.
# 속보는 설명란에 이 머리말만 있어서, 지우고 나면 빈 설명이 된다(화면·요약에 쓰지 않음)
DATELINE = re.compile(r"^\s*\[[^\]]{1,30}\]\s*(?:[^=\s]{1,10}(?:\s[^=\s]{1,10}){0,3}\s*기자\s*=\s*)?")

# 제목이 이렇게 시작하는 글은 분야와 상관없이 뺀다.
# 속보는 곧 같은 내용의 정식 기사가 따로 올라오고, 인사·부고·사진은 요약할 내용이 없다
SKIP_TITLE_PREFIXES = ("[속보]", "[인사]", "[부고]", "[포토]", "[사진]", "[게시판]", "[표]")


def strip_dateline(text):
    return DATELINE.sub("", text or "", count=1).strip()


def fits_source(title, src):
    """제목만 보고 이 소스의 분야에 맞는 기사인지 고른다(sources.json의 includeKeywords·excludeKeywords).
    전체 피드만 있는 매체에서 다른 분야 기사가 섞이지 않게 하려는 것. 완벽하지 않아 놓치는 기사는 있다."""
    if title.startswith(SKIP_TITLE_PREFIXES):
        return False
    include = src.get("includeKeywords") or []
    exclude = src.get("excludeKeywords") or []
    if include and not any(k in title for k in include):
        return False
    return not any(k in title for k in exclude)


def short_summary(raw):
    text = strip_dateline(clean_text(raw))
    if len(text) <= SUMMARY_LIMIT:
        return text
    return text[:SUMMARY_LIMIT].rstrip() + "…"


def first_img(raw):
    m = re.search(r"<img[^>]+src=[\"']([^\"']+)", raw or "")
    return m.group(1) if m else None


def parse_date(text):
    """RSS(Sun, 22 Nov 2026 19:00:18 +0900)와 Atom(2026-11-17T18:45:00Z) 두 모양을 모두 읽는다."""
    if not text:
        return None
    text = text.strip()
    try:
        d = parsedate_to_datetime(text)
    except (TypeError, ValueError):
        try:
            d = datetime.fromisoformat(text.replace("Z", "+00:00"))
        except ValueError:
            return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=timezone.utc)   # 시간대가 없으면 UTC로 본다
    return d.astimezone(KST)


def child_text(node, *tags):
    for tag in tags:
        found = node.find(tag)
        if found is not None and (found.text or "").strip():
            return found.text
    return ""


def image_of(node, *raw_texts):
    for tag in (MEDIA + "content", MEDIA + "thumbnail"):
        m = node.find(tag)
        if m is not None and m.get("url"):
            return m.get("url")
    enc = node.find("enclosure")
    if enc is not None and (enc.get("type") or "").startswith("image") and enc.get("url"):
        return enc.get("url")
    for raw in raw_texts:
        src = first_img(raw)
        if src:
            return src
    return None


def parse_feed(data):
    """RSS 2.0의 <item>과 Atom의 <entry>를 같은 모양(dict)으로 바꾼다."""
    root = ET.fromstring(data)
    entries = []
    for item in root.iter("item"):
        desc = child_text(item, "description")
        body = child_text(item, CONTENT + "encoded")
        entries.append({
            "title": clean_text(child_text(item, "title")),
            "link": child_text(item, "link"),
            "published": parse_date(child_text(item, "pubDate", "{http://purl.org/dc/elements/1.1/}date")),
            # content:encoded(본문)는 요약에 쓰지 않는다. 사진 주소를 찾을 때만 본다
            "summary": short_summary(desc),
            "imageUrl": image_of(item, desc, body),
            "categories": [clean_text(c.text).lower() for c in item.findall("category") if c.text],
        })
    for entry in root.iter(ATOM + "entry"):
        link = ""
        for l in entry.findall(ATOM + "link"):
            if l.get("rel", "alternate") == "alternate" and l.get("href"):
                link = l.get("href")
                break
        desc = child_text(entry, ATOM + "summary")
        entries.append({
            "title": clean_text(child_text(entry, ATOM + "title")),
            "link": link,
            "published": parse_date(child_text(entry, ATOM + "published", ATOM + "updated")),
            "summary": short_summary(desc),
            "imageUrl": image_of(entry, desc, child_text(entry, ATOM + "content")),
            "categories": [(c.get("term") or "").lower() for c in entry.findall(ATOM + "category")],
        })
    return entries


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return resp.read()


def load_json(path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def main():
    now = datetime.now(KST)
    cutoff = now - timedelta(days=KEEP_DAYS)
    sources = load_json(SOURCES_PATH, {}).get("sources", [])
    old = load_json(ARTICLES_PATH, {"updatedAt": None, "articles": []})

    # 지난번에 모은 기사도 7일 안이면 남긴다. RSS는 최근 몇십 개만 보여 주므로, 새로 못 받은 기사가 사라지지 않게.
    # 단, 지금 소스 목록에 없는 소스의 기사와 지금 거르기 규칙에 안 맞는 기사는 뺀다
    # (소스 주소나 키워드를 바꾸면 예전에 섞여 들어온 기사도 함께 정리되게)
    src_by_id = {src["id"]: src for src in sources}
    by_link = {}
    for a in old.get("articles", []):
        src = src_by_id.get(a.get("sourceId"))
        if not a.get("link") or not src or not fits_source(a.get("title", ""), src):
            continue
        a["summary"] = strip_dateline(a.get("summary", ""))
        by_link[normalize_link(a["link"])] = a

    ok_count = 0
    failed = []   # 실패한 소스 이름. 저장은 하되 마지막에 오류로 끝내려고 모은다
    for src in sources:
        name = src.get("name", src.get("id"))
        try:
            entries = parse_feed(fetch(src["rssUrl"]))
        except Exception as e:  # 네트워크·형식 오류 모두 이 소스만 건너뛴다
            warn(f"[실패] {name} ({src.get('rssUrl')}): {type(e).__name__}: {e}")
            failed.append(name)
            continue
        ok_count += 1
        # 분야 전용 피드가 없는 매체는 전체 피드에서 분류(category)로 골라 다른 분야 기사가 섞이지 않게 한다
        wanted = {c.lower() for c in src.get("categories", [])}
        if wanted:
            entries = [e for e in entries if wanted & set(e["categories"])]
        recent = 0
        for e in entries:
            link = normalize_link(e["link"])
            if not link.startswith(("http://", "https://")) or not e["title"]:
                continue
            if not fits_source(e["title"], src):
                continue
            published = e["published"]
            if published is None:
                # 날짜 없는 기사는 처음 본 시각으로 둔다(이미 있던 기사면 예전 값을 지킨다)
                published = now
            if published < cutoff:
                continue
            recent += 1
            if link in by_link:
                continue   # 링크가 같으면 같은 기사: 처음 저장한 것을 그대로 둔다
            by_link[link] = {
                "id": article_id(link),
                "title": e["title"],
                "link": link,
                "source": name,
                "sourceId": src["id"],
                "field": src["field"],
                "lang": src.get("lang", "ko"),
                "publishedAt": published.isoformat(timespec="seconds"),
                "summary": e["summary"],
                "imageUrl": e["imageUrl"],   # 저장만 한다. 화면에는 쓰지 않는다
            }
        log(f"[성공] {name}: 받은 기사 {len(entries)}개 중 최근 {KEEP_DAYS}일 {recent}개")

    if sources and ok_count == 0:
        print("::error::모든 소스가 실패해 articles.json을 바꾸지 않습니다.", flush=True)
        sys.exit(1)

    # 7일 지난 기사 빼기 → 소스별 최신 20개 → 분야별로 고르게 전체 MAX_TOTAL개
    def when(a):
        return datetime.fromisoformat(a["publishedAt"])

    fresh = sorted((a for a in by_link.values() if when(a) >= cutoff), key=when, reverse=True)
    per_source = {}
    by_field = {}   # 분야 id -> 그 분야 기사 목록(최신순)
    for a in fresh:
        n = per_source.get(a["sourceId"], 0)
        if n < MAX_PER_SOURCE:
            per_source[a["sourceId"]] = n + 1
            by_field.setdefault(a["field"], []).append(a)

    # 전체를 "가장 최신 순"으로 자르면 하루에 수십 개씩 올라오는 분야(경제·AI)가 다 차지하고,
    # 기사가 드문 분야(과학·인문)는 밀려나 화면에서 사라진다.
    # 그래서 분야마다 최신 기사를 한 개씩 돌아가며 담는다. 기사가 적은 분야가 바닥나면 남은 자리는 다른 분야가 채운다
    queues = [list(items) for items in by_field.values()]
    kept = []
    while len(kept) < MAX_TOTAL and any(queues):
        for q in queues:
            if q and len(kept) < MAX_TOTAL:
                kept.append(q.pop(0))
    # AI 요약("ai" 칸)이 붙은 기사는 돈(요약 비용)과 검수 시간을 들여 만든 것이고, issue.html?article= 주소로
    # 이미 화면에 연결돼 있다. 소스별 20개·전체 개수 제한에 밀려 지워지면 그 주소가 깨지고 요약도 날아가므로,
    # 7일이 지나기 전까지는 제한과 상관없이 남긴다. 그만큼 전체 개수가 제한을 조금 넘을 수 있다
    kept_ids = {a["id"] for a in kept}
    rescued = [a for a in fresh if a.get("ai") and a["id"] not in kept_ids]
    if rescued:
        log(f"AI 요약이 있어 제한과 상관없이 남긴 기사 {len(rescued)}개")
        kept.extend(rescued)
    kept.sort(key=when, reverse=True)   # 파일 안 순서는 예전처럼 최신순

    # 예전에는 기사 목록이 그대로면 updatedAt도 그대로 두었다(빈 커밋을 막으려고).
    # 그랬더니 수집이 멀쩡히 돌아도 화면의 "마지막 업데이트"가 며칠 전으로 남아, 수집이 멈춘 것과 구별할 수 없었다.
    # 그래서 수집에 성공했으면 늘 지금 시각을 적는다. 대신 하루 2번 Actions 커밋이 생긴다
    if kept == old.get("articles"):
        log(f"바뀐 기사 없음 (전체 {len(kept)}개) - 갱신 시각만 바꾼다")
    out = {
        "_comment": "scripts/fetch_news.py가 만드는 파일. 손으로 고치지 않는다. 제목·링크·RSS 설명 앞부분만 있고 본문은 없다.",
        "updatedAt": now.isoformat(timespec="seconds"),
        "articles": kept,
    }
    ARTICLES_PATH.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # 실제로 남은 개수(분야 고르게 담기 뒤)를 소스별·분야별로 찍는다
    saved_src, saved_field = {}, {}
    for a in kept:
        saved_src[a["sourceId"]] = saved_src.get(a["sourceId"], 0) + 1
        saved_field[a["field"]] = saved_field.get(a["field"], 0) + 1
    log("소스별 저장 개수: " + ", ".join(f"{k} {v}" for k, v in saved_src.items()))
    log("분야별 저장 개수: " + ", ".join(f"{k} {v}" for k, v in saved_field.items()))
    log(f"저장: 전체 {len(kept)}개 → data/{ARTICLES_PATH.name}")

    # 일부 소스 실패: 받은 기사는 이미 저장했다. 그래도 오류로 끝내야 Actions 화면이 빨간색이 되어 알아챌 수 있다
    if failed:
        print(f"::error::수집 실패한 소스 {len(failed)}개: {', '.join(failed)}", flush=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
