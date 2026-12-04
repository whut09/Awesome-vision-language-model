#!/usr/bin/env python
"""Collect NeurIPS 2026 VLM papers and their code links from the official virtual site.

Usage: python scripts/sync_neurips2026_vlm.py

Fetches https://neurips.cc/virtual/2026/papers.html, filters VLM/MLLM titles,
then visits each new poster page to pick up an official GitHub code link.
Filter and taxonomy mirror the other sync_* scripts.
"""

import html
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

PAPER_PATTERN = re.compile(
    r'(?i)vision[- ]language[- ]models?|vision[- ]language[- ]foundation[- ]models?'
    r'|large[- ]vision[- ]language|visual[- ]language[- ]models?'
    r'|multimodal[- ]large[- ]language|multi-modal[- ]large[- ]language'
    r'|multimodal[- ]llms?|multi-modal[- ]llms?|video[- ]llms?|video[- ]large[- ]language'
    r'|\bVLMs?\b|\bMLLMs?\b'
)
EXCLUDED_PATTERN = re.compile(r'(?i)VLA|vision[- ]language[- ]action|vision[- ]language[- ]navigation|VLN')

SECTIONS = [
    'Multimodal Architecture and Training',
    'Pre-training, Alignment, and Adaptation',
    'Reasoning, Inference, and Test-Time Scaling',
    'Efficient VLMs and Deployment',
    'Grounding, Spatial, and Pixel Understanding',
    'Video, Temporal, and 4D Understanding',
    'Hallucination Mitigation and Faithfulness',
    'Safety, Security, Privacy, and Robustness',
    'Evaluation and Benchmarks',
    'Domain-Specific VLMs and Applications',
]

SECTION_RULES = [
    (re.compile(r'(?i)hallucin|faithful|semantic grounding errors'), 'Hallucination Mitigation and Faithfulness'),
    (re.compile(r'(?i)safety|jailbreak|adversarial|backdoor|privacy|security|copyright|watermark|robust|bias|unlearn|calibrat'), 'Safety, Security, Privacy, and Robustness'),
    (re.compile(r'(?i)benchmark|evaluat|probing|assess|diagnos|measure|judge|leaderboard'), 'Evaluation and Benchmarks'),
    (re.compile(r'(?i)video|temporal|streaming|motion|spatio-temporal|4D|scene segmentation'), 'Video, Temporal, and 4D Understanding'),
    (re.compile(r'(?i)ground|segmentation|detection|locali[sz]|spatial|3D|point cloud|depth|pixel|region|referring|OCR|layout|geometric'), 'Grounding, Spatial, and Pixel Understanding'),
    (re.compile(r'(?i)token pruning|token compression|token reduction|token merging|quantiz|accelerat|efficient|lightweight|distill|deployment|serving|memory-efficient|\bedge\b|\bfast\b|speed'), 'Efficient VLMs and Deployment'),
    (re.compile(r'(?i)reason|inference|test[- ]time|chain[- ]of[- ]thought|\bCoT\b|reward|GRPO|reinforcement|planning|think'), 'Reasoning, Inference, and Test-Time Scaling'),
    (re.compile(r'(?i)pre[- ]train|alignment|prompt|adapt|fine[- ]tun|continual|transfer|representation learning|encoder'), 'Pre-training, Alignment, and Adaptation'),
    (re.compile(r'(?i)medical|biomed|clinical|pathology|health|remote sensing|autonomous driving|robot|document|aerial|geospatial|forensics|industrial|art|music'), 'Domain-Specific VLMs and Applications'),
]

TABLE_HEADER = '| Year | Pub | Title | Links | Main Institution |'
INDEX_URL = 'https://neurips.cc/virtual/2026/papers.html'


def fetch(url: str, timeout: int = 40) -> str:
    request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read().decode('utf-8', 'ignore')


def normalized_title(title: str) -> str:
    return re.sub(r'[^a-z0-9]', '', title.lower())


def paper_section(title: str) -> str:
    for pattern, section in SECTION_RULES:
        if pattern.search(title):
            return section
    return 'Multimodal Architecture and Training'


