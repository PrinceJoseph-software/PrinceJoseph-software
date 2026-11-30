"""Builds assets/header.svg. Run from the repo root: python scripts/header.py"""
import sys

from theme import BG, FG, MUTED, NAVY, TINT, CHIP_TEXT, EDGE, SANS, MONO, font_css

LINES = [
    "apps that keep working offline",
    "APIs that survive bad networks",
    "backend lead @ LED Technology Networks",
]
CHAR_W = 11.4
CYCLE = 13.5


def typing(preview, x0=94, y=208):
    out, n = [], len(LINES)
    for i, s in enumerate(LINES):
        w = len(s) * CHAR_W + 6
        a, b = i / n, (i + 1) / n
        k = sorted(set(round(v, 4) for v in [0, a, a + 0.085, b - 0.03, b, 1]))

        def vals(on, off):
            m = {0: off, round(a, 4): off, round(a + 0.085, 4): on,
                 round(b - 0.03, 4): on, round(b, 4): off, 1: off}
            return ";".join(str(m[v]) for v in k)
        kt = ";".join(str(v) for v in k)
        init = w if (preview and i == 0) else 0
        out.append(f'''
  <clipPath id="c{i}"><rect x="{x0}" y="{y-24}" width="{init}" height="34">
    <animate attributeName="width" values="{vals(w, 0)}" keyTimes="{kt}" dur="{CYCLE}s" repeatCount="indefinite"/>
  </rect></clipPath>
  <text x="{x0}" y="{y}" clip-path="url(#c{i})" class="mono" fill="{FG}">{s}</text>
  <rect x="{x0 + init}" y="{y-19}" width="10" height="24" fill="{TINT}" opacity="{1 if (preview and i == 0) else 0}">
    <animate attributeName="x" values="{vals(x0 + w, x0)}" keyTimes="{kt}" dur="{CYCLE}s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="{vals(1, 0)}" keyTimes="{kt}" dur="{CYCLE}s" repeatCount="indefinite" calcMode="discrete"/>
  </rect>''')
    return "".join(out)


def build(preview=False):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="290" viewBox="0 0 1200 290" role="img" aria-label="Nyobah-Joseph Prince. Full-stack developer, backend focus. Build till I build no more.">
  <style>
    {font_css()}
    .name {{ font: 700 70px {SANS}; letter-spacing: -1.5px; }}
    .chip {{ font: 600 13px {SANS}; letter-spacing: 2.5px; }}
    .mono {{ font: 500 20px {MONO}; }}
    .note {{ font: 500 16px {MONO}; }}
  </style>
  <rect x="0.5" y="0.5" width="1199" height="289" rx="14" fill="{BG}" stroke="{EDGE}"/>
  <rect x="64" y="44" width="218" height="30" rx="15" fill="{NAVY}"/>
  <text x="173" y="64" text-anchor="middle" class="chip" fill="{CHIP_TEXT}">FULL-STACK DEVELOPER</text>
  <text x="298" y="64" class="chip" fill="{MUTED}">BACKEND FOCUS</text>
  <text x="60" y="146" class="name" fill="{FG}">Nyobah-Joseph Prince</text>
  <rect x="64" y="166" width="180" height="4" rx="2" fill="{NAVY}"/>
  <text x="64" y="208" class="mono" fill="{MUTED}">&gt;_</text>
  {typing(preview)}
  <text x="64" y="248" class="note" fill="{MUTED}"><tspan fill="{TINT}">#</tspan> build till I build no more</text>
</svg>
'''


if __name__ == "__main__":
    with open("assets/header.svg", "w") as f:
        f.write(build())
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as f:
            f.write(build(preview=True))
