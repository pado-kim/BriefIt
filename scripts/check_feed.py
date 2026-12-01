"""data/feed.json(이슈 단위)이 약속한 모양을 지키는지 검사한다.

실행: 프로젝트 폴더에서  python scripts/check_feed.py
샘플 데이터뿐 아니라 나중에 RSS로 채운 진짜 기사에도 계속 쓰기 때문에,
"분야당 5개" 같은 샘플 전용 조건은 오류로 보지 않고 요약 표에서 개수만 보여 준다.
한 이슈는 서로 다른 매체 3곳 이상의 기사를 바탕으로 한다(sources).
"""
import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

# 어느 폴더에서 실행해도 같은 파일을 읽도록, 이 스크립트 위치를 기준으로 프로젝트 폴더를 잡는다.
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# 기사 성격. 값이 늘어나면 여기와 docs/화면을 같이 고친다.
KINDS = ["market", "industry", "concept", "current"]

# 필수 항목과 그 종류. isSample은 진짜 기사에서는 없을 수 있어 따로 검사한다.
REQUIRED = {
    "id": str,
    "title": str,
    "summary": str,
    "sources": list,
    "publishedAt": str,
    "field": str,
    "topics": list,
    "kind": str,
    "highlights": list,
}

# 한 이슈가 바탕으로 삼아야 하는 서로 다른 매체의 최소 개수, 핵심 요약 문장 수 범위, 제목 강조 단어 수 상한.
MIN_SOURCES = 3
POINTS_MIN, POINTS_MAX = 3, 6

# 핵심 요약은 두 모양 중 하나다. 옛 모양 points(불릿 목록)와 새 모양 brief(소제목 + 짧은 문단).
# 새 모양 칸 이름은 issue.html의 BRIEF_PARTS와 같아야 화면이 소제목을 붙일 수 있다.
BRIEF_PARTS = ["what", "why", "impact", "next"]
BRIEF_NUMBERS_MAX = 4   # 요약 전체 숫자 3~4개 이하 규칙 (docs/summary-rules.md)
HIGHLIGHTS_MAX = 2
SOURCE_KEYS = ["name", "title", "url", "publishedAt"]

# 이슈 상세의 이해도별 맥락 필드. 모두 "없으면 건너뜀"이라 샘플 일부 이슈에만 있어도 된다.
# 이해도 키는 levels.json의 id와 같아야 화면이 분야별 이해도로 문구를 고를 수 있다.
LEVELS = ["beginner", "intermediate", "expert"]

# 온보딩 "알고 싶은 이유"의 id는 main()에서 reasons.json을 읽어 정한다.
# 여기에 따로 적어 두면 이유가 늘 때마다 두 곳을 고쳐야 하고, 한쪽을 빠뜨리면 화면과 검사가 어긋난다.
REASONS = []
FOR_YOU_POINTS_MIN, FOR_YOU_POINTS_MAX = 1, 2

# "쉽게 풀어서"(easy)는 빈 줄로 나눈 문단 2~4개, 공백 포함 450자 이하를 권장한다. 빈 줄이 없는 예전 이슈는 검사하지 않는다.
EASY_PARAGRAPHS_MIN, EASY_PARAGRAPHS_MAX, EASY_MAX_CHARS = 2, 4, 450

# 요약 길이 권장 범위(글자 수). 벗어나도 오류가 아니라 경고만 한다.
SUMMARY_MIN, SUMMARY_MAX = 50, 110


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"파일을 찾을 수 없어요: {path}")
    except json.JSONDecodeError as e:
        sys.exit(f"JSON 문법 오류예요: {path.name} {e.lineno}번째 줄 근처 ({e.msg})")