def row_sort_key(row: str) -> str:
    parts = row.split('|')
    year = int(parts[1].strip())
    return f'{9999 - year:04d}|{parts[3].strip().lower()}'


def get_code_link(poster_url: str):
    """Pick the first plausible project GitHub link from a poster detail page."""
    try:
        page = fetch(poster_url, timeout=25)
    except Exception:
        return None
    for url in re.findall(r'href="(https?://github\.com/[^"]+)"', page, re.I):
        path = url.split('github.com/', 1)[1].strip('/')
        if '/' not in path:
            continue
        first_segment = path.split('/', 1)[0].lower()
        if first_segment in {'sponsors', 'issues', 'pull', 'orgs', 'topics', 'features', 'marketplace', 'settings', 'apps'}:
            continue
        return url.rstrip('/')
    return None


def main() -> None:
    readme = Path(__file__).resolve().parent.parent / 'README.md'
    raw = readme.read_bytes()
    has_bom = raw.startswith(b'\xef\xbb\xbf')
    text = raw.decode('utf-8-sig').replace('\r\n', '\n')
    lines = text.split('\n')

    existing = set()
    for match in re.finditer(r'\*\*(?P<title>[^*]+)\*\*', text):
        existing.add(normalized_title(match.group('title')))

    index = fetch(INDEX_URL, timeout=90)
    candidates = []
    for match in re.finditer(r'<a href="/virtual/2026/poster/(\d+)">([^<]+)</a>', index):
        title = html.unescape(match.group(2)).strip()
        if not (PAPER_PATTERN.search(title) and not EXCLUDED_PATTERN.search(title)):
            continue
        if normalized_title(title) in existing:
            continue
        candidates.append((title, match.group(1)))

    # de-duplicate candidates by title
    seen = set()
    unique = []
    for title, poster_id in candidates:
        key = normalized_title(title)
        if key in seen:
            continue
        seen.add(key)
        unique.append((title, poster_id))

    # fetch code links concurrently
    code_links = {}
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = {
            pool.submit(get_code_link, f'https://neurips.cc/virtual/2026/poster/{poster_id}'): (title, poster_id)
            for title, poster_id in unique
        }
        for future in as_completed(futures):
            title, poster_id = futures[future]
            try:
                link = future.result()
            except Exception:
                link = None
            if link:
                code_links[poster_id] = link

    new_rows = {section: [] for section in SECTIONS}
    for title, poster_id in unique:
        url = f'https://neurips.cc/virtual/2026/poster/{poster_id}'
        links = f'[[paper]({url})]'
        if poster_id in code_links:
            links += f' [[code]({code_links[poster_id]})]'
        title = title.replace('|', '\\|')
        new_rows[paper_section(title)].append(f'| 2026 | NeurIPS | [{title}]({url}) | {title[:120]} | {today} |')

    inserted = 0
    for section in SECTIONS:
        if not new_rows[section]:
            continue
        marker = f'### {section}'
        if marker not in lines:
            raise SystemExit(f'Missing section: {section}')
        section_index = lines.index(marker)
        header_index = section_index + 1
        while lines[header_index] != TABLE_HEADER:
            header_index += 1
        lines[header_index + 2:header_index + 2] = new_rows[section]
        inserted += len(new_rows[section])

    position = 0
    while position < len(lines):
        if lines[position] != TABLE_HEADER:
            position += 1
            continue
        row_start = position + 2
        row_end = row_start
        while row_end < len(lines) and re.match(r'^\|\s*\d{4}\s*\|', lines[row_end]):
            row_end += 1
        rows = sorted(lines[row_start:row_end], key=row_sort_key)
        lines[row_start:row_end] = rows
        position = row_start + len(rows)

    out = '\n'.join(lines)
    readme.write_bytes(out.encode('utf-8-sig' if has_bom else 'utf-8'))
    print(f'Candidates: {len(unique)}, Added: {inserted}, With code: {len(code_links)}')


if __name__ == '__main__':
    main()
