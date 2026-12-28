"""Offline checks for weekly additions. Temporary fixtures never enter issues/."""

import base64
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts import build

PIXEL = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
)


class IssueTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory(dir=build.ROOT)
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def fixture(self, start="2000-01-01", end="2000-01-07"):
        folder = self.root / end
        folder.mkdir()
        data = {"start": start, "end": end, "cover": "cover.png"}
        (folder / "cover.png").write_bytes(PIXEL)
        for key in build.SECTIONS:
            image = f"{key} 图片.png"
            (folder / image).write_bytes(PIXEL)
            data[key] = {
                "image": image, "title": f"{key} <test> & {end}",
                "sources": [{"name": "Example", "url": "https://example.org/?a=1&b=2"}]
            }
        self.save(folder, data)
        return folder, data

    def save(self, folder, data):
        (folder / "issue.json").write_text(json.dumps(data), encoding="utf-8")

    def test_one_issue(self):
        folder, _ = self.fixture()
        issue = build.read_issue(folder)
        self.assertNotIn('class="previous"', build.home(issue, []))
        self.assertNotIn("下一期", build.reader([issue], 0))
        self.assertNotIn("上一期", build.reader([issue], 0))

    def test_year_change_navigation_links_and_escaping(self):
        a, _ = self.fixture("1999-12-20", "1999-12-26")
        b, _ = self.fixture("1999-12-27", "2000-01-02")
        issues = [build.read_issue(folder, strict=True) for folder in (b, a)]
        build.build(self.root, issues, "https://example.org/weekly/")
        home = (self.root / "index.html").read_text()
        self.assertIn('href="issues/2000-01-02/#research"', home)
        self.assertIn('href="./issues/1999-12-26/#news"', home)
        self.assertIn("1999.12.27 — 2000.01.02", home)
        self.assertIn("&lt;test&gt; &amp;", home)
        archive = (self.root / "archive/index.html").read_text()
        self.assertLess(archive.index("<h2>2000"), archive.index("<h2>1999"))
        new = (self.root / "issues/2000-01-02/index.html").read_text()
        old = (self.root / "issues/1999-12-26/index.html").read_text()
        self.assertIn("https://example.org/weekly/issues/2000-01-02/cover.png", new)
        self.assertIn('href="../1999-12-26/"', new)
        self.assertIn('href="../2000-01-02/"', old)
        self.assertIn('href="https://example.org/?a=1&amp;b=2"', old)
        self.assertIn("news%20", new)
        self.assertEqual((self.root / "issues/1999-12-26/research 图片.png").read_bytes(), PIXEL)
        self.assertFalse((self.root / "issues/1999-12-26/issue.json").exists())

    def test_release_requires_links_or_explicitly_pending_references(self):
        folder, data = self.fixture()
        data["news"]["sources"] = [{"name": "Example"}]
        self.save(folder, data)
        self.assertIn("<li>Example</li>", build.reader([build.read_issue(folder)], 0))
        with self.assertRaises(ValueError):
            build.read_issue(folder, strict=True)
        data["news"]["sources"][0]["url_pending"] = True
        self.save(folder, data)
        issue = build.read_issue(folder, strict=True)
        self.assertIn("<li>Example</li>", build.reader([issue], 0))
        data["news"]["sources"][0]["url"] = "not-a-link"
        self.save(folder, data)
        with self.assertRaises(ValueError):
            build.read_issue(folder, strict=True)
        data["news"]["sources"] = []
        self.save(folder, data)
        with self.assertRaises(ValueError):
            build.read_issue(folder, strict=True)

    def test_invalid_inputs(self):
        folder, data = self.fixture()
        for field, value in (("cover", "missing.png"), ("cover", "../outside.png"),
                             ("cover", data["news"]["image"]), ("end", "2000-12-09"),
                             ("start", "2000-01-14")):
            self.save(folder, {**data, field: value})
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                build.read_issue(folder)
        data["research"]["sources"][0]["url"] = "javascript:alert(1)"
        self.save(folder, data)
        with self.assertRaises(ValueError):
            build.read_issue(folder)
