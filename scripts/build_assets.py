"""Builds the static SVGs in assets/. Edit the CONTENT section, then run:  python scripts/build_assets.py"""
import math
import os
from theme import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(OUT, exist_ok=True)

# ═══════════════════════════════ CONTENT ═══════════════════════════════
NAME = "Harsh Kadam"
ROLE = "AI/ML Engineer & Software Developer · Agentic AI · Secure Intelligent Systems"
TAGLINES = [
    "Turning complex problems into intelligent, scalable software systems.",
    "Engineering agentic AI pipelines, secure backends & optimization engines.",
    "Exploring AI and cybersecurity through research-driven engineering.",
]
TELEMETRY_LEFT = "APPLIED AI · AGENTIC SYSTEMS · CYBERSECURITY · EVOLUTIONARY COMPUTING"
TELEMETRY_RIGHT = "MUMBAI, MH · IST UTC+05:30"

IDENTITY = [
    ("Role", "AI/ML Engineer · Software Developer"),
    ("Focus", "Agentic AI · Intelligent Systems"),
    ("Base", "Mumbai, Maharashtra · IST"),
    ("Runtime", "FastAPI · PostgreSQL · Docker"),
    ("ML Stack", "scikit-learn · SHAP · Gemini API"),
    ("Active", "GenoScript-PGx → ClinPGx integration"),
    ("Links", "github.com/harshkdm31"),
]
DOMAINS = [
    ("Applied AI & Machine Learning", ROSE),
    ("Generative AI & Agentic Systems", VIOLET),
    ("Cybersecurity & Digital Trust", ROSE),
    ("Explainable & Interpretable AI", VIOLET),
    ("AI in Pharmacogenomics", CYAN),
    ("Evolutionary Computation", AMBER),
    ("Full-Stack Engineering", CYAN),
    ("Algorithms & Computational Complexity", AMBER),
    ("Computational Research", ROSE),
]
STATUS = [("COLLAB", "OPEN TO COLLABORATION", "#34d399"), ("MODE", "THEORY → IMPLEMENTATION", ROSE_L), ("BUILD", "SYSTEMS OPERATIONAL", CYAN_L)]

MATRIX = [
    ("ML & AGENTIC AI", (VIOLET, "#baabc7"), VIOLET_L, "01",
     [("Python", "#3b82f6"), ("scikit-learn", AMBER), ("Pandas", VIOLET), ("NumPy", CYAN), ("Gemini API", ROSE),
      ("Multi-Agent", VIOLET_L), ("SHAP", ROSE_L), ("NetworkX", CYAN_L), ("Plotly", "#34d399")],
     ("MODEL LAYER", "INFERENCE · AGENTS"), .86),
    ("BACKEND & TOOLING", (CYAN, CYAN_L), CYAN_L, "02",
     [("FastAPI", "#34d399"), ("Streamlit", ROSE), ("PostgreSQL", "#3b82f6"), ("SQLite", CYAN_L), ("Prisma", VIOLET_L),
      ("Uvicorn", AMBER), ("Docker", "#3b82f6"), ("Linux", AMBER_L), ("Git", ROSE)],
     ("SERVICE LAYER", "API · CONTAINERS"), .82),
]
CORE_LANGS = "Python · C · Java · JavaScript · SQL · HTML5 · CSS3"

BUILDS = [
    dict(slug="ARGUS", title="ARGUS", color=CYAN, color2=ROSE, glyph="eye",
         lines=["Evidence-first digital trust engine:", "fuses threat intel into a live trust", "graph + auditable Trust Passports."],
         lang="Python", badge="◆ NextGen Hackathon '26 · Finalist", badge_col=AMBER_L),
    dict(slug="GenoScript-PGx", title="GenoScript-PGx", color=VIOLET, color2=ROSE, glyph="helix",
         lines=["Pharmacogenomic drug-response", "inference from CYP genotypes, with", "SHAP-attributed, ClinPGx-grounded output."],
         lang="Python", badge="◇ Active research", badge_col=VIOLET_L),
    dict(slug="MOEA-Scheduling", title="MOEA Scheduler", color=AMBER, color2=ROSE, glyph="pareto",
         lines=["NSGA-II scheduler co-optimizing", "makespan × energy; Pareto fronts", "benchmarked with HV & IGD."],
         lang="Python", badge="◇ Evolutionary computing", badge_col=AMBER_L),
    dict(slug="SENTRY", title="SENTRY", color=ROSE, color2=VIOLET, glyph="radar",
         lines=["Real-time threat detection over", "network, endpoint & app telemetry;", "anomalies mapped to MITRE ATT&CK."],
         lang="Python", badge="◇ SOC · Host isolation", badge_col=ROSE_L),
]
FOOTER_KICKER = "✦  HARSH KADAM  ·  MUMBAI  ✦"
FOOTER_LINE = "From theory to implementation: engineering intelligent systems."
FOOTER_META = "HARSHKDM31 · APPLIED AI · AGENTIC SYSTEMS · SECURE SOFTWARE"
# ═══════════════════════════════════════════════════════════════════════


