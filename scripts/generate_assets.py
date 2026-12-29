#!/usr/bin/env python3
"""Generate custom cosmic SVG assets for Anuradha Gaur's GitHub profile README."""

import math
import os
import random
from xml.sax.saxutils import escape

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
os.makedirs(OUT_DIR, exist_ok=True)


def starfield(rng: random.Random, width: int, height: int, count: int, exclude=None) -> str:
    """Return SVG markup for crisp multi-layer stars with gentle SMIL twinkle."""
    parts = []
    colors = ["#F8FAFC", "#E0E7FF", "#C4B5FD", "#67E8F9", "#93C5FD", "#DDD6FE"]
    for i in range(count):
        x = rng.uniform(8, width - 8)
        y = rng.uniform(8, height - 8)
        if exclude and exclude(x, y):
            continue
        r = rng.choices([0.7, 1.0, 1.35, 1.9], weights=[52, 28, 14, 6])[0]
        color = rng.choice(colors)
        base_op = rng.uniform(0.28, 0.92)
        if i % 4 == 0:
            dur = rng.uniform(2.8, 6.2)
            begin = rng.uniform(0.0, 4.0)
            parts.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{color}" opacity="{base_op:.2f}">'
                f'<animate attributeName="opacity" values="{base_op:.2f};{max(0.12, base_op * 0.25):.2f};{base_op:.2f}" '
                f'dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/></circle>'
            )
        else:
            parts.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{color}" opacity="{base_op:.2f}"/>'
            )
    # Add 5 subtle 4-point sparkle stars
    for i in range(5):
        sx = rng.uniform(40, width - 40)
        sy = rng.uniform(24, height - 36)
        if exclude and exclude(sx, sy):
            continue
        s = rng.uniform(4.5, 8.0)
        color = rng.choice(["#C4B5FD", "#67E8F9", "#F8FAFC"])
        dur = rng.uniform(3.5, 6.0)
        parts.append(
            f'<path d="M{sx:.1f},{sy - s:.1f} L{sx + s*0.22:.1f},{sy - s*0.22:.1f} '
            f'L{sx + s:.1f},{sy:.1f} L{sx + s*0.22:.1f},{sy + s*0.22:.1f} '
            f'L{sx:.1f},{sy + s:.1f} L{sx - s*0.22:.1f},{sy + s*0.22:.1f} '
            f'L{sx - s:.1f},{sy:.1f} L{sx - s*0.22:.1f},{sy - s*0.22:.1f} Z" '
            f'fill="{color}" opacity="0.72">'
            f'<animate attributeName="opacity" values="0.78;0.2;0.78" dur="{dur:.1f}s" begin="{i*0.7:.1f}s" repeatCount="indefinite"/>'
            f'</path>'
        )
    return "\n  ".join(parts)


def perspective_grid(width: int, y_top: int, y_bottom: int, stroke: str = "#6366F1") -> str:
    """Subtle futuristic perspective floor grid."""
    lines = []
    cx = width / 2.0
    # Horizontal receding lines (quadratic spacing)
    rows = 8
    for i in range(rows + 1):
        t = (i / rows) ** 1.75
        y = y_top + (y_bottom - y_top) * t
        op = 0.03 + 0.14 * t
        lines.append(
            f'<line x1="0" y1="{y:.1f}" x2="{width}" y2="{y:.1f}" stroke="{stroke}" stroke-opacity="{op:.3f}" stroke-width="0.9"/>'
        )
    # Perspective rays from vanishing point above horizon
    vp_y = y_top - 110
    for i in range(-14, 15):
        bx = cx + i * (width / 12.0)
        tx = cx + (bx - cx) * ((y_top - vp_y) / (y_bottom - vp_y))
        op = max(0.03, 0.15 - abs(i) * 0.008)
        lines.append(
            f'<line x1="{tx:.1f}" y1="{y_top:.1f}" x2="{bx:.1f}" y2="{y_bottom:.1f}" stroke="{stroke}" stroke-opacity="{op:.3f}" stroke-width="0.9"/>'
        )
    return "\n  ".join(lines)


