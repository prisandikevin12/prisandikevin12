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


def render(total, levels):
    colors = ["#293442", "#377b75", "#80dbc1", "#ff8060", "#ffda83"]
    cells = []
    for col, week in enumerate(levels):
        for row, level in enumerate(week):
            cells.append(f'<rect x="{91+17*col}" y="{106+19*row}" fill="{colors[level]}" width="13" height="15" rx="4"/>')
    legend = "".join(
        f'<rect x="{745+i*20}" y="264" width="14" height="15" rx="4" fill="{color}"/>'
        for i, color in enumerate(colors)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 310" width="1000" height="310">
<style>text{{font:17px monospace;fill:#a7cfc7}}.title{{font:bold 42px Georgia,serif;fill:#ffe6ad}}</style>
<defs><linearGradient id="night" x2="1" y2="1"><stop stop-color="#102933"/><stop offset=".68" stop-color="#0c111c"/></linearGradient></defs>
<rect width="1000" height="310" rx="18" fill="url(#night)"/>
<g transform="translate(56 47)">
<path stroke="#ffc469" stroke-width="3" d="M0 -32v62m-10 -20h20m-20 44h20"/>
<rect x="-17" y="-21" width="34" height="42" rx="15" fill="#ec6040"/>
<ellipse rx="8" ry="21" fill="#ffba62"/></g>
<text x="92" y="62" class="title">Offerings</text>
<text x="961" y="57" text-anchor="end" style="font:24px Georgia,serif;fill:#ffdfa2">{total:,} contributions in the past year</text>
<path d="M39 85H961" stroke="#416260"/>
<text x="38" y="143">Mon</text><text x="38" y="181">Wed</text><text x="38" y="219">Fri</text>
<g transform="translate(0 5)">{"".join(cells)}</g>
<text x="39" y="278">II  /  {len(levels)} WEEKS</text>
<text x="681" y="278">Less</text>{legend}<text x="854" y="278">More</text>
</svg>
"""


levels = [[sum(day["contributionCount"] >= limit for limit in (1, 3, 6, 10))
           for day in week["contributionDays"]] for week in weeks]
svg = render(total, levels)
Path("contrib.svg").write_text(svg, encoding="utf-8")
