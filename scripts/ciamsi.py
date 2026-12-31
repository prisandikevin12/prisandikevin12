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

def render(hanzi, rank, wisdom, omen, date):
    lines = textwrap.wrap(wisdom, width=43)
    height = 276 + 34 * max(0, len(lines) - 2)
    seal = "".join(
        f'<text x="127" y="{155 + (i - (len(hanzi)-1)/2)*57}" text-anchor="middle" font-size="53" font-weight="bold">{html.escape(ch)}</text>'
        for i, ch in enumerate(hanzi)
    )
    quote = "".join(
        f'<text x="250" y="{137 + 34*i + (17 if len(lines)==1 else 0)}" font-size="29">{html.escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" viewBox="0 0 1000 {height}">
<style>
text {{font-family:Georgia,serif;fill:#fff0cb}}
.meta {{font:18px 'Courier New',monospace;fill:#94dfcf}}
@media(prefers-reduced-motion:no-preference) {{.halo {{animation:glow 4s ease-in-out infinite alternate}}}}
@keyframes glow {{to {{opacity:.45}}}}
</style>
<defs>
<radialGradient id="ink" cx="13%" cy="50%" r="75%"><stop stop-color="#45212a"/><stop offset=".48" stop-color="#181621"/><stop offset="1" stop-color="#0c111c"/></radialGradient>
<linearGradient id="seal" x2=".9" y2="1"><stop stop-color="#dc5034"/><stop offset="1" stop-color="#811f24"/></linearGradient>
</defs>
<rect width="1000" height="{height}" rx="18" fill="url(#ink)"/>
<g stroke="#efa868" fill="none" class="halo">
<circle cx="127" cy="135" r="99" stroke-dasharray="1 7" stroke-width="2"/>
<circle cx="127" cy="135" r="91" opacity=".46"/>
<path d="M28 135h198M127 27v216"/>
</g>
<rect x="76" y="62" width="102" height="146" rx="13" fill="url(#seal)" stroke="#ffc47a" stroke-width="2"/>
<rect x="82" y="68" width="90" height="134" rx="8" stroke="#ffd291" fill="none"/>
{seal}
<text x="250" y="59" font-size="38" font-weight="bold">Ciamsi</text>
<text x="398" y="57" class="meta" letter-spacing="2">DAILY CODING FORTUNE</text>
<text x="955" y="57" text-anchor="end" class="meta">{date} WIB</text>
<path d="M250 84H789" stroke="#705342"/>
<text x="955" y="91" text-anchor="end" style="font:bold 18px 'Courier New',monospace;fill:#ffa480">  {html.escape(rank)}</text>
{quote}
<g transform="translate(250 {height-45})">
<path fill="#ff926e" d="M0 -7l8 -8 8 8 -8 8Z"/>
<text x="29" class="meta" letter-spacing="2">OMEN</text>
<text x="110" font-size="23" style="fill:#b2e7da">{html.escape(omen)}</text>
</g>
</svg>
'''


svg = render(hanzi, rank, wisdom, omen, today)
Path("ciamsi.svg").write_text(svg, encoding="utf-8")
