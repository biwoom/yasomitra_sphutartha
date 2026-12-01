#!/usr/bin/env python3
"""Extract a chapter from the supplied flat GRETIL TEI; no network or dependencies.

Boundaries follow the titles and closing markers in the supplied text.
An extraction is not a critical-edition or manuscript-completeness certificate.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

NS = "http://www.tei-c.org/ns/1.0"
DEFAULT_XML = (Path(__file__).resolve().parents[1] / "sources" / "gretil"
               / "Yasomitra-Sphutartha-Wogihara-GRETIL.xml")
ROMANS = ("", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX")
ORDINALS = {
    1: r"prathama", 2: r"dvitīya", 3: r"tṛtīya", 4: r"caturtha",
    5: r"pa[ñṃ]cama", 6: r"ṣaṣṭha", 7: r"saptama", 8: r"[aā]ṣṭama",
    9: r"navama",
}


class BoundaryError(ValueError):
    """The supplied evidence does not determine an unambiguous chapter boundary."""


def norm(text: str) -> str:
    return " ".join(text.split())


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def chapter_number(value: str) -> int:
    value = value.strip().upper()
    if value.isdigit() and 0 < int(value) < len(ROMANS):
        return int(value)
    if value in ROMANS[1:]:
        return ROMANS.index(value)
    raise argparse.ArgumentTypeError("Use a chapter number 1–9 or Roman numeral I–IX.")


def read_tei(path: Path) -> tuple[ET.ElementTree, ET.Element, list[dict]]:
    """Read existing direct body children, preserving their text and observed indices."""
    tree = ET.parse(path)
    bodies = tree.findall(f".//{{{NS}}}body")
    if len(bodies) != 1:
        raise BoundaryError("Expected exactly one TEI body in the supplied XML.")
    body = bodies[0]
    blocks, page = [], 1
    for index, element in enumerate(body):
        text = "".join(element.itertext())
        start_page = page
        markers = re.findall(r"Abhidh-k-vy\s+(\d+)", text)
        if markers:
            page = int(markers[-1])
        blocks.append({"index": index, "tag": element.tag.rsplit("}", 1)[-1],
                       "page_start": start_page, "page_end": page,
                       "sanskrit": text})
    if not blocks:
        raise BoundaryError("The TEI body is empty.")
    return tree, body, blocks


def find_titles(blocks: list[dict]) -> list[dict]:
    """Recognize the actual title forms, including I split across two paragraphs."""
    titles = []
    for pos, block in enumerate(blocks):
        text = norm(block["sanskrit"])
        match = re.match(r"^([IVX]+)(?:\s+(.*))?$", text)
        if not match or match[1] not in ROMANS[1:]:
            continue
        number = ROMANS.index(match[1])
        title_end = pos
        rest = (match[2] or "").strip()
        if not rest:
            if pos + 1 >= len(blocks):
                continue
            rest = norm(blocks[pos + 1]["sanskrit"])
            title_end = pos + 1
        # This deliberately rejects body sentences and verse labels such as (IV.1).
        if len(rest) > 260 or ("nirdeś" not in rest and rest != "(pudgalaviniścayaḥ)"):
            continue
        if "kośasthān" in rest and not re.search(ORDINALS[number], rest):
            raise BoundaryError(f"Title ordinal disagrees with {match[1]} at body {pos}.")
        titles.append({"chapter": number, "roman": match[1], "title_index": pos,
                       "title_end_index": title_end,
                       "title_text": norm(" ".join(b["sanskrit"]
                                                   for b in blocks[pos:title_end + 1]))})
    numbers = [item["chapter"] for item in titles]
    if len(numbers) != len(set(numbers)):
        raise BoundaryError("Duplicate chapter titles; refusing to choose one silently.")
    if numbers != sorted(numbers):
        raise BoundaryError("Chapter titles are out of order.")
    return titles


def locate_end(blocks: list[dict], title: dict, limit: int) -> tuple[int, str]:
    number = title["chapter"]
    start = title["title_end_index"] + 1
    section = [norm(block["sanskrit"]) for block in blocks[start:limit]]
    if number == 8:
        candidates = [start + i for i, line in enumerate(section)
                      if line.endswith("iti bhāvasādhanam iti.")]
        if (len(candidates) != 1 or limit == len(blocks)
                or any(line and not re.fullmatch(r"\(?Abhidh-k-vy \d+\)?(?: blank)?", line)
                       for line in section[candidates[0] - start + 1:])):
            raise BoundaryError("VIII: could not confirm the final sentence before IX.")
        return candidates[0], "VIII ends at its last sentence before the IX title."
    if number == 9:
        closings = [i for i, line in enumerate(section)
                    if line == "samāptaś cāṣṭamakośasthānasaṃbaddha eva pudgalaviniścayaḥ."]
        if (len(closings) != 1 or len(section) < 7 or closings[0] != len(section) - 8
                or not section[-3].startswith("ācāryayaśomitrakṛtāyāṃ")
                or not section[-2].startswith("graṃthakārasaṃkhyā ")
                or section[-1] != "śubhaṃ"):
            raise BoundaryError("IX: could not confirm the closing of the discussion and book.")
        return limit - 1, "IX includes the book epilogue through śubhaṃ."
    candidates = [start + i for i, line in enumerate(section)
                  if line.startswith("ācāryayaśomitra") and "kośasthān" in line]
    if len(candidates) != 1 or not re.search(ORDINALS[number], norm(blocks[candidates[0]]["sanskrit"])):
        raise BoundaryError(f"Expected one matching author colophon for chapter {number}.")
    return candidates[0], "Matching author colophon."


def locate_chapter(blocks: list[dict], number: int) -> dict:
    titles = find_titles(blocks)
    matches = [item for item in titles if item["chapter"] == number]
    if len(matches) != 1:
        raise BoundaryError(f"No unique title for chapter {number}; no range was assumed.")
    title = matches[0]
    later = [item for item in titles if item["title_index"] > title["title_index"]]
    limit = later[0]["title_index"] if later else len(blocks)
    end, end_evidence = locate_end(blocks, title, limit)
    start = title["title_index"]
    preamble = []
    # The first chapter in this file has an immediately preceding standalone book title.
    if number == 1 and start:
        previous = norm(blocks[start - 1]["sanskrit"])
        if re.fullmatch(r"sphuṭ[āa]rthā\s+abhidharmakośavyākhyā", previous):
            start -= 1
            preamble.append({"index": start, "text": previous})
    verse_labels = []
    for block in blocks[title["title_end_index"] + 1:end]:
        match = re.match(r"\(([IVX]+)\.([^)]*)\)", norm(block["sanskrit"]))
        if match:
            verse_labels.append(match[0][1:-1])
    if number <= 8 and (not verse_labels or not verse_labels[0].startswith(title["roman"] + ".")):
        raise BoundaryError("The first observed verse label does not confirm the chapter title.")
    following = [{"index": b["index"], "tag": b["tag"], "text": norm(b["sanskrit"])}
                 for b in blocks[end + 1:limit] if norm(b["sanskrit"])]
    return {**title, "start_index": start, "end_index_inclusive": end,
            "body_block_count": end - start + 1,
            "end_text": norm(blocks[end]["sanskrit"]),
            "end_evidence": end_evidence,
            "first_verse_label": verse_labels[0] if verse_labels else None,
            "last_verse_label": verse_labels[-1] if verse_labels else None,
            "included_book_title": preamble, "following_material_not_included": following,
            "next_title": later[0]["title_text"] if later else None}


def write_extraction(xml_path: Path, output_dir: Path, number: int) -> dict:
    xml_path, output_dir = xml_path.resolve(), output_dir.resolve()
    before = sha256_file(xml_path)
    tree, body, blocks = read_tei(xml_path)
    scope = locate_chapter(blocks, number)
    selected = blocks[scope["start_index"]:scope["end_index_inclusive"] + 1]
    names = ("source_blocks.json", "chapter.txt", "chapter.xml", "extraction_report.json")
    if output_dir.exists():
        raise BoundaryError("Extraction requires a new output directory.")
    # Reserialize a TEI subtree with the original header. Never alter the input tree on disk.
    root = ET.Element(tree.getroot().tag, dict(tree.getroot().attrib))
    header = tree.getroot().find(f"{{{NS}}}teiHeader")
    if header is not None:
        root.append(copy.deepcopy(header))
    text_element = ET.SubElement(root, f"{{{NS}}}text")
    new_body = ET.SubElement(text_element, f"{{{NS}}}body", dict(body.attrib))
    for element in list(body)[scope["start_index"]:scope["end_index_inclusive"] + 1]:
        new_body.append(copy.deepcopy(element))
    ET.register_namespace("", NS)
    xml_bytes = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    text = "\n\n".join(block["sanskrit"] for block in selected) + "\n"
    report = {"schema_version": 1, "source_filename": xml_path.name,
              "source_sha256_before": before, "scope": scope,
              "scope_statement": "Chapter scope from the observed title through the closing marker in the report, inclusive.",
              "limitations": ["Checks only this supplied electronic file, not manuscripts or independent editions.",
                              "Following paratext is reported, not silently attached to the chapter.",
                              "chapter.xml is a TEI reserialization; byte identity is asserted only for the unchanged input file.",
                              "Page and Tibetan reference markers are retained; no translation units or new verse numbers are invented."]}
    output_dir.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".extract-", dir=output_dir.parent) as temp:
        staging = Path(temp) / "chapter"
        staging.mkdir()
        (staging / names[0]).write_text(
            json.dumps(selected, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (staging / names[1]).write_text(text, encoding="utf-8")
        (staging / names[2]).write_bytes(xml_bytes)
        after = sha256_file(xml_path)
        if after != before:
            raise BoundaryError("The input changed during extraction; retry against a stable file.")
        report["source_sha256_after"] = after
        report["input_unchanged"] = True
        report["outputs"] = [
            {"path": name, "sha256": sha256_file(staging / name),
             "size_bytes": (staging / name).stat().st_size}
            for name in names[:-1]
        ]
        (staging / names[3]).write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if output_dir.exists():
            raise BoundaryError("The output directory was created during extraction.")
        staging.rename(output_dir)
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("xml", type=Path, nargs="?", default=DEFAULT_XML, help="GRETIL TEI XML (default: repository source)")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--chapter", type=chapter_number, help="Chapter number or Roman numeral")
    group.add_argument("--list", action="store_true", help="Show boundaries found in this XML without writing files")
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.list:
            _, _, blocks = read_tei(args.xml)
            result = [locate_chapter(blocks, number) for number in range(1, 10)]
        else:
            if args.output_dir is None:
                parser.error("--output-dir is required with --chapter")
            result = write_extraction(args.xml, args.output_dir, args.chapter)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ET.ParseError, BoundaryError) as exc:
        print(f"Extraction stopped: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
