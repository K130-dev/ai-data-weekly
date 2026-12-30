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
        self.assertIn('href="issues/2000-01-07/#news"', build.home(issue))
        self.assertNotIn("下一期", build.reader([issue], 0))
        self.assertNotIn("上一期", build.reader([issue], 0))
        self.assertEqual(build.filter_panel([issue], "topics", {}), "")

    def test_archive_groups_only_featured_companies_and_deduplicates_topics(self):
        folder, data = self.fixture()
        data["news"].update(companies=["OpenAI"], topics=["测评"])
        data["research"].update(companies=["NVIDIA"], topics=[" 测评", "视频生成", "测评"])
        self.save(folder, data)
        issue = build.read_issue(folder)
        groups = {"模型公司": ["OpenAI", "NVIDIA"], "数商公司": ["Mercor"]}
        firms = build.filter_panel([issue], "companies", groups)
        self.assertIn('data-filter="[&quot;OpenAI&quot;, &quot;NVIDIA&quot;]">模型公司', firms)
        self.assertNotIn("数商公司", firms)
        self.assertNotIn("Mercor", firms)
        topics = build.filter_panel([issue], "topics", {"模型能力": ["测评"]})
        self.assertEqual(topics.count(">测评</button>"), 1)
        self.assertIn(">模型能力</button>", topics)
        self.assertIn("其他主题", topics)
        self.assertIn(">视频生成</button>", topics)
        rows = build.issue_rows([issue], "../")
        self.assertIn('data-companies="[&quot;OpenAI&quot;]"', rows)
        self.assertIn('data-topics="[&quot;测评&quot;, &quot;视频生成&quot;]"', rows)

    def test_archive_tag_validation_and_escaping(self):
        folder, data = self.fixture()
        for field, invalid in (("companies", "Mercor"), ("topics", [" "]), ("topics", [42])):
            with self.subTest(field=field, invalid=invalid), self.assertRaises(ValueError):
                data["news"][field] = invalid
                self.save(folder, data)
                build.read_issue(folder)
            del data["news"][field]
        data["news"].update(companies=["A&B"], topics=["<topic>"])
        self.save(folder, data)
        issue = build.read_issue(folder)
        firms = build.filter_panel([issue], "companies", {})
        topics = build.filter_panel([issue], "topics", {})
        self.assertIn("其他公司", firms)
        self.assertIn("A&amp;B", firms)
        self.assertIn("&lt;topic&gt;", topics)
        self.assertNotIn("<topic>", topics)

    def test_year_change_navigation_links_and_escaping(self):
        a, _ = self.fixture("1999-12-20", "1999-12-26")
        b, _ = self.fixture("1999-12-27", "2000-01-02")
        issues = [build.read_issue(folder, strict=True) for folder in (b, a)]
        build.build(self.root, issues, "https://example.org/weekly/")
        home = (self.root / "index.html").read_text()
        self.assertIn('href="issues/2000-01-02/#research"', home)
        self.assertIn('href="issues/2000-01-02/#news"', home)
        self.assertIn('href="./archive/">往期归档</a>', home)
        self.assertNotIn('issues/1999-12-26/', home)
        self.assertNotIn('class="issue-row"', home)
        self.assertIn("1999.12.27 — 2000.01.02", home)
        self.assertIn("&lt;test&gt; &amp;", home)
        archive = (self.root / "archive/index.html").read_text()
        self.assertIn('href="../issues/1999-12-26/#news"', archive)
        self.assertEqual(archive.count('class="issue-row"'), 2)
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
