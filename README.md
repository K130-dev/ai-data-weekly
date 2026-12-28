# AI Data Weekly · AI 数据周刊

一份专注于 AI 数据产业与技术研究的独立中文周刊。每周精选一篇行业新闻、一篇技术研究，读者可直接查看高清信息图，再从图下的原始信源继续阅读。

[在线阅读](https://k130-dev.github.io/ai-data-weekly/) · [往期归档](https://k130-dev.github.io/ai-data-weekly/archive/) · [Codex 维护约定](AGENTS.md)

## 在本地阅读

使用 Python 3.10 或更新版本，无需安装依赖。在仓库根目录运行以下命令。

```sh
python3 scripts/build.py
python3 -m http.server 4173 --directory dist --bind 127.0.0.1
```

打开 [首页](http://127.0.0.1:4173/)、[往期归档](http://127.0.0.1:4173/archive/) 或 [关于周刊](http://127.0.0.1:4173/about/)。更新内容后重新构建并刷新浏览器。按 Ctrl+C 停止本地服务。

也可以直接在浏览器打开构建产物里的 `index.html` 离线审阅。离线版需要 JavaScript 解析跨页导航，并隐藏复制链接按钮，避免分享本机路径。

单期页的 `#news` 和 `#research` 分别直达新闻与研究。点击信息图进入高清查看。可拖动、双击、双指缩放，或用 Ctrl/⌘ 加滚轮及加减键调节。点击百分比适应宽度，按 Esc 退出。关闭 JavaScript 时点击图片会打开原件。

## 每周新增一期

向 Codex 提供当期三张正式原图、刊期、两篇标题和对应原文链接即可。标题和日期在图中清晰可见时可直接从图中核对。以下是手工更新步骤。

1. 按封面结束日期新建 `issues/YYYY-MM-DD/`。放入三张原件，保留文件格式。可使用 PNG、JPEG、WebP。
2. 在同一目录建立 UTF-8 编码的 `issue.json`。参考已有清单或下方字段示例。示例中的虚拟地址仅用于说明格式。
3. 运行构建和测试。新一期自动排在首页，往期按结束日期倒序排列，并按年份归档。首页最多展示三期往刊。每期拥有独立的 `issues/YYYY-MM-DD/` 地址。
4. 对照正式图核实目录标题、信源和无障碍描述。在手机和电脑检查显示及高清阅读。发布另行确认。

```json
{
  "start": "2000-01-01",
  "end": "2000-01-07",
  "cover": "cover.png",
  "news": {
    "title": "新闻图中的标题",
    "image": "news.png",
    "summary": "可选的首页导读",
    "alt": "可选的新闻图文字说明",
    "sources": [{"name": "来源名称与文章标题", "url": "https://example.org/news"}]
  },
  "research": {
    "title": "技术图中的标题",
    "image": "research.png",
    "summary": "可选的首页导读",
    "alt": "可选的研究图文字说明",
    "sources": [{"name": "研究机构与原文标题", "url": "https://example.org/study"}]
  }
}
```

每篇支持多条来源。尚未取得网址时，预览版可省略该条的 `url`，只展示来源名。连名称也未明确时使用空数组。请勿推测或拼接原文地址。预览版带有 `noindex` 标记，仍应仅在受控环境中查看。

## 项目目录

| 路径 | 用途 |
| --- | --- |
| `issues/` | 每期三张正式原图和一份元数据 |
| `templates/` | 公用页头、页脚、各页面及可复用片段 |
| `assets/` | 站点样式、标识、线条插图、复制链接与高清阅读脚本 |
| `scripts/build.py` | 校验数据、生成静态页面、原样复制图片 |
| `tests/` | 离线检查单期、多期、跨年导航与错误输入 |
| `dist/` | 每次成功构建后替换的本地产物，已从版本管理中排除 |

## 检查与 GitHub Pages 发布

```sh
python3 -m unittest discover -s tests -v
```

正式构建还需要站点根地址，以便生成 canonical 和 Open Graph 封面地址。下方命令仅生成本地文件。实际使用前请核对站点地址。

```sh
python3 scripts/build.py --release-url https://k130-dev.github.io/ai-data-weekly/
```

正式构建要求每篇至少有一条具名信源。默认要求所有条目均有 HTTP(S) 地址。对已经核对过名称、暂时缺少网址且按原样获准发布的信源，可逐条标记 `"url_pending": true`，网页只显示来源名。取得链接后用 `"url"` 替换该标记。脚本不联网，网址格式检查无法验证原文内容与可访问性。失败时旧版 `dist/` 可能仍在，应以本次命令成功为准。

`main` 分支保存源文件，GitHub Pages 从 `gh-pages` 分支根目录发布。推送到公开仓库会公开文件和历史。仅在编辑授权后推送。更新 `main` 不会自动更新网站。

发布时从待发布的源码提交完成测试及正式构建。将 `gh-pages` 分支检出到独立工作目录，核对并同步 `dist/` 内的全部产物（含 `.nojekyll`），只提交生成的网站文件。正常推送 `gh-pages` 后检查 Pages 构建结果，再打开首页、归档与当期阅读页验证。不要强制推送。