def build_hero() -> str:
    rng = random.Random(42)
    W, H = 1200, 460
    px, py, pr = 600, 198, 92  # central planet behind title

    # Stars avoid dense center behind text
    stars = starfield(
        rng, W, H, 130,
        exclude=lambda x, y: (300 < x < 900 and 155 < y < 295)
    )
    grid = perspective_grid(W, 336, H, "#6366F1")

    # Orbiting constellation coordinates on left/right wings
    left_const = "M128,124 L176,94 L224,132 L262,102 L296,148"
    right_const = "M904,136 L944,96 L996,128 L1046,88 L1088,126"

    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Anuradha Gaur — Beyond the Known. Into the Possible.">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#030510"/>
      <stop offset="48%" stop-color="#070B1E"/>
      <stop offset="100%" stop-color="#040714"/>
    </linearGradient>
    <radialGradient id="nebulaViolet" cx="22%" cy="32%" r="48%">
      <stop offset="0%" stop-color="#7C3AED" stop-opacity="0.34"/>
      <stop offset="55%" stop-color="#4C1D95" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="#070B1E" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="nebulaBlue" cx="80%" cy="28%" r="46%">
      <stop offset="0%" stop-color="#2563EB" stop-opacity="0.30"/>
      <stop offset="55%" stop-color="#1E3A8A" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#070B1E" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="nebulaCyan" cx="50%" cy="46%" r="34%">
      <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.22"/>
      <stop offset="45%" stop-color="#6366F1" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#070B1E" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="planetHalo" cx="50%" cy="50%" r="50%">
      <stop offset="52%" stop-color="#8B5CF6" stop-opacity="0.38"/>
      <stop offset="70%" stop-color="#22D3EE" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#070B1E" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="planetBody" cx="38%" cy="30%" r="68%">
      <stop offset="0%" stop-color="#67E8F9" stop-opacity="0.92"/>
      <stop offset="22%" stop-color="#6366F1" stop-opacity="0.95"/>
      <stop offset="55%" stop-color="#2E1065" stop-opacity="0.98"/>
      <stop offset="88%" stop-color="#090D24" stop-opacity="1"/>
      <stop offset="100%" stop-color="#040614" stop-opacity="1"/>
    </radialGradient>
    <radialGradient id="planetRim" cx="30%" cy="26%" r="72%">
      <stop offset="74%" stop-color="#22D3EE" stop-opacity="0"/>
      <stop offset="93%" stop-color="#A78BFA" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#67E8F9" stop-opacity="0.78"/>
    </radialGradient>
    <linearGradient id="ringGrad1" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.08"/>
      <stop offset="30%" stop-color="#22D3EE" stop-opacity="0.72"/>
      <stop offset="55%" stop-color="#A78BFA" stop-opacity="0.95"/>
      <stop offset="85%" stop-color="#6366F1" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#6366F1" stop-opacity="0.08"/>
    </linearGradient>
    <linearGradient id="ringGrad2" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0.06"/>
      <stop offset="45%" stop-color="#C4B5FD" stop-opacity="0.62"/>
      <stop offset="100%" stop-color="#22D3EE" stop-opacity="0.08"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="250" y1="0" x2="950" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#E0E7FF"/>
      <stop offset="28%" stop-color="#FFFFFF"/>
      <stop offset="55%" stop-color="#C4B5FD"/>
      <stop offset="82%" stop-color="#67E8F9"/>
      <stop offset="100%" stop-color="#E0E7FF"/>
    </linearGradient>
    <linearGradient id="lineAccent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22D3EE" stop-opacity="0"/>
      <stop offset="28%" stop-color="#8B5CF6" stop-opacity="0.9"/>
      <stop offset="50%" stop-color="#22D3EE" stop-opacity="1"/>
      <stop offset="72%" stop-color="#6366F1" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#6366F1" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="frameGrad" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#22D3EE" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#6366F1" stop-opacity="0.55"/>
    </linearGradient>
    <filter id="glowSoft" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="8" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="glowText" x="-15%" y="-40%" width="130%" height="180%">
      <feGaussianBlur stdDeviation="4.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="glowSm" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="2.6" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <clipPath id="cardClip">
      <rect x="0" y="0" width="{W}" height="{H}" rx="18"/>
    </clipPath>
    <clipPath id="planetClip">
      <circle cx="{px}" cy="{py}" r="{pr}"/>
    </clipPath>
    <clipPath id="frontRingClip">
      <rect x="0" y="{py}" width="{W}" height="{H - py}"/>
    </clipPath>
    <clipPath id="backRingClip">
      <rect x="0" y="0" width="{W}" height="{py}"/>
    </clipPath>
    <linearGradient id="horizonFade" x1="0" y1="320" x2="0" y2="395" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#070B1E" stop-opacity="0"/>
      <stop offset="100%" stop-color="#040714" stop-opacity="0.25"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#cardClip)">
    <!-- Deep Space Canvas -->
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <rect width="{W}" height="{H}" fill="url(#nebulaViolet)"/>
    <rect width="{W}" height="{H}" fill="url(#nebulaBlue)"/>
    <rect width="{W}" height="{H}" fill="url(#nebulaCyan)"/>

    <!-- Subtle Futuristic Horizon Grid -->
    <g opacity="0.92">
      {grid}
    </g>
    <line x1="0" y1="336" x2="{W}" y2="336" stroke="url(#lineAccent)" stroke-width="1.2" opacity="0.72"/>

    <!-- Starfield -->
    {stars}

    <!-- Subtle Constellations -->
    <g stroke="#818CF8" stroke-opacity="0.24" stroke-width="0.9" stroke-dasharray="3 4">
      <path d="{left_const}"/>
      <path d="{right_const}"/>
    </g>
    <g fill="#67E8F9" opacity="0.68">
      <circle cx="128" cy="124" r="2.1"/><circle cx="176" cy="94" r="1.8"/><circle cx="224" cy="132" r="2.2"/><circle cx="262" cy="102" r="1.6"/><circle cx="296" cy="148" r="2.0"/>
      <circle cx="904" cy="136" r="2.0"/><circle cx="944" cy="96" r="1.8"/><circle cx="996" cy="128" r="2.3"/><circle cx="1046" cy="88" r="1.6"/><circle cx="1088" cy="126" r="2.0"/>
    </g>

    <!-- Command Station Circular HUD Arcs -->
    <g opacity="0.22" stroke="#67E8F9" fill="none">
      <circle cx="{px}" cy="{py}" r="188" stroke-width="0.8" stroke-dasharray="2 10"/>
      <circle cx="{px}" cy="{py}" r="236" stroke-width="0.7" stroke-dasharray="18 14 2 14">
        <animateTransform attributeName="transform" type="rotate" from="0 {px} {py}" to="360 {px} {py}" dur="90s" repeatCount="indefinite"/>
      </circle>
    </g>

    <!-- Planet Atmospheric Halo -->
    <circle cx="{px}" cy="{py}" r="158" fill="url(#planetHalo)"/>

    <!-- Back Orbital Rings -->
    <g clip-path="url(#backRingClip)">
      <g transform="rotate(-14 {px} {py})">
        <ellipse cx="{px}" cy="{py}" rx="268" ry="50" stroke="url(#ringGrad1)" stroke-width="2.2" fill="none" opacity="0.62"/>
        <ellipse cx="{px}" cy="{py}" rx="296" ry="62" stroke="url(#ringGrad2)" stroke-width="1.1" stroke-dasharray="6 8" fill="none" opacity="0.45"/>
      </g>
      <g transform="rotate(11 {px} {py})">
        <ellipse cx="{px}" cy="{py}" rx="218" ry="34" stroke="#22D3EE" stroke-width="1.0" fill="none" opacity="0.36"/>
      </g>
    </g>

    <!-- Central Glowing Planet -->
    <circle cx="{px}" cy="{py}" r="{pr}" fill="url(#planetBody)"/>
    <g clip-path="url(#planetClip)" opacity="0.35">
      <!-- Subtle orbital latitude curves across planet surface -->
      <ellipse cx="{px - 10}" cy="{py - 32}" rx="112" ry="18" stroke="#A78BFA" stroke-width="0.9" fill="none"/>
      <ellipse cx="{px - 4}" cy="{py - 6}" rx="120" ry="22" stroke="#67E8F9" stroke-width="0.9" fill="none"/>
      <ellipse cx="{px + 2}" cy="{py + 22}" rx="116" ry="20" stroke="#818CF8" stroke-width="0.8" fill="none"/>
      <ellipse cx="{px + 6}" cy="{py + 48}" rx="102" ry="14" stroke="#6366F1" stroke-width="0.7" fill="none"/>
      <!-- Subtle glow flare on upper-left limb -->
      <circle cx="{px - 46}" cy="{py - 48}" r="46" fill="#67E8F9" opacity="0.24"/>
    </g>
    <circle cx="{px}" cy="{py}" r="{pr}" fill="url(#planetRim)"/>
    <circle cx="{px}" cy="{py}" r="{pr}" stroke="#A78BFA" stroke-opacity="0.42" stroke-width="1.2" fill="none"/>

    <!-- Front Orbital Rings + Orbiting Satellites -->
    <g clip-path="url(#frontRingClip)">
      <g transform="rotate(-14 {px} {py})">
        <ellipse cx="{px}" cy="{py}" rx="268" ry="50" stroke="url(#ringGrad1)" stroke-width="2.6" fill="none" filter="url(#glowSm)"/>
        <ellipse cx="{px}" cy="{py}" rx="296" ry="62" stroke="url(#ringGrad2)" stroke-width="1.2" stroke-dasharray="6 8" fill="none" opacity="0.72"/>
      </g>
      <g transform="rotate(11 {px} {py})">
        <ellipse cx="{px}" cy="{py}" rx="218" ry="34" stroke="#22D3EE" stroke-width="1.2" fill="none" opacity="0.6"/>
      </g>
    </g>

    <!-- Animated Orbiting Beacon Nodes -->
    <g transform="rotate(-14 {px} {py})">
      <circle r="4.2" fill="#22D3EE" filter="url(#glowSm)">
        <animateMotion dur="14s" repeatCount="indefinite" path="M {px - 268},{py} a 268,50 0 1,0 536,0 a 268,50 0 1,0 -536,0"/>
      </circle>
      <circle r="2.8" fill="#E9D5FF" filter="url(#glowSm)">
        <animateMotion dur="22s" begin="-7s" repeatCount="indefinite" path="M {px + 296},{py} a 296,62 0 1,1 -592,0 a 296,62 0 1,1 592,0"/>
      </circle>
    </g>

    <!-- Subtle Dark Scrim Behind Hero Typography for Razor Readability -->
    <ellipse cx="{px}" cy="222" rx="345" ry="52" fill="#040714" opacity="0.42" filter="url(#glowSoft)"/>

    <!-- Hero Eyebrow -->
    <text x="{px}" y="66" text-anchor="middle" font-family="'SF Mono','JetBrains Mono','Fira Code',Menlo,Consolas,monospace" font-size="11.5" letter-spacing="4.2" fill="#67E8F9" opacity="0.88">
      &#9670;  DIGITAL UNIVERSE  //  COMMAND STATION 01  &#9670;
    </text>

    <!-- Main Heading -->
    <text x="{px}" y="220" text-anchor="middle" font-family="'Segoe UI','Inter',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif" font-size="68" font-weight="800" letter-spacing="11" fill="url(#titleGrad)" filter="url(#glowText)">
      ANURADHA GAUR
    </text>

    <!-- Glowing Horizon Accent Rule -->
    <rect x="275" y="242" width="650" height="2" rx="1" fill="url(#lineAccent)"/>
    <circle cx="600" cy="243" r="3.4" fill="#67E8F9" filter="url(#glowSm)">
      <animate attributeName="opacity" values="1;0.45;1" dur="3s" repeatCount="indefinite"/>
    </circle>

    <!-- Primary Tagline -->
    <text x="{px}" y="279" text-anchor="middle" font-family="'SF Mono','JetBrains Mono','Fira Code',Menlo,Consolas,monospace" font-size="16.5" font-weight="600" letter-spacing="4.6" fill="#E0E7FF">
      BEYOND THE KNOWN.  INTO THE POSSIBLE.
    </text>

    <!-- Bottom Telemetry Strip -->
    <text x="{px}" y="392" text-anchor="middle" font-family="'SF Mono','JetBrains Mono','Fira Code',Menlo,Consolas,monospace" font-size="11" letter-spacing="2.8" fill="#94A3B8" opacity="0.88">
      CSE UNDERGRADUATE  &#8226;  NEWTON SCHOOL OF TECHNOLOGY  &#8226;  @ANURADHAAGAUR
    </text>

    <!-- Subtle Status Pills -->
    <g font-family="'SF Mono','JetBrains Mono','Fira Code',Menlo,Consolas,monospace" font-size="9.5" letter-spacing="1.6">
      <rect x="46" y="406" width="184" height="24" rx="12" fill="#0B1228" fill-opacity="0.76" stroke="#22D3EE" stroke-opacity="0.38"/>
      <circle cx="64" cy="418" r="3" fill="#22D3EE">
        <animate attributeName="opacity" values="1;0.3;1" dur="2.2s" repeatCount="indefinite"/>
      </circle>
      <text x="144" y="421.5" text-anchor="middle" fill="#CBD5E1">SIGNAL: ONLINE</text>

      <rect x="970" y="406" width="184" height="24" rx="12" fill="#0B1228" fill-opacity="0.76" stroke="#A78BFA" stroke-opacity="0.38"/>
      <circle cx="988" cy="418" r="3" fill="#A78BFA"/>
      <text x="1068" y="421.5" text-anchor="middle" fill="#CBD5E1">PUNE, IN · B.TECH</text>
    </g>

    <!-- Minimal Corner HUD Brackets -->
    <g stroke="#67E8F9" stroke-opacity="0.58" stroke-width="1.6" fill="none">
      <path d="M22,42 L22,22 L42,22"/>
      <path d="M{W - 42},22 L{W - 22},22 L{W - 22},42"/>
      <path d="M22,{H - 42} L22,{H - 22} L42,{H - 22}"/>
      <path d="M{W - 42},{H - 22} L{W - 22},{H - 22} L{W - 22},{H - 42}"/>
    </g>

    <!-- Shooting Star Accent -->
    <line x1="180" y1="68" x2="255" y2="86" stroke="#67E8F9" stroke-width="1.2" stroke-linecap="round" opacity="0">
      <animate attributeName="opacity" values="0;0;0.85;0;0" keyTimes="0;0.65;0.70;0.78;1" dur="9s" repeatCount="indefinite"/>
      <animateTransform attributeName="transform" type="translate" values="0,0;220,54" dur="9s" repeatCount="indefinite"/>
    </line>
  </g>

  <!-- Outer Gradient Rim Border -->
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="17.5" stroke="url(#frameGrad)" stroke-width="1.2"/>
</svg>
'''


def build_divider() -> str:
    W, H = 1200, 42
    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="presentation">
  <defs>
    <linearGradient id="divLine" x1="60" y1="0" x2="1140" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0"/>
      <stop offset="24%" stop-color="#6366F1" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#22D3EE" stop-opacity="0.95"/>
      <stop offset="76%" stop-color="#8B5CF6" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#8B5CF6" stop-opacity="0"/>
    </linearGradient>
    <filter id="dGlow" x="-40%" y="-80%" width="180%" height="260%">
      <feGaussianBlur stdDeviation="2.5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <line x1="60" y1="21" x2="554" y2="21" stroke="url(#divLine)" stroke-width="1.1"/>
  <line x1="646" y1="21" x2="1140" y2="21" stroke="url(#divLine)" stroke-width="1.1"/>
  <circle cx="574" cy="21" r="1.6" fill="#A78BFA" opacity="0.72"/>
  <circle cx="626" cy="21" r="1.6" fill="#A78BFA" opacity="0.72"/>
  <g filter="url(#dGlow)">
    <polygon points="600,11 609,21 600,31 591,21" fill="#070B19" stroke="#22D3EE" stroke-width="1.4"/>
    <circle cx="600" cy="21" r="2.6" fill="#67E8F9">
      <animate attributeName="opacity" values="1;0.38;1" dur="3.4s" repeatCount="indefinite"/>
    </circle>
  </g>
</svg>
'''


