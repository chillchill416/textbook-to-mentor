# 发布文案包 · textbook-to-mentor

> 给发布用的成品文案，全部可直接复制。口径以本文件为准，README / Release / 社交平台不得各自发挥。
> 最后核对：2026-12-09。发布前请再看一遍第 6 节「能说与不能说」。

---

## 1. 一句话定位（中 / 英）

**解决一个问题**：考前几天，教材几百页，看完合上书什么都说不出来，哪些必学全靠猜。
**做法**：把教材和课件变成一位考前导师——先砍出必学主干，再用费曼复述逼你亲口讲一遍。讲得出来，才算真会。

The problem: the exam is close, the textbook is long, and you can't say anything back with the book closed. What we built: a mentor skill that cuts the book to its must-learn backbone, then makes you explain every point out loud. If you can't say it, you don't know it yet.

---

## 2. 30 秒电梯陈述（面试 / 路演 / 与人安利用）

中文：

> 要解决的是这件事：考前几天，教材几百页，看完合上书什么都说不出来，也不知道哪些必学、哪些能放。我们做的 skill 把教材编译成一位导师：考前先按先修关系砍出必学/可后补/可跳过三档，几天走完主干；然后不检查你"看没看"，而是用费曼复述检查你"讲不讲得出来"——60 秒内把术语翻成人话、给生活类比、说清边界，3 分当场判。讲不出来就退回先修节点重来。我们用同济高数真实跑过模拟，137 节点、263 条结构边，跨 3 章的回答 14.6 秒给出，费曼那轮拿了 2/3。

English:

> The problem: an exam is close, the book is long, and students close it without being able to say anything back. This skill compiles a textbook into a mentor: it cuts the book into must-learn / catch-up / skippable so you can cover the backbone in days, then tests you with Feynman recitation instead of "did you read it". Explain the term in plain words, give an analogy, state the boundary — 60 seconds, scored out of 3. If you can't, it walks you back to the prerequisite. Simulated on a real 442-page calculus textbook: 137 nodes, 263 edges, a 3-chapter answer in 14.6 s, 2/3 on Feynman.

---

## 3. 面向群体（谁该用 / 谁不该用）

### 该用

| 人群 | 场景 | 他此刻的痛点 |
|---|---|---|
| **大学生 / 研究生（期末考、考研、专业课）** | 考前几天到两周，教材几百页，划重点靠猜 | "看完了但合上书讲不出来"，不知道哪些必须会、哪些可以放 |
| **时间紧的转专业 / 补先修者** | 一门新课要快速补齐，没有一学期时间 | 不知道从哪一章切入，按页码顺序读又太慢 |
| **想把课程做成可复用助教资产的人**（老师 / 助教 / 学习小组） | 同一门课每学期重复讲，想把教材沉淀成能对话的资产 | 讲义是静态的，学生问同一个点要重复答 |

### 不该用

- 想**按学期节奏慢慢学**、要完整教学体验的人——这是考前突击工具，不是网课。
- 想要**自动判分、成绩保证**的人——费曼和连线题按明确评分表判，但判分由 agent 按表执行 + 学生自评对照，不承诺任何分数提升。
- 手里**只有扫描版 PDF、又不愿手敲目录**的人——当前脚本只吃纯文本大纲；扫描版照目录手敲一份带 `@pN` 的标题即可，项目不附带 OCR 工具。

---

## 4. 核心优势（主打费曼）

### ★ 主推：费曼复述——把"看过"验成"会讲"

> **看懂不等于会讲。每道题 60 秒，讲给我听。**

费曼是这套 skill 的核心。现有备考工具大多在优化"怎么讲给你听"（苏格拉底式、诊断式、讲义溯源），我们反过来：**让你讲，当场按表打分**。

- 术语可以用，但**只堆术语直接 0 分**——必须翻译成生活语言
- 必须给一个**生活类比**
- 必须说清**边界**（它不是什么）
- 3 分制，60 秒只是提示不计分；讲不出来就**退回先修节点**重来，不硬推答案

