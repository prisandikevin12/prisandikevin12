import random
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

FORTUNES = [
    ("大吉 · GREAT LUCK", "Your next push will pass without a single merge conflict.", "git push --force-with-lease"),
    ("大吉 · GREAT LUCK", "A bug you feared will dissolve on the very first breakpoint.", "Clear cache & take a sip of coffee"),
    ("中吉 · MEDIUM LUCK", "Clean abstractions await. Refactor what feels heavy today.", "Split that 400-line file"),
    ("中吉 · MEDIUM LUCK", "Steady commits build stronger temples than midnight sprints.", "Write one solid unit test"),
    ("小吉 · SMALL LUCK", "The answer hides in the documentation you almost skipped.", "Read the changelog"),
    ("小吉 · SMALL LUCK", "A small typo guards the gate. Check your semicolons and types.", "Run the linter before committing"),
    ("吉 · BLESSING", "An old side project will spark a fresh idea today.", "Revisit an archived repo"),
    ("末吉 · FUTURE LUCK", "Patience in debugging brings clarity before sunset.", "Step away from the screen for 5 mins"),
    ("凶 · CAUTION", "Beware of quick fixes in production. Backup before you touch it.", "Double-check your .env file"),
]

wib = timezone(timedelta(hours=7))
today = datetime.now(wib).strftime("%Y-%m-%d")
rank, wisdom, omen = random.choice(FORTUNES)

scroll = f"""```text
      ______________________________________________________________
    / \\                                                             \\
   |   |  [ CIAMSI // DAILY CODING FORTUNE — {today} WIB ]         |
    \\_ |                                                             |
       |  Lot    : {rank:<49} |
       |  Wisdom : {wisdom[:49]:<49} |"""

if len(wisdom) > 49:
    scroll += f"\n       |           {wisdom[49:]:<49} |"

scroll += f"""
       |  Omen   : {omen:<49} |
       |   __________________________________________________________|___
       |  /                                                             /
       \\_/_____________________________________________________________/
```"""

readme_path = Path("README.md")
content = readme_path.read_text(encoding="utf-8")

updated = re.sub(
    r"<!-- CIAMSI_START -->.*?<!-- CIAMSI_END -->",
    f"<!-- CIAMSI_START -->\n{scroll}\n<!-- CIAMSI_END -->",
    content,
    flags=re.DOTALL,
)

readme_path.write_text(updated, encoding="utf-8")