def build_section_header(index: str, title: str, subtitle: str, accent: str = "#22D3EE") -> str:
    W, H = 1200, 68
    title_e = escape(title)
    subtitle_e = escape(subtitle.upper())
    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{title_e}">
  <defs>
    <linearGradient id="hLine" x1="0" y1="0" x2="{W}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.85"/>
      <stop offset="32%" stop-color="#8B5CF6" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#6366F1" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="hTitle" x1="0" y1="0" x2="540" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="60%" stop-color="#C4B5FD"/>
      <stop offset="100%" stop-color="{accent}"/>
    </linearGradient>
  </defs>
  <rect x="12" y="14" width="4" height="36" rx="2" fill="{accent}" opacity="0.9"/>
  <text x="30" y="25" font-family="'SF Mono','JetBrains Mono','Fira Code',Menlo,Consolas,monospace" font-size="10.5" letter-spacing="3.2" fill="{accent}" opacity="0.9">
    SECTION {index}  //  {subtitle_e}
  </text>
  <text x="30" y="51" font-family="'Segoe UI','Inter',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif" font-size="25" font-weight="750" letter-spacing="3.4" fill="url(#hTitle)">
    {title_e}
  </text>
  <line x1="12" y1="62" x2="{W - 12}" y2="62" stroke="url(#hLine)" stroke-width="1"/>
