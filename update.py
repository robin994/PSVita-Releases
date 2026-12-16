"""Generate the download index from published GitHub releases."""
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import quote

OWNER = "robin994"
HUB = "PSVita-Releases"
GROUPS = {"plugins": "Plugins", "tools": "Tools & apps", "ports": "Game ports"}
PACKAGES = (".vpk", ".zip", ".skprx", ".suprx", ".7z", ".exe", ".dmg", ".tar.gz")


def api(repo, path=""):
    return json.loads(subprocess.check_output(
        ["gh", "api", f"repos/{OWNER}/{repo}{path}"]
    ))


def releases(repo):
    if repo != HUB and api(repo)["visibility"] != "public":
        raise ValueError(f"{repo} is no longer public")
    page = 1
    while True:
        batch = api(repo, f"/releases?per_page=100&page={page}")
        for item in batch:
            if item["draft"] or not item["published_at"]:
                continue
            assets = [a for a in item["assets"] if a["state"] == "uploaded" and a["size"]]
            if assets:
                yield item, assets
        if len(batch) < 100:
            return
        page += 1


def render(projects, fetch=releases):
    rows = {group: [] for group in GROUPS}
    sources = [(group, repo, name, desc, suffix, fetch(repo))
               for group, repo, name, desc, suffix in projects]
    hosted = {}
    for item, assets in fetch(HUB):
        match = re.fullmatch(r"(plugins|tools|ports)/([a-z0-9-]+)/([\w.+-]+)", item["tag_name"])
        if match:
            group, slug, version = match.groups()
            hosted.setdefault((group, slug), []).append((dict(item, version=version), assets))
    for (group, slug), items in hosted.items():
        sources.append((group, HUB, slug, "Hosted here", PACKAGES, items))

    for group, repo, name, desc, suffix, items in sources:
        channels = {}
        for item, assets in items:
            packages = [a for a in assets if a["name"].lower().endswith(suffix)]
            if not packages:
                continue
            preview = item["prerelease"]
            if preview not in channels or item["published_at"] > channels[preview][0]["published_at"]:
                channels[preview] = item, packages
        for preview, (item, packages) in sorted(channels.items()):
            if preview and False in channels and item["published_at"] <= channels[False][0]["published_at"]:
                continue
            project = name if repo == HUB else f"[{name}](https://github.com/{OWNER}/{repo})"
            channel = "Pre-release" if preview else "Stable"
            version = item.get("version", item["tag_name"])
            notes = f"[{version}]({item['html_url']})"
            links = " · ".join(f"[{quote(a['name'], safe='.-_')}]({a['browser_download_url']})"
                               for a in sorted(packages, key=lambda a: a["name"]))
            rows[group].append(f"| {project} | {desc} | {channel} | {notes} | {links} |")

    lines = ["# PS Vita releases", "",
             "Plugins, tools and game ports by [robin994](https://github.com/robin994).", "",
             "Select a **version** for installation instructions, required game data and extra files. "
             "Use **Download** for the main package. Pre-releases are experimental.", ""]
    for group, title in GROUPS.items():
        if rows[group]:
            lines.extend([f"## {title}", "", "| Project | Description | Channel | Version | Download |",
                          "| --- | --- | --- | --- | --- |", *rows[group], ""])
    lines.extend(["## Release archive", "",
                  "Public projects keep their release history in the linked repositories. "
                  "Binary-only packages appear in [this archive](https://github.com/robin994/PSVita-Releases/releases).", "",
                  "The index refreshes daily. See the [maintainer guide](PUBLISHING.md).", ""])
    return "\n".join(lines)


if __name__ == "__main__":
    Path("README.md").write_text(render(json.loads(Path("projects.json").read_text())))
