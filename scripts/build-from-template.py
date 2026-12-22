#!/usr/bin/env python3
"""Rebuild the plugins from a checkout of the Universal App Template.

Usage (from the root of this repo):
    python3 scripts/build-from-template.py ../UniversalAppTemplate

It reads groups.json, copies each folder listed under template_plugins (a whole
plugin kept in the template, such as fleet-plugin/: everything but its tests),
copies each listed skill folder from
<template>/.claude/skills/<name>/ into plugins/<plugin>/skills/<name>/
exactly as it is (file modes kept), and rewrites every plugin.json and
.claude-plugin/marketplace.json. Skills are never edited by this script.
A plugin's version goes up by one patch number only when its skills
changed, so `claude plugin update` and claude.ai pick up real changes.
Run it again whenever the template's skills change, then commit.
"""
import hashlib
import json
import re
import subprocess
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def tree_hash(folder: Path) -> str:
    """One fingerprint for every file name, mode and byte under a folder."""
    h = hashlib.sha256()
    if folder.is_dir():
        for f in sorted(folder.rglob("*")):
            if f.is_file():
                h.update(str(f.relative_to(folder)).encode())
                h.update(oct(f.stat().st_mode & 0o777).encode())
                h.update(f.read_bytes())
    return h.hexdigest()


def next_version(old_manifest: Path, changed: bool) -> str:
    """1.0.0 for a new plugin; bump the patch number when its skills change."""
    if not old_manifest.is_file():
        return "1.0.0"
    old = json.loads(old_manifest.read_text()).get("version", "1.0.0")
    if not changed:
        return old
    major, minor, patch = (int(x) for x in old.split("."))
    return f"{major}.{minor}.{patch + 1}"


def content_hash(folder: Path) -> str:
    """tree_hash of a plugin, not counting the version in its manifest."""
    h = hashlib.sha256()
    for f in sorted(folder.rglob("*")) if folder.is_dir() else []:
        if not f.is_file() or "__pycache__" in f.parts:
            continue
        data = f.read_bytes()
        if f.name == "plugin.json" and f.parent.name == ".claude-plugin":
            manifest = json.loads(data)
            manifest.pop("version", None)
            data = json.dumps(manifest, sort_keys=True).encode()
        h.update(str(f.relative_to(folder)).encode())
        h.update(oct(f.stat().st_mode & 0o111).encode())
        h.update(data)
    return h.hexdigest()


def copy_template_plugin(source: Path, pdir: Path, license_text: str) -> dict:
    """Copy a whole plugin from the template. Its published version goes up by one
    patch number only when its content changed. Returns the manifest."""
    old_version = None
    old_manifest = pdir / ".claude-plugin" / "plugin.json"
    if old_manifest.is_file():
        old_version = json.loads(old_manifest.read_text()).get("version")
    before = content_hash(pdir)
    if pdir.exists():
        shutil.rmtree(pdir)
    shutil.copytree(source, pdir, symlinks=False,
                    ignore=shutil.ignore_patterns("tests", "__pycache__", ".DS_Store"))
    (pdir / "LICENSE").write_text(license_text)
    manifest_path = pdir / ".claude-plugin" / "plugin.json"
    manifest = json.loads(manifest_path.read_text())
    if old_version is None:
        manifest["version"] = manifest.get("version", "1.0.0")
    elif content_hash(pdir) == before:
        manifest["version"] = old_version
    else:
        major, minor, patch = (int(x) for x in old_version.split("."))
        manifest["version"] = f"{major}.{minor}.{patch + 1}"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


def summary(skill_md: Path) -> str:
    """The first sentence of a skill's description, for the plugin README."""
    lines = skill_md.read_text(encoding="utf-8").splitlines()
    text = ""
    for i, line in enumerate(lines[1:], 1):
        if line.strip() == "---":
            break
        if line.startswith("description:"):
            text = line[len("description:"):].strip()
            for more in lines[i + 1:]:
                if more.startswith((" ", "\t")):
                    text += " " + more.strip()
                else:
                    break
            break
    text = text.strip("\"'>| ").replace('\\"', '"')
    first = re.split(r"(?<=[.!?])\s|\s\u2014\s", text, maxsplit=1)[0]
    if len(first) > 220:
        first = first[:217].rsplit(" ", 1)[0] + "..."
    return first


def template_tools(skill_dir: Path, template: Path) -> list:
    """Scripts in the template's tools/ folder that a skill points at."""
    found = set()
    for f in skill_dir.rglob("*"):
        if f.is_file() and f.suffix in {".md", ".sh", ".py", ".txt"}:
            for ref in re.findall(r"(?:\./)?(tools/[A-Za-z0-9_./-]+)",
                                  f.read_text(encoding="utf-8", errors="ignore")):
                ref = ref.rstrip(".")
                if not (skill_dir / ref).exists() and (template / ref).exists():
                    found.add(ref)
    return sorted(found)


