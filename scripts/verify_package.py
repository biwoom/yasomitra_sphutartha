#!/usr/bin/env python3
"""Verify this handoff's integrity and structural/textual consistency, not meaning.

Uses only Python's standard library. No network, credentials, or local app needed.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

from extract_chapter import BoundaryError, chapter_number, locate_chapter, norm, read_tei, sha256_file

DEFAULT_COUNTS = {1: 177, 2: 247, 3: 150}
MANIFEST = "references/PACKAGE_MANIFEST.json"
LIMITATIONS = [
    "A pass certifies the checks described here against the supplied files; it does not judge translation meaning, speaker attribution, doctrinal correctness, or textual emendations.",
    "Source coverage means the observed title-to-colophon range in this electronic XML, not completeness against manuscripts or independent editions.",
    "Markdown validation supports the generated document format: explicit HTML anchors, inline links, footnotes, blockquotes, and fenced original blocks. External URLs are not contacted.",
    "The manifest is a local inventory, not a digital signature. Updating both a file and its recorded hash changes the baseline.",
]


class Report:
    def __init__(self, structure_only: bool):
        self.data = {"schema_version": 1, "mode": "structure_only" if structure_only else "full",
                     "generated_at_utc": datetime.now(timezone.utc).isoformat(),
                     "errors": [], "warnings": [], "chapters": [], "checks": {},
                     "limitations": list(LIMITATIONS)}
        if structure_only:
            self.data["limitations"].append("Manifest hashes, sizes, and inventory coverage were deliberately NOT checked.")

    def error(self, code: str, message: str, path: str = "") -> None:
        self.data["errors"].append({"code": code, "path": path, "message": message})

    def warning(self, code: str, message: str, path: str = "") -> None:
        self.data["warnings"].append({"code": code, "path": path, "message": message})

    def finish(self) -> dict:
        self.data["ok"] = not self.data["errors"]
        self.data["status"] = ("failed" if not self.data["ok"] else
                               "structure_checks_passed" if self.data["mode"] == "structure_only" else "checks_passed")
        return self.data


def path_key(path: PurePosixPath) -> str:
    """Compare filenames using the same Unicode form on macOS and elsewhere."""
    return unicodedata.normalize("NFC", path.as_posix())


def safe_relative(root: Path, value: str) -> Path:
    if not isinstance(value, str) or not value or "\\" in value:
        raise ValueError("Expected a nonempty POSIX-style relative path.")
    relative = PurePosixPath(value)
    if relative.is_absolute() or PureWindowsPath(value).drive or ".." in relative.parts:
        raise ValueError("Absolute paths and parent traversal are not allowed.")
    target = (root / value).resolve()
    if not target.is_relative_to(root.resolve()):
        raise ValueError("The path resolves outside the package.")
    return target


def display_path(root: Path, path: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.name


def read_json(path: Path, report: Report, root: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        report.error("json_read", str(exc), display_path(root, path))
        return None


def validate_manifest(root: Path, report: Report) -> None:
    path = root / MANIFEST
    manifest = read_json(path, report, root)
    if not isinstance(manifest, dict) or not isinstance(manifest.get("files"), list):
        report.error("manifest_schema", "Manifest must contain a files array.", MANIFEST)
        return
    excluded = {MANIFEST}
    excluded_values = manifest.get("excluded_paths", [])
    if not isinstance(excluded_values, list):
        report.error("manifest_exclusion", "excluded_paths must be an array.", MANIFEST)
        excluded_values = []
    for value in excluded_values:
        try:
            safe_relative(root, value)
            excluded.add(path_key(PurePosixPath(value)))
        except (ValueError, TypeError) as exc:
            report.error("manifest_exclusion", str(exc), str(value))
    actual_files = {}
    for entry in root.iterdir():
        if entry.name == ".git":
            continue
        for actual in (entry.rglob("*") if entry.is_dir() and not entry.is_symlink() else (entry,)):
            if not actual.is_file() or actual.name == ".DS_Store" or "__pycache__" in actual.parts or actual.suffix == ".pyc":
                continue
            key = path_key(actual.relative_to(root))
            if key in actual_files:
                report.error("manifest_collision", "Two filesystem paths have the same normalized name.", key)
            actual_files[key] = actual

    seen, checked = set(), 0
    for item in manifest["files"]:
        if not isinstance(item, dict):
            report.error("manifest_entry", "Each file entry must be an object.", MANIFEST)
            continue
        value = item.get("path")
        try:
            target = safe_relative(root, value)
            key = path_key(PurePosixPath(value))
            if key in actual_files:
                target = safe_relative(root, actual_files[key].relative_to(root).as_posix())
        except (ValueError, TypeError) as exc:
            report.error("manifest_path", str(exc), str(value))
            continue
        value = key
        if value in seen:
            report.error("manifest_duplicate", "Duplicate file path.", value)
        seen.add(value)
        if value in excluded:
            report.error("manifest_excluded_entry", "An excluded file must not also have a hash entry.", value)
        if not isinstance(item.get("sha256"), str) or not re.fullmatch(r"[0-9a-fA-F]{64}", item["sha256"]):
            report.error("manifest_hash_schema", "Expected a 64-digit SHA-256 hex string.", value)
            continue
        if type(item.get("size_bytes")) is not int or item["size_bytes"] < 0:
            report.error("manifest_size_schema", "Expected a nonnegative integer size_bytes.", value)
            continue
        if not isinstance(item.get("kind"), str) or not item["kind"].strip():
            report.error("manifest_kind", "A nonempty kind is required.", value)
        if not target.is_file():
            report.error("manifest_missing", "Listed file is missing.", value)
            continue
        try:
            actual_size = target.stat().st_size
            actual_hash = sha256_file(target)
        except OSError as exc:
            report.error("manifest_read", str(exc), value)
            continue
        checked += 1
        if actual_size != item["size_bytes"]:
            report.error("size_mismatch", f"Expected {item['size_bytes']} bytes; found {actual_size}.", value)
        if actual_hash != item["sha256"].lower():
            report.error("sha256_mismatch", "File bytes do not match the recorded SHA-256.", value)
    for relative in sorted(actual_files.keys() - seen - excluded):
        report.error("manifest_unlisted", "File is neither inventoried nor explicitly excluded.", relative)
    report.data["checks"]["manifest_files_checked"] = checked
    report.data["checks"]["manifest_excluded_paths"] = sorted(excluded)


def normalize_source(text: str) -> str:
    text = re.sub(r"\[Tib\.[^\]]*\]", "", text)
    text = re.sub(r"\(?Abhidh-k-vy\s+\d+\)?", "", text)
    return norm(text)


def validate_records(value, fields: tuple[str, ...], name: str, report: Report) -> list[dict]:
    if not isinstance(value, list) or not value:
        report.error("record_array", "Expected a nonempty array of records.", name)
        return []
    records = []
    for position, item in enumerate(value):
        if not isinstance(item, dict):
            report.error("record_type", f"Record {position} is not an object.", name)
            continue
        for field in fields:
            if not isinstance(item.get(field), str) or not item[field].strip():
                report.error("empty_field", f"Record {item.get('id', position)!r}: {field} is missing, empty, or not text.", name)
        if isinstance(item.get("id"), str) and item["id"].strip():
            records.append(item)
    for key, count in Counter(item["id"] for item in records).items():
        if count > 1:
            report.error("duplicate_id", f"ID {key} occurs {count} times.", name)
    return records


def fenced_blocks(text: str, report: Report, path: str) -> tuple[list[dict], str]:
    lines = text.splitlines(keepends=True)
    blocks, outside, active = [], [], None
    for number, line in enumerate(lines, 1):
        opening = re.match(r"^ {0,3}(`{3,}|~{3,})([^\n]*)\r?\n?$", line)
        if active is None:
            if opening:
                active = {"marker": opening[1], "info": opening[2].strip(), "lines": [], "line": number}
                outside.append("\n")
            else:
                outside.append(line)
        else:
            close = re.match(r"^ {0,3}([`~]+)\s*$", line)
            if close and close[1][0] == active["marker"][0] and len(close[1]) >= len(active["marker"]):
                active["text"] = "".join(active.pop("lines"))
                blocks.append(active)
                active = None
            else:
                active["lines"].append(line)
            outside.append("\n")
    if active is not None:
        report.error("unclosed_fence", f"Code fence opened on line {active['line']} is not closed.", path)
    return blocks, "".join(outside)


def footnote_definitions(text: str) -> tuple[dict[str, str], list[str]]:
    lines = text.splitlines()
    definitions, duplicates = {}, []
    index = 0
    while index < len(lines):
        match = re.match(r"^\[\^([^\]]+)\]:[ \t]*(.*)$", lines[index])
        if not match:
            index += 1
            continue
        label, content = match[1], [match[2]]
        index += 1
        while index < len(lines) and (not lines[index].strip() or lines[index].startswith("    ") or lines[index].startswith("\t")):
            line = lines[index]
            content.append(line[4:] if line.startswith("    ") else line.lstrip("\t"))
            index += 1
        if label in definitions:
            duplicates.append(label)
        definitions[label] = "\n".join(content).strip()
    return definitions, duplicates


def inline_destinations(text: str):
    """Destinations in this package's inline-link subset; handles URL parentheses."""
    text = re.sub(r"(`+)[^`\n]*\1", "", text)
    for match in re.finditer(r"(?<!\\)\]\(", text):
        position, depth, chars = match.end(), 1, []
        while position < len(text):
            char = text[position]
            if char == "\\" and position + 1 < len(text):
                chars.extend((char, text[position + 1]))
                position += 2
                continue
            if char == "(":
                depth += 1
            elif char == ")":
                depth -= 1
                if not depth:
                    break
            chars.append(char)
            position += 1
        if depth:
            continue
        value = "".join(chars).strip()
        if value.startswith("<") and ">" in value:
            value = value[1:value.index(">")]
        else:
            value = value.split(maxsplit=1)[0] if value else ""
        if value:
            yield re.sub(r"\\([() ])", r"\1", value)


