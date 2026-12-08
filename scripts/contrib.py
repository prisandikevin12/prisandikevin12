import json
import os
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_REPOSITORY_OWNER", "prisandikevin12")
TOKEN = os.environ["GITHUB_TOKEN"]

QUERY = """
query($user: String!) {
  user(login: $user) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            date
          }
        }
      }
    }
  }
}
"""

req = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": QUERY, "variables": {"user": USERNAME}}).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
        "User-Agent": "temple-contrib-bot",
    },
)

with urllib.request.urlopen(req) as res:
    data = json.loads(res.read().decode("utf-8"))

cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
total = cal["totalContributions"]
weeks = cal["weeks"][-52:]

def glyph_and_class(count: int):
    if count == 0:
        return "·", "l0"
    if count <= 2:
        return "░", "l1"
    if count <= 5:
        return "▒", "l2"
    if count <= 9:
        return "▓", "l3"
    return "█", "l4"

cells = []
start_x = 76
start_y = 84
step_x = 13.6
step_y = 16

for col, week in enumerate(weeks):
    x = start_x + col * step_x
    for row, day in enumerate(week["contributionDays"]):
        y = start_y + row * step_y
        ch, cls = glyph_and_class(day["contributionCount"])
        cells.append(f'    <text class="cell {cls}" x="{x:.1f}" y="{y}">{ch}</text>')

cells_svg = "\n".join(cells)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 225" width="820" height="225">
  <defs>
    <style>
      .bg {{ fill: #0d1117; stroke: #8b1e1e; stroke-width: 1.5; }}
      .corner {{ fill: #d4af37; font-family: 'Courier New', Consolas, monospace; font-size: 14px; }}
      .mono {{ font-family: 'Courier New', Consolas, monospace; font-size: 13px; white-space: pre; }}
      .gold {{ fill: #d4af37; font-weight: bold; }}
      .crimson {{ fill: #e03131; }}
      .muted {{ fill: #6e7681; font-size: 11px; }}
      .cell {{ font-family: 'Courier New', Consolas, monospace; font-size: 13px; text-anchor: middle; }}

      .l0 {{ fill: #30363d; }}
      .l1 {{ fill: #6b1a1a; }}
      .l2 {{ fill: #c92a2a; }}
      .l3 {{ fill: #ff4d4d; }}
      .l4 {{ fill: #d4af37; }}
    </style>
  </defs>

  <!-- Frame -->
  <rect class="bg" x="4" y="4" width="812" height="217" rx="8" />
  <text class="corner" x="14" y="24">╔</text>
  <text class="corner" x="794" y="24">╗</text>
  <text class="corner" x="14" y="212">╚</text>
  <text class="corner" x="794" y="212">╝</text>

  <!-- Header -->
  <g class="mono">
    <text class="gold" x="38" y="40">❖ OFFERINGS // CONTRIBUTION HEATMAP</text>
    <text class="muted" x="782" y="40" text-anchor="end">{total} commits in the last year</text>
    <text class="crimson" x="38" y="56">══════════════════════════════════════════════════════════════════════════════════════════</text>

    <!-- Day Labels -->
    <text class="muted" x="38" y="100">Mon</text>
    <text class="muted" x="38" y="132">Wed</text>
    <text class="muted" x="38" y="164">Fri</text>
  </g>

  <!-- ASCII Heatmap Grid -->
  <g>
{cells_svg}
  </g>

  <!-- Legend -->
  <g class="mono">
    <text class="muted" x="628" y="202">Less</text>
    <text class="cell l0" x="670" y="202">·</text>
    <text class="cell l1" x="686" y="202">░</text>
    <text class="cell l2" x="702" y="202">▒</text>
    <text class="cell l3" x="718" y="202">▓</text>
    <text class="cell l4" x="734" y="202">█</text>
    <text class="muted" x="752" y="202">More</text>
  </g>
</svg>
'''

Path("contrib.svg").write_text(svg, encoding="utf-8")
