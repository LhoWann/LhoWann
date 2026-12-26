from html import escape
from pathlib import Path
from string import Template

KICKER = "DATA SCIENCE UNDERGRADUATE"
KICKER_ARIA = "Data Science Undergraduate"
NAME = "Muhammad Ridwan"
SUBTITLE = "Applied Machine Learning · Biomedical AI"

THEMES = {
    "banner-dark.svg": {
        "bg0": "#0b0f17",
        "bg1": "#111827",
        "border": "#ffffff",
        "border_op": "0.08",
        "grid": "#e2e8f0",
        "grid_op": "0.04",
        "kicker_fill": "#94a3b8",
        "name_fill": "#f8fafc",
        "subtitle_fill": "#94a3b8",
        "accent": "#6366f1",
        "ring": "#cbd5e1",
        "ring_op": "0.10",
        "ring_accent_op": "0.35",
        "dot": "#818cf8",
    },
    "banner-light.svg": {
        "bg0": "#ffffff",
        "bg1": "#f8fafc",
        "border": "#0f172a",
        "border_op": "0.08",
        "grid": "#0f172a",
        "grid_op": "0.04",
        "kicker_fill": "#475569",
        "name_fill": "#0f172a",
        "subtitle_fill": "#475569",
        "accent": "#4f46e5",
        "ring": "#0f172a",
        "ring_op": "0.08",
        "ring_accent_op": "0.28",
        "dot": "#4f46e5",
    },
}

SVG_TEMPLATE = Template("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 220" width="900" height="220" role="img" aria-label="$name, $kicker_aria. $subtitle">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="$bg0" />
      <stop offset="100%" stop-color="$bg1" />
    </linearGradient>

    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="$grid" stroke-opacity="$grid_op" stroke-width="0.75" />
    </pattern>

    <linearGradient id="gridFade" x1="0.35" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="1" />
    </linearGradient>
    <mask id="gridMask">
      <rect width="900" height="220" fill="url(#gridFade)" />
    </mask>

    <clipPath id="card">
      <rect width="900" height="220" rx="12" />
    </clipPath>
  </defs>

  <style>
    .sans { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', Helvetica, Arial, sans-serif; }
    .mono { font-family: 'SF Mono', 'Cascadia Code', 'JetBrains Mono', Consolas, 'Courier New', monospace; }
  </style>

  <g clip-path="url(#card)">
    <rect width="900" height="220" fill="url(#bg)" />
    <rect width="900" height="220" fill="url(#grid)" mask="url(#gridMask)" />

    <!-- Minimal geometric scientific mark (static, crisp) -->
    <g fill="none">
      <circle cx="760" cy="110" r="118" stroke="$ring" stroke-opacity="$ring_op" stroke-width="1" />
      <circle cx="760" cy="110" r="82" stroke="$accent" stroke-opacity="$ring_accent_op" stroke-width="1" stroke-dasharray="3 6" />
      <circle cx="760" cy="110" r="46" stroke="$ring" stroke-opacity="$ring_op" stroke-width="1" />
      <line x1="642" y1="110" x2="878" y2="110" stroke="$ring" stroke-opacity="$ring_op" stroke-width="0.75" />
      <line x1="760" y1="0" x2="760" y2="220" stroke="$ring" stroke-opacity="$ring_op" stroke-width="0.75" />
      <circle cx="760" cy="110" r="3.5" fill="$dot" />
      <circle cx="842" cy="110" r="2.5" fill="$dot" fill-opacity="0.7" />
      <circle cx="760" cy="64" r="2" fill="$ring" fill-opacity="0.45" />
    </g>
  </g>

  <rect x="0.5" y="0.5" width="899" height="219" rx="11.5" fill="none" stroke="$border" stroke-opacity="$border_op" />

  <!-- Editorial typography -->
  <text x="52" y="58" class="mono" font-size="28" font-weight="600" letter-spacing="1" fill="${kicker_fill}">$kicker</text>
  <text x="50" y="121" class="sans" font-size="62" font-weight="700" letter-spacing="-1.2" fill="${name_fill}">$name</text>
  <rect x="52" y="142" width="56" height="3" rx="1.5" fill="$accent" />
  <text x="52" y="188" class="sans" font-size="30" font-weight="400" fill="${subtitle_fill}">$subtitle</text>
</svg>
""")


def generate_banners():
    base = Path(__file__).parent
    for filename, colors in THEMES.items():
        svg = SVG_TEMPLATE.substitute(
            kicker=escape(KICKER),
            kicker_aria=escape(KICKER_ARIA),
            name=escape(NAME),
            subtitle=escape(SUBTITLE),
            **colors,
        )
        out = base / filename
        out.write_text(svg, encoding="utf-8", newline="\n")
        print(f"Generated: {out}")


if __name__ == "__main__":
    generate_banners()