对考前最有用的是：考前稀缺的不是"再看一遍"，而是**发现自己在哪一步其实是假懂**。一道费曼题 60 秒，假懂当场现形。真实模拟里，学生说"导数就是速度"，导师判 2/3——翻译和类比过关，但没说清"它不是函数值本身"，扣 1 分，并给出改进版。

### 支撑优势（四条，按重要性排）

1. **以点破面四步回答**：问任何一个点，先说它在整本书的什么位置，再向上（为什么需要它）、向下（能推出什么）、横向（最容易跟谁混），最后给一句能直接念出来的人话 + 出处。只解释这个点就结束，算不合格。
2. **考前分档 + 主干贯通**：按素材里的考核线索把节点分成必学 / 可后补 / 可跳过，各标风险；跳过的不是扔掉，每个留一张极简连接卡（一句话 + 一条入边 + 一条出边），仍可被跨章连线题考到。**突击是保底，贯通是加分。**
3. **两条验收，都指向"关系"而非"记忆"**：跨章节连线题（至少跨两章、调用两个以上节点、说出因果关系）+ 费曼复述。不做骨架默写，不做新情境综合题。
4. **溯源与不编造**：每个判断带定位值（页码 / 幻灯片号 / 目录行号 / 时间戳）；素材没写的因果标〔推断，可改〕；没补到细节的节点直说"这个点的细节还在补，我不能给你编一个解法"。

---

## 5. 创新点 / 和现有工具的分界（对外说法）

> 我们不声称这个赛道是空的，我们声称**交付物不同**。

- 别人把教材变成一本新教材或一个能检索的知识库；我们变成一位能对话、能冲刺、能验收的导师。
- 别人优化教学法（怎么讲得更好）；我们优化知识结构本身（这张图对不对、全不全、每个点坐在哪）。
- 别人用习题正确率判断掌握；我们用费曼复述 + 跨章连线判断——能不能讲出来、能不能把两章连起来，比选对答案更难伪装。

技术上的两个小创新（可讲，别夸大）：
- **标题派生稳定 id**：节点 id 由标题哈希派生（`n` + sha1 前 10 位），大纲里插一行不会让后面所有节点改号。
- **可纠正大纲优先**：Phase 1 只给候选节点和候选结构边，先给人看、让人改；真实的依赖边到 Phase 2 逐条补证据才写进正式图。没有出处的边不进正式图。

---

## 6. 能说与不能说（发布前必读）

### 能说（有据可查）

- "基于同济《高等数学》第七版上册（442 页扫描版）完成**模拟测试**"
- "编译出 137 节点 / 263 条结构边，无环"
- "跨 3 章、带 6 处页码定位的回答，**14.6 秒**给出（真实墙钟计时，含推理与工具耗时）"
- "冲刺分档、费曼评分、未补节点不编造三类场景按协议跑通；费曼模拟得分 **2/3**"
- "结构校验 147 PASS / 0 FAIL；样例 321 PASS / 0 FAIL（见 VERIFICATION.md）"

### 不能说（说了就是硬伤）

- ❌ "真人实测 / 学生实测 / 用户验证"——**是 agent 扮演学生的模拟**，不是真人受试。
- ❌ "提高成绩 / 保过 / 一定掌握"——不承诺任何成绩结果。
- ❌ "自动判分 / 机器评分"——校验器只查**结构**（字段、边、题型文件存在），**不查回答质量、不查溯源内容是否正确、不查引用长度**。费曼和连线题的评分由 agent 按表执行 + 学生自评对照。
- ❌ "直接支持 PDF / PPT / 视频"——当前脚本只从**纯文本大纲**抽章节；PDF/PPTX/视频只探测不解析。扫描版 PDF 需照目录手敲带 `@pN` 的大纲。
- ❌ "137 个知识点都补完了"——只补了 **4 张代表性节点卡**，其余仍是骨架状态。
- ❌ "页码精确核对过"——页码来自目录 OCR，属 **B 级**，个别待对照原书。
- ❌ "完全消除幻觉"——无出处的边标推断，未补细节的节点会拒答，但这不等于零错误。