</svg>
'''


def build_project_card(
    filename: str,
    code: str,
    title: str,
    tagline: str,
    badge: str,
    accent1: str,
    accent2: str,
    motif_svg: str,
    seed: int,
) -> str:
    rng = random.Random(seed)
    W, H = 580, 232
    stars = starfield(rng, W, H, 38, exclude=lambda x, y: x < 340 and y > 72)
    title_e = escape(title)
    tagline_e = escape(tagline)
    badge_e = escape(badge)

    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{title_e} — {tagline_e}">
  <defs>
    <linearGradient id="pbg_{seed}" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#050816"/>
      <stop offset="55%" stop-color="#0A1026"/>
      <stop offset="100%" stop-color="#060A1B"/>
    </linearGradient>
    <radialGradient id="pglow_{seed}" cx="82%" cy="46%" r="52%">
      <stop offset="0%" stop-color="{accent1}" stop-opacity="0.34"/>
      <stop offset="55%" stop-color="{accent2}" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#060A1B" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="pborder_{seed}" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{accent1}" stop-opacity="0.62"/>
      <stop offset="50%" stop-color="#1E293B" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{accent2}" stop-opacity="0.52"/>
    </linearGradient>
    <linearGradient id="pbar_{seed}" x1="0" y1="0" x2="260" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{accent1}"/>
      <stop offset="100%" stop-color="{accent2}" stop-opacity="0"/>
    </linearGradient>
    <filter id="pg_{seed}" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="pclip_{seed}">
      <rect x="0" y="0" width="{W}" height="{H}" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#pclip_{seed})">
    <rect width="{W}" height="{H}" fill="url(#pbg_{seed})"/>
    <rect width="{W}" height="{H}" fill="url(#pglow_{seed})"/>
    <!-- Subtle tech dot pattern -->
    <g opacity="0.16" fill="{accent1}">
      {"".join(f'<circle cx="{x}" cy="{y}" r="0.9"/>' for x in range(28, W, 38) for y in range(28, H, 38))}
    </g>
    {stars}

    <!-- Unique Project Illustration Motif (Right Half) -->
    <g filter="url(#pg_{seed})">
      {motif_svg}
    </g>

    <!-- Left Content Hierarchy -->
    <text x="30" y="42" font-family="'SF Mono','JetBrains Mono','Fira Code',Menlo,Consolas,monospace" font-size="10.5" letter-spacing="2.8" fill="{accent1}" opacity="0.92">
      WORLD {code}
    </text>

    <text x="30" y="102" font-family="'Segoe UI','Inter',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif" font-size="33" font-weight="800" letter-spacing="2.5" fill="#F8FAFC">
      {title_e}
    </text>

    <rect x="30" y="116" width="210" height="2.2" rx="1" fill="url(#pbar_{seed})"/>

    <text x="30" y="146" font-family="'Segoe UI','Inter',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif" font-size="12.8" fill="#CBD5E1">
      {tagline_e}
    </text>

    <!-- Status Pill -->
    <rect x="30" y="176" width="{max(168, len(badge) * 7.6 + 34):.0f}" height="28" rx="14" fill="#0B132B" fill-opacity="0.88" stroke="{accent1}" stroke-opacity="0.48"/>
    <circle cx="46" cy="190" r="3" fill="{accent1}"/>
    <text x="58" y="194" font-family="'SF Mono','JetBrains Mono','Fira Code',Menlo,Consolas,monospace" font-size="9.5" letter-spacing="1.4" fill="#E2E8F0">
      {badge_e}
    </text>

    <!-- Corner HUD tick -->
    <path d="M{W - 32},18 L{W - 18},18 L{W - 18},32" stroke="{accent1}" stroke-opacity="0.6" stroke-width="1.4" fill="none"/>
  </g>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="15.5" stroke="url(#pborder_{seed})" stroke-width="1.2"/>
</svg>
'''


