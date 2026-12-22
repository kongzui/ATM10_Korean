#!/usr/bin/env python3
"""한국어가 비어 있던 언어 키의 새 번역을 검증하고 리소스팩 산출물에 합친다.

원본 JAR은 읽기만 한다. 번역은 `working/missing_translation/lang/<네임스페이스>.json`에
`{"키": "한국어"}`로 보관한다. 이미 검수한 산출물의 다른 키는 바꾸지 않는다.
"""

from __future__ import annotations

import argparse
import io
import json
import re
import zipfile
from pathlib import Path

from audit_mod_language_rebase import LANG_RE
from audit_mod_language_rebase import OUTPUT_ASSETS
from audit_mod_language_rebase import load_output
from audit_mod_language_rebase import select_language_jars
from audit_mod_language_rebase import validation_errors
from local_paths import resolve_source_root

PROJECT_ROOT = Path(__file__).resolve().parents[1]
WORK_ROOT = PROJECT_ROOT / "working/missing_translation/lang"
HANGUL_RE = re.compile("[가-힣]")
# 언어 키가 아니라 문구 자체를 키로 쓰는 항목(Patchouli 책 이름 등)의 원문 확인용 목록
LITERAL_KEYS = PROJECT_ROOT / "working/missing_translation/literal_keys.json"
# 뜻을 옮기지 않고 원문을 그대로 두는 키와 이유
KEEP_ENGLISH = PROJECT_ROOT / "working/missing_translation/keep_english.json"


def read_languages(archive: zipfile.ZipFile, target: dict[str, dict[str, str]]) -> None:
    """JAR과 그 안에 묶인 JAR의 영어 언어 파일을 네임스페이스별로 합친다."""
    for name in archive.namelist():
        match = LANG_RE.fullmatch(name)
        if match and match.group(2).lower() == "en_us":
            text = archive.read(name).decode("utf-8-sig")
            text = re.sub(r"(?m)^\s*//.*$", "", text)
            value = json.loads(re.sub(r",(\s*})", r"\1", text), strict=False)
            for key, item in value.items():
                if not isinstance(item, str):
                    item = json.dumps(item, ensure_ascii=False)
                target.setdefault(match.group(1).lower(), {})[key] = item
        elif name.startswith("META-INF/") and name.endswith(".jar"):
            with zipfile.ZipFile(io.BytesIO(archive.read(name))) as nested:
                read_languages(nested, target)


def load_english(instance: Path) -> dict[str, dict[str, str]]:
    english: dict[str, dict[str, str]] = {}
    jars, _ = select_language_jars(instance)
    for jar in jars:
        with zipfile.ZipFile(jar) as archive:
            read_languages(archive, english)
    return english


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("namespaces", nargs="*", help="생략하면 작업 폴더 전체")
    parser.add_argument("--english-cache", type=Path, help="미리 모은 영어 JSON(EN)")
    parser.add_argument("--write-output", action="store_true")
    args = parser.parse_args()
    if args.english_cache:
        english = load_json(args.english_cache)["EN"]
    else:
        english = load_english(resolve_source_root(None))
    literals = load_json(LITERAL_KEYS)
    keep = load_json(KEEP_ENGLISH)
    failed = False
    names = args.namespaces or sorted(path.stem for path in WORK_ROOT.glob("*.json"))
    for namespace in names:
        korean = load_json(WORK_ROOT / f"{namespace}.json")
        source = {
            key: value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
            for key, value in english.get(namespace, {}).items()
        }
        source |= literals.get(namespace, {})
        output = load_output(namespace)
        errors = validation_errors(namespace, source, korean)
        errors += [f"{namespace}:{key}: 원문에 없는 키" for key in set(korean) - set(source)]
        for key, value in korean.items():
            words = re.sub(r"%(?:\d+\$)?[-\d.]*[a-zA-Z]|[§&].", "", source.get(key, ""))
            if (
                re.search(r"[A-Za-z]{2}", words)
                and not HANGUL_RE.search(value)
                and key not in keep.get(namespace, {})
            ):
                errors.append(f"{namespace}:{key}: 한글이 없음 → {value!r}")
        missing = [key for key in source if key not in korean and key not in output]
        print(f"{namespace}: 새 값 {len(korean)}, 남은 누락 {len(missing)}, 오류 {len(errors)}")
        for error in errors[:40]:
            print("  " + error)
        for key in missing[:10]:
            print(f"  누락 {key}")
        failed |= bool(errors or missing)
        if args.write_output and not errors:
            merged = output | korean
            order = [key for key in source if key in merged]
            if output:
                order = [*output, *(key for key in order if key not in output)]
            path = OUTPUT_ASSETS / namespace / "lang/ko_kr.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(
                json.dumps({key: merged[key] for key in order}, ensure_ascii=False, indent=2)
                + "\n",
                encoding="utf-8",
                newline="\n",
            )
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
