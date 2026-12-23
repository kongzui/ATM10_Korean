#!/usr/bin/env python3
"""8.1 품질 재검수 계열의 퀘스트·언어·KubeJS·가이드 산출물을 기준 커밋과 현재 원문으로 검증해요."""

from __future__ import annotations

import json
import re
import subprocess
import tempfile
import zipfile
from functools import lru_cache
from pathlib import Path

from build_ae2_guide import FRONT_MATTER_RE
from build_ae2_guide import HEADING_RE
from build_ae2_guide import IMAGE_TARGET_RE
from build_ae2_guide import INLINE_CODE_RE
from build_ae2_guide import LINK_TARGET_RE
from build_ae2_guide import NAVIGATION_TITLE_RE
from build_ae2_guide import TAG_RE
from build_ae2_quests import parse_language_snbt
from build_ae2_quests import validate_value
from ftbquests_layout import added_quest_english
from ftbquests_layout import merged_locale_file
from ftbquests_layout import split_locale_files
from ftbquests_layout import with_added_english
from local_paths import PROJECT_ROOT, resolve_source_root
from missing_guides import translated_files
from rebase_ftbquests import MANUAL_OVERRIDES
from rebase_ftbquests import VALIDATION_ERROR_EXCEPTIONS
from snapshot_instance import collect
from verify_compat_release import sha256

REREVIEW_ROOT = PROJECT_ROOT / "working/quality_rereview"
OUTPUT = PROJECT_ROOT / "output/8.1"
QUEST_LANG = "overrides/config/ftbquests/quests/lang/ko_kr"
PACK_ASSETS = "resourcepack/ATM10_Korean/assets"
ADDED_ENGLISH = "added_english.json"
PLACEHOLDER_RE = re.compile(r"%(?:\d+\$)?[a-zA-Z%]|\{\d+\}")
FORMAT_RE = re.compile(r"[&§][0-9a-fk-or]", re.IGNORECASE)
PATCHOULI_TAG_RE = re.compile(r"\$\([^)]*\)")
PATCHOULI_TOOLTIP_RE = re.compile(r"\$\(t:[^)]*\)")
PATCHOULI_MARK_RE = re.compile(r"\$\([^)]*\)|/\$")
# 설치된 JAR 원문과 비교하는 가이드에서 번역할 수 있는 JSON 필드예요. 나머지는 원문과 같아야 해요.
GUIDE_TEXT_FIELDS = {
    "name",
    "text",
    "title",
    "description",
    "header",
    "heading",
    "link_text",
}
MDX_PATTERNS = (
    ("링크", re.compile(r"\]\(([^)]+)\)")),
    ("태그", re.compile(r"</?[A-Za-z][^>]*>")),
    ("제목 단계", re.compile(r"(?m)^(#{1,6})\s")),
    ("인라인 코드", re.compile(r"`[^`\n]*`")),
    ("목록", re.compile(r"(?m)^\s*([-*]|\d+\.)\s")),
    ("굵은 글씨", re.compile(r"\*\*")),
)
MDX_FRONT_MATTER_RE = re.compile(r"\A---\n(.*?)\n---", re.DOTALL)
NUMBER_RE = re.compile(r"\d+(?:[.,]\d+)*")
# Immersive Engineering 설명서의 링크·설정 태그에서 화면에 보이는 글만 떼어 낼 때 써요.
MANUAL_VISIBLE_RE = re.compile(r"^(<link;[^;>]*;)[^;>]*|^(<config;b;[^;>]*)[^>]*")
JS_STRING_RE = re.compile(r"'(?:\\.|[^'\\\n])*'|\"(?:\\.|[^\"\\\n])*\"")


def families() -> list[tuple[str, dict]]:
    """검수를 마친 계열의 범위 파일을 순서대로 읽어요."""
    result = []
    for path in sorted(REREVIEW_ROOT.glob("*/scope.json")):
        scope = json.loads(path.read_text(encoding="utf-8"))
        if scope.get("status") == "completed":
            result.append((path.parent.name, scope))
    return result


def added_language_english(namespace: str) -> dict[str, str]:
    """재검수에서 새로 추가한 언어 키의 영어 원문을 계열 전체에서 모아요."""
    added: dict[str, str] = {}
    for name, _ in families():
        path = REREVIEW_ROOT / name / ADDED_ENGLISH
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            added.update(data.get(namespace, {}))
    return added


