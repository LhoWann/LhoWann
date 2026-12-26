from html import escape
from pathlib import Path
from string import Template

ROLE_LABEL = "BIOMEDICAL MACHINE LEARNING RESEARCHER"
NAME = "Muhammad Ridwan"
TAGLINE = "Medical Computer Vision  ·  Cross-Site Generalization  ·  Clinical AI"
STATUS = "OPEN TO REMOTE RESEARCH & ML ROLES"

SVG_TEMPLATE = Template("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 260" width="900" height="260" role="img" aria-label="$name, $role_label. $tagline">
  <defs>
    <!-- Deep obsidian slate background -->
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="55%" stop-color="#0c1220" />
      <stop offset="100%" stop-color="#111827" />
    </linearGradient>

    <!-- Subtle ambient glows -->
    <radialGradient id="glowIndigo" cx="755" cy="130" r="220" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#6366f1" stop-opacity="0.28" />
      <stop offset="55%" stop-color="#6366f1" stop-opacity="0.06" />
      <stop offset="100%" stop-color="#6366f1" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="glowAmber" cx="80" cy="260" r="260" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0.08" />
      <stop offset="100%" stop-color="#f59e0b" stop-opacity="0" />
    </radialGradient>

    <!-- Precision grid fading out -->
    <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M28 0H0V28" fill="none" stroke="#e2e8f0" stroke-opacity="0.045" stroke-width="0.75" />
    </pattern>
    <radialGradient id="gridFade" cx="755" cy="130" r="440" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="1" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0" />
    </radialGradient>
    <mask id="gridMask">
      <rect width="900" height="260" fill="url(#gridFade)" />
    </mask>

    <linearGradient id="nameFill" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#f8fafc" />
      <stop offset="100%" stop-color="#cbd5e1" />
    </linearGradient>
    <linearGradient id="accentLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#818cf8" />
      <stop offset="60%" stop-color="#a78bfa" />
      <stop offset="100%" stop-color="#f59e0b" />
    </linearGradient>

    <clipPath id="card">
      <rect width="900" height="260" rx="14" />
    </clipPath>
  </defs>

  <style>
    .sans { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', Helvetica, Arial, sans-serif; }
    .mono { font-family: 'SF Mono', 'Cascadia Code', 'JetBrains Mono', Consolas, 'Courier New', monospace; }
    .rise { animation: rise 0.8s cubic-bezier(0.2, 0.7, 0.2, 1) both; }
    .d1 { animation-delay: 0.08s; }
    .d2 { animation-delay: 0.2s; }
    .d3 { animation-delay: 0.32s; }
    .d4 { animation-delay: 0.44s; }
    @keyframes rise {
      from { opacity: 0; transform: translateY(8px); }
      to { opacity: 1; transform: translateY(0); }
    }
    @media (prefers-reduced-motion: reduce) {
      .rise { animation: none; }
    }
  </style>

  <g clip-path="url(#card)">
    <rect width="900" height="260" fill="url(#bg)" />
    <rect width="900" height="260" fill="url(#grid)" mask="url(#gridMask)" />
    <rect width="900" height="260" fill="url(#glowAmber)" />
    <rect width="900" height="260" fill="url(#glowIndigo)" />

    <!-- Geometric precision rings (right visual) -->
    <g fill="none">
      <circle cx="755" cy="130" r="155" stroke="#ffffff" stroke-opacity="0.035" />
      <circle cx="755" cy="130" r="115" stroke="#ffffff" stroke-opacity="0.075" />
      <circle cx="755" cy="130" r="78" stroke="#818cf8" stroke-opacity="0.32" stroke-dasharray="2 7">
        <animateTransform attributeName="transform" type="rotate" from="0 755 130" to="360 755 130" dur="65s" repeatCount="indefinite" />
      </circle>
      <circle cx="755" cy="130" r="42" stroke="#ffffff" stroke-opacity="0.10" />

      <!-- Crosshair axes -->
      <line x1="620" y1="130" x2="890" y2="130" stroke="#ffffff" stroke-opacity="0.04" />
      <line x1="755" y1="10" x2="755" y2="250" stroke="#ffffff" stroke-opacity="0.04" />

      <!-- Rotating arc -->
      <circle cx="755" cy="130" r="115" stroke="#818cf8" stroke-opacity="0.65" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="72 650">
        <animateTransform attributeName="transform" type="rotate" from="0 755 130" to="360 755 130" dur="16s" repeatCount="indefinite" />
      </circle>
    </g>

    <!-- Orbiting nodes -->
    <g>
      <circle cx="833" cy="130" r="3.5" fill="#a5b4fc" />
      <animateTransform attributeName="transform" type="rotate" from="0 755 130" to="360 755 130" dur="20s" repeatCount="indefinite" />
    </g>
    <g>
      <circle cx="640" cy="130" r="2.8" fill="#f59e0b" />
      <animateTransform attributeName="transform" type="rotate" from="360 755 130" to="0 755 130" dur="32s" repeatCount="indefinite" />
    </g>
    <g>
      <circle cx="755" cy="88" r="2.2" fill="#e2e8f0" fill-opacity="0.85" />
      <animateTransform attributeName="transform" type="rotate" from="0 755 130" to="360 755 130" dur="11s" repeatCount="indefinite" />
    </g>

    <!-- Core pulse -->
    <circle cx="755" cy="130" r="12" fill="#f59e0b" fill-opacity="0.14">
      <animate attributeName="r" values="10;18;10" dur="4.5s" repeatCount="indefinite" />
      <animate attributeName="fill-opacity" values="0.2;0.03;0.2" dur="4.5s" repeatCount="indefinite" />
    </circle>
    <circle cx="755" cy="130" r="4.5" fill="#f59e0b" />
  </g>

  <!-- Hairline border -->
  <rect x="0.5" y="0.5" width="899" height="259" rx="13.5" fill="none" stroke="#ffffff" stroke-opacity="0.09" />

  <!-- Editorial Typography -->
  <g class="rise d1">
    <rect x="56" y="64" width="20" height="1.5" fill="#818cf8" />
    <text x="86" y="69" class="mono" font-size="11" font-weight="600" letter-spacing="2.2" fill="#818cf8">$role_label</text>
  </g>

  <text x="54" y="124" class="sans rise d2" font-size="44" font-weight="700" letter-spacing="-0.8" fill="url(#nameFill)">$name</text>

  <rect x="56" y="142" width="56" height="2.5" rx="1.25" fill="url(#accentLine)" class="rise d3" />

  <text x="56" y="176" class="sans rise d3" font-size="14.5" font-weight="400" fill="#94a3b8">$tagline</text>

  <!-- Availability pill -->
  <g class="rise d4">
    <rect x="56" y="198" width="268" height="26" rx="13" fill="#ffffff" fill-opacity="0.04" stroke="#ffffff" stroke-opacity="0.09" />
    <circle cx="73" cy="211" r="3.5" fill="#34d399">
      <animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite" />
    </circle>
    <text x="85" y="215" class="mono" font-size="10" font-weight="500" letter-spacing="1.1" fill="#cbd5e1">$status</text>
  </g>
</svg>
""")


def create_github_banner(output_svg=None):
    if output_svg is None:
        output_svg = Path(__file__).parent / "banner.svg"
    svg_content = SVG_TEMPLATE.substitute(
        role_label=escape(ROLE_LABEL),
        name=escape(NAME),
        tagline=escape(TAGLINE),
        status=escape(STATUS),
    )

    with open(output_svg, "w", encoding="utf-8") as f:
        f.write(svg_content)

    print(f"Banner SVG generated: {output_svg}")


if __name__ == "__main__":
    create_github_banner()
