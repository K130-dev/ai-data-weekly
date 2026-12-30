"""Build AI Data Weekly from issue folders using only the Python standard library."""

import argparse
import json
import shutil
import struct
from datetime import date
from html import escape
from itertools import groupby
from pathlib import Path
from string import Template
from tempfile import TemporaryDirectory
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = {"news": ("01", "行业新闻"), "research": ("02", "技术精读")}
BRAND = "AI Data Weekly · AI 数据周刊"
INTRO = "一份专注于 AI 数据产业与技术研究的独立中文周刊。每周一篇行业新闻，一篇技术精读。"


def render(name, **fields):
    html = (ROOT / "templates" / f"{name}.html").read_text(encoding="utf-8")
    return Template(html).substitute(fields)


def required(data, key):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"请填写 {key}")
    return value.strip()


def link(value):
    parsed = urlsplit(value)
    if (parsed.scheme not in {"https", "http"} or not parsed.hostname
            or parsed.username is not None or any(c.isspace() for c in value)):
        raise ValueError(f"链接无效 {value!r}")
    return escape(value)


def tags(values):
    if not isinstance(values, list) or any(not isinstance(v, str) or not v.strip() for v in values):
        raise ValueError("公司和主题标签应为非空字符串组成的列表")
    return list(dict.fromkeys(v.strip() for v in values))


def tag_data(values):
    return escape(json.dumps(values, ensure_ascii=False))


def dimensions(path):
    """Read only headers. Reserve page space before loading the original files."""
    with path.open("rb") as image:
        head = image.read(32)
        suffix = path.suffix.lower()
        if suffix == ".png" and head.startswith(b"\x89PNG\r\n\x1a\n") and head[12:16] == b"IHDR":
            return struct.unpack(">II", head[16:24])
        if suffix == ".webp" and head[:4] == b"RIFF" and head[8:12] == b"WEBP":
            if head[12:16] == b"VP8X":
                return tuple(1 + int.from_bytes(head[i:i+3], "little") for i in (24, 27))
            if head[12:16] == b"VP8L":
                bits = int.from_bytes(head[21:25], "little")
                return 1 + (bits & 16383), 1 + ((bits >> 14) & 16383)
            if head[12:16] == b"VP8 ":
                return tuple(n & 16383 for n in struct.unpack("<HH", head[26:30]))
        if suffix in {".jpeg", ".jpg"} and head[:2] == b"\xff\xd8":
            image.seek(2)
            while image.read(1) == b"\xff":
                marker = image.read(1)
                while marker == b"\xff":
                    marker = image.read(1)
                length, = struct.unpack(">H", image.read(2))
                if length < 2 or marker in (b"\xda", b"\xd9"):
                    break
                if marker[0] in (0xc0, 0xc1, 0xc2, 0xc3):
                    height, width = struct.unpack(">xHH", image.read(5))
                    return width, height
                image.seek(length - 2, 1)
    raise ValueError(f"图片格式错误，请使用原始 PNG、JPEG 或 WebP 文件 {path.name}")


def date_range(data):
    if not isinstance(data, dict):
        raise ValueError("请使用 start 和 end 填写起止日期")
    start = date.fromisoformat(required(data, "start"))
    end = date.fromisoformat(required(data, "end"))
    if data["start"] != start.isoformat() or data["end"] != end.isoformat() or start > end:
        raise ValueError("请核对起止日期，日期格式应为 YYYY-MM-DD")
    return start, end


def read_issue(folder, strict=False):
    data = json.loads((folder / "issue.json").read_text(encoding="utf-8"))
    start, end = date_range(data)
    if start.weekday() != 0 or (end - start).days != 6:
        raise ValueError("刊期应从周一开始，在同一周的周日结束")
    # Published links keep their original cover date after a calendar correction.
    cover_end = end
    if "cover_dates" in data:
        _, cover_end = date_range(data["cover_dates"])
    if folder.name != cover_end.isoformat():
        raise ValueError("目录名应为封面结束日期 YYYY-MM-DD")
    data["date"] = start.strftime("%Y.%m.%d") + " — " + end.strftime(
        "%m.%d" if start.year == end.year else "%Y.%m.%d")
    data["slug"] = folder.name
    data["files"] = {}

    for key in ("cover", *SECTIONS):
        section = data if key == "cover" else data[key]
        filename = required(section, "cover" if key == "cover" else "image")
        path = folder / filename
        if path.name != filename or path.is_symlink() or not path.is_file():
            raise ValueError(f"请检查本期图片 {filename}")
        if filename in data["files"]:
            raise ValueError(f"重复使用图片 {filename}")
        w, h = dimensions(path)
        if not w or not h:
            raise ValueError(f"图片尺寸错误 {filename}")
        data["files"][filename] = path
        section["image_url"] = f"issues/{folder.name}/{quote(filename)}"
        section["size"] = f'width="{w}" height="{h}"'
        if key == "cover":
            continue
        section["title"] = escape(required(section, "title"))
        section["summary"] = escape(section.get("summary", "").strip())
        section["alt"] = escape(section.get("alt", "").strip()) or section["summary"] or section["title"]
        for field in ("companies", "topics"):
            section[field] = tags(section.get(field, []))
        sources = section["sources"]
        if not isinstance(sources, list) or (strict and not sources):
            raise ValueError(f"请检查 {key}.sources，正式构建至少需要一条信源")
        for source in sources:
            source["name"] = escape(required(source, "name"))
            if "url" in source:
                source["url"] = link(required(source, "url"))
            elif strict and source.get("url_pending") is not True:
                raise ValueError(f'{SECTIONS[key][1]}「{source["name"]}」缺少原始链接 url')
    return data