def scope_paths(scope: dict) -> set[str]:
    paths = {f"{QUEST_LANG}/{relative}" for relative in scope.get("quest_files", [])}
    paths.update(
        f"{PACK_ASSETS}/{namespace}/lang/ko_kr.json"
        for namespace in scope.get("language_namespaces", [])
    )
    paths.update(
        f"overrides/kubejs/{relative}" for relative in scope.get("kubejs_files", [])
    )
    paths.update(scope.get("guide_files", []))
    paths.update(scope.get("new_guide_files", []))
    paths.update(
        f"overrides/kubejs/{path}" for path in scope.get("new_kubejs_files", {})
    )
    return paths


def allowed_paths() -> set[str]:
    """완료된 재검수 계열이 바꿀 수 있는 output 경로만 허용해요."""
    paths: set[str] = set()
    for _, scope in families():
        paths.update(scope_paths(scope))
    return paths


def git_text(commit: str, relative: str) -> str:
    return subprocess.run(
        ["git", "show", f"{commit}:output/8.1/{relative}"],
        cwd=PROJECT_ROOT,
        check=True,
        capture_output=True,
    ).stdout.decode("utf-8")


def git_language_snbt(commit: str, relative: str) -> dict:
    """기준 커밋의 분할 언어 SNBT를 현재 산출물과 같은 파서로 읽어요."""
    with tempfile.TemporaryDirectory(dir=PROJECT_ROOT / "temp") as directory:
        path = Path(directory) / "baseline.snbt"
        path.write_text(git_text(commit, relative), encoding="utf-8")
        return parse_language_snbt(path)


@lru_cache(maxsize=1)
def merged_english(instance: Path) -> dict:
    """게임이 실제로 읽는 병합본 영어를 한 번만 읽어요."""
    return parse_language_snbt(merged_locale_file(instance, "en_us"))


def verify_quests(name: str, scope: dict, instance: Path, record) -> int:
    english_files = {
        relative.removesuffix("_merged"): path
        for relative, path in split_locale_files(instance, "en_us").items()
    }
    manual = json.loads(MANUAL_OVERRIDES.read_text(encoding="utf-8"))
    revision_root = REREVIEW_ROOT / name / "quests"
    keys = 0
    for relative in scope.get("quest_files", []):
        added = added_quest_english(relative)
        english = with_added_english(
            relative, parse_language_snbt(english_files[relative])
        )
        # 새로 넣은 키의 영어 원문은 게임이 읽는 병합본 영어와 같아야 해요.
        if added:
            merged = merged_english(instance)
            if any(
                english[key] != source or merged.get(key) != source
                for key, source in added.items()
            ):
                raise ValueError(f"{relative}: 추가한 키의 영어 원문이 현재와 달라요")
            record(merged_locale_file(instance, "en_us"), instance, "instance")
        output_path = OUTPUT / QUEST_LANG / relative
        current = parse_language_snbt(output_path)
        baseline = git_language_snbt(
            scope["baseline_commit"], f"{QUEST_LANG}/{relative}"
        )
        if set(current) != set(baseline) | set(added):
            raise ValueError(f"{relative}: 기준 대비 퀘스트 키가 추가·삭제됐어요")
        if set(current) - set(english):
            raise ValueError(f"{relative}: 현재 영어에 없는 키가 있어요")
        for key, value in current.items():
            items = value if isinstance(value, list) else [value]
            if any("\n" in item for item in items):
                raise ValueError(f"{relative}:{key}: 실제 줄바꿈 문자가 들어 있어요")
            ignored = VALIDATION_ERROR_EXCEPTIONS.get(key, set())
            errors = [
                error
                for error in validate_value(key, english[key], value)
                if not any(error.endswith(reason) for reason in ignored)
            ]
            if errors:
                raise ValueError("; ".join(errors))
            if value != baseline.get(key) and manual.get(key) != value:
                raise ValueError(f"{relative}:{key}: 8.1 수동 검수 목록과 불일치")
            keys += 1
        stem = Path(relative).stem
        revision_path = revision_root / f"{stem}.json"
        if revision_path.is_file():
            for key, value in json.loads(
                revision_path.read_text(encoding="utf-8")
            ).items():
                if current.get(key) != value:
                    raise ValueError(f"{relative}:{key}: 수정본과 산출물 불일치")
            record(revision_path, PROJECT_ROOT, "project")
        record(english_files[relative], instance, "instance")
        record(output_path, OUTPUT, "output")
    return keys


