"""Generates the live SVGs (hero-stats, github-telemetry, contribution-pulse, contrib-3d-terrain) from the GitHub GraphQL API.

Runs every 6 hours in .github/workflows/update-stats.yml. Locally:
    GITHUB_TOKEN=ghp_xxx python scripts/generate_stats.py
    python scripts/generate_stats.py --placeholder   # no network; shows "syncing"
    python scripts/generate_stats.py --demo          # sample numbers, layout preview only
"""
import datetime as dt
import json
import math
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from theme import *  # noqa

USER = os.environ.get("GH_USER", "harshkdm31")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")

QUERY = """
query($login:String!){
  user(login:$login){
    followers{totalCount}
    pullRequests{totalCount}
    issues{totalCount}
    repositories(ownerAffiliations:OWNER, isFork:false, first:100, privacy:PUBLIC){
      totalCount
      nodes{ stargazerCount languages(first:10, orderBy:{field:SIZE, direction:DESC}){ edges{ size node{ name color } } } }
    }
    contributionsCollection{
      totalCommitContributions
      restrictedContributionsCount
      contributionCalendar{ totalContributions weeks{ contributionDays{ date contributionCount } } }
    }
  }
}"""


def fetch(token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-telemetry"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    u = data["data"]["user"]
    langs = {}
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            n = e["node"]["name"]
            langs.setdefault(n, [0, e["node"]["color"] or VIOLET])
            langs[n][0] += e["size"]
    cc = u["contributionsCollection"]
    days = [d for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    return dict(stars=sum(r["stargazerCount"] for r in u["repositories"]["nodes"]),
                repos=u["repositories"]["totalCount"], followers=u["followers"]["totalCount"],
                prs=u["pullRequests"]["totalCount"], issues=u["issues"]["totalCount"],
                commits=cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
                total=cc["contributionCalendar"]["totalContributions"], langs=langs, days=days)


def streaks(days):
    c = [d["contributionCount"] for d in days]
    longest = run = 0
    for v in c:
        run = run + 1 if v else 0
        longest = max(longest, run)
    i = len(c) - 1
    if i >= 0 and c[i] == 0:
        i -= 1
    cur = 0
    while i >= 0 and c[i]:
        cur, i = cur + 1, i - 1
    return cur, longest


def fmt(n):
    if n is None:
        return "—"
    return f"{n/1000:.1f}k" if n >= 10000 else f"{n:,}"


# ───────────────────────── hero stats ─────────────────────────
def hero(s):
    W, H = 1000, 148
    cards = [("REPOSITORIES", "engineered & shipped", s.get("repos"), (ROSE_L, ROSE), ROSE),
             ("STARS", "across all repositories", s.get("stars"), (VIOLET_L, VIOLET), VIOLET),
             ("CONTRIBUTIONS", "activity · last 12 months", s.get("total"), (CYAN_L, CYAN), CYAN),
             ("CURRENT STREAK", "consecutive active days", s.get("cur"), (AMBER_L, AMBER), AMBER)]
    defs = "".join(f'<linearGradient id="g{i}" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="{a}"/><stop offset="100%" stop-color="{b}"/></linearGradient>'
                   for i, (_, _, _, (a, b), _) in enumerate(cards))
    css = f""".big{{font-family:{SANS};font-size:50px;font-weight:800;letter-spacing:-1px;}}
.lbl{{font-family:{MONO};font-size:12px;letter-spacing:3px;font-weight:700;}}
.sub{{font-family:{MONO};font-size:10px;fill:{MUTED};letter-spacing:1px;}}
.pl{{animation:pl 3.2s ease-in-out infinite;}} @keyframes pl{{0%,100%{{stroke-opacity:.25}}50%{{stroke-opacity:.9}}}}"""
    o = [svg_open(W, H, "Repositories, stars, contributions and current streak", css, defs)]
    for i, (lbl, sub, val, (a, b), edge) in enumerate(cards):
        x = 8 + i * 248
        o.append(f'<g transform="translate({x},8)">')
        o.append(f'<rect width="236" height="132" rx="14" fill="url(#panel)" stroke="{edge}" stroke-opacity=".45" class="pl" style="animation-delay:{i*.4:.1f}s"/>')
        o.append(f'<rect x="1" y="1" width="234" height="130" rx="13" fill="none" stroke="url(#g{i})" stroke-opacity=".5"/>')
        o.append(mini_const(18, 22, a, seed=i + 5, scale=.7))
        o.append(f'<text x="118" y="74" text-anchor="middle" class="big" fill="url(#g{i})" filter="url(#glow)">{fmt(val)}</text>')
        o.append(f'<text x="118" y="100" text-anchor="middle" class="lbl" fill="{a}">{lbl}</text>')
        o.append(f'<text x="118" y="118" text-anchor="middle" class="sub">{esc(sub)}</text>')
        o.append('</g>')
    return o


# ───────────────────────── telemetry + languages ─────────────────────────
def telemetry(s, status):
    W, H = 1000, 300
    pw = 490
    o = [svg_open(W, H, "Development telemetry and most used languages")]
    o.append(panel(0, 0, pw, H, ROSE, "a", top=False))
    o.append(header_row(22, 38, "ACTIVITY FOOTPRINT", ROSE, ROSE_L))
    o.append(f'<line x1="18" y1="54" x2="{pw-18}" y2="54" stroke="{LINE2}"/>')
    rows = [("Commits · last 12 months", s.get("commits")), ("Pull Requests", s.get("prs")), ("Issues Opened", s.get("issues")),
            ("Followers", s.get("followers")), ("Active Days · 12 months", s.get("active"))]
    for i, (k, v) in enumerate(rows):
        y = 90 + i * 37
        o.append(f'<text x="24" y="{y}" class="sans" font-size="14" fill="{TXT2}">{k}</text><text x="296" y="{y}" text-anchor="end" class="mono" font-size="14" font-weight="700" fill="{WHITE}">{fmt(v)}</text>')
    # ring: longest streak
    cx, cy, r = 392, 158, 54
    lg = s.get("longest")
    frac = min(1, (lg or 0) / 60)
    circ = 2 * math.pi * r
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r+14}" fill="none" stroke="{ROSE}" stroke-opacity=".3" stroke-dasharray="2 6"><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="30s" repeatCount="indefinite"/></circle>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LINE2}" stroke-width="7"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#9db5cf" stroke-width="7" stroke-linecap="round" stroke-dasharray="{circ*frac:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})" filter="url(#glow)"/>')
    o.append(f'<text x="{cx}" y="{cy+8}" text-anchor="middle" class="sans" font-size="30" font-weight="800" fill="{WHITE}">{fmt(lg)}</text>')
    o.append(f'<text x="{cx}" y="{cy+28}" text-anchor="middle" class="meta" fill="{ROSE_L}" style="fill:{ROSE_L}">LONGEST STREAK</text>')
    o.append(sparkle(cx + 50, cy - 56, 7))
    o.append(f'<circle cx="{cx}" cy="{cy-r-14}" r="3" fill="#9db5cf" class="dot"/>')
    o.append(f'<text x="24" y="{H-20}" class="meta">{esc(status)}</text>')

    x0 = pw + 20
    o.append(panel(x0, 0, W - x0, H, VIOLET, "l", top=False))
    o.append(f'<g transform="translate({x0},0)">')
    o.append(header_row(22, 38, "MOST USED LANGUAGES", VIOLET, VIOLET_L))
    o.append(f'<line x1="18" y1="54" x2="{W-x0-18}" y2="54" stroke="{LINE2}"/>')
    langs = sorted(s.get("langs", {}).items(), key=lambda kv: -kv[1][0])[:6]
    tot = sum(v[0] for _, v in langs) or 1
    bw = W - x0 - 44
    o.append(f'<clipPath id="lb"><rect x="22" y="76" width="{bw}" height="10" rx="5"/></clipPath><g clip-path="url(#lb)"><rect x="22" y="76" width="{bw}" height="10" fill="{LINE2}"/>')
    x = 22
    for _, (sz, col) in langs:
        w = bw * sz / tot
        o.append(f'<rect x="{x:.1f}" y="76" width="{w:.1f}" height="10" fill="{col}"/>')
        x += w
    o.append('</g>')
    if not langs:
        o.append(f'<text x="{(W-x0)/2}" y="180" text-anchor="middle" class="meta">AWAITING FIRST SYNC…</text>')
    for i, (name, (sz, col)) in enumerate(langs):
        lx = 22 + (i % 2) * 226
        ly = 124 + (i // 2) * 52
        pct = sz / tot
        o.append(f'<circle cx="{lx+5}" cy="{ly-4}" r="4.5" fill="{col}"/><text x="{lx+18}" y="{ly}" class="sans" font-size="14" fill="{TXT}">{esc(name)}</text>'
                 f'<text x="{lx+206}" y="{ly}" text-anchor="end" class="mono" font-size="11.5" fill="{TXT2}">{pct*100:.1f}%</text>'
                 f'<rect x="{lx+18}" y="{ly+10}" width="188" height="3" rx="1.5" fill="{LINE2}"/><rect x="{lx+18}" y="{ly+10}" width="{max(3, 188*pct):.0f}" height="3" rx="1.5" fill="{col}"/>')
    o.append('</g>')
    return o


# ───────────────────────── contribution pulse ─────────────────────────
def pulse(s):
    W, H = 1000, 320
    days = (s.get("days") or [])[-30:]
    vals = [d["contributionCount"] for d in days]
    defs = f'''<linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="{ROSE}" stop-opacity=".35"/><stop offset="100%" stop-color="{ROSE}" stop-opacity="0"/></linearGradient>
<linearGradient id="ln" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{VIOLET}"/><stop offset="50%" stop-color="#9db5cf"/><stop offset="100%" stop-color="{ROSE_L}"/></linearGradient>'''
    css = ".draw{stroke-dasharray:1;stroke-dashoffset:0;}"
    o = [svg_open(W, H, "Contribution pulse, last 30 days", css, defs)]
    o.append(panel(0, 0, W, H, ROSE, "p", top=False))
    o.append(header_row(22, 38, "ACTIVITY FOOTPRINT · LAST 30 DAYS", ROSE, ROSE_L))
    if vals:
        peak = max(vals)
        pi = vals.index(peak)
        pdate = days[pi]["date"][5:].replace("-", ".")
        o.append(f'<text x="{W-24}" y="38" text-anchor="end" class="mono" font-size="10.5" letter-spacing="1" fill="{TXT2}">YEARLY <tspan fill="{WHITE}" font-weight="700">{fmt(s.get("total"))}</tspan> · TODAY <tspan fill="{WHITE}" font-weight="700">+{vals[-1]}</tspan> · PEAK <tspan fill="{WHITE}" font-weight="700">{peak}</tspan> ({pdate})</text>')
    o.append(f'<line x1="18" y1="54" x2="{W-18}" y2="54" stroke="{LINE2}"/>')
    gx, gy, gw, gh = 58, 86, W - 96, 168
    top = max(vals) if vals and max(vals) > 0 else 4
    for k in range(4):
        y = gy + gh - gh * k / 3
        o.append(f'<line x1="{gx}" y1="{y:.0f}" x2="{gx+gw}" y2="{y:.0f}" stroke="{LINE2}" stroke-dasharray="3 4"/><text x="{gx-10}" y="{y+3:.0f}" text-anchor="end" class="mono" font-size="9.5" fill="{DIM}">{round(top*k/3)}</text>')
    if not vals:
        o.append(f'<text x="{W/2}" y="{gy+gh/2}" text-anchor="middle" class="meta">AWAITING FIRST SYNC…</text>')
        return o
    n = len(vals)
    pts = [(gx + gw * i / (n - 1 if n > 1 else 1), gy + gh - gh * v / top) for i, v in enumerate(vals)]
    d = f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(1, n):
        (x0, y0), (x1, y1) = pts[i - 1], pts[i]
        mx = (x0 + x1) / 2
        d += f" C {mx:.1f} {y0:.1f} {mx:.1f} {y1:.1f} {x1:.1f} {y1:.1f}"
    o.append(f'<path d="{d} L {pts[-1][0]:.1f} {gy+gh} L {pts[0][0]:.1f} {gy+gh} Z" fill="url(#area)"/>')
    o.append(f'<path d="{d}" fill="none" stroke="url(#ln)" stroke-width="2.4" filter="url(#glow)"/>')
    for i, ((x, y), v) in enumerate(zip(pts, vals)):
        if v == 0:
            continue
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#0a0a0f" stroke="#9db5cf" stroke-width="2"/><circle cx="{x:.1f}" cy="{y:.1f}" r="1.4" fill="#fff"/>')
        o.append(f'<text x="{x:.1f}" y="{y-10:.1f}" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{TXT}">{v}</text>')
    for i in range(0, n, 5):
        o.append(f'<text x="{pts[i][0]:.1f}" y="{gy+gh+22}" text-anchor="middle" class="mono" font-size="9.5" fill="{DIM}">{days[i]["date"][5:].replace("-", ".")}</text>')
    o.append(f'<text x="{pts[-1][0]:.1f}" y="{gy+gh+22}" text-anchor="middle" class="mono" font-size="9.5" fill="{DIM}">{days[-1]["date"][5:].replace("-", ".")}</text>')
    return o


# ───────────────────────── 3D contribution terrain ─────────────────────────
def _shade(h, f):
    import colorsys
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, l, ss = colorsys.rgb_to_hls(r, g, b)
    r, g, b = colorsys.hls_to_rgb(hh, max(0, min(1, l * f)), ss)
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


# Virgo, approximate RA (hours) / Dec (degrees) of the main stars
VIRGO = {"spica": (13.42, -11.2), "theta": (13.16, -5.5), "gamma": (12.69, -1.4), "eta": (12.33, -0.7), "beta": (11.84, 1.8),
         "nu": (11.77, 6.5), "omicron": (12.09, 8.7), "delta": (12.93, 3.4), "epsilon": (13.04, 11.0), "zeta": (13.58, -0.6),
         "tau": (14.03, 1.5), "v109": (14.77, 1.9), "iota": (14.27, -6.0), "mu": (14.72, -5.7)}
VIRGO_LINES = [("omicron", "nu"), ("nu", "beta"), ("beta", "eta"), ("eta", "gamma"), ("gamma", "delta"), ("delta", "epsilon"),
               ("gamma", "theta"), ("theta", "spica"), ("spica", "zeta"), ("delta", "zeta"), ("zeta", "tau"), ("tau", "v109"),
               ("zeta", "iota"), ("iota", "mu")]


def terrain(s):
    W, H = 1000, 490
    days = s.get("days") or []
    # place days on a 52-week x 7-weekday grid (GitHub layout: Sunday = row 0)
    cells = []
    if days:
        d0 = dt.date.fromisoformat(days[0]["date"])
        off = (d0.weekday() + 1) % 7
        for i, d in enumerate(days):
            cells.append(((i + off) // 7, (dt.date.fromisoformat(d["date"]).weekday() + 1) % 7, d["contributionCount"], d["date"]))
        last = max(c[0] for c in cells)
        cells = [(w - (last - 51), r, c, dd) for w, r, c, dd in cells if w > last - 52]
    else:
        cells = [(w, r, 0, "") for w in range(52) for r in range(7)]
    max_c = max((c[2] for c in cells), default=0) or 1
    active = sum(1 for c in cells if c[2])
    total = sum(c[2] for c in cells)

    dxw, dyw, dxd, dyd = 14.0, 4.35, -13.5, 6.2
    ox, oy, tw, th = 150.0, 188.0, 6.4, 3.0

    def iso(w, d, h=0.0):
        return ox + w * dxw + d * dxd, oy + w * dyw + d * dyd - h

    levels = [("#14161c", "#0d0f13", "#090a0d"),
              (VIOLET, _shade(VIOLET, .7), _shade(VIOLET, .5)),
              (ROSE, ROSE_D, ROSE_DD),
              (ROSE_L, ROSE, ROSE_D),
              ("#eef3f8", ROSE_L, ROSE)]

    def lvl(c):
        if c <= 0:
            return 0
        f = math.log1p(c) / math.log1p(max_c)
        return 1 if f <= .35 else 2 if f <= .6 else 3 if f <= .85 else 4

    defs = f"""<linearGradient id="tb" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#090b0f"/><stop offset="55%" stop-color="#0b0e13"/><stop offset="100%" stop-color="#050608"/></linearGradient>
<radialGradient id="tn1" cx="72%" cy="22%" r="48%"><stop offset="0%" stop-color="{ROSE}" stop-opacity=".22"/><stop offset="50%" stop-color="{ROSE_DD}" stop-opacity=".08"/><stop offset="100%" stop-color="#050608" stop-opacity="0"/></radialGradient>
<radialGradient id="tn2" cx="30%" cy="20%" r="40%"><stop offset="0%" stop-color="{VIOLET}" stop-opacity=".16"/><stop offset="100%" stop-color="#050608" stop-opacity="0"/></radialGradient>
<radialGradient id="tcore" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#fff"/><stop offset="32%" stop-color="{ROSE_L}" stop-opacity=".9"/><stop offset="65%" stop-color="{ROSE}" stop-opacity=".35"/><stop offset="100%" stop-color="{ROSE}" stop-opacity="0"/></radialGradient>
<linearGradient id="tsky" gradientUnits="userSpaceOnUse" x1="290" y1="0" x2="400" y2="0"><stop offset="0%" stop-color="{VIOLET_L}" stop-opacity=".6"/><stop offset="50%" stop-color="{ROSE}" stop-opacity=".9"/><stop offset="100%" stop-color="{ROSE_L}"/></linearGradient>
<clipPath id="tc"><rect width="{W}" height="{H}" rx="14"/></clipPath>"""
    css = ".pk{stroke-dasharray:3 5;animation:pk 30s linear infinite;} @keyframes pk{to{stroke-dashoffset:-160}}"
    o = [svg_open(W, H, "3D contribution terrain, last 52 weeks", css, defs)]
    o.append(f'<g clip-path="url(#tc)"><rect width="{W}" height="{H}" fill="url(#tb)"/><rect width="{W}" height="{H}" fill="url(#tn1)"/><rect width="{W}" height="{H}" fill="url(#tn2)"/>')
    o.append(stars(W, 200, 70, seed=52))

    # sky: HK constellation (upper left) and Virgo (upper right)
    hk = [(300, 56), (302, 82), (299, 108), (330, 58), (328, 82), (331, 106), (358, 54), (357, 82), (359, 110), (388, 60), (392, 106)]
    hke = [(0, 1), (1, 2), (3, 4), (4, 5), (1, 4), (6, 7), (7, 8), (7, 9), (7, 10)]
    o.append("".join(f'<line x1="{hk[a][0]}" y1="{hk[a][1]}" x2="{hk[b][0]}" y2="{hk[b][1]}" stroke="url(#tsky)" stroke-width="1.1" opacity=".75"/>' for a, b in hke))
    o.append("".join(f'<circle cx="{x}" cy="{y}" r="{2.6 if i == 7 else 1.7}" fill="{"#fff" if i == 7 else ROSE_L}" class="tw" style="animation-delay:{i*.35:.1f}s"/>' for i, (x, y) in enumerate(hk)))
    o.append(f'<circle cx="{hk[7][0]}" cy="{hk[7][1]}" r="10" fill="url(#tcore)" class="tw"/>')
    ra0, ra1, de0, de1 = 11.6, 14.9, -13, 13
    vx0, vx1, vy0, vy1 = 950, 650, 66, 186

    def vp(k):
        ra, de = VIRGO[k]
        return vx0 + (ra - ra0) / (ra1 - ra0) * (vx1 - vx0), vy0 + (de1 - de) / (de1 - de0) * (vy1 - vy0)
    for a, b in VIRGO_LINES:
        (x1, y1), (x2, y2) = vp(a), vp(b)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{CYAN_L}" stroke-opacity=".55" stroke-width="1"/>')
    for i, k in enumerate(VIRGO):
        x, y = vp(k)
        if k == "spica":
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="url(#tcore)" class="tw"/>' + sparkle(round(x, 1), round(y, 1), 10) + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="#fff"/>')
        else:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1.9 if k in ("epsilon", "gamma", "beta") else 1.4}" fill="{CYAN_L}" class="tw" style="animation-delay:{i*.3:.1f}s"/>')
    sx, sy = vp("spica")
    o.append(f'<text x="{sx-16:.0f}" y="{sy+24:.0f}" class="meta">SPICA · α VIR</text>')
    o.append(f'<text x="{vx0:.0f}" y="{vy0-12}" text-anchor="end" class="meta">VIRGO · ♍</text>')

    # pillars, back to front
    cells.sort(key=lambda c: (c[0] * dyw + c[1] * dyd, c[0]))
    peaks = []
    for w, r, c, dd in cells:
        h = 2.0 if c <= 0 else 7.0 + math.log1p(c) / math.log1p(max_c) * 72.0
        top, left, right = levels[lvl(c)]
        cx, cy = iso(w, r, h)
        bx, by = iso(w, r)
        N, E, S_, Wp = (cx, cy - th), (cx + tw, cy), (cx, cy + th), (cx - tw, cy)
        Eb, Sb, Wb = (bx + tw, by), (bx, by + th), (bx - tw, by)
        pts = lambda *q: " ".join(f"{a:.1f},{b:.1f}" for a, b in q)
        o.append(f'<polygon points="{pts(Wp, S_, Sb, Wb)}" fill="{left}"/><polygon points="{pts(S_, E, Eb, Sb)}" fill="{right}"/><polygon points="{pts(N, E, S_, Wp)}" fill="{top}"/>')
        if c:
            peaks.append((c, w, cx, cy - th, dd))

    # constellation through the biggest days
    if peaks:
        chosen = []
        for p in sorted(peaks, key=lambda p: (-p[0], p[1])):
            if all(abs(p[1] - q[1]) >= 6 for q in chosen):
                chosen.append(p)
            if len(chosen) == 7:
                break
        top_pk = sorted(chosen, key=lambda p: p[1])
        d = "M " + " L ".join(f"{p[2]:.1f} {p[3]-6:.1f}" for p in top_pk)
        o.append(f'<path d="{d}" fill="none" stroke="{ROSE_L}" stroke-opacity=".7" stroke-width="1.1" class="pk"/>')
        for p in top_pk:
            o.append(f'<circle cx="{p[2]:.1f}" cy="{p[3]-6:.1f}" r="2.4" fill="#fff" class="tw"/>')
        c, w, x, y, dd = max(chosen, key=lambda p: (p[0], -p[1]))
        o.append(f'<circle cx="{x:.1f}" cy="{y-6:.1f}" r="14" fill="url(#tcore)" class="tw"/>' + sparkle(round(x, 1), round(y - 6, 1), 9))
        ty = max(56, y - 46)
        o.append(f'<line x1="{x:.1f}" y1="{y-14:.1f}" x2="{x:.1f}" y2="{ty+6:.1f}" stroke="#fff" stroke-opacity=".5"/>')
        o.append(f'<text x="{x:.1f}" y="{ty:.1f}" text-anchor="middle" class="mono" font-size="11" font-weight="700" fill="{WHITE}">★ {c} ({dd[5:].replace("-", ".")})</text>')
    else:
        o.append(f'<text x="{W/2}" y="300" text-anchor="middle" class="meta">AWAITING FIRST SYNC…</text>')
    o.append('</g>')
    o.append(f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="13.5" fill="none" stroke="{ROSE}" stroke-width="1.3" class="b-pulse"/>')
    o.append(header_row(22, 30, "3D CONTRIBUTION TERRAIN · 52 WEEKS", ROSE, ROSE_L))
    o.append(f'<text x="{W-22}" y="30" text-anchor="end" class="mono" font-size="10.5" letter-spacing="1" fill="{TXT2}">TOTAL <tspan fill="{WHITE}" font-weight="700">{fmt(total if days else None)}</tspan> · ACTIVE DAYS <tspan fill="{WHITE}" font-weight="700">{fmt(active if days else None)}</tspan> · PEAK <tspan fill="{WHITE}" font-weight="700">{max_c if days else "—"}</tspan></text>')
    o.append(f'<text x="22" y="{H-18}" class="meta">INTENSITY</text>')
    for i, (tp, _, _) in enumerate(levels):
        o.append(f'<rect x="{96+i*20}" y="{H-27}" width="14" height="10" rx="2" fill="{tp}" stroke="{LINE}"/>')
    o.append(f'<text x="{206}" y="{H-18}" class="meta">LOW → PEAK DAY</text>')
    return o


def write(name, parts):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write("\n".join(parts) + "\n</svg>\n")
    print("wrote", name)


def main():
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).strftime("%Y-%m-%d %H:%M IST")
    if "--placeholder" in sys.argv:
        s, status = {}, "SYNCING · FIRST UPDATE RUNS AFTER THE WORKFLOW IS ENABLED"
    elif "--demo" in sys.argv:
        import random
        rnd = random.Random(3)
        today = dt.date(2026, 12, 26)
        days = [{"date": (today - dt.timedelta(days=363 - i)).isoformat(), "contributionCount": (0 if rnd.random() > .35 + .35 * math.sin(i / 23) else int(rnd.expovariate(.28) * (1.4 + math.sin(i / 37))))} for i in range(364)]
        s = dict(stars=48, repos=23, followers=41, prs=37, issues=19, commits=612, total=sum(d["contributionCount"] for d in days), days=days,
                 langs={"Python": [520000, "#3572A5"], "Jupyter Notebook": [210000, "#DA5B0B"], "JavaScript": [90000, "#f1e05a"],
                        "C++": [60000, "#f34b7d"], "Java": [40000, "#b07219"], "PHP": [20000, "#4F5D95"]})
        status = "DEMO DATA"
    else:
        tok = os.environ.get("GITHUB_TOKEN")
        if not tok:
            raise SystemExit("Set GITHUB_TOKEN (or use --placeholder / --demo)")
        s, status = fetch(tok), f"SYNCED {now}"
    if s.get("days"):
        s["cur"], s["longest"] = streaks(s["days"])
        s["active"] = sum(1 for d in s["days"] if d["contributionCount"])
    write("hero-stats.svg", hero(s))
    write("github-telemetry.svg", telemetry(s, status))
    write("contribution-pulse.svg", pulse(s))
    write("contrib-3d-terrain.svg", terrain(s))


if __name__ == "__main__":
    main()