def plugin_readme(plugin: dict, market: str, skills_dir: Path,
                  template: Path) -> str:
    out = [f"# {plugin['displayName']}", "", plugin["description"], "",
           f"Part of the `{market}` marketplace. From a terminal:", "",
           "```",
           f"claude plugin install {plugin['name']}@{market}",
           "```", "",
           f"Each skill below can be called as `/{plugin['name']}:<skill>`, "
           "and Claude also reaches for it on its own when the work fits.", "",
           "## Skills", ""]
    uses_tools = []
    for name in plugin["skills"]:
        md = skills_dir / name / "SKILL.md"
        if md.is_file():
            out.append(f"- `{name}`: {summary(md)}")
            if template_tools(skills_dir / name, template):
                uses_tools.append(f"`{name}`")
    out += ["", "## Where these came from", "",
            "Every skill here is copied as written from `.claude/skills/` in "
            "[UniversalAppTemplate](https://github.com/bhwilkoff/"
            "UniversalAppTemplate)."]
    if uses_tools:
        out += ["", "A few of them point at scripts in that template's "
                "`tools/` folder, so those steps only run in a project built "
                "from the template: " + ", ".join(uses_tools) + ". The rest "
                "of each skill, the reasoning and the patterns, works "
                "anywhere."]
    return "\n".join(out) + "\n"


def plugin_tests_pass(folder: Path) -> bool:
    """A template plugin ships hooks to every machine, so its own tests have to pass.
    No tests found counts as a failure."""
    r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=folder,
                       capture_output=True, text=True)
    ran = re.search(r"^Ran (\d+) tests?", r.stderr, re.M)
    if r.returncode == 0 and ran and int(ran[1]):
        return True
    print(r.stderr[-4000:])
    return False


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    template = Path(sys.argv[1]).expanduser().resolve()
    source = template / ".claude" / "skills"
    if not source.is_dir():
        print(f"No .claude/skills folder in {template}")
        return 1

    groups = json.loads((ROOT / "groups.json").read_text())
    for plugin in groups.get("template_plugins", []):     # before anything is written
        src = template / plugin["folder"]
        if (src / ".claude-plugin" / "plugin.json").is_file() and not plugin_tests_pass(src):
            print(f"The tests of {plugin['folder']} fail, so nothing from this template commit is published.")
            return 1
    defaults = groups["plugin_defaults"]
    entries = []
    missing = []

    for plugin in groups["plugins"]:
        pdir = ROOT / "plugins" / plugin["name"]
        skills_dir = pdir / "skills"
        before = tree_hash(skills_dir)
        if skills_dir.exists():
            shutil.rmtree(skills_dir)
        skills_dir.mkdir(parents=True)
        for name in plugin["skills"]:
            src = source / name
            if not (src / "SKILL.md").is_file():
                missing.append(f"{plugin['name']}/{name}")
                continue
            shutil.copytree(src, skills_dir / name, symlinks=False)
        manifest_path = pdir / ".claude-plugin" / "plugin.json"
        version = next_version(manifest_path, tree_hash(skills_dir) != before)

        manifest = {
            "name": plugin["name"],
            "version": version,
            "displayName": plugin["displayName"],
            "description": plugin["description"],
            "author": defaults["author"],
            "homepage": defaults["homepage"],
            "repository": defaults["repository"],
            "license": defaults["license"],
            "keywords": plugin["keywords"],
        }
        (pdir / ".claude-plugin").mkdir(parents=True, exist_ok=True)
        manifest_path.write_text(
            json.dumps(manifest, indent=2) + "\n")
        (pdir / "LICENSE").write_text((ROOT / "LICENSE").read_text())
        (pdir / "README.md").write_text(plugin_readme(
            plugin, groups["marketplace"]["name"], skills_dir, template))

        entries.append({
            "name": plugin["name"],
            "source": f"./plugins/{plugin['name']}",
            "description": plugin["description"],
            "category": defaults["category"],
            "keywords": plugin["keywords"],
        })

    for plugin in groups.get("template_plugins", []):
        src = template / plugin["folder"]
        pdir = ROOT / "plugins" / plugin["name"]
        if (src / ".claude-plugin" / "plugin.json").is_file():
            manifest = copy_template_plugin(src, pdir, (ROOT / "LICENSE").read_text())
        elif (pdir / ".claude-plugin" / "plugin.json").is_file():
            missing.append(plugin["folder"])          # published once, now gone
            manifest = json.loads((pdir / ".claude-plugin" / "plugin.json").read_text())
        else:
            print(f"{plugin['folder']} is not in the template yet; {plugin['name']} is skipped.")
            continue
        entries.append({
            "name": plugin["name"],
            "source": f"./plugins/{plugin['name']}",
            "description": manifest["description"],
            "category": defaults["category"],
        })

    market = groups["marketplace"]
    marketplace = {
        "name": market["name"],
        "owner": market["owner"],
        "description": market["description"],
        "plugins": entries,
    }
    (ROOT / ".claude-plugin").mkdir(exist_ok=True)
    (ROOT / ".claude-plugin" / "marketplace.json").write_text(
        json.dumps(marketplace, indent=2) + "\n")

    total = sum(len(p["skills"]) for p in groups["plugins"])
    lost = [m for m in missing if "/" in m]
    print(f"Copied {total - len(lost)} of {total} skills into "
          f"{len(groups['plugins'])} plugins.")
    placed = {n for p in groups["plugins"] for n in p["skills"]}
    placed |= {n for v in groups.get("not_packaged", {}).values()
               for n in v["skills"]}
    new = sorted(d.name for d in source.iterdir()
                 if (d / "SKILL.md").is_file() and d.name not in placed)
    if new:
        print("In the template but not in groups.json yet:", ", ".join(new))
    if missing:
        print("Missing from the template:", ", ".join(missing))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
