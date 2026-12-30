import unittest
from unittest.mock import patch

from update import HUB, render, releases


def release(tag, date, preview=False, filename="app.vpk"):
    return (dict(tag_name=tag, published_at=date, prerelease=preview, html_url="notes"),
            [dict(name=filename, browser_download_url="download")])


class IndexTests(unittest.TestCase):
    def test_channels(self):
        items = [release("old", "1", True), release("stable", "2"),
                 release("beta", "3", True), release("empty", "4", filename="notes.txt")]
        page = render([("tools", "app", "App", "Test", ".vpk")],
                      lambda repo: [] if repo == HUB else items)
        self.assertIn("[stable]", page)
        self.assertIn("[beta]", page)
        self.assertNotIn("[old]", page)
        self.assertNotIn("[empty]", page)

    def test_hosted(self):
        page = render([], lambda repo: [release("ports/demo/v1", "1", True),
                                        release("ports/demo/v2", "2"),
                                        release("other/v3", "3")])
        self.assertIn("| demo |", page)
        self.assertIn("[v2]", page)
        self.assertNotIn("[v1]", page)
        self.assertNotIn("other", page)

    @patch("update.api", return_value={"visibility": "private"})
    def test_private_source(self, api):
        with self.assertRaises(ValueError):
            list(releases("app"))

    @patch("update.api", return_value=[dict(draft=True), dict(draft=False, published_at="1",
           assets=[dict(state="uploaded", size=0), dict(state="new", size=4)])])
    def test_no_download(self, api):
        self.assertEqual([assets for _, assets in releases(HUB)], [[]])

    def test_tekken_first_release(self):
        tag = "ports/tekken-tag-native/v0.1"
        item, assets = release(tag, "1", filename="converter.zip")
        page = render([], lambda repo: [(item, assets)])
        self.assertIn("Tekken Tag Native | Closed | 🟡 Ongoing | Awaiting first release", page)
        assets.append(dict(name="game.vpk", browser_download_url="package"))
        page = render([], lambda repo: [(item, assets)])
        self.assertEqual(page.count("Tekken Tag Native | Closed"), 1)
        self.assertNotIn("Tekken Tag Native | Closed | 🟡 Ongoing | Awaiting first release", page)
        self.assertIn("[converter.zip](download) | [game.vpk](package)", page)
        self.assertIn("[Guide](docs/tekken-tag-native.md)", page)

    def test_nolf_entries(self):
        page = render([("ports", "nolf-vita", "The Operative: No One Lives Forever", "", ".vpk")],
                      lambda repo: [release("ports/no-one-lives-forever/v0.1.0-beta.1", "1", True)] if repo == HUB
                      else [release("v0.1.0-beta.1", "2", True)])
        self.assertIn("The Operative: No One Lives Forever | [Open](https://github.com/robin994/nolf-vita) | 🟡 Ongoing "
                      "| [v0.1.0-beta.1](notes) Pre-release | [Guide](docs/no-one-lives-forever.md)", page)
        self.assertEqual(page.count("The Operative: No One Lives Forever | "), 1)
        self.assertIn("<strong>The Operative: No One Lives Forever</strong> (1)", page)

    def test_nolf2_entry(self):
        old = [release(f"ports/no-one-lives-forever-2/v0.1.0-beta.{n}", str(n), True) for n in (1, 2, 3)]
        page = render([("ports", "nolf2-vita", "No One Lives Forever 2: A Spy in H.A.R.M.'s Way", "", ".vpk")],
                      lambda repo: old if repo == HUB else [release("v0.1.0-beta.3", "4", True)])
        self.assertIn("H.A.R.M.'s Way | [Open](https://github.com/robin994/nolf2-vita) | 🟡 Ongoing "
                      "| [v0.1.0-beta.3](notes) Pre-release | [Guide](docs/no-one-lives-forever-2.md)", page)
        self.assertEqual(page.count("H.A.R.M.'s Way | "), 1)
        self.assertIn("H.A.R.M.&#x27;s Way</strong> (3)", page)

    def test_i_ninja_entry(self):
        page = render([], lambda repo: [release("ports/i-ninja/v0.1.0-beta.1", "1", True)])
        self.assertIn("I-Ninja | Closed | 🟡 Ongoing | [v0.1.0-beta.1](notes) Pre-release | [Guide](docs/i-ninja.md)", page)
        self.assertEqual(page.count("I-Ninja | Closed"), 1)

    def test_crash_nitro_kart_entry(self):
        page = render([], lambda repo: [release("ports/crash-nitro-kart/v0.1.0-beta.1", "1", True)])
        self.assertIn("Crash Nitro Kart | Closed | 🟡 Ongoing | [v0.1.0-beta.1](notes) Pre-release | [Guide](docs/crash-nitro-kart.md)", page)
        self.assertEqual(page.count("Crash Nitro Kart | Closed"), 1)

    def test_zatch_bell_entry(self):
        old = [release("ports/zatch-bell-mamodo-fury/v0.1.0-beta.1", "1", True),
               release("ports/zatch-bell-mamodo-fury/v1.0.0", "2")]
        page = render([("ports", "zatchbell-vita-recomp", "Zatch Bell! Mamodo Fury", "", ".vpk")],
                      lambda repo: old if repo == HUB else [release("v1.0.0", "3")])
        self.assertIn("Zatch Bell! Mamodo Fury | [Open](https://github.com/robin994/zatchbell-vita-recomp) | 🟡 Ongoing "
                      "| [v1.0.0](notes) Stable | [Guide](docs/zatch-bell-mamodo-fury.md)", page)
        self.assertEqual(page.count("Zatch Bell! Mamodo Fury | "), 1)
        self.assertIn("<strong>Zatch Bell! Mamodo Fury</strong> (2)", page)

    def test_public_tools(self):
        item, assets = release("v1.5.0", "1")
        assets.append(dict(name="strikers.ini", browser_download_url="config"))
        page = render([("ports", "strikersVita", "Strikers", "", ".vpk")],
                      lambda repo: [] if repo == HUB else [(item, assets)])
        self.assertIn("[Open](https://github.com/robin994/strikersVita)", page)
        self.assertIn("strikersVita/v1.5.0/smstrikers-port/tools/prepare_strikers_vita.py", page)
        self.assertIn("[strikers.ini](config) | [app.vpk](download)", page)

    def test_project_status_and_pages(self):
        projects = [("tools", name, name, "", ".vpk") for name in ("FlashVita", "LiveAreaDesigner")]
        projects.append(("ports", "battleship-vita", "BattleShip", "", ".vpk"))
        page = render(projects, lambda repo: [] if repo == HUB else [
            release("v1", "1"), release("v2", "2", True)])
        self.assertEqual(page.count("| 🟢 Completed |"), 2)
        self.assertIn("FlashVita) | 🔴 Discontinued |", page)
        self.assertIn("LiveAreaDesigner) | 🟡 Ongoing |", page)
        for repo in ("NeoVitaDB-Catalog", "NeoVitaDB-Catalog-Test", "LiveAreaDesigner"):
            self.assertIn(f"https://robin994.github.io/{repo}/", page)
            self.assertIn(f"https://github.com/robin994/{repo})", page)
        for line in page.splitlines():
            if line.startswith("| Project"):
                columns = line.count("|")
            elif line.startswith("|"):
                self.assertEqual(line.count("|"), columns)

    def test_changelog_includes_superseded_and_assetless_versions(self):
        old, _ = release("v1", "2026-01-01")
        old["body"] = "First build"
        new, assets = release("v2", "2026-02-01")
        new["body"] = "Second build"
        page = render([("tools", "FlashVita", "FlashVita", "", ".vpk")],
                      lambda repo: [] if repo == HUB else [(old, []), (new, assets)])
        self.assertIn('src="icons/FlashVita.svg"', page)
        history = page.split("## Changelogs")[1]
        self.assertLess(history.index("Second build"), history.index("First build"))
        self.assertEqual(history.count("<details>"), history.count("</details>"))
