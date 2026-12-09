<p align="center">
  <a href="./README.md">English</a> · <b>简体中文</b>
</p>

<div align="center">

# textbook-to-mentor

### 考前突击专用：别再"看完了"，要能"讲出来"

> **要解决的问题**：考前几天，教材几百页。看完合上书，什么都说不出来；哪些必学、哪些可以放，全靠猜。
>
> 这个 skill 把教材/课件大纲编译成一位**考前导师（study mentor）**，做两件事：
> **① 砍主干** —— 按先修关系把整本书分成必学 / 可后补 / 可跳过，几天走完主干；
> **② 验掌握** —— 用**费曼式复述**逼你亲口讲一遍：60 秒内把术语翻成人话、给生活类比、说清边界，3 分当场判。
>
> **看懂不算会，讲出来才算。** 这不是又一个把知识讲给你听的家教（tutor），是一位知道每个点在整本书里坐在哪、并检验你能不能讲出来的导师。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Standard-green.svg)](https://agentskills.io)

> **真实教材模拟测试**：同济《高等数学》第七版上册（442 页扫描版）编译出 137 节点 / 263 条结构边。模拟考前场景中，一条跨 3 章、带 6 处页码定位的回答在 **14.6 秒**内给出；冲刺分档、费曼评分、未补节点不编造三类场景均按协议跑通。这是 agent 模拟、不是真人实测；含教材目录的详细记录不随本仓库分发。

一条命令安装（需 Node.js 22.20+）：

```bash
npx skills add chillchill416/textbook-to-mentor -g
```

**如果"讲得出来才算会"这个思路戳到你了，点个 ⭐** —— 让更多考前的人看到它。

</div>

> **可用状态**：GitHub 仓库尚未创建，这条命令在发布日前会返回 404；README 文字有意保留，发布前请先建仓。已安装的用户可用 `npx skills list -g` 查实际路径——不同客户端装到 `~/.agents/skills/`、`~/.claude/skills/` 或 `~/.cursor/skills/`，不要假设固定目录。

下面这张图是示意图——真实的依赖边在 Phase 2 用你自己的素材补证据后生成：

```mermaid
flowchart TD
  scarcity["稀缺性"] --> oc["机会成本"]
  oc --> ca["比较优势"]
  oc -.->|易混| sunk["沉没成本"]
```

问 **"机会成本是什么？"**，导师不是只解释一个点，而是走完四步：

> **定位**：机会成本是整张图的第一个岔口——它从"稀缺性"（大纲第 3 行）长出来，后面关于选择、次优用途、沉没成本辨析和比较优势的东西都从它分叉。
>
> **向上**〔推断，可改〕：一种常见理解是，因为资源稀缺，任何选择都要放弃点什么；成本通常理解为不只是账面付款，还包括被放弃的最佳替代的价值。合成大纲在"机会成本"下面列了"次优用途"（大纲第 5 行；这是概念出处，因果关系在素材中未明示）。
>
> **向下**〔推断，可改〕：一种常见解释是，它可类比到比较优势——谁放弃得更少谁就该专门做（大纲第 7 行）；这条因果链在素材中未明示。
>
> **横向**〔推断，可改〕：通常容易混的是沉没成本（大纲第 6 行）——那个是已经付出去、收不回来的，不是"放弃掉的最佳替代"；一种常见建议是做决策看机会成本，不看沉没成本。
>
> **一句话**：机会成本就是"你放弃掉的那条最好的路本来能给你什么"。
>
> *以上是演示回答协议的范文，依据合成大纲写成，不是对真实教材页码的引用。标有〔推断，可改〕的三条线是推断，不是教材明示的因果。*

这就是"以点破面"。

## 一句话说清我们在做什么

给一位导师一本教材，他不只会解释你问的那个知识点。他会把这个点放回整张知识网络里，告诉你：它从哪来（先修）、它能走到哪（下游）、它最容易跟谁搞混（横向），以及教材的定位值（页码 / 幻灯片号 / 目录行号）是什么。

更关键的是，他把整本书分成**必学 / 可后补 / 可跳过**三档，并标出每档的风险——几天就能带你走完主干，而不是从第 1 页读到第 500 页。被跳过的节点不会被丢掉：每个保留一张极简连接卡（一句话 + 一条入边 + 一条出边），仍可被跨章节连线题考到。**突击是保底，贯通是加分。**

**当前实际能吃进去的输入**：`scripts/build_skeleton.py` 只从**纯文本大纲（`.txt` / `.md`）**抽章节。PDF / PPTX / 视频只做**探测**（类型、大小、标题层级线索），不会导出大纲——请先把它导成文本大纲，`templates/outline.txt` 是期望格式。扫描版 PDF 会额外标记 `needs_ocr: true` / `manual_outline_required: true`：先 OCR 目录，再整理成带 `@pN` 页码标记的纯文本大纲（如 `1.1 映射与函数 @p1`），脚本会把标记写成 `locator.page`。OCR 页码是 B 级数据，须对照原书核对。下面关于素材权重的三句问询依然适用。

## 谁该用

| 人群 | 场景 | 痛点 |
|---|---|---|
| **大学生 / 研究生**（期末、考研、专业课） | 考前几天到两周，教材几百页 | "看完了但合上书讲不出来"，不知道哪些必会、哪些能放 |
| **补先修 / 转专业者** | 一门新课要快速补齐，没有一学期 | 不知从哪切入，按页码顺序读又太慢 |
| **做课程助教资产的人** | 同一门课反复讲，想沉淀成能对话的资产 | 讲义是静态的，同一个点要答很多遍 |

**不该用**：想按学期节奏慢慢学的（这是突击工具，不是网课）；想要自动判分和成绩保证的（我们按表判，但不承诺分数）；只有扫描版 PDF 又不愿照目录手敲大纲的（当前脚本只吃纯文本大纲）。

## 谁在做，我们的不同在哪

教育垂类不是空的，有玩家：备考 skill 大致集中在**几百到几千 star** 的量级（GitHub API 快照 2026-12-08，具体数值会漂移）。最接近的是 [textbook-anything](https://github.com/Alchemist-Jo/textbook-anything)*，它已经做了不少结构工作——会追踪"每个先修用在哪"、生成带完整解答的关联习题、做 transfer check，还带一份 166 页的示例教材。但它的产物是**新生成的一本教材（HTML/PDF）**，不是你能就着某一个点追问的导师。

\* 它的 README badge 自标 v0.4；GitHub 上最新的 release/tag 是 v0.2.0。

我们不认为这是空白地带，我们主张的是不同的交付物：

| | textbook-anything（badge 自标 v0.4*） | 现有书→skill / 题库 | textbook-to-mentor |
|---|---|---|---|
| 产出 | 生成的新教材（HTML/PDF，166 页示例） | 可调用方法/章节，或答案 | 一个可对话的导师 skill：图 + 冲刺路径 |
| 先修关系 | 追踪每个先修用在哪 | 平铺 / 无 | 先修→下游显式成边，每条有出处 |
| 溯源与证据 | 教学笔记 | 不要求 | 每条判断带定位值（页码/幻灯片号/目录行号）+ 依据；无出处的边标 `inferred`，不进正式图 |
| 习题 | 关联习题带完整解答；transfer check | 触发测试 / 答案 | 跨章节连线 + 费曼复述 |
| 交互 | 读生成的文档 | 检索一个单元 | 随问随答：四步回答协议 |
| 冲刺规划 | 无（按模型预算分档，不决定跳过） | 无 | 必学 / 可后补 / 可跳过，各标风险 |
| 安装 | `npx skills add Alchemist-Jo/textbook-anything --skill textbook-anything -g` | — | `npx skills add chillchill416/textbook-to-mentor -g` |

我们守住三条不同：

1. **能对话的结构。** 追踪先修不是我们独有；把这张图变成对任意一点的随问随答，才是。textbook-anything 给你一份文档，我们给你一位导师。
2. **能冲刺，不只是全。** 我们决定必学/可后补/可跳过、给跳过节点留极简连接卡、答错时回退先修。生成教材不做"跳哪一章"的决定。
3. **两种"融会贯通"的验收。** 跨章节连线题 + 费曼式复述检验的是整张图的理解；textbook-anything 的 transfer check 是习题层面的另一种测试，目的不同。

## 核心机制：结构优先

Phase 1 只从目录产出一张**可纠正的章节大纲**，不是成品依赖图。真实的"先修→下游"边到 Phase 2 补了出处才写。没有出处的边标 `inferred`，不进正式图。

每个节点必须带五样东西：

1. **一句话直觉** — 用生活语言讲清这个点在解决什么问题
2. **先修** — 理解它之前必须先懂什么，以及为什么
3. **下游** — 它能推出哪些后续概念，在素材哪些位置出现
4. **易混** — 学生最常跟它搞混的概念，混在哪里
5. **溯源** — 定位值（页码 / 幻灯片号 / 目录行号 / 时间戳）+ 依据；素材里没写的推断，必须标记为推断

## 回答协议：什么才算一次合格的回答

用户问任何一个成熟（`enriched`）节点，导师必须按顺序做完这四步：

```text
1. 定位  —— 先说这个点在整张图的哪个位置
2. 三条线 —— 向上（为什么需要它）/ 向下（能推出什么）/ 横向（跟谁容易混）
3. 直觉  —— 一句话把它讲成人话，能直接念出来
4. 溯源  —— 每个判断标定位值；素材之外的内容明确说"这是补充"
```

`skeleton_only` 节点走两步降级：**一句话直觉 + 已知定位值**，若判为可跳过再给一张极简连接卡；绝不编造三条线。只解释这个点就结束，对 `enriched` 节点视为不合格。这是靠约定和样例自检落实的明确契约，**不是自动判分**；上面的"机会成本"是范文。

## 两条线：冲刺教练与导师

- **冲刺教练（时间不够时）**：追加一条**考频信号**，来自用户标注或权威素材里的考核线索（作业/例题/老师划的重点），一律标注"推断，可改"；然后按依赖图给出主干路径，分成**必学 / 可后补 / 可跳过**三档，各标风险。答错时回退到先修节点，不讲答案硬推。被跳过的节点不会丢掉：每个保留一张**极简连接卡**——一句话 + 一条入边 + 一条出边——仍可被跨章节连线题考到。
- **导师（有时间时）**：走完上面的四步协议和下面的两种验收。

**突击是保底，贯通是加分。**

## 验收：只做两种，费曼是核心

**★ 费曼式复述 —— 把"看过"验成"会讲"**：术语可以用，但**只堆术语直接 0 分**；必须翻译成生活语言、给出生活类比、说清"它不是什么"（边界）。3 分制逐项判，60 秒只是提示不计分。

> 对考前最有用的是：考前稀缺的不是"再看一遍"，而是**发现自己在哪一步其实是假懂**。一道费曼题 60 秒，假懂当场现形。真实模拟中学生说"导数就是速度"，导师判 2/3——翻译和类比过关，但没说清"它不是函数值本身"，扣 1 分，并给出改进版。

- **跨章节连线题**：至少跨两章，答案必须调用两个以上节点，且显式说出节点间的因果关系

不做骨架默写、新情境综合题。评分由 agent 按表执行 + 学生自评对照（不是自动判分，不承诺分数提升）。

## 工作流

```text
纯文本大纲 .txt/.md（用户自有）   <-- 当前脚本唯一能抽取的格式
        |
        v
Phase 0  素材盘点   问三句 + 探测 → 权重策略（哪份是权威？哪份定结构？）
        |           ★ 不按文件数量猜权重
        v
Phase 1  大纲速出   纯文本大纲 → 可纠正的章节大纲
        |           ★ 合成样例 <1 秒（17 节点）；真实教材试跑（442 页扫描版）137 节点 / 263 条结构边
        |           ★ 先给用户看图纠正，此时还没有依赖边
        v
Phase 2  补边+细节  有出处的先修/下游边 + 一句话直觉 / 易混 / 溯源 / 考频（LLM 编译器在对话里完成）
        |
        v
Phase 3  评测集     跨章节连线题 + 费曼式复述提示（LLM 编译器在对话里完成）
```

Phase 0–1 由脚本产出。**Phase 2–3 由 LLM 编译器在对话里完成**，按下面的清单执行。

### 素材权重：先问，不猜

学生手里的素材是老师给的，构成完全不可控。编译器启动先问三句：

1. 这门课老师给了哪些材料？（先扫描，把清单摆给用户确认）
2. 考试/作业主要以哪份为准？（**用户指定的那份就是权威源，不能被页数推翻**）
3. 哪些只是补充参考？（降权）

| 素材构成（目标工作流） | 结构来源 | 考点权重来源 |
|---|---|---|
| 教材 + PPT | 教材目录（先导成文本） | PPT 命中章节 |
| 只有 PPT | 标题层级 + 页序（先导成文本） | 篇幅 / 重复出现 |
| 只有教材 | 教材目录（先导成文本） | 例题密度 / 课后题 |
| 含视频 | 转写按时间戳 | PPT 或用户标注 |

当前脚本对 PDF/PPTX/视频只**探测不解析成大纲**，请先导出结构为 `.txt`/`.md`。扫描版 PDF 还会报 `needs_ocr`，此时 `probe_status: ok` 只表示文件能打开，不表示能抽大纲。PPT 不是教材的劣质副本——**它是老师替你做过的考点标注**。但权重必须由用户确认，不能由脚本臆断。考试范围每次都要问；用户说不出时默认全篇都考，并明确告知这一默认。

## 编译器操作清单（Phase 2–3，由 LLM 在对话里完成）

脚本到 Phase 1 就停了。接下来由 agent 直接把下列文件写进 bundle：

**Phase 2 要写：**

1. `nodes/<node-id>.md` —— 每个骨架节点一张卡，按 `templates/node.md` 写。节点 id 由标题派生（10 位 hex），**不是顺序号**；从 `.build/skeleton.json` 里抄准确 id。
2. `references/concept-graph.md` —— Mermaid 图；实线只给有出处的依赖边，虚线给 `inferred` 结构边。
3. `references/syllabus.md` —— 章节 ↔ 节点映射，覆盖全部骨架节点。
4. `BUILD_MANIFEST.json` —— 把 `pipeline.current_phase` 改成 `2`，记录已完成阶段与时间戳。从 `templates/manifest.json` 起手；大部头教材可以停在 `current_phase: 1` 分批写卡，校验器在推进到 phase 2 前只检查已存在的卡。
5. `SKILL.md` —— 把 skill 根目录的 `SKILL.md` 用 `cp` 复制到 bundle 根目录（**不要用软链**，bundle 会被拷走）。缺了它校验器会 FAIL。

每张卡的要求：

- 只有五个字段都有真实出处时才写 `status: enriched`；否则保持 `skeleton_only`。
- 每条先修 / 下游 / 易混都要有 `concept_locator`，并且要么有 `relation_evidence`（引用的原文因果句 + 定位），要么标 `relation_inferred: true`。光写页码**不算**关系出处。
- `locator.source` 必须指向真实存在的文件；用**定位值**（页码 / 幻灯片号 / 目录行号 / 时间戳），而不是只写"页码"。
- 逐字引用**合计 ≤25 字/节点**（所有 `relation_evidence` 加总）；`one_liner` 必须原创。这是写作规则——校验器**不检查**引用长度和原创性。

**Phase 3 要写：**

1. `evaluations/link-questions.md` —— 至少一道跨章节连线题，两个以上 `target_nodes`，显式因果关系。
2. `evaluations/feynman-prompts.md` —— 费曼题带"只堆术语不算解释"规则、生活类比与边界要求、评分表。
3. `evaluations/mastery.json` —— 每节点掌握快照：`node_id` / `status: master|weak|unknown` / `last_checked` / `error_count`。
4. `BUILD_MANIFEST.json` —— 把 `pipeline.current_phase` 改成 `3`。

然后跑 `python scripts/validate_bundle.py --bundle <bundle>`。它只查**结构**：不查回答质量、不查溯源内容是否正确、不查引用长度。

## 快速上手（5 步）

1. 把材料放进 `<bundle>/materials/` —— 当前只支持纯文本大纲（`.txt` / `.md`），格式见 `templates/outline.txt`。**扫描版 PDF 不需要 OCR 工具**：翻开目录，把标题手敲进文本文件即可。在标题末尾加 `@pN` 记录书的页码（如 `1.1 映射与函数 @p1`）；`@P1` 和 `@p 1` 也能识别。
2. 找到已安装的 skill 目录——同时有 `SKILL.md` 和 `scripts/` 的那一层。用 `npx skills list -g` 查实际位置；不同客户端装到 `~/.agents/skills/`、`~/.claude/skills/` 或 `~/.cursor/skills/`，不要假设固定路径，然后 `cd` 进去。
3. 扫描并确认权重。复制 `examples/sample-source/phase0-answers.json`，改好三句回答和 roles，然后跑。`roles` 里的路径相对 `--dir` 解析——用 `textbook-outline.txt` 这样的裸文件名，不要写仓库相对路径。
   ```bash
   python scripts/scan_materials.py --dir ./<bundle>/materials --out ./<bundle>/.build/materials-report.json --confirm-with ./<bundle>/materials/answers.json
   ```
4. 生成可纠正大纲：
   ```bash
   python scripts/build_skeleton.py --outline ./<bundle>/materials/outline.txt --source ./<bundle>/materials/outline.txt --out ./<bundle>/.build/skeleton.json --skip-exercise-lines
   ```
5. 在装了这个 skill 的 agent 里说 **"用 textbook-to-mentor 把我的教材做成导师"**，再问 **"机会成本是什么？"** agent 会按上面的编译器清单在对话里完成 Phase 2–3。

## 安装与进阶用法

一条命令就够（需 Node.js 22.20+）：

```bash
npx skills add chillchill416/textbook-to-mentor -g
```

### 离线脚本：只到 Phase 1

```bash
# 1. 扫描素材，产出权重建议（raw 报告）
python scripts/scan_materials.py --dir ./my-materials --out ./my-bundle/.build/materials-report.json

# 2. 生成可纠正的大纲（合成样例 <1 秒 / 17 节点；442 页扫描版真实教材试跑 137 节点 / 263 条边）
python scripts/build_skeleton.py --outline ./my-materials/outline.txt --source ./my-materials/outline.txt --out ./my-bundle/.build/skeleton.json

# 3. 校验：phase 1 的 bundle 可以 PASS；FAIL 通常意味着 Phase 0 未确认或缺 SKILL.md
python scripts/validate_bundle.py --bundle ./my-bundle
```

第 1–2 步只产出 `.build/` 目录。第 3 步在 LLM 编译器按上面的清单写完 Phase 2–3 文件之前**必然 FAIL**——这是"编译未完成"的正常信号，不是脚本 bug。

### 端到端可复现样例

```bash
bash scripts/rebuild_sample.sh
```

这条命令从 `examples/sample-materials/` 重建 `examples/sample-bundle/`（包括标题派生的节点 id），并跑完校验器。该 bundle 是 **Phase 2 中间态**（仍有 `skeleton_only` 卡），但能通过结构校验。扫描前后对照见 `examples/sample-materials/scan-report-raw.json`。

## 产物结构

```text
<book-slug>-mentor/
├── SKILL.md                    # 统一入口：回答协议 + 三角色路由
├── BUILD_MANIFEST.json         # 阶段状态 + 素材权重 + 审计
├── references/
│   ├── concept-graph.md        # Phase 1 可纠正大纲图（结构边，非依赖图）
│   └── syllabus.md             # 章节 ↔ 节点映射
├── nodes/<node-id>.md          # 先修 / 下游 / 易混 / 直觉 / 定位值
├── evaluations/
│   ├── link-questions.md       # 跨章节连线题
│   ├── feynman-prompts.md      # 费曼复述题 + 评分表
│   └── mastery.json            # 每节点掌握快照
└── .build/
    ├── materials-report.json   # Phase 0 产出
    └── skeleton.json           # Phase 1 产出（可纠正的章节大纲）
```

## 为什么教材是比商业书更好的素材

- 目录和章节顺序就是现成的先修关系，不用从零猜
- 小结和习题直接暴露作者认为重要的节点
- 课后题自带标准答案，是天然的评测集——不用自己造测试题
- 一个学科可以有多本教材，冲突之处正好可以显式化

代价是：商业书蒸馏常用的"原子化 skill"不变量在这里不成立。我们坚持的是**结构优先**——一个节点脱离了图就没有意义。

## 边界与红线

- 只处理用户自有的教材与课件；本仓库不分发教材原文
- **逐字引用合计 ≤25 字/节点**（所有引用证据加总），`one_liner` 必须原创。这是写作规则，靠人/agent 遵守——校验器不检查。
- 每个知识节点必须带定位值（页码 / 幻灯片号 / 目录行号 / 时间戳）；推断内容单独标记
- 不承诺成绩提升，不替代教师，不给考试答案以外的投机建议
- 教材本身有错的，标注"教材此处可能有误"，不 silently 传播

## 与生态的关系

本项目站在已有方法论的肩上：

- [textbook-anything](https://github.com/Alchemist-Jo/textbook-anything) — 先修追踪 + 关联习题，产出生成教材
- [cangjie-skill](https://github.com/kangarooking/cangjie-skill) — 长内容 → 原子化能力卡，提供了提取与验证的底座
- [nuwa-skill](https://github.com/alchaincyf/nuwa-skill) — 蒸馏人的思维方式
- [darwin-skill](https://github.com/alchaincyf/darwin-skill) — skill 的实跑盲评与棘轮机制

我们不做通用蒸馏器，也不做通用教学引擎。我们只做一件事：**把一套教材，变成一张能对话、能冲刺的知识网络。**

## 依赖

- **Python 3.8+** —— 三个脚本只用标准库
- **可选** `pypdf`（PDF）/ `python-pptx`（PPTX）—— 没有它们时这两类文件只探测不解析
- **Node.js 22.20+** —— 只用于 `npx skills add`
- 一个支持 Agent Skills 的 agent 客户端（Claude Code / Codex / Cursor 等）

## 路线图

- [x] v0.1 — MVP 骨架：SKILL.md + 四份协议 + 三个脚本 + 可校验样例
- [x] v0.2（部分）— 真实教材端到端：442 页扫描版教材产出 137 节点 / 263 条结构边；4 张代表性节点卡与跨章评测通过 147/147 项检查（见 [VERIFICATION.md](./VERIFICATION.md)）。137 节点全量补卡与**真人**限时突击仍待完成；模拟冲刺路径已跑通。
- [ ] v0.3 — **三个合成学科样例** + 一键安装（当前样例是 Phase 2 中间态，不是完成的 demo）
- [ ] v1.0 — 同学科多教材合并，冲突显式化

## 没有 skill 也能用

编译产物就是纯 Markdown + JSON。即使你不装 skill、或项目停更，`nodes/`、`references/concept-graph.md` 和 `references/syllabus.md` 依然可以直接当章节大纲和知识图看。装 skill 是为了四步回答、冲刺规划和验收题；文件本身留着就能离线复习。

## 给它一个 ⭐

这个项目想验证一件事：**备考工具不该只优化"怎么讲给你听"，该优化"怎么验你会不会"。** 如果你认同，Star 是最好的投票；如果你发现哪张卡讲错了，Issue 比 Star 更有价值。

发布文案与各平台可复制版本见 [LAUNCH_COPY.md](./LAUNCH_COPY.md)。

## License

MIT，对用户教材素材另有 NOTICE 例外——见 [LICENSE](./LICENSE)。