def verify_languages(scope: dict, record) -> int:
    keys = 0
    for namespace in scope.get("language_namespaces", []):
        relative = f"{PACK_ASSETS}/{namespace}/lang/ko_kr.json"
        current = json.loads((OUTPUT / relative).read_text(encoding="utf-8"))
        # 한국어 파일이 없던 모드는 기준 커밋에 파일이 없으므로 모든 키를 새 키로 봐요.
        baseline = (
            {}
            if namespace in scope.get("new_language_namespaces", [])
            else json.loads(git_text(scope["baseline_commit"], relative))
        )
        # 새 키는 뒤에만 붙고, 번역 전 영어 원문을 기준으로 같은 검사를 받아요.
        added = {
            key: value
            for key, value in added_language_english(namespace).items()
            if key not in baseline
        }
        baseline.update({key: added[key] for key in current if key in added})
        if list(current) != list(baseline) or not set(added) <= set(current):
            raise ValueError(f"{namespace}: 기준 대비 키 목록·순서가 바뀌었어요")
        for key, value in current.items():
            old = baseline[key]
            if not isinstance(value, str):
                # 텍스트 컴포넌트 목록 같은 비문자열 값은 기준과 같을 때만 허용해요.
                if value != old:
                    raise ValueError(
                        f"{namespace}:{key}: 문자열이 아닌 값이 바뀌었어요"
                    )
                keys += 1
                continue
            if sorted(PLACEHOLDER_RE.findall(value)) != sorted(
                PLACEHOLDER_RE.findall(old)
            ):
                raise ValueError(f"{namespace}:{key}: 자리표시자 불일치")
            if sorted(FORMAT_RE.findall(value)) != sorted(FORMAT_RE.findall(old)):
                raise ValueError(f"{namespace}:{key}: 서식 코드 불일치")
            keys += 1
        record(OUTPUT / relative, OUTPUT, "output")
    return keys


def same_guide_shape(new: object, old: object, where: str) -> None:
    """가이드 JSON은 구조와 문자열 밖의 값이 같고, 문자열의 서식 태그가 같아야 해요."""
    if isinstance(old, dict):
        if not isinstance(new, dict) or list(new) != list(old):
            raise ValueError(f"{where}: 가이드 필드 구성이 바뀌었어요")
        for key in old:
            same_guide_shape(new[key], old[key], f"{where}.{key}")
    elif isinstance(old, list):
        if not isinstance(new, list) or len(new) != len(old):
            raise ValueError(f"{where}: 가이드 목록 길이가 바뀌었어요")
        for index, (child, base) in enumerate(zip(new, old)):
            same_guide_shape(child, base, f"{where}[{index}]")
    elif isinstance(old, str):
        if not isinstance(new, str):
            raise ValueError(f"{where}: 가이드 값 자료형이 바뀌었어요")
        for pattern in (PATCHOULI_TAG_RE, FORMAT_RE):
            if pattern.findall(new) != pattern.findall(old):
                raise ValueError(f"{where}: 가이드 서식 태그 불일치")
    elif new != old:
        raise ValueError(f"{where}: 문자열이 아닌 가이드 값이 바뀌었어요")


def guide_tags(text: str) -> list[str]:
    """태그 목록을 돌려줘요. 번역할 수 있는 링크·설정 태그의 보이는 글은 비교에서 빼요."""
    return [
        MANUAL_VISIBLE_RE.sub(lambda match: match.group(1) or match.group(2), tag)
        for tag in TAG_RE.findall(text)
    ]


