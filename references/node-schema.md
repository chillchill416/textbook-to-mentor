# 知识节点 Schema

> 一个节点脱离了图就没有意义。这是本项目和原子化 skill 的根本分界线。
> 溯源分两类：**概念出处**证明概念在素材里的位置，**关系出处**证明两个概念之间的因果 / 依赖关系。概念出处不能代替关系出处。

## 节点文件结构

`nodes/<id>.md`，正文用 Markdown，机器可读字段放 YAML frontmatter。

```yaml
---
id: opportunity-cost
title: 机会成本
locator:
  source: principles-of-economics.pdf   # 必须指向真实存在的文件
  page: 32
  kind: page            # page | slide | timestamp | outline
one_liner: 你放弃掉的那条最好的路本来能给你什么
exam_signal: high        # high | medium | low | unknown
exam_evidence: 课后题 P45 第 3 题；例题 P33   # 只写 AUTHORITATIVE 素材的考核线索，不写出现次数
status: enriched         # skeleton_only | enriched | supplemental
inferred: false
prerequisites:
  - id: scarcity
    why: 资源稀缺才会迫使选择，选择才有放弃
    concept_locator: p.28-31
    relation_evidence: "P30：正因为资源有限，人们必须在各种用途之间做出选择"
    relation_inferred: false    # 原文明示因果，才转实线
downstream:
  - id: comparative-advantage
    how: 谁放弃得更少谁就该专门做
    concept_locator: p.45
    relation_evidence: null      # 教材未明示因果
    relation_inferred: true      # 默认推断，不进正式图
confusable:
  - id: sunk-cost
    difference: 沉没成本已付出且收不回，机会成本是放弃掉的最佳替代
    concept_locator: p.33
    relation_evidence: "P33：沉没成本不参与当前决策的选择"
    relation_inferred: false
connection_card:                # status: skeleton_only 且判为"可后补 / 可跳过"时必填
  one_liner: 你放弃掉的那条最好的路本来能给你什么
  inbound:  {id: scarcity, relation_inferred: true}
  outbound: {id: comparative-advantage, relation_inferred: true}
---
```

### supplemental 节点（补充节点，教材未覆盖）

```yaml
---
id: n5739905c21
title: 绝对优势
locator:
  source: references/supplemental-notes.md   # 指向真实存在的补充笔记，不改教材大纲
  line: 2
  kind: outline
status: supplemental
supplemental: true
inferred: true
one_liner: 谁干同样的活产出更多，谁就有绝对优势
---
```

补充节点是**考前补充，不是教材内容**：不进主干、不提供考频信号、不声称出自教材大纲。
它们必须写在 `examples/sample-source/nodes/`，由 `rebuild_sample.sh` 在 Phase 1 之后合并进 `.build/skeleton.json`，
并在 `syllabus.md` 单列"补充节点（教材未覆盖）"一节。`status: supplemental` 的卡不要求 `exam_signal` /
`prerequisites` / `downstream` / `confusable`，但仍必须有真实 `locator`。

## 字段要求

| 字段 | 必需 | 规则 |
|---|---|---|
| `id` | 是 | 由标题派生的稳定 slug（10 位 hex），全包唯一，编译后不改名；必须与该卡文件名及 `.build/skeleton.json` 中的节点一致 |
| `title` | 是 | 教材原术语，不自造 |
| `locator` | 是 | 必须有 `source` + 定位值，且 `source` 指向**真实存在**的文件；找不到就写 `null` 并标 `inferred: true` |
| `one_liner` | Phase 2 / 连接卡 | 用生活语言，能直接念出来；不允许复述教材定义 |
| `exam_signal` | Phase 2 | 必须配 `exam_evidence` 写考核线索依据；**出现次数不算依据**，不允许裸标 high |
| `prerequisites` | Phase 2 | 每项带 `why` + `concept_locator` + `relation_inferred`，明示因果时才填 `relation_evidence`；**教材起点节点允许为空**，但必须同时写 `starting_point: true` 并在正文"向上"段写明这是起点，禁止为凑字段编造先修 |
| `starting_point` | 条件 | 仅起点节点填空 prerequisites 时写 `true`；普通节点不写 |
| `downstream` | Phase 2 | 每项带 `how` + `concept_locator` + `relation_inferred`，规则同上 |
| `confusable` | Phase 2 | 每项必须说清"混在哪里"，不能只列名字；带 `concept_locator` + `relation_inferred` |
| `connection_card` | 跳过节点 | 被判"可后补 / 可跳过"的 `skeleton_only` 节点必填：一句话 + 一条入边 + 一条出边 |
| `status` | 是 | `skeleton_only` 时上述 Phase 2 字段可缺省；`supplemental` 表示教材未覆盖的考前补充，不要求 Phase 2 字段；不得假装已补全 |
| `inferred` | 是 | 任一字段无出处即为 true |
| `cycle_confirmed` | 条件 | 环形依赖经人工确认后才写 `true` |

