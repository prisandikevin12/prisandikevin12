import random
import re
import textwrap
import unicodedata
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

def pad(text: str, width: int) -> str:
    # Hitung lebar asli (karakter Mandarin = 2 kolom)
    visual_len = sum(2 if unicodedata.east_asian_width(c) in ("W", "F") else 1 for c in text)
    return text + " " * max(0, width - visual_len)

wib = timezone(timedelta(hours=7))
today = datetime.now(wib).strftime("%Y-%m-%d")
rank, wisdom, omen = random.choice(FORTUNES)

wrapped = textwrap.wrap(wisdom, width=48)
header = f"[ CIAMSI // DAILY CODING FORTUNE — {today} WIB ]"

lines = [
    "      ______________________________________________________________",
    "    / \\                                                             \\",
    f"   |   |  {pad(header, 59)}|",
    "    \\_ |                                                             |",
    f"       |  Lot    : {pad(rank, 50)}|",
    f"       |  Wisdom : {pad(wrapped[0], 50)}|",
]

for extra in wrapped[1:]:
    lines.append(f"       |           {pad(extra, 50)}|")

lines += [
    f"       |  Omen   : {pad(omen, 50)}|",
    "       |   __________________________________________________________|___",
    "       |  /                                                             /",
    "       \\_/_____________________________________________________________/",
]

scroll = "```text\n" + "\n".join(lines) + "\n```"

readme_path = Path("README.md")
content = readme_path.read_text(encoding="utf-8")

updated = re.sub(
    r"<!-- CIAMSI_START -->.*?<!-- CIAMSI_END -->",
    f"<!-- CIAMSI_START -->\n{scroll}\n<!-- CIAMSI_END -->",
    content,
    flags=re.DOTALL,
)

readme_path.write_text(updated, encoding="utf-8")