def is_iso_time(text):
    try:
        datetime.fromisoformat(text.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def is_iso_date(text):
    """타임라인 date용. 일까지 아는 사건은 2026-10-28, 월 단위로만 말하는 사건은 2026-10 형식을 허용한다."""
    if re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", text):
        return True
    return is_iso_time(text)


def count_numbers(text):
    """요약 속 숫자 개수를 센다. 날짜(10월, 26일, 2026년)와 모델 이름 속 숫자(GPT-6)는 읽는 부담이 적어 빼고,
    '3.75~4%' 같은 범위는 숫자 하나로 본다. 완벽한 규칙이 아니라서 결과는 오류가 아니라 경고로만 쓴다."""
    text = re.sub(r"\d+\s*~\s*\d+\s*(월|일)", "", text)       # 4~7일, 1~10월
    text = re.sub(r"\d+\s*(년|월|일)", "", text)                # 2026년, 1년 전, 11월, 26일
    text = re.sub(r"(?<!\d)(19|20)\d{2}(?![\d,.])", "", text)   # '2026 로보월드'처럼 이름에 붙은 연도
    text = re.sub(r"(\d[\d,.]*)\s*~\s*\d[\d,.]*", r"\1", text)  # 3.75~4 → 하나
    return len(re.findall(r"(?<![\w.-])\d[\d,.]*", text))


def check_brief(item, name, errors, warnings):
    """소제목 문단 요약(brief): [{part, text}]. part는 what/why/impact/next 중 하나, 순서대로, 겹치지 않게."""
    brief = item.get("brief")
    if not isinstance(brief, list) or not brief:
        errors.append(f"{name}: brief는 비어 있지 않은 목록이어야 해요")
        return
    parts = []
    for number, entry in enumerate(brief, start=1):
        label = f"{name}의 brief {number}번"
        if not isinstance(entry, dict):
            errors.append(f"{label}: {{ part, text }} 모양이 아니에요")
            continue
        part = entry.get("part")
        if part not in BRIEF_PARTS:
            errors.append(f"{label}: part '{part}'는 {', '.join(BRIEF_PARTS)} 중 하나여야 해요")
        if not isinstance(entry.get("text"), str) or not entry["text"].strip():
            errors.append(f"{label}: 'text'가 없거나 비어 있어요")
        parts.append(part)
    for dup, count in Counter(parts).items():
        if count > 1:
            errors.append(f"{name}: brief에 '{dup}' 칸이 {count}번 들어 있어요")
    # 화면은 정해진 순서로 그리지만, 데이터도 같은 순서여야 사람이 읽고 고치기 쉽다.
    known = [p for p in parts if p in BRIEF_PARTS]
    if known != sorted(known, key=BRIEF_PARTS.index):
        warnings.append(f"{name}: brief 칸 순서가 {' → '.join(BRIEF_PARTS)}와 달라요")
    # "무슨 일"과 "왜"는 요약의 뼈대라 빠지면 안 된다. 영향·다음은 필요할 때만 쓴다.
    for required in ("what", "why"):
        if required not in parts:
            errors.append(f"{name}: brief에 '{required}' 칸이 없어요")
    total = sum(count_numbers(e["text"]) for e in brief if isinstance(e, dict) and isinstance(e.get("text"), str))
    if total > BRIEF_NUMBERS_MAX:
        warnings.append(f"{name}: brief 속 숫자가 {total}개예요 (권장 {BRIEF_NUMBERS_MAX}개 이하, 날짜 제외)")


def check_points(item, name, errors):
    points = item.get("points")
    if not isinstance(points, list):
        return
    if not POINTS_MIN <= len(points) <= POINTS_MAX:
        errors.append(f"{name}: points가 {len(points)}개예요 ({POINTS_MIN}~{POINTS_MAX}개여야 해요)")
    if any(not isinstance(p, str) or not p.strip() for p in points):
        errors.append(f"{name}: points에 비어 있거나 글자가 아닌 항목이 있어요")


def check_highlights(item, name, errors):
    highlights = item.get("highlights")
    if not isinstance(highlights, list):
        return
    if len(highlights) > HIGHLIGHTS_MAX:
        errors.append(f"{name}: highlights가 {len(highlights)}개예요 (최대 {HIGHLIGHTS_MAX}개)")
    title = item.get("title") if isinstance(item.get("title"), str) else ""
    for word in highlights:
        # 화면에서 제목 속 글자를 찾아 강조하므로, 제목에 없는 단어는 강조할 수 없다.
        if not isinstance(word, str) or not word or word not in title:
            errors.append(f"{name}: highlights '{word}'가 제목 안에 없어요")


def check_sources(item, name, errors, warnings):
    sources = item.get("sources")
    if not isinstance(sources, list):
        return
    if len(sources) < MIN_SOURCES:
        message = f"{name}: 출처(sources)가 {len(sources)}개예요 (서로 다른 매체 {MIN_SOURCES}곳 이상이어야 해요)"
        # /brief 명령으로 기사 하나를 바로 이슈로 올릴 때는 출처가 1~2곳일 수 있다.
        # 이건 일부러 허용한 경우라 막지는 않되, 출처가 적다는 사실은 경고로 계속 보이게 한다.
        if item.get("madeBy") == "brief" and sources:
            warnings.append(message)
        else:
            errors.append(message)

    names, latest = [], None
    for number, source in enumerate(sources, start=1):
        label = f"{name}의 출처 {number}번"
        if not isinstance(source, dict):
            errors.append(f"{label}: {{ }} 모양이 아니에요")
            continue
        for key in SOURCE_KEYS:
            if not isinstance(source.get(key), str) or not source[key].strip():
                errors.append(f"{label}: '{key}'가 없거나 비어 있어요")
        if isinstance(source.get("name"), str):
            names.append(source["name"].strip())
        if isinstance(source.get("url"), str) and not source["url"].startswith("https://"):
            errors.append(f"{label}: url은 https://로 시작해야 해요")
        published = source.get("publishedAt")
        if isinstance(published, str):
            if is_iso_time(published):
                moment = datetime.fromisoformat(published.replace("Z", "+00:00"))
                latest = moment if latest is None or moment > latest else latest
            else:
                errors.append(f"{label}: publishedAt '{published}'는 올바른 날짜·시간이 아니에요")

    # 같은 매체 기사 여러 개를 "여러 출처"로 세면 요약의 신뢰 근거가 부풀려지므로 이름 중복은 오류다.
    for dup, count in Counter(names).items():
        if count > 1:
            errors.append(f"{name}: 매체 '{dup}'가 출처에 {count}번 들어 있어요 (매체 이름은 서로 달라야 해요)")

    # 카드에 보이는 시각은 근거 기사 중 가장 최근 시각과 같아야 한다.
    top = item.get("publishedAt")
    if latest is not None and isinstance(top, str) and is_iso_time(top):
        if datetime.fromisoformat(top.replace("Z", "+00:00")) != latest:
            errors.append(f"{name}: publishedAt이 출처 중 가장 최근 시각({latest.strftime('%Y-%m-%dT%H:%M:%SZ')})과 달라요")


def check_levels(value, label, errors):
    """{beginner, intermediate, expert} 세 문구가 모두 있고 비어 있지 않은지 본다."""
    if not isinstance(value, dict):
        errors.append(f"{label}: {{ beginner, intermediate, expert }} 모양이 아니에요")
        return
    for level in LEVELS:
        if not isinstance(value.get(level), str) or not value[level].strip():
            errors.append(f"{label}: '{level}' 문구가 없거나 비어 있어요")


def check_list_ids(entries, name, label, errors):
    """timeline·concepts 항목의 id가 있고 겹치지 않는지 본다. id는 나중에 행동 기록에 쓰므로 유일해야 한다."""
    ids = [e.get("id") for e in entries if isinstance(e, dict)]
    for dup, count in Counter(ids).items():
        if count > 1:
            errors.append(f"{name}: {label} id '{dup}'가 {count}번 들어 있어요")


def check_context(item, name, all_ids, errors):
    for key in ("whyItMatters", "background"):
        if key in item:
            check_levels(item[key], f"{name}의 {key}", errors)

    if "timeline" in item:
        timeline = item["timeline"]
        if not isinstance(timeline, list):
            errors.append(f"{name}: timeline은 목록이어야 해요")
        else:
            for number, entry in enumerate(timeline, start=1):
                label = f"{name}의 timeline {number}번"
                if not isinstance(entry, dict):
                    errors.append(f"{label}: {{ }} 모양이 아니에요")
                    continue
                for key in ("id", "date", "text"):
                    if not isinstance(entry.get(key), str) or not entry[key].strip():
                        errors.append(f"{label}: '{key}'가 없거나 비어 있어요")
                if entry.get("importance") not in (1, 2, 3) or isinstance(entry.get("importance"), bool):
                    errors.append(f"{label}: importance는 1, 2, 3 중 하나여야 해요")
                if isinstance(entry.get("date"), str) and not is_iso_date(entry["date"]):
                    errors.append(f"{label}: date '{entry['date']}'는 올바른 날짜가 아니에요 (예: 2026-10-28 또는 월 단위 2026-10)")
            check_list_ids(timeline, name, "timeline", errors)

    if "concepts" in item:
        concepts = item["concepts"]
        if not isinstance(concepts, list):
            errors.append(f"{name}: concepts는 목록이어야 해요")
        else:
            for number, entry in enumerate(concepts, start=1):
                label = f"{name}의 concepts {number}번"
                if not isinstance(entry, dict):
                    errors.append(f"{label}: {{ }} 모양이 아니에요")
                    continue
                for key in ("id", "name"):
                    if not isinstance(entry.get(key), str) or not entry[key].strip():
                        errors.append(f"{label}: '{key}'가 없거나 비어 있어요")
                check_levels({k: entry.get(k) for k in LEVELS}, label, errors)
            check_list_ids(concepts, name, "concepts", errors)

    if "related" in item:
        related = item["related"]
        if not isinstance(related, list):
            errors.append(f"{name}: related는 목록이어야 해요")
        else:
            for number, entry in enumerate(related, start=1):
                label = f"{name}의 related {number}번"
                if not isinstance(entry, dict):
                    errors.append(f"{label}: {{ }} 모양이 아니에요")
                    continue
                target = entry.get("issueId")
                # 없는 id를 가리키면 화면에서 "이어서 볼 이슈"가 빈 링크가 되므로 실제 id와 맞는지 확인한다.
                if target not in all_ids:
                    errors.append(f"{label}: issueId '{target}'는 feed.json에 없는 이슈예요")
                elif target == item.get("id"):
                    errors.append(f"{label}: 자기 자신을 가리키고 있어요")
                if not isinstance(entry.get("reason"), str) or not entry["reason"].strip():
                    errors.append(f"{label}: 'reason'이 없거나 비어 있어요")


def check_for_you(item, name, errors):
    """이유별 맞춤 포인트: fitOrder(잘 맞는 이유 순서)와 points(이유별 1~2줄)가 서로 맞는지 본다."""
    if "forYou" not in item:
        return
    for_you = item["forYou"]
    label = f"{name}의 forYou"
    if not isinstance(for_you, dict):
        errors.append(f"{label}: {{ fitOrder, points }} 모양이 아니에요")
        return

    order = for_you.get("fitOrder")
    points = for_you.get("points")
    if not isinstance(order, list) or not order:
        errors.append(f"{label}: fitOrder가 비어 있거나 목록이 아니에요")
        order = []
    if not isinstance(points, dict):
        errors.append(f"{label}: points가 {{ }} 모양이 아니에요")
        points = {}

    for reason in order:
        if reason not in REASONS:
            errors.append(f"{label}: fitOrder의 '{reason}'는 허용된 이유가 아니에요 ({', '.join(REASONS)})")
    for dup, count in Counter(r for r in order if isinstance(r, str)).items():
        if count > 1:
            errors.append(f"{label}: fitOrder에 '{dup}'가 {count}번 들어 있어요")

    # 맞지 않는 이유는 억지로 쓰지 않는 규칙이므로, points 키는 fitOrder와 정확히 같아야 한다.
    for reason in points:
        if reason not in order:
            errors.append(f"{label}: points의 '{reason}'가 fitOrder에 없어요")
    for reason in order:
        if reason not in points:
            errors.append(f"{label}: fitOrder의 '{reason}'에 해당하는 points가 없어요")
            continue
        lines = points[reason]
        if not isinstance(lines, list) or not FOR_YOU_POINTS_MIN <= len(lines) <= FOR_YOU_POINTS_MAX:
            errors.append(f"{label}: points['{reason}']는 {FOR_YOU_POINTS_MIN}~{FOR_YOU_POINTS_MAX}줄 목록이어야 해요")
        elif any(not isinstance(line, str) or not line.strip() for line in lines):
            errors.append(f"{label}: points['{reason}']에 비어 있거나 글자가 아닌 줄이 있어요")


def main():
    fields = load_json(DATA / "fields.json")
    topics_by_field = load_json(DATA / "topics.json")
    feed = load_json(DATA / "feed.json")
    REASONS[:] = [r["id"] for r in sorted(load_json(DATA / "reasons.json"), key=lambda r: r["order"])]

    field_ids = {f["id"]: f["label"] for f in fields}
    items = feed.get("items") if isinstance(feed, dict) else None
    if not isinstance(items, list):
        sys.exit('feed.json 맨 위에 "items" 목록이 있어야 해요.')

    errors, warnings = [], []
    seen_ids = Counter(i.get("id") for i in items if isinstance(i, dict))
    all_ids = {i.get("id") for i in items if isinstance(i, dict)}
    reported_duplicates = set()  # 같은 id가 겹친 기사마다 똑같은 오류가 반복되지 않도록 한 번만 알린다

    for index, item in enumerate(items, start=1):
        # 오류 메시지에서 어떤 기사인지 알 수 있도록 id가 있으면 id, 없으면 순서를 쓴다.
        name = item.get("id") if isinstance(item, dict) and isinstance(item.get("id"), str) else f"{index}번째 이슈"
        if not isinstance(item, dict):
            errors.append(f"{name}: 이슈 하나가 {{ }} 모양이 아니에요")
            continue

        for key, kind_type in REQUIRED.items():
            if key not in item:
                errors.append(f"{name}: 필수 항목 '{key}'가 없어요")
            elif not isinstance(item[key], kind_type):
                errors.append(f"{name}: '{key}'의 종류가 맞지 않아요 ({kind_type.__name__}이어야 해요)")
            elif kind_type is str and not item[key].strip():
                errors.append(f"{name}: '{key}'가 비어 있어요")

        if "isSample" in item and not isinstance(item["isSample"], bool):
            errors.append(f"{name}: 'isSample'은 true 또는 false여야 해요")

        if isinstance(item.get("id"), str) and seen_ids[item["id"]] > 1 and item["id"] not in reported_duplicates:
            reported_duplicates.add(item["id"])
            errors.append(f"{name}: id가 {seen_ids[item['id']]}개 이슈에서 겹쳐요")

        field = item.get("field")
        if isinstance(field, str) and field not in field_ids:
            errors.append(f"{name}: field '{field}'는 fields.json에 없는 분야예요")

        topics = item.get("topics")
        if isinstance(topics, list):
            valid_topics = {t["id"] for t in topics_by_field.get(field, [])} if field in field_ids else set()
            all_topics = {t["id"] for ts in topics_by_field.values() for t in ts}
            for topic in topics:
                if topic not in all_topics:
                    errors.append(f"{name}: topic '{topic}'는 topics.json에 없는 토픽이에요")
                elif field in field_ids and topic not in valid_topics:
                    errors.append(f"{name}: topic '{topic}'는 분야 '{field}'에 속하지 않아요")
            if len(set(topics)) != len(topics):
                errors.append(f"{name}: topics 안에 같은 토픽이 두 번 들어 있어요")

        if isinstance(item.get("kind"), str) and item["kind"] not in KINDS:
            errors.append(f"{name}: kind '{item['kind']}'는 {', '.join(KINDS)} 중 하나여야 해요")

        if isinstance(item.get("publishedAt"), str) and not is_iso_time(item["publishedAt"]):
            errors.append(f"{name}: publishedAt '{item['publishedAt']}'는 올바른 날짜·시간이 아니에요 (예: 2026-10-28T08:30:00Z)")

        # 핵심 요약은 brief(새 모양)나 points(옛 모양) 중 하나는 꼭 있어야 한다. 둘 다 있으면 서로 어긋날 수 있어 막는다.
        if "brief" in item and "points" in item:
            errors.append(f"{name}: brief와 points가 둘 다 있어요 (하나만 남겨 주세요)")
        elif "brief" in item:
            check_brief(item, name, errors, warnings)
        elif not isinstance(item.get("points"), list):
            errors.append(f"{name}: 핵심 요약이 없어요 (brief 또는 points가 필요해요)")
        check_points(item, name, errors)
        check_highlights(item, name, errors)
        check_sources(item, name, errors, warnings)
        check_context(item, name, all_ids, errors)
        check_for_you(item, name, errors)

        # "쉽게 풀어서" 탭이 숨겨져 있어(SHOW_EASY_TAB = false) 실제 이슈에는 easy를 만들지 않는다.
        # 그래서 필수가 아니라 "있으면 모양을 검사"하는 항목으로 둔다. 탭을 되살리면 다시 필수로 올린다.
        easy = item.get("easy")
        if "easy" in item and not isinstance(easy, str):
            errors.append(f"{name}: 'easy'는 글자여야 해요")
        if isinstance(easy, str) and re.search(r"\n\s*\n", easy):
            paragraphs = [p for p in re.split(r"\n\s*\n", easy) if p.strip()]
            if not EASY_PARAGRAPHS_MIN <= len(paragraphs) <= EASY_PARAGRAPHS_MAX:
                warnings.append(f"{name}: easy가 {len(paragraphs)}문단이에요 (권장 {EASY_PARAGRAPHS_MIN}~{EASY_PARAGRAPHS_MAX}문단)")
            if len(easy) > EASY_MAX_CHARS:
                warnings.append(f"{name}: easy가 {len(easy)}자예요 (권장 {EASY_MAX_CHARS}자 이하)")

        summary = item.get("summary")
        if isinstance(summary, str) and summary.strip() and not SUMMARY_MIN <= len(summary) <= SUMMARY_MAX:
            warnings.append(f"{name}: 요약이 {len(summary)}자예요 (권장 {SUMMARY_MIN}~{SUMMARY_MAX}자)")

    # 결과 출력
    print(f"이슈 {len(items)}개를 검사했어요.\n")
    for message in errors:
        print(f"[오류] {message}")
    for message in warnings:
        print(f"[경고] {message}")
    if errors or warnings:
        print()

    print("분야별 이슈 수 (토픽이 빈 배열인 이슈 수):")
    for fid, label in field_ids.items():
        mine = [i for i in items if isinstance(i, dict) and i.get("field") == fid]
        empty = sum(1 for i in mine if i.get("topics") == [])
        print(f"  {label}: {len(mine)}개 ({empty}개)")
    print("kind별 이슈 수:")
    for kind in KINDS:
        print(f"  {kind}: {sum(1 for i in items if isinstance(i, dict) and i.get('kind') == kind)}개")
    print("출처 개수별 이슈 수:")
    counts = Counter(len(i["sources"]) for i in items if isinstance(i, dict) and isinstance(i.get("sources"), list))
    for count, total in sorted(counts.items()):
        print(f"  {count}곳: {total}개")
    print()

    print(f"결과: 오류 {len(errors)}개 / 경고 {len(warnings)}개")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
