#!/usr/bin/env python3
"""한국어가 없던 안내서에서 문장만 뽑아 번역하고 원래 구조에 다시 넣는다.

원본 JAR은 읽기만 한다. 번역은 `working/missing_translation/guides/<묶음>.json`에
`{"에셋 경로#번호": "한국어"}`로 보관하고, 영어 문장은 실행할 때마다 JAR에서 다시 뽑는다.
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any

from local_paths import resolve_source_root
from version_context import active_output_root

PROJECT_ROOT = Path(__file__).resolve().parents[1]
WORK_ROOT = PROJECT_ROOT / "working/missing_translation/guides"
OUTPUT_PACK = active_output_root() / "resourcepack/ATM10_Korean"
LBR_ROOT = "assets/little_big_redstone/guides/little_big_redstone/guide/"
EI_ROOT = "assets/extended_industrialization/guides/extended_industrialization/guide/"
METER_ROOT = "assets/energymeter/guides/energymeter/guide/"
MI_ROOT = "assets/modern_industrialization/mi_guidebook/"
MFFS_ROOT = "assets/oracle_index/books/mffs/"
XNET_ROOT = "assets/rftoolsbase/patchouli_books/manual/en_us/"
IRONS_ROOT = "assets/irons_spellbooks/patchouli_books/iss_guide_book/en_us/"
BESTIARY_ROOT = "assets/iceandfire/lang/bestiary/en_us_0/"
# 묶음 → (JAR 이름 형식, 원문 정규식, 형식, 한국어 경로로 바꿀 때의 앞부분과 새 앞부분)
GROUPS: dict[str, tuple[str, str, str, str, str]] = {
    "little_big_redstone": (
        "little-big-redstone-*.jar",
        LBR_ROOT + r"(?!_)(?!assets/).*\.md",
        "markdown",
        LBR_ROOT,
        LBR_ROOT + "_ko_kr/",
    ),
    "extended_industrialization": (
        "extended-industrialization-*.jar",
        EI_ROOT + r"(?!_)(?!assets/).*\.md",
        "markdown",
        EI_ROOT,
        EI_ROOT + "_ko_kr/",
    ),
    "industrialization_overdrive": (
        "industrialization_overdrive-*.jar",
        MI_ROOT + r"(?!_).*\.md",
        "markdown",
        MI_ROOT,
        MI_ROOT + "_ko_kr/",
    ),
    "energymeter": (
        "energymeter-*.jar",
        METER_ROOT + r"(?!_)(?!assets/).*\.md",
        "markdown",
        METER_ROOT,
        METER_ROOT + "_ko_kr/",
    ),
    "mffs": (
        "mffs-*.jar",
        MFFS_ROOT + r"(?!\.translated/).*(?:\.mdx|_meta\.json)",
        "oracle",
        MFFS_ROOT,
        MFFS_ROOT + ".translated/ko_kr/",
    ),
    "xnet": (
        "xnet-*.jar",
        XNET_ROOT + r".*\.json",
        "json",
        XNET_ROOT,
        XNET_ROOT.replace("en_us", "ko_kr"),
    ),
    "irons_spellbooks": (
        "irons_spellbooks-*.jar",
        IRONS_ROOT + r".*\.json",
        "json",
        IRONS_ROOT,
        IRONS_ROOT.replace("en_us", "ko_kr"),
    ),
    "iceandfire": (
        "iceandfire-*.jar",
        BESTIARY_ROOT + r"(?!example).*\.txt",
        "bestiary",
        BESTIARY_ROOT,
        BESTIARY_ROOT.replace("en_us_0", "ko_kr_0"),
    ),
}
TEXT_FIELDS = ("name", "title", "text", "description", "subtitle", "landing_text")
TAG_RE = re.compile(r"</?[A-Za-z][^<>]*>|\{[^{}]*\}")
LINK_TARGET_RE = re.compile(r"\]\(([^)]*)\)")
CODE_RE = re.compile(r"`[^`]*`")
NUMBER_RE = re.compile(r"\d+(?:[.,]\d+)*")
PATCHOULI_RE = re.compile(r"\$\([^)]*\)")
BLOCK_START_RE = re.compile(r"\s*(?:#{1,6} |[-*+] |\d+\. |> )")
# 괴물 도감은 줄마다 고정 위치에 그려지고 자동 줄바꿈이 없다. 0.945배 축소 전 기준 폭이다.
BESTIARY_WIDTH = 180
BESTIARY_FIRST_PAGE_LINES = 20


def glyph_width(char: str) -> int:
    """기본 글꼴에서 글자가 차지하는 대략의 폭."""
    if char == " ":
        return 4
    if ord(char) > 0x2000:
        return 9
    return 4 if char in "il.,:;'!|()" else 6


def text_width(text: str) -> int:
    return sum(map(glyph_width, text))


def has_words(text: str) -> bool:
    """태그와 링크 대상을 뺀 뒤 읽을 낱말이 남는지 본다."""
    visible = TAG_RE.sub(" ", LINK_TARGET_RE.sub("]", text))
    return bool(re.search(r"[A-Za-z]{2}", visible))


def markdown_segments(text: str) -> list[tuple[int, int, str]]:
    """(첫 줄, 끝 줄, 문장) 목록. 문단은 한 문장으로 합치고 태그만 있는 줄은 뺀다."""
    lines = text.split("\n")
    segments: list[tuple[int, int, str]] = []
    index = 0
    if lines and lines[0].strip() == "---":
        index = next(i for i in range(1, len(lines)) if lines[i].strip() == "---") + 1
        for number in range(1, index - 1):
            match = re.fullmatch(r'\s+title:\s*"?(.*?)"?\s*', lines[number])
            if match:
                segments.append((number, number, match[1]))
    in_code = False
    depth = 0
    while index < len(lines):
        line = lines[index]
        if line.strip().startswith("```"):
            in_code = not in_code
        # 여러 줄에 걸친 태그의 속성 줄은 문장이 아니다.
        opened = depth > 0
        depth += line.count("<") - line.count(">") + line.count("=>")
        depth = max(depth, 0)
        if line.lstrip().startswith("> "):
            depth = 0
        if in_code or opened or depth or not has_words(line):
            index += 1
            continue
        end = index
        while (
            not re.match(r"\s*#{1,6} ", line)
            and end + 1 < len(lines)
            and lines[end + 1].strip()
            and not BLOCK_START_RE.match(lines[end + 1])
            and not re.fullmatch(r"\s*(?:</?[A-Za-z][^<>]*>\s*)+", lines[end + 1])
            and lines[end + 1].count("<") == lines[end + 1].count(">")
        ):
            end += 1
        joined = " ".join(item.strip() for item in lines[index : end + 1])
        segments.append((index, end, joined))
        index = end + 1
    return segments


def json_segments(value: Any, path: tuple = (), every: bool = False):
    """표시 문구가 든 JSON 문자열의 위치와 값을 차례로 낸다."""
    if isinstance(value, dict):
        for key, item in value.items():
            if isinstance(item, str):
                if (every or key in TEXT_FIELDS) and has_words(item):
                    yield (*path, key), item
            else:
                yield from json_segments(item, (*path, key), every)
    elif isinstance(value, list):
        for number, item in enumerate(value):
            yield from json_segments(item, (*path, number), every)


def bestiary_segments(text: str) -> list[tuple[int, int, str]]:
    """그림 지시 줄과 빈 줄로 나뉜 문단을 (첫 줄, 끝 줄, 문장)으로 묶는다."""
    lines = text.splitlines()
    drawn = -1
    segments: list[tuple[int, int, str]] = []
    start: int | None = None
    for number, line in enumerate([*lines, ""]):
        directive = "<" in line or ">" in line
        if not directive:
            drawn += 1
        # 왼쪽 쪽에서 오른쪽 쪽으로 넘어가도 문단은 이어지므로 줄 수만 지키면 된다.
        if line.strip() and not directive:
            start = number if start is None else start
        elif start is not None:
            joined = " ".join(item.strip() for item in lines[start:number])
            segments.append((start, number - 1, joined))
            start = None
    return segments


def wrap(text: str, width: int) -> list[str]:
    """낱말 단위로 줄을 나눈다. 번역에 넣은 줄바꿈은 그대로 지킨다."""
    result: list[str] = []
    for part in text.split("\n"):
        current = ""
        for word in part.split(" "):
            candidate = f"{current} {word}" if current else word
            if current and text_width(candidate) > width:
                result.append(current)
                current = word
            else:
                current = candidate
        result.append(current)
    return result


def read_sources(group: str, instance: Path) -> dict[str, str]:
    pattern, regex, _, _, _ = GROUPS[group]
    jars = sorted((instance / "mods").glob(pattern))
    if len(jars) != 1:
        raise FileNotFoundError(f"{group}: JAR {len(jars)}개를 찾음({pattern})")
    with zipfile.ZipFile(jars[0]) as archive:
        return {
            name: archive.read(name).decode("utf-8-sig").replace("\r\n", "\n")
            for name in sorted(archive.namelist())
            if re.fullmatch(regex, name)
        }


def file_format(group: str, name: str) -> str:
    kind = GROUPS[group][2]
    if kind != "oracle":
        return kind
    return "meta" if name.endswith(".json") else "markdown"


def extract(group: str, sources: dict[str, str]) -> dict[str, dict[str, Any]]:
    """묶음 전체의 `경로#번호 → 영어와 조건` 표를 만든다."""
    prefix = GROUPS[group][3]
    table: dict[str, dict[str, Any]] = {}
    for name, text in sources.items():
        kind = file_format(group, name)
        short = name.removeprefix(prefix)
        if kind in {"json", "meta"}:
            found = json_segments(json.loads(text), every=kind == "meta")
            entries = [(value, None) for _, value in found]
        elif kind == "bestiary":
            entries = [(joined, end - start + 1) for start, end, joined in bestiary_segments(text)]
        else:
            entries = [(joined, None) for _, _, joined in markdown_segments(text)]
        for number, (english, lines) in enumerate(entries, 1):
            item: dict[str, Any] = {"en": english}
            if lines is not None:
                item["lines"] = lines
            table[f"{short}#{number}"] = item
    return table


def check(key: str, english: str, korean: str, max_lines: int | None) -> list[str]:
    """태그·링크·숫자·서식이 원문과 같은지 확인한다."""
    errors = []
    checks = {
        "태그": TAG_RE,
        "링크 대상": LINK_TARGET_RE,
        "인라인 코드": CODE_RE,
        "$() 서식": PATCHOULI_RE,
        "숫자": NUMBER_RE,
    }
    for label, pattern in checks.items():
        if Counter(pattern.findall(english)) != Counter(pattern.findall(korean)):
            errors.append(f"{key}: {label} 불일치")
    if english.count("**") != korean.count("**"):
        errors.append(f"{key}: 굵은 글씨 표식 불일치")
    marker = re.match(r"(?:#{1,6} |[-*+] |\d+\. |> )", english)
    if marker and not korean.startswith(marker[0]):
        errors.append(f"{key}: 줄머리 표식 불일치")
    if not korean.strip():
        errors.append(f"{key}: 빈 번역")
    if max_lines is not None:
        wrapped = wrap(korean, BESTIARY_WIDTH)
        if len(wrapped) > max_lines:
            errors.append(f"{key}: {max_lines}줄 자리에 {len(wrapped)}줄")
        if any(mark in korean for mark in "<>"):
            errors.append(f"{key}: 꺾쇠는 그림 지시로 읽혀 쓸 수 없음")
    return errors


def replace_lines(text: str, segments: list[tuple[int, int, str]], values: list[str]) -> str:
    lines = text.split("\n")
    for (start, end, english), korean in reversed(list(zip(segments, values))):
        if start == end and re.match(r"\s+title:", lines[start]):
            lines[start] = lines[start].replace(english, korean, 1)
            continue
        indent = re.match(r"\s*", lines[start])[0]
        lines[start : end + 1] = [indent + korean]
    return "\n".join(lines)


def build(group: str, sources: dict[str, str], korean: dict[str, str]):
    """검증된 번역을 원래 파일 구조에 넣어 `한국어 경로 → 내용`을 만든다."""
    _, _, _, prefix, target = GROUPS[group]
    result: dict[str, str] = {}
    for name, text in sources.items():
        kind = file_format(group, name)
        short = name.removeprefix(prefix)
        output = target + short
        if kind in {"json", "meta"}:
            document = json.loads(text)
            translated = copy.deepcopy(document)
            found = json_segments(document, every=kind == "meta")
            for number, (path, _) in enumerate(found, 1):
                node = translated
                for part in path[:-1]:
                    node = node[part]
                node[path[-1]] = korean[f"{short}#{number}"]
            content = json.dumps(translated, ensure_ascii=False, indent=2) + "\n"
        elif kind == "bestiary":
            lines = text.splitlines()
            for number, (start, end, _) in enumerate(bestiary_segments(text), 1):
                wrapped = wrap(korean[f"{short}#{number}"], BESTIARY_WIDTH)
                size = end - start + 1
                lines[start : end + 1] = wrapped + [""] * (size - len(wrapped))
            content = "\n".join(lines) + "\n"
        else:
            segments = markdown_segments(text)
            values = [korean[f"{short}#{n}"] for n in range(1, len(segments) + 1)]
            content = replace_lines(text, segments, values)
        result[output] = content
    return result


def translate(group: str, sources: dict[str, str]):
    """번역을 원문과 대조하고 `(문장 수, 번역 수, 오류, 한국어 파일)`을 돌려준다."""
    table = extract(group, sources)
    path = WORK_ROOT / f"{group}.json"
    korean = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    errors = [f"{key}: 번역 없음" for key in table if key not in korean]
    errors += [f"{key}: 원문에 없는 키" for key in korean if key not in table]
    for key, item in table.items():
        if key in korean:
            errors += check(key, item["en"], korean[key], item.get("lines"))
    files = {} if errors else build(group, sources, korean)
    return len(table), len(korean), errors, files


def translated_files(instance: Path) -> dict[str, str]:
    """누적 검증기가 산출물과 비교할 `리소스팩 경로 → 내용` 전체를 다시 만든다."""
    result: dict[str, str] = {}
    for group in GROUPS:
        _, _, errors, files = translate(group, read_sources(group, instance))
        if errors:
            raise ValueError(f"{group}: " + "; ".join(errors[:5]))
        result.update(files)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("groups", nargs="*", help="생략하면 전체 묶음")
    parser.add_argument("--extract", type=Path, help="영어 문장 표를 쓸 프로젝트 폴더")
    parser.add_argument("--write-output", action="store_true")
    args = parser.parse_args()
    unknown = set(args.groups) - set(GROUPS)
    if unknown:
        parser.error(f"모르는 묶음: {sorted(unknown)}")
    instance = resolve_source_root(None)
    failed = False
    for group in args.groups or GROUPS:
        sources = read_sources(group, instance)
        if args.extract:
            table = extract(group, sources)
            folder = args.extract.resolve()
            folder.relative_to(PROJECT_ROOT)
            folder.mkdir(parents=True, exist_ok=True)
            (folder / f"{group}.json").write_text(
                json.dumps(table, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
            )
            size = sum(len(item["en"]) for item in table.values())
            print(f"{group}: 파일 {len(sources)}, 문장 {len(table)}, {size}자")
            continue
        segments, translated, errors, files = translate(group, sources)
        print(f"{group}: 문장 {segments}, 번역 {translated}, 오류 {len(errors)}")
        for error in errors[:60]:
            print("  " + error)
        failed |= bool(errors)
        if args.write_output and not errors:
            for name, content in files.items():
                output = OUTPUT_PACK / name
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_text(content, encoding="utf-8", newline="\n")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
