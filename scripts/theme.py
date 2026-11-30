"""Shared colours and the embedded Space Grotesk font for the profile SVGs."""
import base64
import os

BG = "#0d1117"
FG = "#e6edf3"
MUTED = "#8b949e"
NAVY = "#2B3252"      # brand colour, used for fills and rules
TINT = "#8C96D4"      # lighter step of the same navy, for small text and the cursor
CHIP_TEXT = "#D4D9F5"
EDGE = "#21262d"
OK = "#1F883D"
BAD = "#CF222E"

SANS = '"Space Grotesk", -apple-system, "Segoe UI", Helvetica, Arial, sans-serif'
MONO = 'ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace'

_FONT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "fonts")


def font_css():
    rules = []
    for weight in (600, 700):
        with open(os.path.join(_FONT_DIR, f"space-grotesk-{weight}.woff"), "rb") as f:
            data = base64.b64encode(f.read()).decode()
        rules.append(f'@font-face {{ font-family: "Space Grotesk"; font-weight: {weight}; '
                     f'src: url(data:font/woff;base64,{data}) format("woff"); }}')
    return "\n    ".join(rules)