def save(name, parts):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write("\n".join(parts) + "\n</svg>\n")
    print("wrote", name)


# ───────────────────────── banner ─────────────────────────
def banner():
    W, H = 1000, 264
    defs = f'''
<linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#07070a"/><stop offset="50%" stop-color="#080a09"/><stop offset="100%" stop-color="#050508"/></linearGradient>
<radialGradient id="nc" cx="77%" cy="48%" r="50%"><stop offset="0%" stop-color="{ROSE}" stop-opacity=".24"/><stop offset="40%" stop-color="{ROSE_DD}" stop-opacity=".1"/><stop offset="100%" stop-color="#050508" stop-opacity="0"/></radialGradient>
<radialGradient id="nv" cx="62%" cy="20%" r="44%"><stop offset="0%" stop-color="#9899ba" stop-opacity=".16"/><stop offset="100%" stop-color="#050508" stop-opacity="0"/></radialGradient>
<radialGradient id="ny" cx="94%" cy="82%" r="36%"><stop offset="0%" stop-color="{CYAN}" stop-opacity=".12"/><stop offset="100%" stop-color="#050508" stop-opacity="0"/></radialGradient>
<radialGradient id="alpha" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#fff"/><stop offset="18%" stop-color="#edf1f6" stop-opacity=".96"/><stop offset="42%" stop-color="{ROSE}" stop-opacity=".6"/><stop offset="72%" stop-color="#496d87" stop-opacity=".22"/><stop offset="100%" stop-color="#385363" stop-opacity="0"/></radialGradient>
<radialGradient id="beta" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#fff"/><stop offset="40%" stop-color="{CYAN_L}" stop-opacity=".7"/><stop offset="100%" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
<linearGradient id="cl" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#d1d3e1" stop-opacity=".5"/><stop offset="45%" stop-color="#9db5cf" stop-opacity=".8"/><stop offset="100%" stop-color="{ROSE_L}" stop-opacity=".95"/></linearGradient>
<linearGradient id="arm1" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#9db5cf" stop-opacity=".6"/><stop offset="50%" stop-color="{VIOLET}" stop-opacity=".28"/><stop offset="100%" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>
<linearGradient id="met" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#fff" stop-opacity="0"/><stop offset="65%" stop-color="{ROSE_L}" stop-opacity=".7"/><stop offset="100%" stop-color="#fff"/></linearGradient>
<linearGradient id="ul" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{ROSE}"/><stop offset="70%" stop-color="{ROSE_L}" stop-opacity=".8"/><stop offset="100%" stop-color="{ROSE_L}" stop-opacity="0"/></linearGradient>
<linearGradient id="shim" gradientUnits="userSpaceOnUse" x1="-200" y1="0" x2="100" y2="0"><stop offset="0%" stop-color="{ROSE_L}"/><stop offset="45%" stop-color="#fff"/><stop offset="55%" stop-color="#fff"/><stop offset="100%" stop-color="{ROSE_L}"/><animate attributeName="x1" values="-200;600;-200" dur="6s" repeatCount="indefinite"/><animate attributeName="x2" values="100;900;100" dur="6s" repeatCount="indefinite"/></linearGradient>
<clipPath id="bc"><rect width="{W}" height="{H}" rx="16"/></clipPath>'''
    css = """.flow{stroke-dasharray:30 260;animation:fl 4.6s ease-in-out infinite;} @keyframes fl{0%{stroke-dashoffset:290;opacity:0}15%{opacity:.95}85%{opacity:.9}100%{stroke-dashoffset:-30;opacity:0}}
.met{animation:mt 7s linear infinite;} @keyframes mt{0%,70%{transform:translate(0,0);opacity:0}72%{opacity:1}84%,100%{transform:translate(-260px,130px);opacity:0}}
.core{animation:cp 3.2s ease-in-out infinite;} @keyframes cp{0%,100%{opacity:.95}50%{opacity:.5}}"""
    o = [svg_open(W, H, f"Hi, I'm {NAME}: {ROLE}", css, defs)]
    o.append('<g clip-path="url(#bc)">')
    for g in ("bg", "nc", "nv", "ny"):
        o.append(f'<rect width="{W}" height="{H}" fill="url(#{g})"/>')
    o.append(stars(W, H, 150, seed=12, avoid=[(40, 60, 620, 220)]))
    o.append(stars(W, H, 30, seed=4))
    # orbits around alpha star
    ax, ay = 778, 120
    o.append(f'<g opacity=".8"><animateTransform attributeName="transform" type="rotate" from="0 {ax} {ay}" to="360 {ax} {ay}" dur="120s" repeatCount="indefinite"/>')
    for rx, ry, op, dash in [(70, 24, .55, ""), (128, 44, .35, ' stroke-dasharray="3 6"'), (190, 64, .22, "")]:
        o.append(f'<ellipse cx="{ax}" cy="{ay}" rx="{rx}" ry="{ry}" transform="rotate(-16 {ax} {ay})" fill="none" stroke="url(#arm1)" stroke-opacity="{op}" stroke-width="1.2"{dash}/>')
    o.append('</g>')
    # HK constellation
    P = {"h1": (652, 56), "h2": (656, 122), "h3": (650, 192), "h4": (718, 60), "h5": (714, 122), "h6": (720, 190),
         "k1": (782, 52), "k2": ax, "k3": (784, 196), "k4": (850, 62), "k5": (860, 186)}
    P["k2"] = (ax, ay)
    edges = [("h1", "h2"), ("h2", "h3"), ("h4", "h5"), ("h5", "h6"), ("h2", "h5"), ("k1", "k2"), ("k2", "k3"), ("k2", "k4"), ("k2", "k5")]
    d = " ".join(f"M {P[a][0]} {P[a][1]} L {P[b][0]} {P[b][1]}" for a, b in edges)
    o.append(f'<path d="{d}" fill="none" stroke="url(#cl)" stroke-width="1.3"/>')
    for i, (a, b) in enumerate(edges):
        o.append(f'<path d="M {P[a][0]} {P[a][1]} L {P[b][0]} {P[b][1]}" fill="none" stroke="#fff" stroke-width="1.6" pathLength="290" class="flow" style="animation-delay:{i*.5:.1f}s"/>')
    for k, (x, y) in P.items():
        if k == "k2":
            continue
        c = ROSE_L if k.startswith("h") else CYAN_L
        o.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{c}" class="tw" style="animation-delay:{(sum(map(ord, k)) % 30) / 10}s"/><circle cx="{x}" cy="{y}" r="1.2" fill="#fff"/>')
    bx, by = P["k5"]
    o.append(f'<circle cx="{bx}" cy="{by}" r="11" fill="url(#beta)" class="core"/>' + sparkle(bx, by, 9))
    o.append(f'<circle cx="{ax}" cy="{ay}" r="30" fill="url(#alpha)" class="core"/>')
    o.append(f'<path d="M {ax-26} {ay} L {ax+26} {ay} M {ax} {ay-26} L {ax} {ay+26}" stroke="#fff" stroke-opacity=".55" stroke-width=".8"/>')
    o.append(sparkle(ax, ay, 14, "#fff", "core") + f'<circle cx="{ax}" cy="{ay}" r="3.2" fill="#fff"/>')
    o.append(f'<circle cx="915" cy="38" r="4" fill="{CYAN_L}" opacity=".85" class="tw"/>')
    # meteors
    o.append(f'<g class="met"><line x1="930" y1="20" x2="980" y2="0" stroke="url(#met)" stroke-width="1.4" stroke-linecap="round"/></g>')
    o.append(f'<g class="met" style="animation-delay:3.4s"><line x1="560" y1="30" x2="600" y2="14" stroke="url(#met)" stroke-width="1.1" stroke-linecap="round"/></g>')
    o.append('</g>')
    o.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="15.5" fill="none" stroke="{LINE}"/>')
    # text
    o.append(f'<text x="58" y="112" class="sans" font-size="44" font-weight="800" letter-spacing="-.5" fill="{WHITE}">Hi, I\'m <tspan fill="url(#shim)">{esc(NAME)}</tspan></text>')
    o.append(f'<rect x="232" y="128" width="250" height="3" rx="1.5" fill="url(#ul)"/>')
    o.append(f'<text x="58" y="166" class="sans" font-size="15.5" fill="{TXT}">{esc(ROLE)}</text>')
    # typing line
    fs, tx, ty = 12.5, 80, 204
    o.append(f'<text x="58" y="{ty}" class="mono" font-size="{fs}" fill="{MUTED}">//</text>')
    slot = 7.0
    total = slot * len(TAGLINES)
    caret = [(0, tx)]
    for i, t in enumerate(TAGLINES):
        wt = len(t) * fs * .6 + 2
        s = i * slot
        pts = [(0, 0), (s, 0), (s + 2.6, wt), (s + 5.9, wt), (s + 6.6, 0), (total, 0)]
        pts = [p for j, p in enumerate(pts) if j == 0 or p[0] > pts[j - 1][0]]
        kt = ";".join(f"{p[0]/total:.4f}" for p in pts)
        o.append(f'<clipPath id="tl{i}"><rect x="{tx}" y="{ty-14}" height="20" width="0"><animate attributeName="width" values="{";".join(f"{p[1]:.1f}" for p in pts)}" keyTimes="{kt}" dur="{total}s" repeatCount="indefinite"/></rect></clipPath>')
        o.append(f'<text x="{tx}" y="{ty}" class="mono" font-size="{fs}" fill="{TXT2}" clip-path="url(#tl{i})">{esc(t)}</text>')
        caret += [(s + .001 if s else 0, tx), (s + 2.6, tx + wt), (s + 5.9, tx + wt), (s + 6.6, tx)]
    caret.append((total, tx))
    cl = []
    for p in caret:
        if not cl or p[0] > cl[-1][0]:
            cl.append(p)
    o.append(f'<rect x="{tx}" y="{ty-11}" width="7" height="14" fill="{ROSE}" class="blink"><animate attributeName="x" values="{";".join(f"{p[1]:.1f}" for p in cl)}" keyTimes="{";".join(f"{p[0]/total:.4f}" for p in cl)}" dur="{total}s" repeatCount="indefinite"/></rect>')
    save("banner.svg", o)


