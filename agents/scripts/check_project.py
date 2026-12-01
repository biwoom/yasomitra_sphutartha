#!/usr/bin/env python3
"""Check the current Yaśomitra Markdown editions or their local links."""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from functools import cache
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

from extract_chapter import BoundaryError, DEFAULT_XML, ROMANS, chapter_number, locate_chapter, read_tei

ROOT = Path(__file__).resolve().parents[2]
EDITIONS = {"draft": "1st-draft", "academic": "2nd-academic", "public": "3rd-public"}
BASELINE_REVIEWED = range(1, 5)
UNIT = re.compile(r'^<a id="(unit-[^"]+)"></a>[ \t]*$', re.M)
ANCHOR = re.compile(r'\b(?:id|name)=["\']([^"\']+)["\']')
SOURCE = re.compile(r"^```original[ \t]*\n(.*?)^\s*```[ \t]*$", re.M | re.S)
KOREAN = re.compile(r"^\*\*한국어 번역\*\*[ \t]*$", re.M)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*$", re.M | re.S)
LINK = re.compile(r'(?<!\\)\]\((?:<([^>\n]+)>|([^\s()]+))(?=[ )])|\b(?:href|src)=["\']([^"\'\n]+)["\']')
DEFINITION = re.compile(r"^\[\^([^\]\n]+)\]:", re.M)
REFERENCE = re.compile(r"(?<!\\)\[\^([^\]\n]+)\](?!:)")


def name(path: Path) -> str:
    return unicodedata.normalize("NFC", path.relative_to(ROOT).as_posix())


def normalize_source(text: str) -> str:
    # These are the position markers used by the supplied GRETIL transcription.
    text = re.sub(r"\[Tib\.[^\]]*\]|\(?Abhidh-k-vy\s+\d+\)?", "", text)
    return "".join(text.split())


def find_links(text: str):
    for match in LINK.finditer(text):
        value = next(part for part in match.groups() if part is not None)
        parts = urlsplit(value)
        if not parts.scheme and not parts.netloc:
            yield unquote(parts.path), unquote(parts.fragment)


def local_target(path: Path, link: str) -> Path:
    return (path.parent / link).resolve() if link else path


@cache
def markdown(path: Path) -> str:
    return path.read_text(encoding="utf-8")


@cache
def anchors(path: Path) -> set[str]:
    body = FENCE.sub("", markdown(path)) if path.suffix == ".md" else markdown(path)
    ids = set(ANCHOR.findall(body))
    if path.suffix == ".md":
        count: Counter[str] = Counter()
        for heading in re.findall(r"^#{1,6}\s+(.+?)[ \t]*#*[ \t]*$", body, re.M):
            slug = "".join(c for c in heading.lower() if c.isalnum() or c in " _-")
            slug = slug.replace(" ", "-")
            ids.add(slug if count[slug] == 0 else f"{slug}-{count[slug]}")
            count[slug] += 1
    return ids


@cache
def line_count(path: Path) -> int:
    with path.open(encoding="utf-8") as stream:
        return sum(1 for _ in stream)


def fragment_exists(path: Path, fragment: str) -> bool:
    lines = re.fullmatch(r"L(\d+)(?:-L(\d+))?", fragment)
    if lines and path.suffix in {".md", ".xml", ".html", ".tsv", ".txt"}:
        start = int(lines[1])
        end = int(lines[2]) if lines[2] else start
        return 1 <= start <= end <= line_count(path)
    return path.suffix not in {".md", ".html"} or fragment in anchors(path)


def duplicates(items):
    return [item for item, count in Counter(items).items() if count > 1]


def check_links(paths: list[Path]) -> tuple[int, list[str]]:
    errors = []
    checked = 0
    for path in paths:
        body = FENCE.sub("", markdown(path)) if path.suffix == ".md" else markdown(path)
        for link, fragment in set(find_links(body)):
            checked += 1
            target = local_target(path, link)
            if link.startswith("/") or not target.is_relative_to(ROOT):
                errors.append(f"{name(path)}: 경로가 저장소 밖을 가리킴: {link}")
            elif not target.exists():
                errors.append(f"{name(path)}: 대상 없음: {link}")
            elif fragment and not fragment_exists(target, fragment):
                errors.append(f"{name(path)}: 앵커 없음: {link}#{fragment}")
    return checked, sorted(errors)


@dataclass
class Unit:
    id: str
    path: Path
    text: str
    original: str | None


def unit_documents(folder: Path, stage: str) -> list[Path]:
    pattern = r"^Yasomitra_.*?_(?:0[1-9]|[1-9]\d)_" if stage == "draft" else r"^(?:\d{2}|[A-D])-"
    return sorted(path.resolve() for path in folder.glob("*.md") if re.match(pattern, path.name))