def markdown_guide_errors(
    new: str, old: str, where: str, expected_numbers: list[str] | None = None
) -> list[str]:
    """GuideME 가이드는 문장만 바뀌고 태그·코드·링크·제목·숫자·front matter는 그대로여야 해요.

    기준 한국어의 본문이 영어 원문과 다른 글이었던 파일은 범위의 `guide_number_exceptions`에
    영어 원문의 숫자 목록을 적어 두고, 기준 대신 그 목록과 같은지 확인해요.
    """
    new = new.replace("\r\n", "\n")
    old = old.replace("\r\n", "\n")
    errors = []
    if guide_tags(new) != guide_tags(old):
        errors.append(f"{where}: 태그가 기준과 달라요")
    new_meta = FRONT_MATTER_RE.match(new)
    old_meta = FRONT_MATTER_RE.match(old)
    if bool(new_meta) != bool(old_meta) or (
        old_meta
        and NAVIGATION_TITLE_RE.sub("", new_meta.group(1))
        != NAVIGATION_TITLE_RE.sub("", old_meta.group(1))
    ):
        errors.append(f"{where}: 제목 밖의 front matter가 바뀌었어요")
    for label, pattern in (
        ("인라인 코드", INLINE_CODE_RE),
        ("링크", LINK_TARGET_RE),
        ("이미지", IMAGE_TARGET_RE),
        ("제목 단계", HEADING_RE),
    ):
        if pattern.findall(new) != pattern.findall(old):
            errors.append(f"{where}: {label}가 기준과 달라요")
    numbers = (
        NUMBER_RE.findall(old) if expected_numbers is None else list(expected_numbers)
    )
    if sorted(NUMBER_RE.findall(new)) != sorted(numbers):
        errors.append(f"{where}: 숫자가 기준과 달라요")
    if new.count("\n---\n") != old.count("\n---\n"):
        errors.append(f"{where}: 수평선 개수가 기준과 달라요")
    return errors


def expected_guide_numbers(scope: dict, relative: str) -> list[str] | None:
    """영어 원문의 숫자로 확인할 가이드면 그 목록을, 아니면 None을 돌려줘요."""
    exception = scope.get("guide_number_exceptions", {}).get(relative)
    return None if exception is None else exception["numbers"]


def english_guide_errors(
    new: object, english: object, where: str, translatable: bool
) -> list[str]:
    """가이드 JSON이 영어 원문과 구조가 같고, 번역하는 필드 밖의 값과 서식 태그가 같은지 봐요."""
    if type(new) is not type(english):
        return [f"{where}: 가이드 값 자료형이 원문과 달라요"]
    if isinstance(english, dict):
        if list(new) != list(english):
            return [f"{where}: 가이드 필드 구성이 원문과 달라요"]
        return [
            error
            for key in english
            for error in english_guide_errors(
                new[key],
                english[key],
                f"{where}.{key}",
                translatable or key in GUIDE_TEXT_FIELDS,
            )
        ]
    if isinstance(english, list):
        if len(new) != len(english):
            return [f"{where}: 가이드 목록 길이가 원문과 달라요"]
        return [
            error
            for index, (child, source) in enumerate(zip(new, english))
            for error in english_guide_errors(
                child, source, f"{where}[{index}]", translatable
            )
        ]
    if not isinstance(english, str) or not translatable:
        return [] if new == english else [f"{where}: 번역하지 않는 값이 바뀌었어요"]
    # 툴팁 태그 안의 글은 화면에 보이므로 번역하고, 태그 순서는 어순에 따라 바뀔 수 있어요.
    marks = [
        sorted(PATCHOULI_MARK_RE.findall(PATCHOULI_TOOLTIP_RE.sub("$(t:)", text)))
        for text in (new, english)
    ]
    return [] if marks[0] == marks[1] else [f"{where}: 서식 태그가 원문과 달라요"]


def mdx_guide_errors(new: str, english: str, where: str) -> list[str]:
    """mdx 가이드는 영어 원문과 링크·태그·제목·목록·코드·숫자·문서 정보가 같아야 해요."""
    new = new.replace("\r\n", "\n")
    english = english.replace("\r\n", "\n")
    errors = [
        f"{where}: {label}가 원문과 달라요"
        for label, pattern in (*MDX_PATTERNS, ("숫자", NUMBER_RE))
        if sorted(pattern.findall(new)) != sorted(pattern.findall(english))
    ]
    metas = [MDX_FRONT_MATTER_RE.match(text) for text in (new, english)]
    if bool(metas[0]) != bool(metas[1]):
        errors.append(f"{where}: front matter가 없어졌거나 새로 생겼어요")
    elif metas[1]:
        # 정보 상자(custom)의 항목 이름과 값은 화면에 보이므로 번역하고, 줄 수만 확인해요.
        kept = [
            [
                "" if line.startswith(("title:", "    ")) else line
                for line in meta.group(1).split("\n")
            ]
            for meta in metas
        ]
        if kept[0] != kept[1]:
            errors.append(f"{where}: 제목 밖의 front matter가 원문과 달라요")
    return errors