# ───────────────────────── telemetry bar ─────────────────────────
def telemetry_bar():
    W, H = 1000, 40
    defs = f'''<linearGradient id="bb" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#09090b"/><stop offset="50%" stop-color="#0a0b0b"/><stop offset="100%" stop-color="#09090b"/></linearGradient>
<linearGradient id="bm" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="{ROSE}" stop-opacity="0"/><stop offset="50%" stop-color="#9db5cf" stop-opacity=".18"/><stop offset="100%" stop-color="{ROSE}" stop-opacity="0"/></linearGradient>
<clipPath id="bc"><rect width="{W}" height="{H}" rx="8"/></clipPath>'''
    css = f""".tag{{font-family:{MONO};font-size:10px;letter-spacing:1.4px;fill:{TXT2};}} .acc{{fill:{ROSE_L};font-weight:700;}}
.beam{{animation:bm 5.5s ease-in-out infinite;}} @keyframes bm{{0%{{transform:translateX(-240px)}}100%{{transform:translateX(1040px)}}}}"""
    o = [svg_open(W, H, "Live telemetry", css, defs)]
    o.append(f'<g clip-path="url(#bc)"><rect width="{W}" height="{H}" fill="url(#bb)"/><rect width="220" height="{H}" fill="url(#bm)" class="beam"/></g>')
    o.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="7.5" fill="none" stroke="{LINE}"/>')
    o.append(f'<circle cx="24" cy="20.5" r="3" fill="{ROSE}" class="dot"/><text x="36" y="24" class="tag"><tspan class="acc">LIVE TELEMETRY</tspan> · {esc(TELEMETRY_LEFT)}</text>')
    o.append(f'<circle cx="{W-226}" cy="20.5" r="2.6" fill="{CYAN_L}" class="dot" style="animation-delay:1.1s"/><text x="{W-24}" y="24" text-anchor="end" class="tag"><tspan class="acc">{esc(TELEMETRY_RIGHT)}</tspan></text>')
    save("telemetry-bar.svg", o)


