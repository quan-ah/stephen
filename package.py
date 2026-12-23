"""Build dist/stephen.zip, the plugin as Claude on the web takes it through "Upload plugin".
The ZIP is committed, so run this after any change to the skill or the manifest.
Usage: python3 package.py
The upload wants one top-level folder with .claude-plugin/plugin.json and skills/ in it; a ZIP of the skill folder alone is refused.
The ZIP carries SKILL.md's full description, which must stay within 1,024 characters, the Agent Skills limit."""
import re, zipfile
from pathlib import Path

root = Path(__file__).parent
desc = re.search(r"(?m)^description: (.*)$", (root / "skills" / "writing" / "SKILL.md").read_text()).group(1)
assert len(desc) <= 1024, len(desc)
out = root / "dist" / "stephen.zip"
out.parent.mkdir(exist_ok=True)
files = [root / ".claude-plugin" / "plugin.json", root / "LICENSE"] + sorted((root / "skills").rglob("*"))
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in files:
        if f.is_dir() or "__pycache__" in f.parts or f.name == ".DS_Store":
            continue
        # a fixed date keeps the ZIP byte-identical when nothing changed
        z.writestr(zipfile.ZipInfo(str(Path("stephen") / f.relative_to(root)), (2026, 1, 1, 0, 0, 0)), f.read_bytes(), zipfile.ZIP_DEFLATED)
names = zipfile.ZipFile(out).namelist()
assert "stephen/.claude-plugin/plugin.json" in names and "stephen/skills/writing/SKILL.md" in names, names
assert not any(n.startswith("stephen/bin/") for n in names), "a top-level bin/ stops the web from installing the plugin"
print(out, len(names), "files,", len(desc), "character description")
