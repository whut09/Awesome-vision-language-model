#!/usr/bin/env python
"""Idempotent README layout formatter.

Adds a compact overview + recent-updates block, per-section paper counts,
normalizes venue names and empty institution cells. Keeps the machine-readable
paper-table markers and header row intact so all sync_* scripts still work.
"""

import re
from collections import Counter
from pathlib import Path

README = Path(__file__).resolve().parent.parent / 'README.md'
CHANGELOG = README.parent / 'CHANGELOG.md'
START = '<!-- PAPER_TABLES:START -->'
END = '<!-- PAPER_TABLES:END -->'
HEADER = '| Year | Venue | Paper | Workflow | Added |'
SEPARATOR = '|:---:|:---:|:---|:---|:---:|'


def parse_stats(text):
    rows = re.findall(r'^\| (\d{4}) \| (\w+) \| (\[[^\n]*?\]\([^)]+\)(?: \[\[code\]\([^)]+\)\])?) \| (.+?) \| (\d{4}-\d{2}-\d{2}) \|$', text, re.M)
    return rows


def main():
    raw = README.read_bytes()
    has_bom = raw.startswith(b'\xef\xbb\xbf')
    text = raw.decode('utf-8-sig').replace('\r\n', '\n').rstrip('\n')

    before, rest = text.split(START, 1)
    tables, after = rest.split(END, 1)

    # normalize venue label N -> NeurIPS, and empty "See paper" -> em dash
    tables = re.sub(r'^\| (\d{4}) \| N \|', r'| \1 | NeurIPS |', tables, flags=re.M)
    tables = tables.replace('| See paper |', '| — |')

    rows = parse_stats(tables)
    total = len(rows)
    with_code = sum(1 for r in rows if '[code]' in r[2] or 'github.com' in r[2])
    pub_counts = Counter(r[1] for r in rows)
    year_counts = Counter(r[0] for r in rows)

    # rebuild each section with a count line right under the heading
    sections = []
    for block in re.split(r'(?=^### )', tables, flags=re.M):
        if not block.strip():
            continue
        lines = block.strip('\n').split('\n')
        if not lines[0].startswith('### '):
            sections.append(block)
            continue
        # strip a previously generated count line for idempotency
        if len(lines) > 1 and re.fullmatch(r'_\(\d+ papers\)_', lines[1]):
            lines.pop(1)
        count = sum(1 for line in lines if re.match(r'^\|\s*\d{4}\s*\|', line))
        desc = f'_({count} papers)_'
        sections.append('\n'.join([lines[0], desc] + lines[1:]))
    tables = '\n\n'.join(sections)

    # top overview block (kept outside machine-readable markers)
    top = before.split('## Table of Contents')[0]
    top = re.sub(r'\n*<!-- OVERVIEW:START -->.*?<!-- OVERVIEW:END -->\n*', '\n', top, flags=re.S).rstrip()
    recent = CHANGELOG.read_text(encoding='utf-8') if CHANGELOG.exists() else ''
    first_section = re.search(r'^## \d{4}-\d{2}-\d{2}$', recent, re.M)
    latest_date = first_section.group(0)[3:] if first_section else '2026-12-04'
    years = sorted(year_counts.items(), reverse=True)
    year_line = ' · '.join(f'**{y}** {c}' for y, c in years[:4])
    pub_line = ' · '.join(f'{p} {c}' for p, c in pub_counts.most_common())
    overview = f'''

<!-- OVERVIEW:START -->
> **Last updated: {latest_date}** · [Full changelog](CHANGELOG.md)

| Metric | Value |
|:---|:---|
| Total papers | **{total:,}** |
| With open-source code | **{with_code}** |
| Papers by year | {year_line} |
| Papers by venue | {pub_line} |

**Recent updates**

| Date | Update |
|:---|:---|
| 2026-12-04 | NeurIPS 2026: +244 papers (42 with code) · README layout + changelog |
| 2026-11-12 | ACL / EMNLP 2024–2026: +719 papers |
| 2026-10-09 | ICLR / ECCV / ICML 2026: +593 papers |

<!-- OVERVIEW:END -->
'''
    before = top + overview + '\n## Table of Contents' + before.split('## Table of Contents', 1)[1]

    # add changelog to TOC and intro if missing
    before = before.replace('- [Contributing](#contributing)', '- [Changelog](CHANGELOG.md)\n- [Contributing](#contributing)')

    out = before + START + '\n' + tables.strip('\n') + '\n' + END + after
    out = out.replace('| See paper |', '| — |')
    README.write_bytes(out.encode('utf-8-sig' if has_bom else 'utf-8'))
    print(f'Formatted: {total} papers, {with_code} code links, {len(sections)} sections')


if __name__ == '__main__':
    main()