# ───────────────────────── divider ─────────────────────────
def divider():
    W, H = 1000, 24
    defs = f'''<linearGradient id="dg" gradientUnits="userSpaceOnUse" x1="20" y1="0" x2="980" y2="0"><stop offset="0%" stop-color="{VIOLET}" stop-opacity="0"/><stop offset="22%" stop-color="{VIOLET}" stop-opacity=".9"/><stop offset="50%" stop-color="{ROSE}"/><stop offset="78%" stop-color="{CYAN}" stop-opacity=".9"/><stop offset="100%" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>
<radialGradient id="orb" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#fff"/><stop offset="40%" stop-color="{ROSE_L}" stop-opacity=".95"/><stop offset="100%" stop-color="{ROSE}" stop-opacity="0"/></radialGradient>
<filter id="soft" filterUnits="userSpaceOnUse" x="0" y="0" width="1000" height="24"><feGaussianBlur stdDeviation="2.5"/></filter>'''
    css = ".travel{animation:tr 5s ease-in-out infinite alternate;} @keyframes tr{from{transform:translateX(-380px)}to{transform:translateX(380px)}}"
    o = [svg_open(W, H, "divider", css, defs)]
    o.append('<rect x="20" y="9" width="960" height="6" rx="3" fill="url(#dg)" filter="url(#soft)" opacity=".65"/><rect x="20" y="10.75" width="960" height="2.5" rx="1.25" fill="url(#dg)"/>')
    o.append('<g class="travel"><circle cx="500" cy="12" r="9" fill="url(#orb)"/></g>' + sparkle(500, 12, 9, ROSE_L))
    save("divider.svg", o)


