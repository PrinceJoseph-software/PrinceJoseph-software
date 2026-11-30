"""Checks each live app and redraws assets/status.svg. Run by .github/workflows/status.yml."""
import time
import urllib.request
from datetime import datetime, timedelta, timezone

APPS = [
    ("Meld", "meld-one.vercel.app"),
    ("Cadence", "cadence-sand-five.vercel.app"),
    ("Collab Canvas", "collab-canvas.vercel.app"),
]

BG, FG, MUTED, ACCENT, RULE = "#2B3252", "#F5F1E8", "#A9AFC8", "#F7C548", "#3A4270"
UP, DOWN = "#5FD38D", "#EF5455"
SANS = '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'
MONO = 'ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace'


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


def render(results, checked):
    row_h, top = 46, 92
    h = top + row_h * len(results) - 4
    rows = []
    for i, (name, host, code, ms) in enumerate(results):
        y = top + i * row_h
        ok = code is not None and code < 400
        col = UP if ok else DOWN
        state = "up" if ok else "down"
        detail = f"{code} · {ms} ms" if code is not None else "no response"
        pulse = (f'<circle cx="80" cy="{y}" r="6" fill="none" stroke="{col}" stroke-width="1.5">'
                 f'<animate attributeName="r" values="6;14;6" dur="2.4s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0.7;0;0.7" dur="2.4s" repeatCount="indefinite"/></circle>') if ok else ""
        rows.append(f'''
  {pulse}<circle cx="80" cy="{y}" r="6" fill="{col}"/>
  <text x="104" y="{y + 6}" class="app" fill="{FG}">{name}</text>
  <text x="300" y="{y + 6}" class="mono" fill="{MUTED}">{host}</text>
  <text x="1136" y="{y + 6}" text-anchor="end" class="mono" fill="{col}">{state}  <tspan fill="{MUTED}">{detail}</tspan></text>
  <line x1="64" y1="{y + row_h / 2}" x2="1136" y2="{y + row_h / 2}" stroke="{RULE}"/>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-label="Live status of deployed apps">
  <style>
    .title {{ font: 600 15px {SANS}; letter-spacing: 3.5px; }}
    .app {{ font: 600 19px {SANS}; }}
    .mono {{ font: 500 16px {MONO}; }}
    .foot {{ font: 500 14px {MONO}; }}
  </style>
  <rect width="1200" height="{h}" rx="14" fill="{BG}"/>
  <text x="64" y="50" class="title" fill="{ACCENT}">LIVE STATUS</text>
  <text x="1136" y="50" text-anchor="end" class="foot" fill="{MUTED}">checked {checked} · every 6h by GitHub Actions</text>
  {"".join(rows)}
</svg>
'''


if __name__ == "__main__":
    results = [(n, h, *check(h)) for n, h in APPS]
    wat = datetime.now(timezone.utc) + timedelta(hours=1)
    stamp = wat.strftime("%d %b %Y, %H:%M WAT")
    with open("assets/status.svg", "w") as f:
        f.write(render(results, stamp))
    for r in results:
        print(r)
