"""Build the profile's SVG mastheads and responsive product-image spread.

Standard-library only. Product PNGs are embedded unchanged; viewBoxes and
`meet` preserve the complete images. No screenshot region is cropped.
"""
from base64 import b64encode
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'profile'
OUT.mkdir(parents=True, exist_ok=True)
THEMES = {
    'light': {'ink': '#17191C', 'secondary': '#555B62', 'accent': '#BF402C'},
    'dark': {'ink': '#F0EEE8', 'secondary': '#ABB2BA', 'accent': '#F07B61'},
}


def text(x, y, value, size, color, weight=400, spacing=0, anchor='start'):
    return (f'<text x="{x}" y="{y}" fill="{color}" '
            f'font-family="Arial, Helvetica, sans-serif" font-size="{size}" '
            f'font-weight="{weight}" letter-spacing="{spacing}" '
            f'text-anchor="{anchor}">{value}</text>')


def save(name, w, h, body, title, description):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">'
        f'<title id="title">{escape(title)}</title>'
        f'<desc id="desc">{escape(description)}</desc>{body}</svg>\n'
    )


for theme, c in THEMES.items():
    for mobile in (False, True):
        # Transparent canvas: the masthead belongs to the GitHub page itself.
        if mobile:
            w, h = 640, 312
            body = text(0, 22, 'COMPUTER ENGINEERING', 16, c['secondary'], 500, 1)
            body += text(636, 22, 'NMIMS / MUMBAI', 16, c['secondary'], 500, 1, 'end')
            body += text(0, 157, 'Arnav', 112, c['ink'], 700, -3.4)
            body += text(0, 277, f'Deshpande<tspan fill="{c["accent"]}">.</tspan>', 112, c['ink'], 700, -3.4)
            body += text(634, 112, 'AI &amp; BACKEND', 17, c['secondary'], 500, .5, 'end')
            body += text(634, 140, 'NATIVE APPS', 17, c['secondary'], 500, .5, 'end')
        else:
            w, h = 1200, 428
            body = text(0, 26, 'COMPUTER ENGINEERING', 19, c['secondary'], 500, 1.6)
            body += text(1196, 26, 'NMIMS / MUMBAI', 19, c['secondary'], 500, 1.6, 'end')
            body += text(0, 202, 'Arnav', 190, c['ink'], 700, -5.5)
            body += text(0, 392, f'Deshpande<tspan fill="{c["accent"]}">.</tspan>', 190, c['ink'], 700, -5.5)
            body += text(1194, 141, 'AI &amp; BACKEND', 25, c['secondary'], 500, .5, 'end')
            body += text(1194, 180, 'NATIVE APPS', 25, c['secondary'], 500, .5, 'end')
        suffix = '-mobile' if mobile else ''
        save(f'masthead-{theme}{suffix}.svg', w, h, body,
             'Arnav Deshpande.',
             'Computer Engineering at NMIMS, Mumbai. AI, backend engineering, and native apps.')


images = {name: b64encode((OUT / f'{name}-preview.png').read_bytes()).decode()
          for name in ('notch', 'carrick')}
for mobile in (False, True):
    # Complete product previews, with equal visual weight. No invented mock UI.
    if mobile:
        w, h = 640, 680
        positions = [(0, 0, 640, 320), (0, 360, 640, 314)]
    else:
        w, h = 1200, 294
        positions = [(0, 0, 584, 292), (616, 0, 584, 292)]
    body = ''
    for i, (name, (x, y, iw, ih)) in enumerate(zip(('notch', 'carrick'), positions)):
        body += f'<defs><clipPath id="image-{i}"><rect x="{x}" y="{y}" width="{iw}" height="{ih}" rx="8"/></clipPath></defs>'
        body += (f'<image x="{x}" y="{y}" width="{iw}" height="{ih}" '
                 f'preserveAspectRatio="xMidYMid meet" clip-path="url(#image-{i})" '
                 f'href="data:image/png;base64,{images[name]}"/>')
    suffix = '-mobile' if mobile else ''
    save(f'selected-work{suffix}.svg', w, h, body,
         'Notch Player and CARRICK — product previews',
         'Notch Player shows its music island and lock-screen record using demo tracks. '
         'CARRICK shows a sample field report and the planner review interface, using synthetic data.')

print('Built four mastheads and two responsive product spreads.')