# ───────────────────────── system identity ─────────────────────────
def identity():
    W, H = 1000, 330
    pw = 490
    o = [svg_open(W, H, "System identity: neofetch profile and research domains")]
    # terminal
    o.append(panel(0, 0, pw, H, ROSE, "t", top=False, sweep=False))
    o.append(f'<rect x="1" y="1" width="{pw-2}" height="38" rx="13" fill="#0c0c11"/><rect x="1" y="26" width="{pw-2}" height="13" fill="#0c0c11"/><line x1="1" y1="39" x2="{pw-1}" y2="39" stroke="{LINE2}"/>')
    for i, c in enumerate(["#799aba", "#a88d58", "#10b981"]):
        o.append(f'<circle cx="{22+i*16}" cy="20" r="5" fill="{c}" opacity=".9"/>')
    o.append(f'<text x="{pw/2}" y="24" text-anchor="middle" class="mono" font-size="10.5" fill="{MUTED}">harsh@devbox:~ — zsh</text>')
    o.append(f'<text x="22" y="70" class="mono" font-size="12"><tspan fill="{ROSE_L}" font-weight="700">harsh@devbox</tspan><tspan fill="{TXT2}"> :~$ </tspan><tspan fill="{TXT}">neofetch --minimal</tspan></text>')
    # mini HK glyph
    g = [(30, 110), (32, 140), (29, 170), (60, 112), (58, 140), (61, 168), (84, 108), (82, 140), (85, 172), (110, 116), (112, 166)]
    e = [(0, 1), (1, 2), (3, 4), (4, 5), (1, 4), (6, 7), (7, 8), (7, 9), (7, 10)]
    o.append('<g opacity=".9">' + "".join(f'<line x1="{g[a][0]}" y1="{g[a][1]}" x2="{g[b][0]}" y2="{g[b][1]}" stroke="{ROSE}" stroke-opacity=".55"/>' for a, b in e))
    o.append("".join(f'<circle cx="{x}" cy="{y}" r="{2.6 if i==7 else 1.8}" fill="{"#fff" if i==7 else ROSE_L}" class="dot" style="animation-delay:{i*.3:.1f}s"/>' for i, (x, y) in enumerate(g)) + '</g>')
    o.append(f'<text x="24" y="200" class="mono" font-size="9.5" letter-spacing="1.4" fill="{ROSE_D}">HK · ✦</text>')
    o.append(f'<text x="148" y="100" class="mono" font-size="12" font-weight="700" fill="{ROSE_L}">harsh@github.com</text>')
    o.append(f'<line x1="148" y1="108" x2="300" y2="108" stroke="{LINE}"/>')
    for i, (k, v) in enumerate(IDENTITY):
        y = 130 + i * 24
        vc = CYAN_L if k in ("Links",) else (AMBER_L if k == "Active" else TXT)
        o.append(f'<text x="148" y="{y}" class="mono" font-size="11" font-weight="700" fill="{ROSE_L}">{esc(k)}</text><text x="218" y="{y}" class="mono" font-size="11" fill="{vc}">{esc(v)}</text>')
    for i, c in enumerate([ROSE, "#9db5cf", ROSE_L, VIOLET, CYAN, "#ffffff"]):
        o.append(f'<rect x="{148+i*24}" y="{130+len(IDENTITY)*24-8}" width="18" height="6" rx="2" fill="{c}"/>')
    o.append(f'<text x="22" y="{H-22}" class="mono" font-size="12"><tspan fill="{ROSE_L}" font-weight="700">harsh@devbox</tspan><tspan fill="{TXT2}"> :~$ </tspan></text><rect x="138" y="{H-33}" width="7" height="14" fill="{ROSE}" class="blink"/>')

    # research domains
    x0 = pw + 20
    o.append(panel(x0, 0, W - x0, H, VIOLET, "r", top=False))
    o.append(f'<g transform="translate({x0},0)">')
    o.append(header_row(22, 38, "RESEARCH DOMAINS", VIOLET, VIOLET_L))
    o.append(mini_const(370, 24, VIOLET_L, seed=3, scale=.8))
    o.append(f'<line x1="18" y1="54" x2="{W-x0-18}" y2="54" stroke="{LINE2}"/>')
    for i, (label, col) in enumerate(DOMAINS):
        y = 76 + i * 21
        o.append(f'<text x="22" y="{y}" class="mono" font-size="10" font-weight="700" fill="{DIM}">{i+1:02d}</text>'
                 f'<circle cx="50" cy="{y-3.5}" r="3" fill="{col}"/>'
                 f'<text x="62" y="{y}" class="sans" font-size="13" fill="{TXT}">{esc(label)}</text>')
    sy = H - 52
    o.append(f'<line x1="18" y1="{sy-14}" x2="{W-x0-18}" y2="{sy-14}" stroke="{LINE2}"/>')
    for i, (k, v, c) in enumerate(STATUS):
        sx = 22 + [0, 146, 320][i]
        o.append(f'<text x="{sx}" y="{sy+2}" class="meta">{k}</text><circle cx="{sx+3}" cy="{sy+19}" r="3" fill="{c}" class="dot" style="animation-delay:{i*.7:.1f}s"/>'
                 f'<text x="{sx+12}" y="{sy+23}" class="mono" font-size="9" font-weight="700" fill="{c}">{esc(v)}</text>')
    o.append('</g>')
    save("system-identity.svg", o)


