#!/usr/bin/env python
"""Convert paper tables to the requested 5-column format:

    | Year | Venue | Paper | Workflow | Added |

- Paper is the title itself linked to the source (not a separate [paper] link).
- Workflow is a short phrase derived from the title.
- Added is the first commit date that introduced the paper (from git history).

Usage: python scripts/convert_table_format.py
"""

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / 'README.md'
MAP_FILE = Path(__file__).resolve().parent / '.added_dates.json'
START = '<!-- PAPER_TABLES:START -->'
END = '<!-- PAPER_TABLES:END -->'
NEW_HEADER = '| Year | Venue | Paper | Workflow | Added |'
NEW_SEP = '|:---:|:---:|:---|:---|:---:|'

ROW_RE = re.compile(
    r'^\| (\d{4}) \| (\w+) \| (\*\*.*\*\*) \| (.+?) \| (.+?) \|$'
)
# New-format row: | Year | Venue | [Title](url) | Workflow | Added |
NEW_ROW_RE = re.compile(
    r'^\| (\d{4}) \| (\w+) \| (\[([^\]]+)\]\(([^)]+)\)(?: \[\[code\]\([^)]+\)\])?) \| (.+?) \| (\d{4}-\d{2}-\d{2}) \|$'
)


def norm(title: str) -> str:
    title = title.strip().replace('*', '')
    return re.sub(r'[^a-z0-9]', '', title.lower())


def build_date_map():
    def titles_at(commit):
        r = subprocess.run(['git', 'show', f'{commit}:README.md'], cwd=ROOT, capture_output=True)
        if r.returncode:
            return set()
        content = r.stdout.decode('utf-8', 'ignore')
        titles = set()
        for line in content.split('\n'):
            if not re.match(r'^\|\s*\d{4}\s*\|', line):
                continue
            parts = line.split('|')
            if len(parts) > 3:
                titles.add(norm(parts[3]))
        return titles

    commits = subprocess.run(
        ['git', 'log', '--reverse', '--format=%h %ad', '--date=short', '--', 'README.md'],
        cwd=ROOT, capture_output=True, text=True,
    ).stdout.strip().split('\n')

    mapping = {}
    prev_set = set()
    for line in commits:
        commit, date = line.split()
        cur = titles_at(commit)
        for title in cur - prev_set:
            mapping.setdefault(title, date)
        prev_set = cur
    MAP_FILE.write_text(json.dumps(mapping), encoding='utf-8')
    return mapping


def workflow_from_title(title: str) -> str:
    """Short description derived from a paper title."""
    t = title.strip()
    # Remove leading article
    t = re.sub(r'^(A|An|The)\s+', '', t)
    # If there is a colon, the part after it is usually the description
    if ':' in t:
        after = t.split(':', 1)[1].strip()
        if len(after.split()) >= 3:
            t = after
    # Trim trailing question punctuation
    t = t.rstrip('?').strip()
    # Collapse whitespace
    t = re.sub(r'\s+', ' ', t)
    # Workflow is a concise noun-phrase style summary (<= 10 words)
    words = t.split()
    if len(words) > 10:
        t = ' '.join(words[:10]) + '…'
    return t


def extract_url(links_cell: str) -> str:
    m = re.search(r'\[\[paper\]\(([^)]+)\)\]', links_cell)
    if m:
        return m.group(1)
    m = re.search(r'\[paper\]\(([^)]+)\)', links_cell)
    return m.group(1) if m else ''


def extract_code(links_cell: str) -> str:
    m = re.search(r'\[\[code\]\(([^)]+)\)\]', links_cell)
    return m.group(1) if m else ''


def main():
    mapping = json.loads(MAP_FILE.read_text(encoding='utf-8')) if MAP_FILE.exists() else {}
    # fill missing from git history
    for k, v in build_date_map().items():
        mapping.setdefault(k, v)
    MAP_FILE.write_text(json.dumps(mapping), encoding='utf-8')

    raw = README.read_bytes()
    has_bom = raw.startswith(b'\xef\xbb\xbf')
    text = raw.decode('utf-8-sig').replace('\r\n', '\n').rstrip('\n')
    before, rest = text.split(START, 1)
    tables, after = rest.split(END, 1)

    sections = []
    converted = 0
    missing_dates = 0
    for block in re.split(r'(?=^### )', tables, flags=re.M):
        if not block.strip():
            continue
        lines = block.strip('\n').split('\n')
        if not lines[0].startswith('### '):
            sections.append(block)
            continue
        new_lines = [lines[0]]
        # preserve count line if present
        idx = 1
        if idx < len(lines) and re.fullmatch(r'_\(\d+ papers\)_', lines[idx]):
            new_lines.append(lines[idx])
            idx += 1
        # find table header (old or new) and skip it + separator
        HEADERS = {'| Year | Pub | Title | Links | Main Institution |', NEW_HEADER}
        while idx < len(lines) and lines[idx] not in HEADERS:
            idx += 1
        if idx >= len(lines):
            sections.append('\n'.join(lines))
            continue
        idx += 2  # skip header + separator
        new_lines.append(NEW_HEADER)
        new_lines.append(NEW_SEP)
        collected = []
        for line in lines[idx:]:
            # already in new format -> keep as-is (idempotent)
            nm = NEW_ROW_RE.match(line)
            if nm:
                year, pub, cell, title, url, workflow, added = nm.groups()
                collected.append((year, added, title.lower(), line))
                continue
            m = ROW_RE.match(line)
            if not m:
                continue
            year, pub, raw_title, links_cell, _institution = m.groups()
            title = raw_title.strip().replace('*', '')
            url = extract_url(links_cell)
            code = extract_code(links_cell)
            added = mapping.get(norm(title), '')
            if not added:
                missing_dates += 1
                added = '2026-12-04'
            workflow = workflow_from_title(title)
            paper_cell = f'[{title}]({url})' if url else title
            if code:
                paper_cell += f' [[code]({code})]'
            collected.append((year, added, title.lower(), f'| {year} | {pub} | {paper_cell} | {workflow} | {added} |'))
            converted += 1
        # year descending, then Added descending, then title descending (within same date)
        collected.sort(key=lambda x: (int(x[0]), x[1], x[2]), reverse=True)
        new_lines.extend(row for _, _, _, row in collected)
        sections.append('\n'.join(new_lines))

    out = before + START + '\n' + '\n\n'.join(sections) + '\n' + END + after
    README.write_bytes(out.encode('utf-8-sig' if has_bom else 'utf-8'))
    print(f'Converted: {converted} rows, missing dates: {missing_dates}')


if __name__ == '__main__':
    main()