### 推荐统一表述

> 基于同济《高等数学》第七版上册（442 页扫描版）完成模拟测试：137 节点 / 263 结构边，跨 3 章回答 14.6 秒给出，费曼与冲刺协议按规则跑通。**这是 agent 模拟，不是真人实测**；含教材目录的详细记录不随仓库分发。

---

## 7. GitHub 仓库字段

- **Repository name**：`textbook-to-mentor`
- **Description（About，≤350 字符）**：

```
Turn a textbook into an exam-ready mentor skill. Cuts the book to a must-learn backbone, then tests you with Feynman recitation: explain it in plain words, give an analogy, state the boundary. One point, whole map.
```

- **Topics（最多 20 个，按搜索价值排序）**：

```
agent-skills, education, exam-prep, feynman-technique, study-tools, knowledge-graph, learning, skill, textbook, study-mentor,考前突击, 费曼学习法
```

> 注：中文 topic 在 GitHub 上搜索价值有限，但有利于中文用户发现；如介意可只留英文。

- **Website**：留空或指向本仓库 README。

---

## 8. Release v0.2.0 正文

```markdown
## 把教材变成考前导师，v0.2.0

考前几天，教材几百页，看完合上书什么都说不出来，哪些必学全靠猜。

这个项目给它一份教材/课件大纲，编译成一位导师 skill：
考前先按先修关系砍出必学 / 可后补 / 可跳过三档，几天走完主干；
然后用**费曼复述**验你到底会不会——60 秒讲出来，翻译成人话、给生活类比、说清边界，3 分当场判；
讲不出来就退回先修节点重来。

问任何一个点，走四步：定位 → 向上/向下/横向 → 一句话直觉 → 溯源。
跳过的节点留极简连接卡，仍可被跨章连线题考到。突击是保底，贯通是加分。

### 这次更新
- 真实教材端到端：同济《高等数学》第七版上册（442 页扫描版）→ 137 节点 / 263 结构边，模拟跨 3 章回答 14.6 秒，费曼 2/3
- 扫描版 PDF 识别（`needs_ocr`）与大纲 `@pN` 页码标记，137/137 节点带书页码
- 起点节点允许无先修（不再造假边）、Phase 2 支持分批补卡
- 修复 9 处数学表述错误（积分上限函数导数的连续性前提、ε-X 等）
- 新增脱敏验证摘要 VERIFICATION.md；样例 321 PASS，真实 bundle 147 PASS
- 统一入口版本升至 0.2.0

### 诚实边界
这是 agent 模拟，不是真人实测；137 节点中 4 张补完细节；页码来自目录 OCR（B 级）待核对。
当前脚本只吃纯文本大纲，扫描版 PDF 照目录手敲一份带 `@pN` 的标题即可。

安装：`npx skills add chillchill416/textbook-to-mentor -g`
文档：[README](./README.md) · [中文](./README.zh-CN.md) · [验证摘要](./VERIFICATION.md)
```

---

## 9. 社交平台文案

### X / Twitter（英文，主推）

```
Post 1 — the problem:
The exam is close, the book is long, and students close it without being able to say anything back.

We built a skill for that. 🧵

Post 2 — the idea:
Feed it a textbook outline. It compiles a mentor that:
• cuts the book into must-learn / catch-up / skippable
• answers any point in 4 moves (locate → up/down/sideways → one-line intuition → source)
• then makes YOU explain it back — Feynman style, 60s, scored /3

If you can't say it, it walks you back to the prerequisite.

Post 3 — the proof + ask:
Simulated on a real 442-page calculus textbook: 137 nodes, 263 edges, a 3-chapter answer in 14.6s. Feynman scored 2/3 — it caught a real misconception.

Agent simulation, not a human study.

If this idea helps you, a star would mean a lot:
github.com/chillchill416/textbook-to-mentor

#AgentSkills #Education #FeynmanTechnique #ExamPrep
```

