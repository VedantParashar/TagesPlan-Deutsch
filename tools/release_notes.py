#!/usr/bin/env python3
"""Print the CHANGELOG.md section for one version (used by the release workflow)."""
import pathlib, re, sys
version = sys.argv[1]
text = (pathlib.Path(__file__).resolve().parent.parent / "CHANGELOG.md").read_text(encoding="utf-8")
m = re.search(rf"^## \[{re.escape(version)}\][^\n]*\n(.*?)(?=^## \[|\Z)", text, re.S | re.M)
print(m.group(1).strip() if m else f"Release v{version}. See CHANGELOG.md.")