def parse_markdown(path: Path, root: Path, chapter: int, report: Report) -> dict:
    name = display_path(root, path)
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        report.error("markdown_read", str(exc), name)
        return {"path": path, "units": [], "anchors": set(), "toc_anchors": [], "links": [], "definitions": {}, "original_count": 0}
    fences, outside = fenced_blocks(text, report, name)
    anchors_list = re.findall(r'<a\s+id=["\']([^"\']+)["\'][^>]*>', outside)
    for anchor, count in Counter(anchors_list).items():
        if count > 1:
            report.error("duplicate_anchor", f"Anchor {anchor!r} occurs {count} times.", name)
    definitions, duplicates = footnote_definitions(outside)
    for label in duplicates:
        report.error("duplicate_footnote", f"Duplicate definition {label!r}.", name)
    references = set(re.findall(r"(?<!\\)\[\^([^\]\n]+)\](?!:)", outside))
    for label in sorted(references - definitions.keys()):
        report.error("missing_footnote", f"No definition for {label!r}.", name)
    for label in sorted(definitions.keys() - references):
        report.error("unused_footnote", f"Definition {label!r} has no reference.", name)
    unit_matches = list(re.finditer(r'^<a\s+id=["\'](unit-[^"\']+)["\'][^>]*>\s*</a>[ \t]*$', text, re.M))
    units = []
    for index, match in enumerate(unit_matches):
        end = unit_matches[index + 1].start() if index + 1 < len(unit_matches) else len(text)
        chunk = text[match.end():end]
        markers = re.search(r"^\*\*범어 원문\*\*\s*\n(.*?)^\*\*한국어 번역\*\*[ \t]*\n", chunk, re.M | re.S)
        if not markers:
            report.error("unit_markers", f"Missing source/translation markers for {match[1]}.", name)
            continue
        source_section = markers[1].strip()
        if chapter in DEFAULT_COUNTS or source_section.startswith("```original"):
            original = re.fullmatch(r"```original[ \t]*\n(.*?)\n```", source_section, re.S)
            if not original:
                report.error("original_fence", f"Expected one original fence in {match[1]}.", name)
                source = ""
            else:
                source = original[1]
        else:
            source_lines = source_section.splitlines()
            if any(line.strip() and not line.startswith(">") for line in source_lines):
                report.error("source_blockquote", f"Non-quoted text in source block {match[1]}.", name)
            source = re.sub(r"^> ?", "", source_section, flags=re.M)
        rest = chunk[markers.end():]
        translation = re.split(r"(?m)^(?=---[ \t]*$|<a\s+id=|#{1,6}\s|\[\^[^\]]+\]:)", rest, maxsplit=1)[0].strip()
        if not translation:
            report.error("empty_markdown_translation", f"Empty translation for {match[1]}.", name)
        units.append({"anchor": match[1], "sanskrit": norm(source), "translation": norm(translation)})
    marker_count = len(re.findall(r"^\*\*한국어 번역\*\*$", text, re.M))
    if marker_count != len(units):
        report.error("translation_marker_count", f"Found {marker_count} markers but {len(units)} parsed units.", name)
    original_count = sum(block["info"] == "original" for block in fences)
    if chapter in DEFAULT_COUNTS and original_count != len(units):
        report.error("original_count", f"Found {original_count} original fences but {len(units)} units.", name)
    return {"path": path, "units": units, "anchors": set(anchors_list),
            "toc_anchors": [a for a in anchors_list if a.startswith(("section-", "unit-"))],
            "links": list(inline_destinations(outside)), "definitions": definitions,
            "original_count": original_count}