def read_units(path: Path, stage: str, errors: list[str]) -> list[Unit]:
    body = markdown(path)
    location = name(path)
    visible = FENCE.sub("", body)
    markup = ANCHOR.findall(visible)
    definitions = DEFINITION.findall(visible)
    for label in duplicates(markup):
        errors.append(f"{location}: 앵커 중복: {label}")
    for label in duplicates(definitions):
        errors.append(f"{location}: 각주 정의 중복: {label}")
    references = set(REFERENCE.findall(visible))
    for label in sorted(references ^ set(definitions)):
        errors.append(f"{location}: 각주 참조와 정의 불일치: {label}")

    matches = list(UNIT.finditer(body))
    if not matches:
        errors.append(f"{location}: 대역 단위 없음")
    if stage != "public" and len(SOURCE.findall(body)) != len(matches):
        errors.append(f"{location}: 원문 블록 수와 대역 수 불일치")
    result = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(body)
        text = body[match.end():end]
        original = None
        if stage == "public":
            heading = re.search(r"^#{2,3} .+\n", text, re.M)
            content = text[heading.end():] if heading else ""
            content = re.split(r"^\[(?:학술본|2차 학술본)|^<a |^#{1,6} |^\[\^", content, maxsplit=1, flags=re.M)[0]
        else:
            source = SOURCE.search(text)
            korean = KOREAN.search(text)
            if not source or not korean or source.end() > korean.start():
                errors.append(f"{location}#{match[1]}: 범어 원문과 한국어 번역 표지 확인 필요")
                continue
            original = source[1]
            content = re.split(r"^<a |^#{1,6} |^---[ \t]*$|^\[\^|^<details", text[korean.end():], maxsplit=1, flags=re.M)[0]
            if not original.strip():
                errors.append(f"{location}#{match[1]}: 빈 원문")
        if not content.strip():
            errors.append(f"{location}#{match[1]}: 빈 한국어 번역")
        result.append(Unit(match[1], path, text, original))
    return result


def edition(chapter: int, stage: str, errors: list[str]) -> list[Unit]:
    folder = ROOT / "translations" / EDITIONS[stage] / f"chapter_{chapter:02d}"
    files = unit_documents(folder, stage)
    if not files:
        errors.append(f"{name(folder)}: 본문 파일 없음")
        return []

    if stage == "draft":
        toc_files = sorted(folder.glob("*_00_*.md"))
    else:
        toc_files = [folder / ("감수현황.md" if stage == "academic" else "README.md")]
    if len(toc_files) != 1 or not toc_files[0].is_file():
        errors.append(f"{name(folder)}: 품별 차례 파일 확인 필요")
        order = files
    else:
        toc = toc_files[0].resolve()
        catalog = markdown(toc)
        if stage == "public":
            catalog = "\n".join(line for line in catalog.splitlines() if line.startswith("|"))
        by_name = {name(path): path for path in files}
        destinations = (local_target(toc, link) for link, _ in find_links(catalog) if link)
        directory_keys = (name(path) for path in destinations if path.is_relative_to(ROOT))
        order = list(dict.fromkeys(by_name[key] for key in directory_keys if key in by_name))
        if set(order) != set(files):
            missing = ", ".join(name(p).rsplit("/", 1)[-1] for p in files if p not in order)
            errors.append(f"{name(toc)}: 차례에서 빠진 본문: {missing}")
            order.extend(p for p in files if p not in order)

    units = [unit for path in order for unit in read_units(path, stage, errors)]
    first = r"unit-[a-d]\d{3}(?:-\d{2})?" if chapter == 1 else rf"unit-{ROMANS[chapter].lower()}-\d{{2}}-\d{{3}}"
    for unit in units:
        if not re.fullmatch(first, unit.id):
            errors.append(f"{name(unit.path)}: 품의 대역 ID 형식과 다름: {unit.id}")
    for uid in duplicates(u.id for u in units):
        errors.append(f"{name(folder)}: 대역 ID 중복: {uid}")
    if stage == "academic":
        for note in ("교정기록.md", "용어검토.md"):
            if not (folder / note).is_file():
                errors.append(f"{name(folder)}: 품별 기록 없음: {note}")
    return units


def compare_edition(draft: list[Unit], other: list[Unit], stage: str, errors: list[str]) -> None:
    if [u.id for u in draft] != [u.id for u in other]:
        errors.append(f"{stage}: 초고와 대역 ID 배열이 다름")
    if stage == "academic":
        originals = {u.id: u.original for u in draft}
        for unit in other:
            if unit.id in originals and originals[unit.id] != unit.original:
                errors.append(f"{name(unit.path)}#{unit.id}: 초고의 원문 블록과 다름")