def jar_guide_files() -> set[str]:
    """영어 원문과 직접 비교하는 가이드예요. 앞선 계열도 기준 커밋과의 비교를 여기에 맡겨요."""
    return {
        relative
        for _, scope in families()
        for root in scope.get("guide_roots", {}).values()
        if "jar" in root
        for relative in scope["guide_files"]
        if relative.startswith(f"{root['output']}/")
    }


def verify_jar_guides(scope: dict, instance: Path, record) -> None:
    """범위에 JAR 이름을 적은 가이드는 기준 커밋 대신 설치된 영어 원문과 비교해요."""
    for root in scope.get("guide_roots", {}).values():
        if "jar" not in root:
            continue
        # 책 하나를 여러 모드 JAR이 나눠 담으면 JAR 이름을 목록으로 적어요.
        patterns = root["jar"] if isinstance(root["jar"], list) else [root["jar"]]
        targets = {
            f"{root['english']}/{relative.removeprefix(root['output'] + '/')}"
            for relative in scope["guide_files"]
            if relative.startswith(f"{root['output']}/")
        }
        sources: dict[str, bytes] = {}
        for pattern in patterns:
            jars = sorted((instance / "mods").glob(pattern))
            if len(jars) != 1:
                raise ValueError(f"{pattern}: 원본 JAR {len(jars)}개")
            with zipfile.ZipFile(jars[0]) as archive:
                for name in archive.namelist():
                    if name not in targets:
                        continue
                    if name in sources:
                        raise ValueError(f"{name}: 원문이 여러 JAR에 있어요")
                    sources[name] = archive.read(name)
        errors = []
        for relative in scope["guide_files"]:
            if not relative.startswith(f"{root['output']}/"):
                continue
            inner = relative.removeprefix(f"{root['output']}/")
            english = sources[f"{root['english']}/{inner}"].decode("utf-8-sig")
            path = OUTPUT / relative
            text = path.read_text(encoding="utf-8")
            if relative.endswith(".mdx"):
                errors += mdx_guide_errors(text, english, relative)
            else:
                errors += english_guide_errors(
                    json.loads(text),
                    json.loads(english),
                    relative,
                    inner.endswith("_meta.json"),
                )
            record(path, OUTPUT, "output")
        if errors:
            raise ValueError("\n".join(errors))


def sfml_code(text: str) -> list[str]:
    """SFM 예제에서 번역할 수 있는 주석과 이름을 지운 나머지 코드를 돌려줘요."""
    lines = (re.sub(r"--.*$", "--", line) for line in text.splitlines())
    return [re.sub(r'(?i)^(\s*name\s+)".*"', r'\1""', line) for line in lines]


def verify_guides(scope: dict, instance: Path, record) -> int:
    verify_jar_guides(scope, instance, record)
    jar_checked = jar_guide_files()
    files = 0
    for relative in scope.get("guide_files", []):
        if relative in jar_checked:
            files += 1
            continue
        path = OUTPUT / relative
        text = path.read_text(encoding="utf-8")
        baseline = git_text(scope["baseline_commit"], relative)
        if relative.endswith((".md", ".txt")):
            errors = markdown_guide_errors(
                text, baseline, relative, expected_guide_numbers(scope, relative)
            )
            if errors:
                raise ValueError("\n".join(errors))
        elif relative.endswith(".sfml"):
            if sfml_code(text) != sfml_code(baseline):
                raise ValueError(f"{relative}: 주석·이름 밖의 코드가 바뀌었어요")
        else:
            same_guide_shape(json.loads(text), json.loads(baseline), relative)
        record(path, OUTPUT, "output")
        files += 1
    return files


def verify_new_guides(scope: dict, instance: Path, record) -> int:
    """한국어가 없던 안내서는 현재 원문과 번역으로 다시 만든 내용과 같아야 해요."""
    listed = scope.get("new_guide_files", [])
    if not listed:
        return 0
    expected = {
        f"resourcepack/ATM10_Korean/{name}": content
        for name, content in translated_files(instance).items()
    }
    if set(expected) != set(listed):
        raise ValueError(
            f"새 안내서 목록 불일치: {sorted(set(expected) ^ set(listed))}"
        )
    for relative in listed:
        text = (OUTPUT / relative).read_text(encoding="utf-8")
        if text != expected[relative]:
            raise ValueError(f"{relative}: 다시 만든 안내서와 달라요")
        record(OUTPUT / relative, OUTPUT, "output")
    return len(listed)