def check_links(documents: list[dict], root: Path, report: Report) -> list[tuple[Path, str]]:
    by_path = {path_key(doc["path"].resolve()): doc for doc in documents}
    toc_links = []
    checked = 0
    for doc in documents:
        for destination in doc["links"]:
            parts = urlsplit(destination)
            if parts.scheme or parts.netloc:
                continue
            try:
                if parts.path.startswith("/"):
                    raise ValueError("Absolute local links are not portable.")
                target = (doc["path"].parent / unquote(parts.path)).resolve() if parts.path else doc["path"].resolve()
                if not target.is_relative_to(root):
                    raise ValueError("Relative link leaves the package.")
            except ValueError as exc:
                report.error("relative_link_path", f"{destination}: {exc}", display_path(root, doc["path"]))
                continue
            checked += 1
            if not target.is_file():
                report.error("relative_link_missing", f"Missing destination: {destination}", display_path(root, doc["path"]))
                continue
            fragment = unquote(parts.fragment)
            if fragment and target.suffix.lower() == ".md":
                target_doc = by_path.get(path_key(target))
                if target_doc is None:
                    try:
                        target_anchors = set(re.findall(r'<a\s+id=["\']([^"\']+)["\']', target.read_text(encoding="utf-8")))
                    except (OSError, UnicodeError) as exc:
                        report.error("relative_link_read", str(exc), display_path(root, target))
                        continue
                else:
                    target_anchors = target_doc["anchors"]
                if fragment not in target_anchors:
                    report.error("relative_link_anchor", f"Missing explicit anchor: {destination}", display_path(root, doc["path"]))
                if not doc["units"] and fragment.startswith(("section-", "unit-")):
                    toc_links.append((target_doc["path"].resolve() if target_doc else target, fragment))
    report.data["checks"]["relative_links_checked"] = report.data["checks"].get("relative_links_checked", 0) + checked
    return toc_links


