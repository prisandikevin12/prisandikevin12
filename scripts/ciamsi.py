import html
import random
import textwrap
from datetime import datetime, timezone, timedelta
from pathlib import Path

FORTUNES = [
    ("大吉", "GREAT LUCK", "Your next push will pass without a single merge conflict.", "git push --force-with-lease"),
    ("大吉", "GREAT LUCK", "A bug you feared will dissolve on the very first breakpoint.", "Clear cache & take a sip of coffee"),
    ("中吉", "MEDIUM LUCK", "Clean abstractions await. Refactor what feels heavy today.", "Split that 400-line file"),
    ("中吉", "MEDIUM LUCK", "Steady commits build stronger temples than midnight sprints.", "Write one solid unit test"),
    ("小吉", "SMALL LUCK", "The answer hides in the documentation you almost skipped.", "Read the changelog"),
    ("小吉", "SMALL LUCK", "A small typo guards the gate. Check your semicolons and types.", "Run the linter before committing"),
    ("吉",   "BLESSING", "An old side project will spark a fresh idea today.", "Revisit an archived repo"),
    ("末吉", "FUTURE LUCK", "Patience in debugging brings clarity before sunset.", "Step away from the screen for 5 mins"),
    ("凶",   "CAUTION", "Beware of quick fixes in production. Backup before you touch it.", "Double-check your .env file"),
]

wib = timezone(timedelta(hours=7))
today = datetime.now(wib).strftime("%Y-%m-%d")
hanzi, rank, wisdom, omen = random.choice(FORTUNES)

wrapped = textwrap.wrap(wisdom, width=56)
w_line1 = html.escape(wrapped[0])
w_line2 = html.escape(wrapped[1]) if len(wrapped) > 1 else ""
omen_esc = html.escape(omen)

# Susun karakter Mandarin vertikal di dalam stempel merah
if len(hanzi) == 2:
    seal_text = (
        f'<text class="seal-char" x="88" y="84" text-anchor="middle">{hanzi[0]}</text>\n'
        f'  <text class="seal-char" x="88" y="122" text-anchor="middle">{hanzi[1]}</text>'
    )
else:
    seal_text = f'<text class="seal-char" x="88" y="106" text-anchor="middle">{hanzi}</text>'

wisdom_svg = f'<text x="175" y="106"><tspan class="label">wisdom </tspan><tspan class="muted">: </tspan><tspan class="val">{w_line1}</tspan></text>'
if w_line2:
    wisdom_svg += f'\n    <text x="175" y="124"><tspan class="val">         {w_line2}</tspan></text>'
    omen_y = 148
else:
    omen_y = 132

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 175" width="820" height="175">
  <defs>
    <style>
      .bg {{ fill: #0d1117; stroke: #8b1e1e; stroke-width: 1.5; }}
      .corner {{ fill: #d4af37; font-family: 'Courier New', Consolas, monospace; font-size: 14px; }}
      .mono {{ font-family: 'Courier New', Consolas, monospace; font-size: 13px; white-space: pre; }}
      .gold {{ fill: #d4af37; font-weight: bold; }}
      .crimson {{ fill: #e03131; }}
      .label {{ fill: #d4af37; font-weight: bold; }}
      .val {{ fill: #e6edf3; }}
      .muted {{ fill: #6e7681; }}
      .divider {{ stroke: #30363d; stroke-width: 1; stroke-dasharray: 4 4; }}
      .seal-box {{ fill: #1a0b0b; stroke: #c92a2a; stroke-width: 2; animation: sealGlow 3s infinite ease-in-out; }}
      .seal-char {{ fill: #ff4d4d; font-family: serif; font-size: 32px; font-weight: bold; animation: sealGlow 3s infinite ease-in-out; }}

      @keyframes sealGlow {{
        0%, 100% {{ opacity: 0.75; }}
        50% {{ opacity: 1; }}
      }}
    </style>
  </defs>

  <!-- Frame -->
  <rect class="bg" x="4" y="4" width="812" height="167" rx="8" />
  <text class="corner" x="14" y="24">╔</text>
  <text class="corner" x="794" y="24">╗</text>
  <text class="corner" x="14" y="162">╚</text>
  <text class="corner" x="794" y="162">╝</text>

  <!-- Red Temple Seal (Left) -->
  <rect class="seal-box" x="46" y="42" width="84" height="92" rx="6" />
  {seal_text}

  <!-- Vertical Divider -->
  <line class="divider" x1="152" y1="28" x2="152" y2="148" />

  <!-- Fortune Text (Right) -->
  <g class="mono">
    <text class="gold" x="175" y="42">❖ CIAMSI // DAILY CODING FORTUNE</text>
    <text class="muted" x="780" y="42" text-anchor="end">{today} WIB</text>
    <text class="crimson" x="175" y="58">════════════════════════════════════════════════════════════════════════</text>

    <text x="175" y="82"><tspan class="label">lot    </tspan><tspan class="muted">: </tspan><tspan class="crimson" font-weight="bold">{rank}</tspan></text>
    {wisdom_svg}
    <text x="175" y="{omen_y}"><tspan class="label">omen   </tspan><tspan class="muted">: </tspan><tspan class="val">{omen_esc}</tspan></text>
  </g>
</svg>
'''

Path("ciamsi.svg").write_text(svg, encoding="utf-8")