def build_social_icon(kind: str, accent: str) -> str:
    """Minimal 46x46 glowing circular cosmic icon badge."""
    if kind == "github":
        icon = (
            '<path fill="#F8FAFC" transform="translate(11,11) scale(1.0)" '
            'd="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.57.1.78-.25.78-.55 '
            '0-.27-.01-1.17-.02-2.12-3.2.7-3.87-1.36-3.87-1.36-.52-1.33-1.28-1.68-1.28-1.68-1.04-.71.08-.7.08-.7 '
            '1.15.08 1.76 1.18 1.76 1.18 1.03 1.76 2.69 1.25 3.35.96.1-.74.4-1.25.73-1.54-2.55-.29-5.24-1.28-5.24-5.68 '
            '0-1.26.45-2.28 1.18-3.09-.12-.29-.51-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.78 0c2.2-1.49 3.17-1.18 '
            '3.17-1.18.62 1.59.23 2.76.11 3.05.74.81 1.18 1.83 1.18 3.09 0 4.41-2.69 5.38-5.25 5.67.41.35.78 1.05.78 2.12 '
            '0 1.53-.01 2.76-.01 3.14 0 .31.21.66.79.55A11.51 11.51 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5Z"/>'
        )
        label = "GitHub"
    elif kind == "linkedin":
        icon = (
            '<path fill="#F8FAFC" transform="translate(12,12) scale(0.92)" '
            'd="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.34V9h3.41v1.56h.05'
            'c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28ZM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13ZM7.12 20.45H3.56V9h3.56v11.45ZM22.22 0H1.77C.79 0 0 .77 0 1.72v20.56C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.72V1.72C24 .77 23.2 0 22.22 0Z"/>'
        )
        label = "LinkedIn"
    else:
        icon = (
            '<g transform="translate(11,11)" stroke="#F8FAFC" stroke-width="1.8" fill="none">'
            '<circle cx="12" cy="12" r="9.5"/>'
            '<ellipse cx="12" cy="12" rx="4.2" ry="9.5"/>'
            '<line x1="2.8" y1="9" x2="21.2" y2="9"/>'
            '<line x1="2.8" y1="15" x2="21.2" y2="15"/>'
            '</g>'
        )
        label = "Portfolio"

    return f'''<svg width="46" height="46" viewBox="0 0 46 46" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">
  <defs>
    <radialGradient id="sg_{kind}" cx="50%" cy="35%" r="65%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#070B19" stop-opacity="0.96"/>
    </radialGradient>
  </defs>
  <circle cx="23" cy="23" r="21" fill="url(#sg_{kind})" stroke="{accent}" stroke-opacity="0.62" stroke-width="1.2"/>
  <circle cx="23" cy="23" r="18" stroke="{accent}" stroke-opacity="0.18" stroke-width="0.7" stroke-dasharray="3 4"/>
  {icon}
</svg>
'''


