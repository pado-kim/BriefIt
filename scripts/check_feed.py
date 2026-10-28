"""data/feed.json이 약속한 모양을 지키는지 검사한다.

실행: 프로젝트 폴더에서  python scripts/check_feed.py
샘플 데이터뿐 아니라 나중에 RSS로 채운 진짜 기사에도 계속 쓰기 때문에,
"분야당 5개" 같은 샘플 전용 조건은 오류로 보지 않고 요약 표에서 개수만 보여 준다.
"""
import json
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
    "source": str,
    "url": str,
    "publishedAt": str,
    "field": str,
    "topics": list,
    "kind": str,
}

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


def main():
    fields = load_json(DATA / "fields.json")
    topics_by_field = load_json(DATA / "topics.json")
    feed = load_json(DATA / "feed.json")

    field_ids = {f["id"]: f["label"] for f in fields}
    items = feed.get("items") if isinstance(feed, dict) else None
    if not isinstance(items, list):
        sys.exit('feed.json 맨 위에 "items" 목록이 있어야 해요.')

    errors, warnings = [], []
    seen_ids = Counter(i.get("id") for i in items if isinstance(i, dict))
    reported_duplicates = set()  # 같은 id가 겹친 기사마다 똑같은 오류가 반복되지 않도록 한 번만 알린다

    for index, item in enumerate(items, start=1):
        # 오류 메시지에서 어떤 기사인지 알 수 있도록 id가 있으면 id, 없으면 순서를 쓴다.
        name = item.get("id") if isinstance(item, dict) and isinstance(item.get("id"), str) else f"{index}번째 기사"
        if not isinstance(item, dict):
            errors.append(f"{name}: 기사 하나가 {{ }} 모양이 아니에요")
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
            errors.append(f"{name}: id가 {seen_ids[item['id']]}개 기사에서 겹쳐요")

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

        if isinstance(item.get("url"), str) and not item["url"].startswith("https://"):
            errors.append(f"{name}: url은 https://로 시작해야 해요")

        summary = item.get("summary")
        if isinstance(summary, str) and summary.strip() and not SUMMARY_MIN <= len(summary) <= SUMMARY_MAX:
            warnings.append(f"{name}: 요약이 {len(summary)}자예요 (권장 {SUMMARY_MIN}~{SUMMARY_MAX}자)")

    # 결과 출력
    print(f"기사 {len(items)}개를 검사했어요.\n")
    for message in errors:
        print(f"[오류] {message}")
    for message in warnings:
        print(f"[경고] {message}")
    if errors or warnings:
        print()

    print("분야별 기사 수 (토픽이 빈 배열인 기사 수):")
    for fid, label in field_ids.items():
        mine = [i for i in items if isinstance(i, dict) and i.get("field") == fid]
        empty = sum(1 for i in mine if i.get("topics") == [])
        print(f"  {label}: {len(mine)}개 ({empty}개)")
    print("kind별 기사 수:")
    for kind in KINDS:
        print(f"  {kind}: {sum(1 for i in items if isinstance(i, dict) and i.get('kind') == kind)}개")
    print()

    print(f"결과: 오류 {len(errors)}개 / 경고 {len(warnings)}개")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