### 小红书 / 即刻（中文，面向国内学生）

```
标题：考前几天别再从第 1 页读到第 500 页了

正文：
考前几天，教材几百页，看完合上书什么都说不出来，哪些必学全靠猜。

做了个东西解决这个问题：把教材变成一个考前导师 skill。它干两件事：
1️⃣ 先帮你砍：按先修关系把整本书分成必学 / 可后补 / 可跳过，几天走完主干
2️⃣ 再逼你讲：费曼复述，60 秒把术语翻成人话 + 生活类比 + 说清边界，3 分当场判

最关键的是第二件事。看懂不等于会讲。考前真正要找的，是那些"我以为我会了"的点——一道费曼题就能让它现形。

讲不出来？它会退回先修节点，不硬推答案。

拿同济高数真实跑过模拟：137 个知识点、263 条关系，跨 3 章的回答 14.6 秒，费曼那轮拿了 2/3（没说清边界，扣 1 分）。说明它是真的在查，不是在夸。

说清楚：这是 agent 模拟，不是真人实测；目前只补了 4 张示范卡，脚本只吃纯文本大纲。

感兴趣可以去 GitHub 点个 star，让更多同学看到：
chillchill416/textbook-to-mentor

#考前突击 #费曼学习法 #高数 #AI工具 #学习方法
```

### 朋友圈 / 微信群（中文短版）

```
考前几天教材几百页，看完合上书讲不出来，哪些必学全靠猜——做了个 skill 解决这个问题：把教材变成导师，先砍出必学主干，再用费曼复述逼你亲口讲一遍，讲不出来退回先修重来。
拿同济高数跑了个模拟，137 个知识点、跨 3 章回答 14.6 秒，费曼那轮 2/3。
是 agent 模拟不是真人实测，先把话说前面。感兴趣 GitHub 搜 textbook-to-mentor，有帮助的话点个 star 🙏
```

### Hacker News / Reddit（标题 + 首句）

```
标题（Show HN）：Show HN: I compiled a 442-page calculus textbook into an exam-prep mentor skill

首句：
Before an exam, students read hundreds of pages and still can't explain anything with the book closed. This skill compiles the textbook into a mentor: it cuts the book into must-learn / catch-up / skippable, then uses Feynman recitation (explain it in plain words + analogy + boundary, 60s, scored /3) to find the points you only think you know. Simulated on the real textbook: 137 nodes, 263 edges, 14.6s cross-chapter answer. Agent simulation, not a human study.
```

---

## 10. Star 引导语（README 内 / 成功后提示）

README 顶部短版（跟在安装命令后）：

> **如果"讲得出来才算会"这个思路戳到你了，点个 ⭐** —— 让更多考前的人看到它。

README 末尾长版：

> 这个项目想验证一件事：**备考工具不该只优化"怎么讲给你听"，该优化"怎么验你会不会"。** 如果你认同，Star 是最好的投票；如果你发现哪张卡讲错了，Issue 比 Star 更有价值。

对话中成功后提示（写进 SKILL.md 的行为，不要每次都念）：

> 只在用户明确说"有用 / 帮到了 / 谢谢"时回一句"如果顺手，去 GitHub 点个 Star 就能让更多人看到"，其余时候不主动要。

---

## 11. 发布顺序（给老板）

1. 建仓 `chillchill416/textbook-to-mentor`，设为 Public，填第 7 节字段
2. 本地跑 `bash scripts/rebuild_sample.sh` + `python scripts/validate_bundle.py --bundle examples/sample-bundle`，确认 321 PASS
3. push 后确认 GitHub Actions（`.github/workflows/validate.yml`）绿
4. 创建 Release v0.2.0，贴第 8 节正文
5. 先发 X + 小红书（第 9 节），观察 24 小时；再发 HN / Reddit（英文社区对"模拟不是真人"这一点敏感，措辞别改）
6. 有人来问时，直接用第 6 节「推荐统一表述」回答，不要临场加码
