"""Generate the self-contained SVG technology labels used by this profile."""
from html import escape
from pathlib import Path

assets = Path(__file__).resolve().parents[1] / 'assets'
assets.mkdir(exist_ok=True)
labels = [('python', 'Python', 'Py'), ('typescript', 'TypeScript', 'TS'),
          ('react', 'React', 'R'), ('fastapi', 'FastAPI', 'F'),
          ('android', 'Android', 'A'), ('git', 'Git', '+')]
for name, label, glyph in labels:
    label, glyph = escape(label), escape(glyph)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="128" height="31" role="img" aria-label="{label}">
<title>{label}</title><rect x=".5" y=".5" width="127" height="30" rx="6" fill="#245d8d" stroke="#427ba9"/>
<rect x="7" y="6" width="23" height="19" rx="4" fill="#ffffff" opacity=".13"/>
<text x="18.5" y="19.5" text-anchor="middle" fill="#ffffff" font-family="Consolas,monospace" font-size="10" font-weight="700">{glyph}</text>
<text x="38" y="20.5" fill="#ffffff" font-family="Trebuchet MS,Verdana,sans-serif" font-size="13">{label}</text></svg>'''
    (assets / (name + '.svg')).write_text(svg, encoding='utf-8', newline='\n')
print('Built 6 technology labels.')