def icon(name):
    return f'<svg class="icon" aria-hidden="true"><use href="#{name}"/></svg>'


def image(section, base, alt, loading="eager"):
    return (f'<img src="{base}{section["image_url"]}" {section["size"]} '
            f'alt="{alt}" loading="{loading}">')


def label(key):
    number, title = SECTIONS[key]
    return f'<span class="label {key}"><b>{number}</b><i>/</i>{title}</span>'


def issue_rows(issues, base):
    def attributes(section):
        return f'data-companies="{tag_data(section["companies"])}" data-topics="{tag_data(section["topics"])}"'

    return "".join(render(
        "row", url=f'{base}issues/{issue["slug"]}/', date=issue["date"],
        cover=image(issue, base, "", "lazy"), news=issue["news"]["title"],
        research=issue["research"]["title"], news_tags=attributes(issue["news"]),
        research_tags=attributes(issue["research"])) for issue in issues)


def filter_panel(issues, field, categories):
    """Only show tags used by at least one story. Keep new tags discoverable."""
    remaining = dict.fromkeys(tag for issue in issues for key in SECTIONS
                              for tag in issue[key][field])
    rows = []

    def button(label, values):
        return (f'<button type="button" data-field="{field}" data-filter="{tag_data(values)}">'
                f'{escape(label)}</button>')

    def row(heading, names):
        buttons = "".join(button(name, [name]) for name in names)
        rows.append(f'<div class="filter-group">{heading}<div>{buttons}</div></div>')

    for category, choices in categories.items():
        names = [name for name in tags(choices) if name in remaining]
        if names:
            row(button(category, names), names)
            for name in names:
                del remaining[name]
    if remaining:
        title = "其他公司" if field == "companies" else ("其他主题" if rows else "内容主题")
        row(f"<span>{title}</span>", remaining)
    return "".join(rows)


def home(latest):
    url = f'issues/{latest["slug"]}/'
    stories = []
    for key in SECTIONS:
        section = latest[key]
        summary = f'<p>{section["summary"]}</p>' if section["summary"] else ""
        stories.append(f'<a class="story {key}" href="{url}#{key}">{label(key)}'
                       f'{icon("right")}<h2>{section["title"]}</h2>{summary}</a>')
    return render("index", date=latest["date"], url=url,
                  cover=image(latest, "./", f'{latest["date"]} 封面 · {latest["news"]["title"]}'),
                  stories="\n".join(stories))


def story(key, section):
    items = []
    for source in section["sources"]:
        name = source["name"]
        if "url" in source:
            name = (f'<a href="{source["url"]}" target="_blank" rel="noopener noreferrer">'
                    f'{name}{icon("external")}</a>')
        items.append(f"<li>{name}</li>")
    if not items:
        items.append("<li>原始信源待补充</li>")
    return render("story", key=key, label=label(key), title=section["title"],
                  url="../../" + section["image_url"], sources="".join(items),
                  graphic=image(section, "../../", section["alt"],
                                "eager" if key == "news" else "lazy"))


def reader(issues, i):
    issue = issues[i]
    older = newer = ""
    if i + 1 < len(issues):
        older = f'<a href="../{issues[i+1]["slug"]}/">{icon("left")} 上一期</a>'
    if i > 0:
        newer = f'<a href="../{issues[i-1]["slug"]}/">下一期 {icon("right")}</a>'
    toc = "".join(f'<a href="#{k}">{label(k)}<span>{issue[k]["title"]}</span></a>'
                  for k in SECTIONS)
    return render("issue", date=issue["date"], cover_url="../../" + issue["image_url"],
                  cover=image(issue, "../../", f'{issue["date"]} 周刊封面'), toc=toc,
                  articles="".join(story(k, issue[k]) for k in SECTIONS),
                  previous=older, following=newer)


