"""Palette + helpers. Matches the obsidian / rose / violet / cyan observatory style."""
import random
from xml.sax.saxutils import escape

ROSE, ROSE_L, ROSE_D, ROSE_DD = "#799aba", "#c0cfe1", "#5c82a2", "#3f5e72"
VIOLET, VIOLET_L = "#9a94b8", "#d3d1e1"
CYAN, CYAN_L = "#4e848c", "#9ac1c6"
AMBER, AMBER_L = "#a88d58", "#c2b787"
WHITE, TXT, TXT2, MUTED, DIM, LINE, LINE2 = "#fafafa", "#e4e4e7", "#a1a1aa", "#71717a", "#52525b", "#27272a", "#18181b"

SANS = "'Inter',-apple-system,'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','SF Mono',Menlo,Consolas,monospace"


def esc(s):
    return escape(str(s))


BASE_CSS = f"""
.sans{{font-family:{SANS};}} .mono{{font-family:{MONO};}}
.hdr{{font-family:{MONO};font-size:11px;letter-spacing:2px;font-weight:700;}}
.meta{{font-family:{MONO};font-size:9.5px;letter-spacing:1.4px;fill:{MUTED};}}
.dot{{animation:dp 2.4s ease-in-out infinite;}} @keyframes dp{{0%,100%{{opacity:1}}50%{{opacity:.3}}}}
.tw{{animation:tw 2.8s ease-in-out infinite;}} @keyframes tw{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
.b-pulse{{animation:bp 3.4s ease-in-out infinite;}} @keyframes bp{{0%,100%{{stroke-opacity:.32}}50%{{stroke-opacity:.92}}}}
.blink{{animation:bl 1.1s step-end infinite;}} @keyframes bl{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""


def svg_open(w, h, title, css="", defs=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(title)}">
<title>{esc(title)}</title>
<defs>
<linearGradient id="panel" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#0e0e14"/><stop offset="100%" stop-color="#050508"/></linearGradient>
<linearGradient id="sheen" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#fff" stop-opacity="0"/><stop offset="50%" stop-color="#fff" stop-opacity=".08"/><stop offset="100%" stop-color="#fff" stop-opacity="0"/></linearGradient>
<filter id="glow" x="-30%" y="-40%" width="160%" height="180%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
{defs}
<style>{BASE_CSS}{css}</style>
</defs>
'''


def panel(x, y, w, h, accent, gid, top=True, sweep=True, r=14):
    """Card in the reference style: dark gradient, gradient top strip, sheen sweep, pulsing border."""
    a1, a2 = accent if isinstance(accent, tuple) else (accent, accent)
    o = [f'<linearGradient id="top{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{w}" y2="0"><stop offset="0%" stop-color="{a1}"/><stop offset="100%" stop-color="{a2}"/></linearGradient>',
         f'<clipPath id="cp{gid}"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>']
    body = [f'<g transform="translate({x},{y})"><g clip-path="url(#cp{gid})">',
            f'<rect width="{w}" height="{h}" fill="url(#panel)"/>']
    if top:
        body.append(f'<rect width="{w}" height="3.5" fill="url(#top{gid})"/>')
    if sweep:
        body.append(f'<rect width="{max(70, w*0.16):.0f}" height="{h}" fill="url(#sheen)" style="animation:sw{gid} {5 + (sum(map(ord, gid)) % 3)}s ease-in-out infinite"/>')
        body.append(f'<style>@keyframes sw{gid}{{0%{{transform:translateX(-{max(70, w*0.16):.0f}px)}}60%,100%{{transform:translateX({w+20}px)}}}}</style>')
    body.append('</g>')
    body.append(f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="{r-.5}" fill="none" stroke="{a1}" stroke-width="1.3" class="b-pulse"/>')
    body.append('</g>')
    return "<defs>" + "".join(o) + "</defs>" + "".join(body)


def header_row(x, y, label, color, light, idx=None, right_x=None):
    o = [f'<circle cx="{x}" cy="{y-4}" r="3.8" fill="{color}" class="dot"/>',
         f'<text x="{x+12}" y="{y}" class="hdr" fill="{light}">{esc(label)}</text>']
    if idx and right_x:
        o.append(f'<text x="{right_x}" y="{y}" text-anchor="end" class="mono" font-size="10" font-weight="700" fill="{DIM}">{idx}</text>')
    return "".join(o)


def mini_const(x, y, color, seed=1, scale=1.0):
    rnd = random.Random(seed)
    pts = [(x, y)]
    for _ in range(3):
        px, py = pts[-1]
        pts.append((px + rnd.uniform(18, 30) * scale, py + rnd.uniform(-14, 14) * scale))
    d = "M " + " L ".join(f"{a:.0f} {b:.0f}" for a, b in pts)
    o = [f'<g opacity=".5"><path d="{d}" fill="none" stroke="{color}" stroke-width="1" stroke-dasharray="2 3"/>']
    for i, (a, b) in enumerate(pts):
        c = "#ffffff" if i % 2 else color
        o.append(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="{2.2 if i % 2 else 1.9}" fill="{c}" class="dot" style="animation-delay:{i*.6:.1f}s"/>')
    ex, ey = pts[-1]
    o.append(f'<path d="M {ex:.0f} {ey-7:.0f} L {ex+1:.0f} {ey-1:.0f} L {ex+7:.0f} {ey:.0f} L {ex+1:.0f} {ey+1:.0f} L {ex:.0f} {ey+7:.0f} L {ex-1:.0f} {ey+1:.0f} L {ex-7:.0f} {ey:.0f} L {ex-1:.0f} {ey-1:.0f} Z" fill="#fff" class="tw"/></g>')
    return "".join(o)


def stars(w, h, n, seed=7, avoid=None):
    rnd = random.Random(seed)
    o = []
    for _ in range(n):
        x, y = rnd.uniform(6, w - 6), rnd.uniform(6, h - 6)
        if avoid and any(a[0] <= x <= a[2] and a[1] <= y <= a[3] for a in avoid):
            continue
        r = rnd.choice([.5, .6, .8, 1.0, 1.2])
        c = rnd.choice(["#ffffff", "#ffffff", "#ffffff", ROSE_L, CYAN_L, VIOLET_L])
        if rnd.random() < .35:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" class="tw" style="animation-delay:{rnd.uniform(0,3):.1f}s;animation-duration:{rnd.uniform(2.2,4.8):.1f}s"/>')
        else:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" opacity="{rnd.uniform(.25,.7):.2f}"/>')
    return "".join(o)


def sparkle(x, y, s, fill="#ffffff", cls="tw"):
    return (f'<path d="M {x} {y-s} L {x+s*.22:.1f} {y-s*.22:.1f} L {x+s} {y} L {x+s*.22:.1f} {y+s*.22:.1f} L {x} {y+s} '
            f'L {x-s*.22:.1f} {y+s*.22:.1f} L {x-s} {y} L {x-s*.22:.1f} {y-s*.22:.1f} Z" fill="{fill}" class="{cls}"/>')