def stage_chapters(stage: str):
    if stage in {"all", "draft"}:
        return range(1, 10)
    base = ROOT / "translations" / EDITIONS[stage]
    return [number for number in range(1, 10)
            if number in BASELINE_REVIEWED or unit_documents(base / f"chapter_{number:02d}", stage)]


def check_corpus(chapters, stage: str) -> tuple[list[str], list[str]]:
    _, _, blocks = read_tei(DEFAULT_XML)
    summaries, errors = [], []
    for chapter in chapters:
        before = len(errors)
        draft = edition(chapter, "draft", errors)
        if draft and [u.id for u in draft] != sorted(u.id for u in draft):
            errors.append("draft: 품의 대역 ID가 순서대로 놓이지 않음")
        scope = locate_chapter(blocks, chapter)
        selected = blocks[scope["start_index"]:scope["end_index_inclusive"] + 1]
        source = normalize_source("\n".join(b["sanskrit"] for b in selected))
        manuscript = normalize_source("\n".join(u.original or "" for u in draft))
        if source != manuscript:
            start = next((i for i, (x, y) in enumerate(zip(source, manuscript)) if x != y), min(len(source), len(manuscript)))
            errors.append(f"GRETIL과 초고의 정규화한 범어 불일치 (문자 {start + 1}, "
                          f"GRETIL {len(source)}자, 초고 {len(manuscript)}자)")
        counts = [f"1차 {len(draft)}"]
        academic, public = [], []
        for edition_stage in ("academic", "public"):
            folder = ROOT / "translations" / EDITIONS[edition_stage] / f"chapter_{chapter:02d}"
            exists = bool(unit_documents(folder, edition_stage))
            required = edition_stage == stage or (edition_stage == "academic" and stage == "public")
            if stage != "draft" and (required or (stage == "all" and (chapter in BASELINE_REVIEWED or exists))):
                units = edition(chapter, edition_stage, errors)
                compare_edition(draft, units, edition_stage, errors)
                if edition_stage == "academic":
                    academic = units
                else:
                    public = units
                counts.append(f'{"2차" if edition_stage == "academic" else "3차"} {len(units)}')
        academic_paths = {u.id: name(u.path) for u in academic}
        for unit in public:
            citations = [local_target(unit.path, link) for link, fragment in find_links(unit.text)
                         if fragment == unit.id]
            if not any(target.is_relative_to(ROOT) and name(target) == academic_paths.get(unit.id)
                       for target in citations):
                errors.append(f"{name(unit.path)}#{unit.id}: 같은 ID의 학술본 연결 없음")
        errors[before:] = [f"{ROMANS[chapter]}: {error}" for error in errors[before:]]
        summaries.append(f'{ROMANS[chapter]} · {", ".join(counts)} · {"확인 필요" if len(errors) != before else "통과"}')
    return summaries, errors


def link_files(values: list[Path]) -> list[Path]:
    roots = values or [ROOT / part for part in ("README.md", "AGENTS.md", "docs", "agents", "translations")]
    if values and any(not path.exists() or not path.resolve().is_relative_to(ROOT) for path in values):
        raise ValueError("존재하는 저장소 내부 경로를 지정하세요.")
    paths = [file.resolve() for path in roots
             for file in (path.rglob("*") if path.is_dir() else [path])
             if file.suffix in {".md", ".html"}
             and (values or not {"work", "sources", "outputs"}.intersection(file.relative_to(ROOT).parts))]
    if not paths or any(not p.is_file() or not p.is_relative_to(ROOT) for p in paths):
        raise ValueError("저장소 안의 Markdown·HTML 파일 또는 해당 폴더를 지정하세요.")
    return sorted(set(paths))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    corpus = commands.add_parser("corpus", help="Check source, units and edition alignment")
    corpus.add_argument("--chapter", type=chapter_number)
    corpus.add_argument("--stage", choices=("all", *EDITIONS), default="all")
    links = commands.add_parser("links", help="Check local Markdown/HTML links and anchors")
    links.add_argument("paths", type=Path, nargs="*")
    args = parser.parse_args()
    try:
        if args.command == "corpus":
            summaries, errors = check_corpus([args.chapter] if args.chapter else stage_chapters(args.stage), args.stage)
            print("\n".join(summaries))
        else:
            checked, errors = check_links(link_files(args.paths))
            print(f"로컬 링크 {checked:,}개 검사 · 문제 {len(errors)}개")
        for error in errors:
            print(error, file=sys.stderr)
        return 1 if errors else 0
    except (OSError, ET.ParseError, BoundaryError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