# ───────────────────────── engineering stack matrix ─────────────────────────
def stack_matrix():
    W, H = 1000, 230
    ch, gap = 174, 17
    cw = (W - gap * (len(MATRIX) - 1)) / len(MATRIX)
    o = [svg_open(W, H, "Engineering stack matrix")]
    for ci, (title, grad, light, idx, items, (m1, m2), fill) in enumerate(MATRIX):
        x = round(ci * (cw + gap), 1)
        o.append(panel(x, 0, cw, ch, grad, f"m{ci}"))
        o.append(f'<g transform="translate({x},0)">')
        o.append(header_row(22, 34, title, grad[0], light, idx, cw - 18))
        o.append(f'<line x1="18" y1="48" x2="{cw-18:.0f}" y2="48" stroke="{LINE2}"/>')
        px, py = 18, 60
        for label, dc in items:
            w = len(label) * 6.7 + 32
            if px + w > cw - 16:
                px, py = 18, py + 36
            o.append(f'<rect x="{px}" y="{py}" width="{w:.0f}" height="26" rx="7" fill="#12121a" stroke="{LINE}"/>'
                     f'<circle cx="{px+13}" cy="{py+13}" r="3" fill="{dc}"/>'
                     f'<text x="{px+23}" y="{py+17}" class="mono" font-size="11" font-weight="500" fill="#f4f4f5">{esc(label)}</text>')
            px += w + 8
        o.append(f'<text x="18" y="146" class="meta">{m1}</text><text x="{cw-18:.0f}" y="146" text-anchor="end" class="meta">{m2}</text>')
        o.append(f'<rect x="18" y="155" width="{cw-36:.0f}" height="5" rx="2.5" fill="{LINE2}"/><rect x="18" y="155" width="{(cw-36)*fill:.0f}" height="5" rx="2.5" fill="url(#topm{ci})"/>')
        o.append('</g>')
    # core languages strip
    y = 192
    o.append(f'<defs><clipPath id="cf"><rect width="{W}" height="36" rx="10"/></clipPath><linearGradient id="fs" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="{ROSE}" stop-opacity="0"/><stop offset="50%" stop-color="#9db5cf" stop-opacity=".22"/><stop offset="100%" stop-color="{CYAN}" stop-opacity="0"/></linearGradient></defs>')
    o.append(f'<g transform="translate(0,{y})"><g clip-path="url(#cf)"><rect width="{W}" height="36" fill="url(#panel)"/><rect width="220" height="36" fill="url(#fs)" style="animation:fb 6s ease-in-out infinite"/></g>'
             f'<style>@keyframes fb{{0%{{transform:translateX(-220px)}}100%{{transform:translateX(1040px)}}}}</style>'
             f'<rect x=".5" y=".5" width="{W-1}" height="35" rx="9.5" fill="none" stroke="{LINE}"/>'
             f'<circle cx="24" cy="18" r="3" fill="#10b981" class="dot"/><text x="36" y="22" class="mono" font-size="10.5" letter-spacing="1.2" fill="{TXT2}"><tspan fill="{ROSE_L}" font-weight="700">CORE LANGUAGES</tspan> · {esc(CORE_LANGS)}</text></g>')
    save("stack-matrix.svg", o)