def build_footer() -> str:
    rng = random.Random(99)
    W, H = 1200, 195
    stars = starfield(rng, W, H, 95, exclude=lambda x, y: (y > 130) or (260 < x < 940 and 40 < y < 126))
    return f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="The universe is infinite. So is curiosity.">
  <defs>
    <linearGradient id="fbg" x1="0" y1="0" x2="0" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#040714"/>
      <stop offset="65%" stop-color="#080D24"/>
      <stop offset="100%" stop-color="#11153A"/>
    </linearGradient>
    <radialGradient id="fLimbGlow" cx="50%" cy="135%" r="58%">
      <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.46"/>
      <stop offset="32%" stop-color="#6366F1" stop-opacity="0.34"/>
      <stop offset="62%" stop-color="#7C3AED" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#040714" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="fArc" x1="120" y1="150" x2="1080" y2="150" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0"/>
      <stop offset="28%" stop-color="#8B5CF6" stop-opacity="0.82"/>
      <stop offset="50%" stop-color="#67E8F9" stop-opacity="1"/>
      <stop offset="72%" stop-color="#6366F1" stop-opacity="0.82"/>
      <stop offset="100%" stop-color="#6366F1" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="fText" x1="250" y1="0" x2="950" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#C4B5FD"/>
      <stop offset="50%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#67E8F9"/>
    </linearGradient>
    <filter id="fGlow" x="-30%" y="-60%" width="160%" height="220%">
      <feGaussianBlur stdDeviation="5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="fClip"><rect width="{W}" height="{H}" rx="16"/></clipPath>
  </defs>

  <g clip-path="url(#fClip)">
    <rect width="{W}" height="{H}" fill="url(#fbg)"/>
    <rect width="{W}" height="{H}" fill="url(#fLimbGlow)"/>
    {stars}

    <!-- Rising Cosmic Horizon Limb -->
    <ellipse cx="600" cy="368" rx="760" ry="236" fill="#030614" stroke="url(#fArc)" stroke-width="2.4" filter="url(#fGlow)"/>
    <ellipse cx="600" cy="376" rx="720" ry="224" stroke="#A78BFA" stroke-opacity="0.22" stroke-width="0.9" stroke-dasharray="6 10" fill="none"/>

    <!-- Orbiting Spark Across Horizon -->
    <circle r="3.2" fill="#67E8F9" filter="url(#fGlow)">
      <animateMotion dur="11s" repeatCount="indefinite" path="M 180,164 Q 600,108 1020,164"/>
      <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.85;1" dur="11s" repeatCount="indefinite"/>
    </circle>

    <!-- Closing Statement -->
    <text x="600" y="76" text-anchor="middle" font-family="'Segoe UI','Inter',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif" font-size="22" font-weight="700" letter-spacing="4.6" fill="url(#fText)" filter="url(#fGlow)">
      THE UNIVERSE IS INFINITE.  SO IS CURIOSITY.
    </text>

    <text x="600" y="108" text-anchor="middle" font-family="'SF Mono','JetBrains Mono','Fira Code',Menlo,Consolas,monospace" font-size="10.5" letter-spacing="3.2" fill="#94A3B8" opacity="0.9">
      END TRANSMISSION  &#8226;  CRAFTED BY ANURADHA GAUR  &#8226;  &#169; 2026
    </text>
  </g>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="15.5" stroke="#6366F1" stroke-opacity="0.34" stroke-width="1"/>
