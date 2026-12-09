"""Refresh profile cards from public GitHub metadata without star counters."""
from collections import Counter
from datetime import datetime, timedelta, timezone
from html import escape
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
USER = 'Alervery'
repos = []
page = 1
while True:
    url = f'https://api.github.com/users/{USER}/repos?per_page=100&type=owner&page={page}'
    request = urllib.request.Request(url, headers={'User-Agent': 'Alervery-public-profile'})
    with urllib.request.urlopen(request, timeout=20) as response:
        batch = json.load(response)
    assert isinstance(batch, list) and all(r.get('private') is False for r in batch)
    repos.extend(batch)
    if len(batch) < 100:
        break
    page += 1

languages = Counter(r['language'] for r in repos if r.get('language'))
snapshot = {
    'source': f'https://api.github.com/users/{USER}/repos',
    'date': datetime.now(timezone(timedelta(hours=8))).date().isoformat(),
    'publicRepositories': len(repos),
    'nonForkRepositories': sum(not r['fork'] for r in repos),
    'forkRepositories': sum(r['fork'] for r in repos),
    'languagesByPrimaryRepositoryLanguageIncludingForks': dict(languages.most_common()),
}
(ROOT / 'data').mkdir(exist_ok=True)
(ROOT / 'data/public-stats.json').write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')

STYLE = '''<style>.surface{fill:#f6f8fc;stroke:#d4dfec}.title{fill:#456b92;font:600 16px 'Trebuchet MS',Verdana,sans-serif}.text{fill:#334f69;font:13px 'Trebuchet MS',Verdana,sans-serif}.note{fill:#64748b;font:10px 'Trebuchet MS',Verdana,sans-serif}.number{fill:#456b92;font:600 16px 'Trebuchet MS',Verdana,sans-serif}@media(prefers-color-scheme:dark){.surface{fill:#142131;stroke:#30445c}.title,.number{fill:#9ec8f4}.text{fill:#d4dfed}.note{fill:#9aadc2}}</style>'''


def card(title, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="430" height="165" viewBox="0 0 430 165" role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{STYLE}<rect class="surface" x=".5" y=".5" width="429" height="164" rx="9"/><text class="title" x="22" y="31">{escape(title)}</text>{body}<text class="note" x="22" y="149">PUBLIC SNAPSHOT · {snapshot['date']}</text></svg>'''


overview = ''
for y, label, value in [(64, 'Public repositories', snapshot['publicRepositories']),
                         (94, 'Non-fork repositories', snapshot['nonForkRepositories']),
                         (124, 'Fork repositories', snapshot['forkRepositories'])]:
    overview += f'<text class="text" x="22" y="{y}">{label}</text><text class="number" x="395" y="{y}" text-anchor="end">{value}</text>'

palette = ['#668fc1', '#c38ba6', '#69a5a0', '#b89d68', '#8b84ad', '#7793a0']
body = ''
total = sum(languages.values())
items = languages.most_common(5)
if len(languages) > 5:
    items.append(('Other', total - sum(value for _, value in items)))
x = 22.0
for index, (name, value) in enumerate(items):
    width = 386 * value / max(total, 1)
    body += f'<rect x="{x:.2f}" y="49" width="{width:.2f}" height="10" fill="{palette[index]}"/>'
    x += width
    col, row = index % 2, index // 2
    lx, ly = 22 + col * 197, 83 + row * 20
    body += f'<circle cx="{lx+4}" cy="{ly-4}" r="4" fill="{palette[index]}"/><text class="text" x="{lx+16}" y="{ly}">{escape(name)} · {value}</text>'
body += '<text class="note" x="22" y="133">PRIMARY LANGUAGE PER REPOSITORY · INCLUDING FORKS</text>'

(ROOT / 'assets/github-overview.svg').write_text(card('Public repositories', overview), encoding='utf-8', newline='\n')
(ROOT / 'assets/languages.svg').write_text(card('Repository languages', body), encoding='utf-8', newline='\n')
print(json.dumps({'publicRepositories': len(repos), 'nonForkRepositories': snapshot['nonForkRepositories'], 'languageGroups': len(languages), 'date': snapshot['date']}, ensure_ascii=False))