def build(out, issues, site_url=""):
    latest = issues[0]
    shutil.copytree(ROOT / "assets", out / "assets")
    (out / ".nojekyll").touch()

    def page(path, title, content, issue=None):
        base = "../" * path.count("/") or "./"
        description = INTRO if not issue else f'{issue["news"]["title"]} · {issue["research"]["title"]}'
        share = '<meta name="robots" content="noindex">'
        if site_url:
            url = site_url + path
            share = f'<link rel="canonical" href="{url}">\n  <meta property="og:url" content="{url}">'
            if issue:
                share += f'\n  <meta property="og:image" content="{site_url}{issue["image_url"]}">'
                share += f'\n  <meta property="og:image:alt" content="{issue["date"]} 周刊封面">'
        nav = ""
        for slug, name in (("", "最新一期"), ("archive/", "往期归档"), ("about/", "关于周刊")):
            current = ' aria-current="page"' if path == slug else ""
            nav += f'<a href="{base}{slug}"{current}>{name}</a>'
        html = render("base", title=title, desc=description, share=share, base=base,
                      nav=nav, main=content, year=latest["slug"][:4],
                      viewer='<script src="../../assets/viewer.js" defer></script>'
                      if path.startswith("issues/") else "")
        folder = out / path
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(html, encoding="utf-8")

    page("", BRAND, home(latest), latest)
    years = []
    for year, group in groupby(issues, key=lambda x: x["end"][:4]):
        years.append(f'<section class="year"><h2>{year}</h2>{issue_rows(group, "../")}</section>')
    groups = json.loads((ROOT / "issues/filters.json").read_text(encoding="utf-8"))
    archive = render("archive", years="".join(years),
                     companies=filter_panel(issues, "companies", groups["companies"]),
                     topics=filter_panel(issues, "topics", groups["topics"]),
                     count=f"{len(issues)} 期 · {len(issues) * len(SECTIONS)} 篇")
    page("archive/", "往期归档 · AI Data Weekly", archive)
    page("about/", "关于周刊 · AI Data Weekly", render("about"))
    for i, issue in enumerate(issues):
        path = f'issues/{issue["slug"]}/'
        page(path, f'{issue["date"]} · {issue["news"]["title"]} | AI Data Weekly',
             reader(issues, i), issue)
        for name, original in issue["files"].items():
            shutil.copyfile(original, out / path / name)


def order_issues(issues):
    ordered = sorted(issues, key=lambda issue: issue["end"], reverse=True)
    for newer, older in zip(ordered, ordered[1:]):
        if newer["end"] == older["end"]:
            raise ValueError(f'刊期重复，请检查 {newer["slug"]} 和 {older["slug"]}')
    return ordered


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release-url", help="检查全部信源并生成正式分享地址，不会部署")
    args = parser.parse_args()
    site_url = ""
    if args.release_url is not None:
        parsed = urlsplit(args.release_url)
        if parsed.query or parsed.fragment:
            parser.error("请使用不含查询参数或锚点的网站根地址")
        site_url = link(args.release_url.rstrip("/") + "/")
    issues = []
    for folder in (ROOT / "issues").iterdir():
        if folder.name.startswith(".") or not folder.is_dir():
            continue
        if folder.is_symlink() or (folder / "issue.json").is_symlink():
            parser.error(f"{folder.name} 请使用本地目录与元数据文件")
        try:
            issues.append(read_issue(folder, strict=bool(site_url)))
        except (KeyError, TypeError, AttributeError, OSError, ValueError, struct.error) as error:
            parser.error(f"issues/{folder.name}，请检查元数据和图片。{error}")
        for key in SECTIONS:
            sources = issues[-1][key]["sources"]
            if not sources or any("url" not in s for s in sources):
                print(f"提示 {folder.name} {SECTIONS[key][1]} 原始链接未补齐")
    if not issues:
        parser.error("请先在 issues/ 中添加一期内容")
    try:
        issues = order_issues(issues)
    except ValueError as error:
        parser.error(str(error))
    dest = ROOT / "dist"
    if dest.exists() and (dest.is_symlink() or not (dest / ".nojekyll").exists()):
        parser.error("dist 不是本项目的构建目录，请检查文件")
    with TemporaryDirectory(dir=ROOT) as tmp:
        out = Path(tmp) / "site"
        out.mkdir()
        build(out, issues, site_url)
        if dest.exists():
            shutil.rmtree(dest)
        out.rename(dest)
    print(f"已生成 {len(issues)} 期，最新一期 {issues[0]['date']}，输出至 dist/")


if __name__ == "__main__":
    main()