## 版权红线：逐字引用 ≤25 字/节点（合计）

- 口径：**该节点全部 `relation_evidence` 中逐字引用合计 ≤25 字**，不是每条 ≤25 字。`one_liner` 必须原创，不得复述教材定义。
- 这是**写作规则，靠写卡人 / agent 遵守**；`validate_bundle.py` 只查结构，**不检查**引用长度或原创性。
- 反例：`one_liner: "成本是商品生产者所放弃的使用价值中最高的那一项"` —— 照抄教材定义，超 25 字且非原创。
- 反例：一个节点里三条 `relation_evidence` 各 20 字，合计 60 字 —— 超合计上限。
- 正例：`one_liner: "你放弃掉的那条最好的路本来能给你什么"` —— 原创生活语言，且保留"最好"这一限定；`relation_evidence` 只摘原文明示因果的短句并带定位。

## 边的规则（概念出处 ≠ 关系出处）

1. **概念出处** `concept_locator`：只证明该概念在素材的哪个位置出现，填页码 / 幻灯片号 / 目录行号 / 时间戳即可。
2. **关系出处** `relation_evidence`：必须引用原文中明示"A 导致 / 前提是 B / A 是 B 的基础"等因果句，并带定位。只有它才能把边从推断转成实线。
3. **关系边默认 `relation_inferred: true`**：教材没有明示因果时，即便两概念出现在同一页、即便关系在常识上成立，也保持 `true`，不进正式图（Mermaid 中只用虚线表示）。
4. **禁止用概念出处冒充关系出处**：只写 `evidence: p.28-31` 这样的页码范围，不足以证明"A 是 B 的先修"，一律按推断处理。
5. 环形依赖禁止自动接受，必须人工确认后在 frontmatter 标 `cycle_confirmed: true`。
6. 边的方向统一是"先修 → 下游"；横向易混用 `confusable`，不塞进依赖边。
7. `source` 指向的文件必须真实存在。校验器已加严：会检查 `locator.source` 指向真实文件、节点 `id` 与文件名一致且与骨架节点对应、节点 `title` 与骨架一致；但仍不检查定位值能否在素材中解析，写卡人仍有义务自行核对。

## 页码从哪来：`@pN` 标记

Phase 1 的大纲行可以写 `1.1 第一节 映射与函数 @p1`：`build_skeleton.py` 会把 `@p1` 剥出标题，写进 `locator.page: 1` 与 `locator.kind: page`。没有标记的节点 `locator.page` 为 `null`，只能停在 `skeleton_only`，不得伪装成已溯源。

扫描版教材的页码通常来自目录 OCR，属于 **B 级数据**：写卡时要在文件里注明"目录 OCR，需对照原书核对"，不能把 OCR 页码当 A 级事实。真实教材试跑中 137/137 节点带上了页码，其中个别页码需要人工核对。

## 正文模板

见 `templates/node.md`。正文按固定四段写：定位 / 向上 / 向下 / 横向，对应回答协议。`skeleton_only` 节点只保留"定位（仅已知出处）+ 一句话直觉"，不编造向上 / 向下 / 横向；被判跳过的节点另按 `connection_card` 给出极简连接，仍可被跨章节连线题考到。
