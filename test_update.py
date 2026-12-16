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
        self.assertEqual(list(releases(HUB)), [])
