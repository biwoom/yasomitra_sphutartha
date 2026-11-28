"""Small regression tests for actual handoff risks; all writes are temporary."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest
import unicodedata
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from extract_chapter import BoundaryError, NS, locate_chapter, norm, read_tei, sha256_file, write_extraction
from verify_package import MANIFEST, verify_package


def dump(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def make_manifest(root: Path) -> None:
    files = []
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.relative_to(root).as_posix() != MANIFEST:
            files.append({"path": path.relative_to(root).as_posix(), "sha256": sha256_file(path),
                          "size_bytes": path.stat().st_size, "kind": path.suffix.lstrip(".") or "data"})
    dump(root / MANIFEST, {"schema_version": 1, "files": files,
                           "excluded_paths": ["reports/verification.json"]})


def fixture(root: Path, prefix: int = 0) -> dict:
    xml = root / "sources" / "gretil" / "source.xml"
    xml.parent.mkdir(parents=True)
    tree_root = ET.Element(f"{{{NS}}}TEI")
    body = ET.SubElement(ET.SubElement(tree_root, f"{{{NS}}}text"), f"{{{NS}}}body")
    texts = ["prefatory text"] * prefix + [
        "II (indriyanirdeśo nāma dvitīyaṃ kośasthānam)", "(II.1) asti.",
        "ācāryayaśomitrakṛtāyāṃ dvitīyaṃ kośasthānaṃ samāptam.",
        "III (lokanirdeśo nāma tṛtīyaṃ kośasthānam)", "(III.1) na nityaṃ bhavati.",
        "pratyayaḥ asti.", "ācāryayaśomitrakṛtāyāṃ tṛtīyaṃ kośasthānaṃ. 3.",
        "IV karmanirdeśa", "(IV.1) karmajaṃ lokavaicitryam.",
        "ācāryayaśomitrakṛtāyāṃ caturthakośasthānaṃ samāptaṃ. 4.",
        "VIII (samāpattinirdeśo nāmāṣṭamaṃ kośasthānam)", "(VIII.1) dhyānam.",
        "ācāryayaśomitrakṛtāyāṃ aṣṭamaṃ kośasthānaṃ samāptam.", "śubhaṃ",
    ]
    for text in texts:
        ET.SubElement(body, f"{{{NS}}}p").text = text
    ET.ElementTree(tree_root).write(xml, encoding="utf-8", xml_declaration=True)
    _, _, blocks = read_tei(xml)
    scope = locate_chapter(blocks, 3)
    selected = blocks[scope["start_index"]:scope["end_index_inclusive"] + 1]
    work = root / "work" / "chapter_03"
    sources = []
    translations = []
    for i, group in enumerate((selected[:2], selected[2:]), 1):
        uid = f"III-01-{i:03}"
        sources.append({"id": uid, "part": "01", "blocks": [x["index"] for x in group],
                        "sanskrit": norm(" ".join(x["sanskrit"] for x in group))})
        translations.append({"id": uid, "title": f"단위 {i}", "speaker": "야쇼미뜨라",
                             "translation": "상주하지 않는다." if i == 1 else "연이 있다.",
                             "note": f"검토 각주 {i}."})
    dump(work / "all_source_units.json", sources)
    dump(work / "part_01_source.json", sources)
    dump(work / "source_blocks.json", selected)
    translation_path = work / "part_01_a_translation.json"
    dump(translation_path, translations)
    destination = root / "translations" / "chapter_03"
    destination.mkdir(parents=True)
    md = destination / "part_01.md"
    lines = ['# 번역문', '', '<a id="section-01-1"></a>', '', '## 01.1 단위', '']
    for source, translation in zip(sources, translations):
        anchor = "unit-" + source["id"].lower()
        label = "n-" + source["id"].lower()
        lines += [f'<a id="{anchor}"></a>', '', f'### 단위[^{label}]', '', '**범어 원문**', '',
                  '```original', source["sanskrit"], '```', '', '**한국어 번역**', '', translation["translation"], '']
    lines += ['---', '', '## 각주', '']
    for translation in translations:
        label = "n-" + translation["id"].lower()
        lines += [f'[^{label}]: 대본 위치: p.1. 화자: 야쇼미뜨라.', '', f'    {translation["note"]}', '']
    md.write_text("\n".join(lines), encoding="utf-8")
    toc_path = destination / "00_TOC.md"
    toc_path.write_text('# 목차\n\n- [단위](part_01.md#section-01-1)\n' + '\n'.join(f'- [{s["id"]}](part_01.md#unit-{s["id"].lower()})' for s in sources) + '\n', encoding="utf-8")
    dump(work / "part_01_toc.json", [{"anchor": "section-01-1", "units": [
        {"id": s["id"], "anchor": "unit-" + s["id"].lower()} for s in sources]}])
    make_manifest(root)
    return {"xml": xml, "md": md, "toc": toc_path, "translation": translation_path}


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.files = fixture(self.root)

    def run_report(self):
        return verify_package(self.root, expected_counts={3: 2})

    def assert_error(self, code):
        result = self.run_report()
        self.assertFalse(result["ok"])
        self.assertIn(code, {entry["code"] for entry in result["errors"]}, result["errors"])

    def test_complete_fixture_passes(self):
        result = self.run_report()
        self.assertTrue(result["ok"], result["errors"])
        self.assertEqual(result["chapters"][0]["original_fences"], 2)
        self.assertEqual(result["mode"], "full")

    def test_mac_filenames_and_finder_metadata(self):
        folder = self.files["md"].parent
        name = "번역문.md"
        target = folder / unicodedata.normalize("NFD", name)
        self.files["md"].rename(target)
        # On macOS links in NFC resolve to decomposed directory entries.
        link_name = name if (folder / name).is_file() else target.name
        toc = self.files["toc"]
        toc.write_text(toc.read_text().replace("part_01.md", link_name))
        make_manifest(self.root)
        manifest = self.root / MANIFEST
        data = json.loads(manifest.read_text())
        for entry in data["files"]:
            entry["path"] = unicodedata.normalize("NFC", entry["path"])
        dump(manifest, data)
        (folder / ".DS_Store").write_bytes(b"Finder metadata")
        (self.root / ".git").mkdir()
        (self.root / ".git" / "HEAD").write_text("ref: refs/heads/main\n")
        report = self.run_report()
        self.assertTrue(report["ok"], report["errors"])
        (folder / "extra.md").write_text("unexpected")
        self.assert_error("manifest_unlisted")

    def test_duplicate_toc_link_is_rejected(self):
        toc = self.files["toc"]
        toc.write_text(toc.read_text() + toc.read_text().splitlines()[-1] + "\n")
        self.assert_error("toc_coverage")

    def test_missing_translation_record(self):
        records = json.loads(self.files["translation"].read_text(encoding="utf-8"))
        dump(self.files["translation"], records[:-1])
        make_manifest(self.root)  # Isolate ID consistency from file-integrity checks.
        self.assert_error("translation_id_set")

    def test_duplicate_translation_record(self):
        records = json.loads(self.files["translation"].read_text(encoding="utf-8"))
        dump(self.files["translation"], records + [records[0]])
        make_manifest(self.root)
        self.assert_error("duplicate_translation_id")

    def test_sanskrit_negation_loss_is_text_mismatch_not_semantic_analysis(self):
        path = self.files["md"]
        path.write_text(path.read_text(encoding="utf-8").replace("na nityaṃ", "nityaṃ"), encoding="utf-8")
        make_manifest(self.root)
        self.assert_error("original_mismatch")

    def test_korean_negation_loss_is_text_mismatch(self):
        path = self.files["md"]
        path.write_text(path.read_text(encoding="utf-8").replace("상주하지 않는다.", "상주한다."), encoding="utf-8")
        make_manifest(self.root)
        self.assert_error("translation_mismatch")

    def test_missing_footnote_definition(self):
        path = self.files["md"]
        path.write_text(path.read_text(encoding="utf-8").replace("[^n-iii-01-001]:", "[damaged]:"), encoding="utf-8")
        make_manifest(self.root)
        self.assert_error("missing_footnote")

    def test_broken_toc_fragment(self):
        path = self.files["toc"]
        path.write_text(path.read_text(encoding="utf-8").replace("#unit-iii-01-001", "#unit-missing"), encoding="utf-8")
        make_manifest(self.root)
        self.assert_error("relative_link_anchor")

    def test_changed_bytes_fail_original_manifest(self):
        path = self.files["md"]
        path.write_text(path.read_text(encoding="utf-8") + "\n", encoding="utf-8")
        self.assert_error("sha256_mismatch")

    def test_dynamic_boundaries_and_input_protection(self):
        shifted = self.root / "shifted"
        files = fixture(shifted, prefix=11)
        _, _, blocks = read_tei(files["xml"])
        scope = locate_chapter(blocks, 4)
        self.assertEqual((scope["start_index"], scope["end_index_inclusive"]), (18, 20))
        self.assertEqual(locate_chapter(blocks, 8)["chapter"], 8)  # nāmāṣṭama sandhi
        before = sha256_file(files["xml"])
        extracted = write_extraction(files["xml"], self.root / "extracted", 4)
        self.assertTrue(extracted["input_unchanged"])
        self.assertEqual(before, sha256_file(files["xml"]))
        with self.assertRaises(BoundaryError):
            write_extraction(self.root / "extracted" / "chapter.xml", self.root / "extracted", 4, force=True)
        corrupted = files["xml"].read_text(encoding="utf-8").replace("tṛtīyaṃ kośasthānaṃ. 3.", "dvitīyaṃ kośasthānaṃ. 3.")
        files["xml"].write_text(corrupted, encoding="utf-8")
        _, _, changed = read_tei(files["xml"])
        with self.assertRaises(BoundaryError):
            locate_chapter(changed, 3)


if __name__ == "__main__":
    unittest.main()