def check_chapter(root: Path, number: int, expected: int | None, xml_blocks: list[dict] | None, report: Report) -> None:
    work = root / "work" / f"chapter_{number:02}"
    destination = root / "translations" / f"chapter_{number:02}"
    if not work.is_dir() or not destination.is_dir():
        report.error("chapter_directory", f"Missing work or translations directory for chapter {number}.")
        return
    all_path = work / "all_source_units.json"
    source = validate_records(read_json(all_path, report, root), ("id", "sanskrit"), display_path(root, all_path), report)
    if not source:
        return
    ids = [item["id"] for item in source]
    if expected is not None and len(source) != expected:
        report.error("expected_unit_count", f"Chapter {number}: expected {expected} source units; found {len(source)}.", display_path(root, all_path))
    source_files = sorted(work.glob("segment_*_source.json" if number == 1 else "part_[0-9][0-9]_source.json"))
    translation_files = sorted(work.glob("segment_*_translation.json" if number == 1 else "part_[0-9][0-9]_*_translation.json"))
    split_source, translations = [], []
    for path in source_files:
        split_source.extend(validate_records(read_json(path, report, root), ("id", "sanskrit"), display_path(root, path), report))
    for path in translation_files:
        translations.extend(validate_records(read_json(path, report, root), ("id", "title", "speaker", "translation", "note"), display_path(root, path), report))
    if [(item["id"], item.get("sanskrit")) for item in source] != [(item["id"], item.get("sanskrit")) for item in split_source]:
        report.error("source_partition", "Part/segment source files do not reproduce all_source_units.json in order.", display_path(root, work))
    translation_ids = [item["id"] for item in translations]
    for uid, count in Counter(translation_ids).items():
        if count > 1:
            report.error("duplicate_translation_id", f"Translation ID {uid} occurs {count} times across files.", display_path(root, work))
    if set(ids) != set(translation_ids):
        report.error("translation_id_set", f"Missing: {sorted(set(ids) - set(translation_ids))}; extra: {sorted(set(translation_ids) - set(ids))}.", display_path(root, work))
    source_by_id, translation_by_id = {x["id"]: x for x in source}, {x["id"]: x for x in translations}
    raw_path = work / "source_blocks.json"
    raw = read_json(raw_path, report, root)
    if not isinstance(raw, list) or not raw or any(not isinstance(x, dict) or type(x.get("index")) is not int or not isinstance(x.get("sanskrit"), str) for x in raw):
        report.error("source_blocks_schema", "Expected source blocks with integer index and Sanskrit text.", display_path(root, raw_path))
    else:
        raw_indices = [item["index"] for item in raw]
        if len(set(raw_indices)) != len(raw_indices) or raw_indices != sorted(raw_indices):
            report.error("source_block_order", "Source-block indices are duplicated or out of order.", display_path(root, raw_path))
        canonical = norm(" ".join(normalize_source(item["sanskrit"]) for item in raw))
        if canonical != norm(" ".join(item.get("sanskrit", "") for item in source)):
            report.error("source_block_coverage", "Source units do not reproduce the normalized source-block text.", display_path(root, raw_path))
        for item in source:
            indices = item.get("blocks")
            if not isinstance(indices, list) or not indices or any(type(index) is not int or index not in raw_indices for index in indices):
                report.error("unit_block_indices", f"Invalid source-block references for {item['id']}.", display_path(root, all_path))
            else:
                lookup = {block["index"]: block for block in raw}
                indicated_text = norm(" ".join(normalize_source(lookup[index]["sanskrit"]) for index in indices))
                if norm(item.get("sanskrit", "")) not in indicated_text:
                    report.error("unit_block_text", f"Source text for {item['id']} is not contained in its referenced blocks.", display_path(root, all_path))
        if xml_blocks is not None:
            try:
                scope = locate_chapter(xml_blocks, number)
                selected = xml_blocks[scope["start_index"]:scope["end_index_inclusive"] + 1]
                if [(x["index"], norm(x["sanskrit"])) for x in raw] != [(x["index"], norm(x["sanskrit"])) for x in selected]:
                    report.error("xml_scope_mismatch", "source_blocks.json does not match the title-to-colophon XML range (whitespace ignored only).", display_path(root, raw_path))
            except BoundaryError as exc:
                report.error("xml_boundary", str(exc), display_path(root, raw_path))
    md_files = sorted(destination.glob("*.md"))
    if not md_files:
        report.error("markdown_missing", "No Markdown documents found.", display_path(root, destination))
    documents = [parse_markdown(path, root, number, report) for path in md_files]
    expected_anchors = {"unit-" + uid.lower().replace(".", "-").replace(" ", "-"): uid for uid in ids}
    recovered_ids, unit_locations = [], {}
    for doc in documents:
        name = display_path(root, doc["path"])
        for item in doc["units"]:
            uid = expected_anchors.get(item["anchor"])
            if uid is None:
                report.error("unknown_markdown_unit", f"Unexpected unit anchor {item['anchor']}.", name)
                continue
            recovered_ids.append(uid)
            unit_locations[uid] = (doc["path"].resolve(), item["anchor"])
            if item["sanskrit"] != norm(source_by_id[uid].get("sanskrit", "")):
                report.error("original_mismatch", f"Source text differs from JSON for {uid} (whitespace ignored only).", name)
            translation = translation_by_id.get(uid)
            if translation is None:
                continue
            if item["translation"] != norm(translation.get("translation", "")):
                report.error("translation_mismatch", f"Korean text differs from JSON for {uid} (whitespace ignored only).", name)
            label = "n-" + item["anchor"][5:]
            footnote = norm(doc["definitions"].get(label, ""))
            expected_note = norm(translation.get("note", ""))
            if not footnote or not footnote.endswith(expected_note):
                report.error("note_mismatch", f"Unit footnote differs from the JSON note for {uid}.", name)
            speaker = translation.get("speaker", "").rstrip(".。")
            if f"화자: {speaker}." not in footnote:
                report.error("speaker_mismatch", f"Unit footnote does not reproduce the speaker for {uid}.", name)
    if recovered_ids != ids:
        report.error("markdown_unit_order", "Markdown units are missing, duplicated, extra, or out of source order.", display_path(root, destination))
    toc_links = check_links(documents, root, report)
    if number in DEFAULT_COUNTS:
        toc_count = sum(not doc["units"] for doc in documents)
        if toc_count != 1:
            report.error("toc_count", f"Expected one separate TOC; found {toc_count}.", display_path(root, destination))
        expected_links = [(doc["path"].resolve(), anchor) for doc in documents
                          if doc["units"] for anchor in doc["toc_anchors"]]
        if toc_links != expected_links or not expected_links:
            report.error("toc_coverage", "TOC links must match every section and unit in source order.", display_path(root, destination))
    if number == 3:
        toc_ids = []
        toc_files = sorted(work.glob("part_[0-9][0-9]_toc.json"))
        for path in toc_files:
            toc = read_json(path, report, root)
            if not isinstance(toc, list):
                report.error("toc_json_schema", "Expected an array of sections.", display_path(root, path))
                continue
            for section in toc:
                if not isinstance(section, dict) or not isinstance(section.get("units"), list):
                    report.error("toc_json_schema", "Each TOC section must contain a units array.", display_path(root, path))
                    continue
                for unit in section["units"]:
                    if not isinstance(unit, dict) or not isinstance(unit.get("id"), str):
                        report.error("toc_json_schema", "Each TOC unit must have an ID.", display_path(root, path))
                        continue
                    uid = unit["id"]
                    toc_ids.append(uid)
                    location = unit_locations.get(uid)
                    if location is None or unit.get("anchor") != location[1]:
                        report.error("toc_json_anchor", f"TOC anchor disagrees with Markdown for {uid}.", display_path(root, path))
                    elif section.get("anchor") not in next(doc["anchors"] for doc in documents if doc["path"].resolve() == location[0]):
                        report.error("toc_section_anchor", f"Missing section anchor for {uid}.", display_path(root, path))
        if toc_ids != ids:
            report.error("toc_json_ids", "TOC JSON IDs do not reproduce the ordered source IDs.", display_path(root, work))
    report.data["chapters"].append({"chapter": number, "expected_units": expected,
                                   "source_units": len(source), "translation_records": len(translations),
                                   "markdown_units": len(recovered_ids), "markdown_files": len(documents),
                                   "original_fences": sum(doc["original_count"] for doc in documents),
                                   "footnote_definitions": sum(len(doc["definitions"]) for doc in documents)})


