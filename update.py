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


TEKKEN = ("ports", "tekken-tag-native")
STATUS = {
    "VitaDisplayCalibration": "Ongoing",
    "FlashVita": "Discontinued",
    "LiveAreaDesigner": "Ongoing",
    "NeoVitaDB-Downloader": "Ongoing",
    "NeoVitaDB-Catalog": "Ongoing",
    "NeoVitaDB-Catalog-Test": "Ongoing",
    "battleship-vita": "Completed",
    "strikersVita": "Completed",
    TEKKEN[1]: "Ongoing",
}
CATALOGS = {"NeoVitaDB-Catalog": "Production", "NeoVitaDB-Catalog-Test": "Test"}
GUIDES = {
    "battleship-vita": "battleship.md",
    "strikersVita": "strikers.md",
    TEKKEN[1]: "tekken-tag-native.md",
}


def installation(key, repo, item, assets):
    guide = GUIDES.get(key)
    install = f"[Guide](docs/{guide})" if guide else f"[Notes]({item['html_url']})"
    raw = f"https://raw.githubusercontent.com/{OWNER}/{repo}/{quote(item['tag_name'], safe='')}"
    tools = []
    if key == "battleship-vita":
        tools.append(f"[Extractor]({raw}/scripts/extract-vita-data.sh)")
    if key == "strikersVita":
        tools.append(f"[PSARC]({raw}/smstrikers-port/tools/prepare_strikers_vita.py)")
    for asset in assets:
        name = asset["name"]
        if name == "strikers.ini" or (repo == HUB and name.lower().endswith(PACKAGES)
                                      and not name.lower().endswith(".vpk")):
            tools.append(f"[{quote(name)}]({asset['browser_download_url']})")
    return install, " · ".join(tools) or "—"


def render(projects, fetch=releases):
    rows = {group: [] for group in GROUPS}
    sources = [(group, repo, repo, name, desc, suffix, fetch(repo))
               for group, repo, name, desc, suffix in projects]
    hosted = {}
    for item, assets in fetch(HUB):
        match = re.fullmatch(r"(plugins|tools|ports)/([a-z0-9-]+)/([\w.+-]+)", item["tag_name"])
        if match:
            group, slug, version = match.groups()
            hosted.setdefault((group, slug), []).append((dict(item, version=version), assets))
    hosted.setdefault(TEKKEN, [])
    for (group, slug), items in hosted.items():
        name = "Tekken Tag Native" if (group, slug) == TEKKEN else slug
        sources.append((group, HUB, slug, name, "Hosted here", ".vpk" if group == "ports" else PACKAGES, items))

    for group, repo, key, name, desc, suffix, items in sources:
        status = STATUS.get(key, "—")
        if key == "LiveAreaDesigner":
            name += f" · [Web editor](https://{OWNER}.github.io/{key}/)"
        channels = {}
        for item, assets in items:
            packages = [a for a in assets if a["name"].lower().endswith(suffix)]
            if not packages:
                continue
            preview = item["prerelease"]
            if preview not in channels or item["published_at"] > channels[preview][0]["published_at"]:
                channels[preview] = item, packages, assets
        if not channels and (group, key) == TEKKEN:
            rows[group].append(f"| {name} | Closed | {status} | Awaiting first release | [Guide](docs/{GUIDES[key]}) | — | — |")
        for preview, (item, packages, assets) in sorted(channels.items()):
            if preview and False in channels and item["published_at"] <= channels[False][0]["published_at"]:
                continue
            source = "Closed" if repo == HUB else f"[Open](https://github.com/{OWNER}/{repo})"
            install, tools = installation(key, repo, item, assets) if group == "ports" else (f"[Notes]({item['html_url']})", "—")
            channel = "Pre-release" if preview else "Stable"
            version = item.get("version", item["tag_name"])
            notes = f"[{version}]({item['html_url']})"
            links = " · ".join(f"[{quote(a['name'], safe='.-_')}]({a['browser_download_url']})"
                               for a in sorted(packages, key=lambda a: a["name"]))
            extra = tools if group == "ports" else desc
            rows[group].append(f"| {name} | {source} | {status} | {notes} {channel} | {install} | {extra} | {links} |")

    lines = ["# PS Vita releases", "",
             "Plugins, tools and game ports by [robin994](https://github.com/robin994).", "",
             "**Open** links to public source code. **Closed** means the Vita source is private. "
             "These labels describe availability, not licensing.", "",
             "Read the installation guide before downloading. Port tools require the matching project files. "
             "Pre-releases are experimental.", ""]
    for group, title in GROUPS.items():
        if rows[group]:
            extra = "Setup tools" if group == "ports" else "Description"
            download = "VPK" if group == "ports" else "Download"
            lines.extend([f"## {title}", "", f"| Project | Source code | Status | Release | Install | {extra} | {download} |",
                          "| --- | --- | --- | --- | --- | --- | --- |", *rows[group], ""])
    lines.extend(["## NeoVitaDB catalogs", "",
                  "Use Production to browse published entries. Test previews changes before publication.", "",
                  "| Project | Source code | Status | GitHub Pages |",
                  "| --- | --- | --- | --- |"])
    for repo, environment in CATALOGS.items():
        lines.append(f"| NeoVitaDB Catalog ({environment}) | [Open](https://github.com/{OWNER}/{repo}) "
                     f"| {STATUS[repo]} | [Open {environment.lower()} catalog](https://{OWNER}.github.io/{repo}/) |")
    lines.extend(["", "## Release archive", "",
                  "Public projects keep their release history in the linked repositories. "
                  "Binary-only packages appear in [this archive](https://github.com/robin994/PSVita-Releases/releases).", "",
                  "The index refreshes daily. See the [maintainer guide](PUBLISHING.md).", ""])
    return "\n".join(lines)


if __name__ == "__main__":
    Path("README.md").write_text(render(json.loads(Path("projects.json").read_text())))
