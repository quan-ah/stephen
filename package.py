"""Build dist/stephen.zip, the plugin as Claude on the web takes it through "Upload plugin".
The ZIP is committed, so run this after any change to the skill or the manifest.
Usage: python3 package.py
The upload wants one top-level folder with .claude-plugin/plugin.json and skills/ in it; a ZIP of the skill folder alone is refused.
The ZIP carries a 200-character description, the limit the web set for an uploaded skill;
the full description stays in skills/writing/SKILL.md for agents that allow 1,024."""
import re, zipfile
from pathlib import Path

SHORT = ("Use before writing, rewriting, shortening or reviewing any document or message. "
         "Sets the structure by a named method, sets the depth and tone, and lints the draft for AI tells.")
assert len(SHORT) <= 200, len(SHORT)
root = Path(__file__).parent
out = root / "dist" / "stephen.zip"
out.parent.mkdir(exist_ok=True)
files = [root / ".claude-plugin" / "plugin.json", root / "LICENSE"] + sorted((root / "skills").rglob("*"))
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in files:
        if f.is_dir() or "__pycache__" in f.parts or f.name == ".DS_Store":
            continue
        data = f.read_bytes()
        if f.name == "SKILL.md":
            text, n = re.subn(r"(?m)^description: .*$", "description: " + SHORT, data.decode(), count=1)
            assert n == 1, "SKILL.md has no description line"
            data = text.encode()
        # a fixed date keeps the ZIP byte-identical when nothing changed
        z.writestr(zipfile.ZipInfo(str(Path("stephen") / f.relative_to(root)), (2026, 1, 1, 0, 0, 0)), data, zipfile.ZIP_DEFLATED)
names = zipfile.ZipFile(out).namelist()
assert "stephen/.claude-plugin/plugin.json" in names and "stephen/skills/writing/SKILL.md" in names, names
assert not any(n.startswith("stephen/bin/") for n in names), "a top-level bin/ stops the web from installing the plugin"
print(out, len(names), "files,", len(SHORT), "character description")