def verify_package(root: Path, structure_only: bool = False, expected_counts: dict[int, int] | None = None) -> dict:
    root = root.resolve()
    report = Report(structure_only)
    expected_counts = dict(DEFAULT_COUNTS if expected_counts is None else expected_counts)
    if not root.is_dir():
        report.error("package_directory", "Package root does not exist.")
        return report.finish()
    if not structure_only:
        validate_manifest(root, report)
    xml_paths = sorted((root / "sources" / "gretil").glob("*.xml"))
    xml_blocks = None
    if len(xml_paths) != 1:
        report.error("source_xml_count", f"Expected one supplied GRETIL XML; found {len(xml_paths)}.")
    else:
        try:
            _, _, xml_blocks = read_tei(xml_paths[0])
            report.data["checks"]["source_xml"] = display_path(root, xml_paths[0])
        except (OSError, ET.ParseError, BoundaryError) as exc:
            report.error("source_xml_read", str(exc), display_path(root, xml_paths[0]))
    found = {int(path.name.removeprefix("chapter_")) for path in (root / "work").glob("chapter_[0-9][0-9]") if path.is_dir()}
    for number in sorted(found | expected_counts.keys()):
        check_chapter(root, number, expected_counts.get(number), xml_blocks, report)
    return report.finish()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package_root", nargs="?", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--structure-only", action="store_true", help="Explicitly skip manifest/hash/inventory checks; report that limitation")
    parser.add_argument("--report", type=Path, help="Write a JSON report as well as printing it")
    parser.add_argument("--expected-count", action="append", default=[], metavar="CHAPTER=COUNT", help="Explicitly replace/add an expected unit count, e.g. III=150")
    args = parser.parse_args(argv)
    counts = dict(DEFAULT_COUNTS)
    for value in args.expected_count:
        try:
            chapter, count = value.split("=", 1)
            counts[chapter_number(chapter)] = int(count)
            if int(count) < 1:
                raise ValueError("count must be positive")
        except (ValueError, argparse.ArgumentTypeError) as exc:
            parser.error(f"Invalid --expected-count {value!r}: {exc}")
    try:
        result = verify_package(args.package_root, args.structure_only, counts)
        text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
        if args.report:
            target = args.report.resolve()
            # Avoid accidentally overwriting any source, translation, script, or manifest.
            root = args.package_root.resolve()
            if target.is_relative_to(root) and not target.is_relative_to(root / "reports"):
                parser.error("Reports inside the package must be written under reports/.")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
        print(text, end="")
        return 0 if result["ok"] else 1
    except (OSError, ValueError, TypeError) as exc:
        print(f"Verification stopped: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