</svg>
'''


def main() -> None:
    files = {
        "hero-universe.svg": build_hero(),
        "divider-cosmic.svg": build_divider(),
        "header-about.svg": build_section_header("01", "THE MIND BEHIND THE CODE", "Profile Dossier", "#A78BFA"),
        "header-stack.svg": build_section_header("02", "MY DIGITAL TOOLKIT", "Core Technologies", "#22D3EE"),
        "header-analytics.svg": build_section_header("03", "MY COMMAND CENTRE", "Live GitHub Telemetry", "#6366F1"),
        "header-projects.svg": build_section_header("04", "WORLDS I'VE BUILT", "Featured Projects", "#A78BFA"),
        "header-footprint.svg": build_section_header("05", "MY FOOTPRINT IN THE DIGITAL UNIVERSE", "Open Source & Milestones", "#22D3EE"),
        "header-connect.svg": build_section_header("06", "OPEN A CHANNEL", "Connect With Me", "#A78BFA"),
        "social-github.svg": build_social_icon("github", "#A78BFA"),
        "social-linkedin.svg": build_social_icon("linkedin", "#38BDF8"),
        "social-portfolio.svg": build_social_icon("portfolio", "#22D3EE"),
        "footer-cosmos.svg": build_footer(),
    }

    # Project 1: SURAAG AI — Forensic Intelligence Network Graph
    suraag_motif = '''
      <g opacity="0.88">
        <circle cx="468" cy="116" r="76" stroke="#A78BFA" stroke-opacity="0.22" stroke-width="1" stroke-dasharray="4 6" fill="none"/>
        <circle cx="468" cy="116" r="46" stroke="#22D3EE" stroke-opacity="0.32" stroke-width="1" fill="none">
          <animate attributeName="r" values="40;54;40" dur="5s" repeatCount="indefinite"/>
          <animate attributeName="opacity" values="0.65;0.18;0.65" dur="5s" repeatCount="indefinite"/>
        </circle>
        <g stroke="#A78BFA" stroke-opacity="0.55" stroke-width="1.2">
          <line x1="468" y1="116" x2="410" y2="74"/>
          <line x1="468" y1="116" x2="528" y2="70"/>
          <line x1="468" y1="116" x2="536" y2="148"/>
          <line x1="468" y1="116" x2="424" y2="174"/>
          <line x1="410" y1="74" x2="528" y2="70" stroke-opacity="0.3"/>
          <line x1="528" y1="70" x2="536" y2="148" stroke-opacity="0.3"/>
          <line x1="410" y1="74" x2="424" y2="174" stroke-opacity="0.28"/>
        </g>
        <circle cx="468" cy="116" r="9" fill="#0B132B" stroke="#22D3EE" stroke-width="2"/>
        <circle cx="468" cy="116" r="3.5" fill="#22D3EE"/>
        <circle cx="410" cy="74" r="5.5" fill="#A78BFA"/>
        <circle cx="528" cy="70" r="6" fill="#6366F1"/>
        <circle cx="536" cy="148" r="5" fill="#67E8F9"/>
        <circle cx="424" cy="174" r="4.8" fill="#C4B5FD"/>
      </g>
    '''
    files["project-suraag.svg"] = build_project_card(
        "project-suraag.svg", "01", "SURAAG AI",
        "AI Forensic Network & Intelligence Platform",
        "3RD PLACE · NST VANGUARDS", "#A78BFA", "#22D3EE", suraag_motif, 101
    )

    # Project 2: AAVRAN AI — Sustainable Polymer Hexagonal Lattice
    hex_pts = lambda cx, cy, r: " ".join(
        f"{cx + r*math.cos(math.radians(60*k - 30)):.1f},{cy + r*math.sin(math.radians(60*k - 30)):.1f}"
        for k in range(6)
    )
    aavran_motif = f'''
      <g opacity="0.9">
        <polygon points="{hex_pts(466, 114, 58)}" fill="#22D3EE" fill-opacity="0.06" stroke="#22D3EE" stroke-opacity="0.58" stroke-width="1.5"/>
        <polygon points="{hex_pts(466, 114, 38)}" fill="#6366F1" fill-opacity="0.12" stroke="#A78BFA" stroke-opacity="0.78" stroke-width="1.4"/>
        <polygon points="{hex_pts(466, 114, 18)}" fill="#22D3EE" fill-opacity="0.24" stroke="#67E8F9" stroke-width="1.2"/>
        <polygon points="{hex_pts(522, 66, 20)}" fill="none" stroke="#67E8F9" stroke-opacity="0.42" stroke-width="1"/>
        <polygon points="{hex_pts(408, 162, 22)}" fill="none" stroke="#A78BFA" stroke-opacity="0.42" stroke-width="1"/>
        <circle cx="466" cy="56" r="3" fill="#67E8F9"/>
        <circle cx="516" cy="85" r="3" fill="#A78BFA"/>
        <circle cx="516" cy="143" r="3" fill="#67E8F9"/>
        <circle cx="466" cy="172" r="3" fill="#6366F1"/>
        <circle cx="416" cy="143" r="3" fill="#A78BFA"/>
        <circle cx="416" cy="85" r="3" fill="#22D3EE"/>
      </g>
    '''
    files["project-aavran.svg"] = build_project_card(
        "project-aavran.svg", "02", "AAVRAN AI",
        "Explainable Food Packaging Engine",
        "DEPLOYED · PACKWISE-AI", "#22D3EE", "#6366F1", aavran_motif, 202
    )

    # Project 3: PITSTOP.EV — Confidence Gauge & Lightning Core
    pitstop_motif = '''
      <g opacity="0.9">
        <path d="M 412 146 A 64 64 0 1 1 524 146" stroke="#1E293B" stroke-width="10" stroke-linecap="round" fill="none"/>
        <path d="M 412 146 A 64 64 0 0 1 516 86" stroke="#38BDF8" stroke-width="10" stroke-linecap="round" fill="none" opacity="0.86"/>
        <path d="M 402 152 A 76 76 0 1 1 534 152" stroke="#22D3EE" stroke-opacity="0.24" stroke-width="1.2" stroke-dasharray="3 7" fill="none"/>
        <polygon points="476,78 446,120 468,120 458,158 492,110 470,110" fill="#67E8F9" fill-opacity="0.9" stroke="#E0F2FE" stroke-width="0.9"/>
        <circle cx="468" cy="174" r="2.6" fill="#38BDF8"/>
        <line x1="426" y1="174" x2="510" y2="174" stroke="#38BDF8" stroke-opacity="0.34" stroke-width="1"/>
      </g>
    '''
    files["project-pitstop.svg"] = build_project_card(
        "project-pitstop.svg", "03", "PITSTOP.EV",
        "Confidence-Aware EV Decision Concept",
        "CONCEPT PROTOTYPE", "#38BDF8", "#8B5CF6", pitstop_motif, 303
    )

    # Project 4: KWIKO — Vision AI Reticle & Detection Grid
    kwiko_motif = '''
      <g opacity="0.9">
        <rect x="412" y="64" width="112" height="106" rx="8" fill="#8B5CF6" fill-opacity="0.06" stroke="#A78BFA" stroke-opacity="0.35" stroke-width="1" stroke-dasharray="4 5"/>
        <g stroke="#C4B5FD" stroke-width="2.2" fill="none">
          <path d="M406,86 L406,58 L434,58"/>
          <path d="M502,58 L530,58 L530,86"/>
          <path d="M406,148 L406,176 L434,176"/>
          <path d="M502,176 L530,176 L530,148"/>
        </g>
        <circle cx="468" cy="117" r="28" stroke="#67E8F9" stroke-opacity="0.72" stroke-width="1.4" fill="none"/>
        <circle cx="468" cy="117" r="11" fill="#A78BFA" fill-opacity="0.28" stroke="#E9D5FF" stroke-width="1.2"/>
        <line x1="418" y1="117" x2="518" y2="117" stroke="#22D3EE" stroke-width="1.5" opacity="0.78">
          <animateTransform attributeName="transform" type="translate" values="0,-40;0,40;0,-40" dur="4.2s" repeatCount="indefinite"/>
        </line>
      </g>
    '''
    files["project-kwiko.svg"] = build_project_card(
        "project-kwiko.svg", "04", "KWIKO",
        "Vision-AI Hyperlocal Storefront Concept",
        "CONCEPT PROTOTYPE", "#C084FC", "#6366F1", kwiko_motif, 404
    )

    for name, content in files.items():
        path = os.path.join(OUT_DIR, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"wrote {name} ({len(content):,} bytes)")


if __name__ == "__main__":
    main()
