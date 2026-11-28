#!/usr/bin/env python3
"""Render supplied, already-written translations; never generate or emend text."""
from __future__ import annotations
import argparse
from collections import OrderedDict
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import textwrap


def normalized(text):
    return re.sub(r'\s+', ' ', text).strip()


def read_array(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if not isinstance(data, list):
        raise ValueError(f'Expected a JSON array: {path}')
    return data


def slug(value):
    return re.sub(r'[^a-z0-9_-]+', '-', value.lower()).strip('-')


def atomic_write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent, delete=False) as f:
        temporary = Path(f.name)
        f.write(text)
    try:
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def build(sources, translations, metadata):
    if not sources:
        raise ValueError('Source list is empty.')
    ids = [x.get('id') for x in sources]
    if not all(isinstance(x, str) and x.strip() for x in ids) or len(set(ids)) != len(ids):
        raise ValueError('Source IDs must be nonempty and unique.')
    mapping = {}
    for item in translations:
        for key in ['id', 'title', 'speaker', 'translation', 'note']:
            if not isinstance(item.get(key), str) or not item[key].strip():
                raise ValueError(f'Missing/empty {key}: {item.get("id")}')
        if item['id'] in mapping:
            raise ValueError(f'Duplicate translation ID: {item["id"]}')
        mapping[item['id']] = item
    if set(mapping) != set(ids):
        raise ValueError(f'ID mismatch; missing={set(ids)-set(mapping)}, extra={set(mapping)-set(ids)}')
    for key in ['title', 'subtitle', 'chapter_label', 'source_citation', 'method_note']:
        if not isinstance(metadata.get(key), str) or not metadata[key].strip():
            raise ValueError(f'Missing metadata: {key}')
    groups = OrderedDict()
    for item in sources:
        if not isinstance(item.get('sanskrit'), str) or not item['sanskrit'].strip():
            raise ValueError(f'Empty Sanskrit: {item["id"]}')
        if '```' in item['sanskrit'] or '```' in mapping[item['id']]['translation']:
            raise ValueError('Nested fences are not supported in source/translation fields.')
        key = item.get('verse_context') or mapping[item['id']].get('section_title') or '본문'
        groups.setdefault(str(key), []).append(item)
    lines = ['# ' + metadata['title'], '', '## ' + metadata['subtitle'], '',
             metadata['chapter_label'] + '.[^edition]', '',
             '범어 원문 뒤에 한국어 번역을 배치하였다.[^method]', '']
    toc = []
    notes = [('edition', metadata['source_citation']), ('method', metadata['method_note'])]
    for group_no, (label, items) in enumerate(groups.items(), 1):
        group_anchor = f'section-{group_no}'
        lines += ['---', '', f'<a id="{group_anchor}"></a>', '', f'## {group_no}. {label}', '']
        toc.append({'title': label, 'anchor': group_anchor, 'units': []})
        for unit_no, item in enumerate(items, 1):
            value = mapping[item['id']]
            anchor, note = 'unit-' + slug(item['id']), 'n-' + slug(item['id'])
            lines += [f'<a id="{anchor}"></a>', '', f'### {group_no}.{unit_no} {value["title"]}[^{note}]', '',
                      '**범어 원문**', '', '```original',
                      textwrap.fill(item['sanskrit'], width=105, break_long_words=False, break_on_hyphens=False),
                      '```', '', '**한국어 번역**', '', value['translation'].strip(), '']
            page = ''
            if item.get('page_start') is not None:
                page = f'대본 위치: Wogihara p.{item["page_start"]}'
                if item.get('page_end') != item['page_start']:
                    page += f'–{item["page_end"]}'
                page += '. '
            notes.append((note, page + '단위: ' + item['id'] + '. 화자: ' + value['speaker'].rstrip('.') + '.\n\n' + value['note']))
            toc[-1]['units'].append({'id': item['id'], 'title': value['title'], 'anchor': anchor})
    lines += ['---', '', '## 각주', '']
    for key, text in notes:
        paras = text.strip().splitlines()
        lines += [f'[^{key}]: ' + paras[0]]
        lines += [('    ' + x) if x else '' for x in paras[1:]]
        lines.append('')
    result = '\n'.join(lines).rstrip() + '\n'
    recovered = [normalized(x) for x in re.findall(r'^```original\n(.*?)\n```', result, re.S | re.M)]
    if recovered != [normalized(x['sanskrit']) for x in sources]:
        raise ValueError('Rendered original text differs from source.')
    refs = set(re.findall(r'\[\^([^\]]+)\](?!:)', result))
    defs = re.findall(r'^\[\^([^\]]+)\]:', result, re.M)
    if refs != set(defs) or len(defs) != len(set(defs)):
        raise ValueError('Footnote mismatch.')
    if len({slug(x) for x in ids}) != len(ids):
        raise ValueError('Distinct IDs collapse to the same anchor.')
    report = {'units': len(ids), 'sections': len(groups), 'original_codeblocks': len(recovered),
              'footnotes': len(defs), 'source_equal_after_whitespace_normalization': True,
              'semantic_review_performed_by_this_script': False}
    return result, toc, report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source', type=Path, required=True)
    p.add_argument('--translations', type=Path, nargs='+', required=True)
    p.add_argument('--metadata', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--toc-output', type=Path, required=True)
    p.add_argument('--overwrite', action='store_true')
    a = p.parse_args()
    inputs = {x.resolve() for x in [a.source, a.metadata, *a.translations]}
    report_path = a.output.with_suffix('.validation.json')
    outputs = [a.output.resolve(), a.toc_output.resolve(), report_path.resolve()]
    if len(set(outputs)) != len(outputs) or any(x in inputs for x in outputs):
        p.error('Output paths must be distinct and must not overwrite any input.')
    if not a.overwrite and any(x.exists() for x in outputs):
        p.error('An output already exists; choose a new path or explicitly use --overwrite.')
    try:
        translations = [item for path in a.translations for item in read_array(path)]
        document, toc, report = build(read_array(a.source), translations,
                                      json.loads(a.metadata.read_text(encoding='utf-8')))
        target = Path(os.path.relpath(a.output.resolve(), a.toc_output.resolve().parent)).as_posix()
        if ' ' in target:
            raise ValueError('Use a document filename/path without spaces for Markdown links.')
        toc_lines = ['# 상세목차', '', f'[{a.output.name}]({target})', '']
        for group in toc:
            toc_lines.append(f'- [{group["title"]}]({target}#{group["anchor"]})')
            for unit in group['units']:
                toc_lines.append(f'  - [{unit["title"]}]({target}#{unit["anchor"]})')
        report['sha256'] = hashlib.sha256(document.encode('utf-8')).hexdigest()
        atomic_write(a.output, document)
        atomic_write(a.toc_output, '\n'.join(toc_lines) + '\n')
        atomic_write(report_path, json.dumps(report, ensure_ascii=False, indent=2) + '\n')
        print(json.dumps(report, ensure_ascii=False, indent=2))
    except (OSError, ValueError, TypeError, KeyError) as exc:
        p.error(str(exc))


if __name__ == '__main__':
    main()
