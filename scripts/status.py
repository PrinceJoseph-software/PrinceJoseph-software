"""Checks each live app and redraws assets/status.svg. Run by .github/workflows/status.yml."""
import math
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

from theme import BG, FG, MUTED, NAVY, TINT, EDGE, OK, BAD, SANS, MONO, font_css

APPS = [
    ("Meld", "meld-one.vercel.app"),
    ("Cadence", "cadence-sand-five.vercel.app"),
    ("Collab Canvas", "collab-canvas.vercel.app"),
]


def check(host):
    start = time.monotonic()
    try:
        req = urllib.request.Request(f"https://{host}", headers={"User-Agent": "status-board"})
        with urllib.request.urlopen(req, timeout=20) as r:
            code = r.status
    except urllib.error.HTTPError as e:
        code = e.code
    except Exception:
        return None, None
    return code, round((time.monotonic() - start) * 1000)


def badge(cx, cy, state):
    """Scalloped 'verified' badge: tick when up, cross when down, dash while pending."""
    colour = {"up": OK, "down": BAD, "pending": MUTED}[state]
    pts = []
    for i in range(121):
        a = 2 * math.pi * i / 120
        r = 11 + 1.3 * math.cos(8 * a)
        pts.append(f"{cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f}")
    shape = f'<polygon points="{" ".join(pts)}" fill="{colour}"/>'
    if state == "up":
        mark = (f'<path d="M{cx-5.2},{cy+0.3} L{cx-1.6},{cy+3.9} L{cx+5.4},{cy-3.6}" fill="none" '
                f'stroke="#ffffff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
    elif state == "down":
        mark = (f'<path d="M{cx-4},{cy-4} L{cx+4},{cy+4} M{cx+4},{cy-4} L{cx-4},{cy+4}" '
                f'stroke="#ffffff" stroke-width="2.4" stroke-linecap="round"/>')
    else:
        mark = f'<path d="M{cx-4.5},{cy} L{cx+4.5},{cy}" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round"/>'
    return shape + mark


def render(results, checked):
    row_h, top = 46, 92
    h = top + row_h * len(results) - 4
    rows = []
    for i, (name, host, code, ms, state) in enumerate(results):
        y = top + i * row_h
        colour = {"up": "#3FB950", "down": "#F85149", "pending": MUTED}[state]
        detail = {"up": f"{code} · {ms} ms", "down": f"{code}" if code else "no response",
                  "pending": "first check running"}[state]
        label = "checking" if state == "pending" else state
        rows.append(f'''
  {badge(80, y, state)}
  <text x="104" y="{y + 6}" class="app" fill="{FG}">{name}</text>
  <text x="300" y="{y + 6}" class="mono" fill="{MUTED}">{host}</text>
  <text x="1136" y="{y + 6}" text-anchor="end" class="mono" fill="{colour}">{label}  <tspan fill="{MUTED}">{detail}</tspan></text>
  <line x1="64" y1="{y + row_h / 2}" x2="1136" y2="{y + row_h / 2}" stroke="{EDGE}"/>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-label="Live status of deployed apps">
  <style>
    {font_css()}
    .title {{ font: 600 13px {SANS}; letter-spacing: 2.5px; }}
    .app {{ font: 600 19px {SANS}; }}
    .mono {{ font: 500 15px {MONO}; }}
    .foot {{ font: 500 13px {MONO}; }}
  </style>
  <rect x="0.5" y="0.5" width="1199" height="{h - 1}" rx="14" fill="{BG}" stroke="{EDGE}"/>
  <rect x="64" y="30" width="122" height="28" rx="14" fill="{NAVY}"/>
  <text x="125" y="49" text-anchor="middle" class="title" fill="{TINT}">LIVE STATUS</text>
  <text x="1136" y="49" text-anchor="end" class="foot" fill="{MUTED}">checked {checked} · every 6h by GitHub Actions</text>
  {"".join(rows)}
</svg>
'''


def main():
    results = []
    for name, host in APPS:
        code, ms = check(host)
        state = "up" if code is not None and code < 400 else "down"
        results.append((name, host, code, ms, state))
        print(name, code, ms)
    stamp = (datetime.now(timezone.utc) + timedelta(hours=1)).strftime("%d %b %Y, %H:%M WAT")
    with open("assets/status.svg", "w") as f:
        f.write(render(results, stamp))


if __name__ == "__main__":
    main()
