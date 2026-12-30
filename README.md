# AI Data Weekly · AI 数据周刊

每周一篇行业报道，一篇技术精读。我们关注 AI 训练数据从哪里来、专家如何把关标注质量，以及谁在评测模型。

[在线阅读](https://k130-dev.github.io/ai-data-weekly/) · [往期归档](https://k130-dev.github.io/ai-data-weekly/archive/) · [Codex 维护约定](AGENTS.md)

点击标题可打开高清信息图，每篇下方的参考资料可追溯到原始报道、机构声明和研究项目。刊期按周一至周日记录，早期封面保留原日期。

## 2026.12.28 — 2027.01.03 ｜ OiiOii 视频模型盲测，HappyWan 两榜第一

[<img src="./issues/2026-12-30/cover.png" width="520" alt="2026.12.28 — 2027.01.03 周刊封面，OiiOii 视频模型盲测与 Manus 跨任务模型评测">](./issues/2026-12-30/cover.png)

### 行业 · [OiiOii 发布视频模型盲测榜单](./issues/2026-12-30/news.png)

14 款模型参与盲测。12 月 30 日，HappyWan 在品牌广告榜和电商榜均列第一。拆开看电商榜的分项胜率，HappyWan 在语义理解上领先 Seedance 2.6，后者在画面质量上更胜一筹。

[OiiOii 官方模型竞技场及排行榜](https://www.oiioii.ai/zh/arena) · [爱范儿｜AI 视频模型太多不会选？OiiOii 模型竞技场做了个「大众点评」](https://www.ifanr.com/1701115)

### 技术 · [Manus 如何跨任务评测模型？](./issues/2026-12-30/research.png)

幻灯片排版清楚，却把财报里的 12% 写成了 21%，该怎么打分？Manus 把用户要求拆成独立评分项，再用公众投票和视频下载记录检验离线评分。

[Manus 官方技术博客｜Manus 如何跨任务评估模型](https://manus.im/zh-cn/blog/how-manus-evaluates-models-across-tasks)

---

## 2026.12.21 — 12.27 ｜ 谁在为 OpenAI 做外部评测？

[<img src="./issues/2026-12-25/cover.png" width="520" alt="2026.12.21 — 12.27 周刊封面，OpenAI 外部评测与 Snorkel AI 专家质检">](./issues/2026-12-25/cover.png)

### 行业 · [OpenAI 外部评测的 8 家机构如何分工？](./issues/2026-12-25/news.png)

有的评测团队可以查阅训练记录，追踪模型的异常行为。有的团队在模型发布前，用自己的题库测试它的推理能力。这张图梳理了两种合作方式，以及 8 家机构各自负责的工作。

[OpenAI 首期协议](https://openai.com/index/our-first-phase-of-embedded-assessments/) · [Hugging Face 评测生态图谱](https://huggingface.co/blog/mapping-evaluation-ecosystem) · [评测机构目录](https://hfpolicy-ai-evaluator-rolodex.static.hf.space/) · [OpenAI 外部测试机制](https://openai.com/index/strengthening-safety-with-external-testing/)

### 技术 · [Snorkel AI 如何监控专家标注质量？](./issues/2026-12-25/research.png)

两位专家的验收率都是 84%，一人漏掉了 7 道好题，另一人却漏掉了 15 道。沿着复审记录往回查，怎样区分个人误判和评分规则带来的问题？

[Snorkel AI 专家数据质检原文](https://snorkel.ai/blog/expert-data-quality-monitoring/)

---

## 2026.12.14 — 12.20 ｜ 两大 AI 数据商撤出中国

[<img src="./issues/2026-12-19/cover.png" width="520" alt="2026.12.14 — 12.20 周刊封面，Surge AI 与 Mercor 的退出安排及 NVIDIA 视频生成测评">](./issues/2026-12-19/cover.png)

### 行业 · [Surge AI 与 Mercor 披露了哪些退出安排？](./issues/2026-12-19/news.png)

从媒体报道、美国议员问询到企业回应，按时间线区分各方提出的问题和企业已确认的安排，并对照五家数据服务商的客户关系与业务状态。

[Business Insider 报道](https://www.businessinsider.com/surge-ai-scales-back-china-work-us-data-backlash-2026-12) · [Mercor 声明](https://www.mercor.com/blog/update-from-mercor-december-17/) · [议员问询公告](https://gottheimer.house.gov/posts/release-gottheimer-fong-demand-answers-from-ai-data-companies-on-reported-sales-to-china) · [Forbes 背景报道](https://tollbit.forbes.com/sites/annatong/2026/08/05/silicon-valleys-other-china-problem-its-training-their-ai/) · [micro1 声明](https://www.micro1.ai/blog/american-data)

### 技术 · [大语言模型能替代视频扩散模型吗？](./issues/2026-12-19/research.png)

让大语言模型写代码来生成视频，哪些画面更容易控制，哪些动作依然难以还原？从视频重建、生成和效率三个角度，读懂 NVIDIA Sana 团队的对比实验。

[NVIDIA Sana 研究项目](https://nvlabs.github.io/Sana/Can-LLMs-Replace-Video-Diffusion/)

---

## 2026.12.07 — 12.13 ｜ Google 发布 Gemini Decision 2

[<img src="./issues/2026-12-15/cover.png" width="520" alt="2026.12.07 — 12.13 周刊封面，Gemini Decision 2 多模态评分与第一视角视频筛选">](./issues/2026-12-15/cover.png)

### 行业 · [Google 发布多模态评分模型 Gemini Decision 2](./issues/2026-12-15/news.png)

画面里有火焰吗？这段视频属于哪一类？动作有多激烈？Google 用同一段视频演示三种提问方式，并介绍 YouTube 如何把校准后的概率用于推荐。

[Google 发布公告](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)

### 技术 · [TwelveLabs 从 100 小时第一视角视频中筛出 52 段用于动作描述评测](./issues/2026-12-15/research.png)

两个模型如何区分拍摄者的前臂和入镜的旁人？经过联合复核和去重，52 段视频中有 42 段在首轮人工审查中获认可。拖地镜头暴露了筛选规则的一个盲点。

[TwelveLabs 实验原文](https://www.twelvelabs.io/research/egocentric-data-filtering) · [研究目录](https://www.twelvelabs.io/research)

---

## 2026.11.30 — 12.06 ｜ AI 训练岗位，前五家平台占四成

[<img src="./issues/2026-12-08/cover.png" width="520" alt="2026.11.30 — 12.06 周刊封面，AI 训练岗位分布与 Seedream 5.5 图像质量评测">](./issues/2026-12-08/cover.png)

### 行业 · [11 月底，59 家平台共有 4,621 个 AI 训练岗位在招](./issues/2026-12-08/news.png)

据 AITraining.jobs 统计，前五家平台占在招条目的 40.9%。全部条目中，79.8% 列出了时薪，这些岗位的时薪中位数为 40 美元。

[AITraining.jobs 11 月招聘月报](https://aitraining.jobs/research/monthly/2026-11)

### 技术 · [字节跳动公布 Seedream 5.5 评测结果，专家如何评价图像真实感与文字准确性？](./issues/2026-12-08/research.png)

只给文字时，专家认为 Seedream 5.5 的画面更真实。给定原图后，他们更偏好 Nano Banana 2.1。两种任务中，专家都更认可 Seedream 5.5 的文字结构。

[字节跳动 Seed 11 月 9 日原文（延伸阅读）](https://seed.bytedance.com/zh/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5)

---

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

1. 每期从周一（`start`）到同一周的周日（`end`），共 7 天。按该周日新建 `issues/YYYY-MM-DD/`。放入三张原件，保留文件格式。可使用 PNG、JPEG、WebP。
2. 在同一目录建立 UTF-8 编码的 `issue.json`。参考已有清单或下方字段示例。示例中的虚拟地址仅用于说明格式。
3. 运行构建和测试。首页只展示最新一期。「往期归档」按周日所在年份收录刊物，并按结束日期倒序排列。每期拥有独立的 `issues/YYYY-MM-DD/` 地址。
4. 对照正式图核实目录标题、信源和无障碍描述。在手机和电脑检查显示及高清阅读。发布另行确认。

```json
{
  "start": "2000-01-03",
  "end": "2000-01-09",
  "cover": "cover.png",
  "news": {
    "title": "新闻图中的标题",
    "image": "news.png",
    "summary": "可选的首页导读",
    "alt": "可选的新闻图文字说明",
    "companies": ["公司甲", "公司乙"],
    "topics": ["企业动向"],
    "sources": [{"name": "来源名称与文章标题", "url": "https://example.org/news"}]
  },
  "research": {
    "title": "技术图中的标题",
    "image": "research.png",
    "summary": "可选的首页导读",
    "alt": "可选的研究图文字说明",
    "companies": ["公司丙"],
    "topics": ["视频模型", "数据质检"],
    "sources": [{"name": "研究机构与原文标题", "url": "https://example.org/study"}]
  }
}
```

2026 年 12 月已发布的五期另存 `cover_dates`，其中 `start` 和 `end` 记录原封面日期。旧目录和永久地址沿用原封面结束日，网站显示、排序和归档使用外层刊期。新刊直接使用周一至周日的日期，无需填写 `cover_dates`。

每篇的 `companies` 只列报道或研究的主体公司，使用统一的标准名称。文中提及的客户、合作机构、对比对象和信源媒体不自动收录。没有明确主体时可省略。

每篇的 `topics` 只填直接相关的标签，可以跨组。比如视频模型盲测同时选「视频模型」和「模型测评」。

| 分组 | 选用标签的依据 |
| --- | --- |
| 模型类型 | 按文章重点讨论的模型选「图像模型」「视频模型」或「语言模型」。视频生成和视频理解都归入「视频模型」。 |
| 数据生产 | 看模型表现选「模型测评」，看素材或标注是否合格选「数据质检」。例如筛选评测用的视频片段，检查的是片段质量，选「数据质检」。 |
| 行业动态 | 数据商的业务调整选「企业动向」。企业的用人需求、岗位报价，以及标注员和领域专家的供给情况都选「人才供需」。 |

归档页按文章筛选。点「按公司选」或「按主题选」展开对应标签，点分组名称可查看整组文章。每次选择一个标签，再点一次取消。切换筛选方式会清除原选择，点「全部」恢复完整目录并收起标签。

构建时自动汇总各篇的标签。分组和显示顺序由 [issues/filters.json](issues/filters.json) 管理。请优先沿用现有标签。未分组的公司和主题会显示在「其他公司」和「其他主题」下，未被文章使用的标签和空分组会自动隐藏。

每篇支持多条来源。尚未取得网址时，预览版可省略该条的 `url`，只展示来源名。连名称也未明确时使用空数组。请勿推测或拼接原文地址。预览版带有 `noindex` 标记，仍应仅在受控环境中查看。

## 项目目录

| 路径 | 用途 |
| --- | --- |
| `issues/` | 按期保存原图与元数据，filters.json 维护公司与主题分组 |
| `templates/` | 公用页头、页脚、各页面及可复用片段 |
| `assets/` | 站点样式、标识、线条插图、归档筛选、复制链接与高清阅读脚本 |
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