def verify_new_kubejs(scope: dict, instance: Path, record) -> int:
    """처음 덮어쓰는 파일은 원본에서 적어 둔 표시 문구만 바뀌어야 해요.

    원본이 게임 폴더의 파일이면 이미 적용됐을 수 있어, 원본에도 같은 교체를 한 뒤 비교해요.
    """
    files = scope.get("new_kubejs_files", {})
    for relative, item in files.items():
        if "jar" in item:
            jars = sorted((instance / "mods").glob(item["jar"]))
            if len(jars) != 1:
                raise ValueError(f"{relative}: 원본 JAR {len(jars)}개")
            with zipfile.ZipFile(jars[0]) as archive:
                source = archive.read(relative)
        else:
            source = (instance / "kubejs" / relative).read_bytes()
        for english, korean in item["replacements"].items():
            if source.count(english.encode()) + source.count(korean.encode()) != 1:
                raise ValueError(
                    f"{relative}: 원본에서 {english}을 한 번 찾지 못했어요"
                )
            source = source.replace(english.encode(), korean.encode())
        path = OUTPUT / "overrides/kubejs" / relative
        if path.read_bytes().replace(b"\r\n", b"\n") != source.replace(b"\r\n", b"\n"):
            raise ValueError(f"{relative}: 표시 문구 밖의 내용이 원본과 달라요")
        if path.suffix == ".json":
            json.loads(path.read_text(encoding="utf-8"))
        else:
            subprocess.run(
                ["node", "--check", str(path)], check=True, capture_output=True
            )
        record(path, OUTPUT, "output")
    return len(files)


def verify_kubejs(scope: dict, record) -> int:
    files = 0
    for relative in scope.get("kubejs_files", []):
        path = OUTPUT / "overrides/kubejs" / relative
        text = path.read_text(encoding="utf-8")
        baseline = git_text(scope["baseline_commit"], f"overrides/kubejs/{relative}")
        if JS_STRING_RE.sub("''", text) != JS_STRING_RE.sub("''", baseline):
            raise ValueError(f"{relative}: 문자열 밖의 코드가 바뀌었어요")
        for new, old in zip(JS_STRING_RE.findall(text), JS_STRING_RE.findall(baseline)):
            if sorted(FORMAT_RE.findall(new)) != sorted(FORMAT_RE.findall(old)):
                raise ValueError(f"{relative}: 서식 코드 불일치 {new}")
        subprocess.run(["node", "--check", str(path)], check=True, capture_output=True)
        record(path, OUTPUT, "output")
        files += 1
    return files


def verify(*, evidence_hash=None):
    instance = resolve_source_root()
    before = collect(instance)
    evidence = {}

    def record(path, root, prefix):
        evidence[f"{prefix}/{path.relative_to(root).as_posix()}"] = sha256(path)
        if evidence_hash:
            evidence_hash(path, root, prefix)

    counts = {}
    try:
        for name, scope in families():
            quest_keys = verify_quests(name, scope, instance, record)
            language_keys = verify_languages(scope, record)
            kubejs_files = verify_kubejs(scope, record)
            kubejs_files += verify_new_kubejs(scope, instance, record)
            guide_files = verify_guides(scope, instance, record)
            guide_files += verify_new_guides(scope, instance, record)
            record(REREVIEW_ROOT / name / "scope.json", PROJECT_ROOT, "project")
            counts[f"quality_rereview_{name}"] = {
                "language_keys": language_keys,
                "quest_keys": quest_keys,
                "kubejs_files": kubejs_files,
                "guide_files": guide_files,
            }
        record(MANUAL_OVERRIDES, PROJECT_ROOT, "project")
        return {
            "status": "passed",
            "counts": counts,
            "instance_unchanged": True,
            "evidence_sha256": evidence,
        }
    finally:
        if before != collect(instance):
            raise ValueError("검증 중 인스턴스 파일 목록·크기·수정 시각 변경")


if __name__ == "__main__":
    result = verify()
    report = PROJECT_ROOT / "versions/8.1/reports/quality_rereview_validation.json"
    report.write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result["counts"], ensure_ascii=False))