# ───────────────────────── build cards ─────────────────────────
def glyph(kind, c):
    o = [f'<circle r="54" fill="url(#neb)"/>',
         f'<circle r="45" fill="none" stroke="{c}" stroke-opacity=".26" stroke-dasharray="2 5" style="animation:scw 22s linear infinite"/>',
         f'<circle r="28" fill="none" stroke="{VIOLET}" stroke-opacity=".35" stroke-dasharray="5 5" style="animation:sccw 30s linear infinite"/>']
    if kind == "eye":
        pts = [(36 * math.cos(a), 36 * math.sin(a)) for a in [i * math.pi / 3 + .4 for i in range(6)]]
        d = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z"
        o += [f'<path d="{d}" fill="none" stroke="{c}" stroke-opacity=".6" stroke-width="1.2"/>', f'<path d="{d}" fill="none" stroke="#fff" stroke-width="1.7" pathLength="248" class="cflow"/>']
        o += [f'<line x1="0" y1="0" x2="{x:.0f}" y2="{y:.0f}" stroke="{c}" stroke-opacity=".25"/>' for x, y in pts]
        o += [f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.4" fill="{[CYAN_L,"#fff",VIOLET_L,ROSE_L][i%4]}" class="tw" style="animation-delay:{i*.5:.1f}s"/>' for i, (x, y) in enumerate(pts)]
        o.append(f'<path d="M -13 0 Q 0 -11 13 0 Q 0 11 -13 0 Z" fill="#050508" stroke="{c}" stroke-width="1.3"/><circle r="4" fill="#fff" class="core"/>')
        return "".join(o)
    if kind == "helix":
        for k in range(9):
            y = -36 + k * 9
            ph = k * .7
            x1, x2 = 16 * math.sin(ph), -16 * math.sin(ph)
            o.append(f'<line x1="{x1:.1f}" y1="{y}" x2="{x2:.1f}" y2="{y}" stroke="{c}" stroke-opacity=".45"/><circle cx="{x1:.1f}" cy="{y}" r="2.2" fill="{VIOLET_L}" class="tw" style="animation-delay:{k*.3:.1f}s"/><circle cx="{x2:.1f}" cy="{y}" r="2.2" fill="{ROSE_L}"/>')
    elif kind == "pareto":
        pts = [(-30 + i * 10, 26 - 52 * (1 - i / 6) ** 2.2) for i in range(7)]
        d = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts)
        o.append(f'<path d="M -34 -34 V 30 H 36" fill="none" stroke="{MUTED}" stroke-opacity=".6"/>')
        o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="1.4"/><path d="{d}" fill="none" stroke="#fff" stroke-width="1.7" pathLength="248" class="cflow"/>')
        o += [f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.3" fill="{AMBER_L}" class="tw" style="animation-delay:{i*.4:.1f}s"/>' for i, (x, y) in enumerate(pts)]
        o += [f'<circle cx="{x}" cy="{y}" r="1.6" fill="{VIOLET_L}" opacity=".7"/>' for x, y in [(4, -12), (14, -2), (22, 6), (-6, -20), (26, -14)]]
        return "".join(o)
    elif kind == "radar":
        o.append(f'<g style="animation:scw 4s linear infinite"><path d="M 0 0 L 40 0 A 40 40 0 0 0 30.6 -25.7 Z" fill="{c}" fill-opacity=".25"/><line x1="0" y1="0" x2="40" y2="0" stroke="{c}" stroke-width="1.4"/></g>')
        o += [f'<circle cx="{x}" cy="{y}" r="2.6" fill="{col}" class="tw" style="animation-delay:{i*.8:.1f}s"/>' for i, (x, y, col) in enumerate([(18, -22, ROSE_L), (-24, 10, AMBER_L), (26, 18, ROSE_L), (-8, -30, "#fff")])]
    o.append('<circle r="12" fill="url(#core)" class="core"/><circle r="3" fill="#fff"/>')
    return "".join(o)


def card(b):
    W, H = 440, 160
    c = b["color"]
    defs = f'''<linearGradient id="bar" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="440" y2="0"><stop offset="0%" stop-color="{c}"/><stop offset="100%" stop-color="{b["color2"]}"/></linearGradient>
<radialGradient id="neb" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="{c}" stop-opacity=".22"/><stop offset="60%" stop-color="{ROSE}" stop-opacity=".06"/><stop offset="100%" stop-color="#050508" stop-opacity="0"/></radialGradient>
<radialGradient id="core" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#fff"/><stop offset="35%" stop-color="{c}" stop-opacity=".7"/><stop offset="100%" stop-color="{ROSE}" stop-opacity="0"/></radialGradient>
<clipPath id="c"><rect width="440" height="160" rx="14"/></clipPath>'''
    css = """.s{animation:sw 5.5s ease-in-out infinite;} @keyframes sw{0%{transform:translateX(-80px)}60%,100%{transform:translateX(520px)}}
@keyframes scw{from{transform:rotate(0)}to{transform:rotate(360deg)}} @keyframes sccw{from{transform:rotate(360deg)}to{transform:rotate(0)}}
.cflow{stroke-dasharray:28 220;stroke-dashoffset:248;animation:cf 4.2s ease-in-out infinite;} @keyframes cf{0%{stroke-dashoffset:248;opacity:0}15%{opacity:.95}85%{opacity:.9}100%{stroke-dashoffset:-28;opacity:0}}
.core{animation:cp 3.2s ease-in-out infinite;} @keyframes cp{0%,100%{opacity:.95}50%{opacity:.4}}"""
    o = [svg_open(W, H, f'{b["title"]}: {" ".join(b["lines"])}', css, defs)]
    o.append(f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#panel)"/><rect width="{W}" height="3.5" fill="url(#bar)"/><rect width="70" height="{H}" fill="url(#sheen)" class="s"/>')
    o.append(f'<g transform="translate(368,84)">{glyph(b["glyph"], c)}</g></g>')
    o.append(f'<rect x=".75" y=".75" width="438.5" height="158.5" rx="13.5" fill="none" stroke="{c}" stroke-width="1.4" class="b-pulse"/>')
    o.append(f'<text x="22" y="40" class="sans" font-size="18" font-weight="700" fill="{WHITE}">{esc(b["title"])}</text>')
    for i, ln in enumerate(b["lines"]):
        o.append(f'<text x="22" y="{66+i*20}" class="sans" font-size="12.5" fill="{TXT2}">{esc(ln)}</text>')
    o.append(f'<circle cx="28" cy="138" r="4.8" fill="#3572A5" class="dot"/><text x="40" y="142" class="mono" font-size="11" fill="#d4d4d8">{esc(b["lang"])}</text>')
    o.append(f'<text x="110" y="142" class="mono" font-size="11" fill="{b["badge_col"]}">{esc(b["badge"])}</text>')
    save(f'card-{b["slug"]}.svg', o)


# ───────────────────────── footer ─────────────────────────
def footer():
    W, H = 1000, 128
    defs = f'''<linearGradient id="fbg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#0c0c0e"/><stop offset="100%" stop-color="#050508"/></linearGradient>
<linearGradient id="w1" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#8180a7" stop-opacity=".55"/><stop offset="50%" stop-color="{ROSE}" stop-opacity=".45"/><stop offset="100%" stop-color="{CYAN}" stop-opacity=".45"/></linearGradient>
<linearGradient id="w2" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="{VIOLET}" stop-opacity=".3"/><stop offset="60%" stop-color="#9db5cf" stop-opacity=".3"/><stop offset="100%" stop-color="{CYAN}" stop-opacity=".35"/></linearGradient>
<clipPath id="fc"><rect width="{W}" height="{H}" rx="14"/></clipPath>'''
    css = ".wv{animation:wv 9s ease-in-out infinite alternate;} @keyframes wv{from{transform:translateX(0)}to{transform:translateX(-40px)}}"
    o = [svg_open(W, H, "Footer", css, defs)]
    o.append(f'<g clip-path="url(#fc)"><rect width="{W}" height="{H}" fill="url(#fbg)"/>')
    o.append(f'<path class="wv" d="M -40 106 C 160 80 320 86 520 102 S 860 86 1060 76 V {H} H -40 Z" fill="url(#w1)" opacity=".7"/>')
    o.append(f'<path d="M -40 116 C 200 100 380 112 560 118 S 880 100 1060 94 V {H} H -40 Z" fill="url(#w2)"/></g>')
    o.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="13.5" fill="none" stroke="{LINE}"/>')
    o.append(mini_const(44, 34, ROSE_L, seed=8, scale=1.1))
    o.append(mini_const(870, 30, CYAN_L, seed=2, scale=1.1))
    o.append(f'<text x="500" y="38" text-anchor="middle" class="mono" font-size="11" font-weight="700" letter-spacing="3" fill="{ROSE_L}">{esc(FOOTER_KICKER)}</text>')
    o.append(f'<text x="500" y="64" text-anchor="middle" class="sans" font-size="16" font-style="italic" fill="{TXT}">{esc(FOOTER_LINE)}</text>')
    o.append(f'<text x="500" y="88" text-anchor="middle" class="mono" font-size="9.5" letter-spacing="2" fill="{MUTED}">{esc(FOOTER_META)}</text>')
    save("footer.svg", o)


if __name__ == "__main__":
    banner(); telemetry_bar(); divider(); identity(); stack_matrix(); footer()
    for b in BUILDS:
        card(b)
