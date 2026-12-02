"""Run once immediately before publishing docs/index.html. Uses only Python stdlib."""
from datetime import datetime, timezone
from pathlib import Path
import re
from zoneinfo import ZoneInfo

page = Path(__file__).resolve().parents[1] / "docs" / "index.html"
instant = datetime.now(timezone.utc).replace(microsecond=0)
berlin = instant.astimezone(ZoneInfo("Europe/Berlin"))
zone = {"CET": "MEZ", "CEST": "MESZ"}[berlin.tzname()]
version = f"{berlin:%Y.%m.%d-%H%M%S} {zone}"
timestamp = instant.isoformat().replace("+00:00", "Z")
pattern = r'<time id="release-version" datetime="[^"]*">[^<]*</time>'
replacement = f'<time id="release-version" datetime="{timestamp}">{version}</time>'
updated, count = re.subn(pattern, replacement, page.read_text(encoding="utf-8"))
if count != 1:
    raise SystemExit("Expected exactly one release-version field.")
page.write_text(updated, encoding="utf-8")
print(version)
