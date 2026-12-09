# 章节 ↔ 节点映射（演示样例）

> 本文件由 Phase 1 大纲生成，节点顺序来自 `textbook-outline.txt`。
> 目录行号即节点定位值；教材原文未随 skill 分发。

## 第1章 稀缺与选择

| 节点 | 标题 | 目录行 | 状态 |
|---|---|---|---|
| n2d7b591fb9 | 第1章 稀缺与选择 | 2 | skeleton_only |
| nb0f97bccd2 | 稀缺性 | 3 | enriched |
| nb5172a28fa | 机会成本 | 4 | enriched |
| nbec2111540 | 次优用途 | 5 | skeleton_only（连接卡） |
| n853c14522b | 沉没成本 | 6 | skeleton_only（连接卡） |
| n29563fac4f | 比较优势 | 7 | enriched |

## 第2章 需求与供给

| 节点 | 标题 | 目录行 | 状态 |
|---|---|---|---|
| nf47b08c8aa | 第2章 需求与供给 | 8 | skeleton_only |
| n74e9e27b99 | 需求定律 | 9 | enriched |
| n322c2416bc | 供给定律 | 10 | skeleton_only（连接卡） |
| ne0e3542c5f | 均衡价格 | 11 | enriched |

## 第3章 弹性

| 节点 | 标题 | 目录行 | 状态 |
|---|---|---|---|
| n54f44e3282 | 第3章 弹性 | 12 | skeleton_only |
| nf0d8b98e7b | 需求价格弹性 | 13 | enriched |
| n4c8bc40c4d | 收入弹性 | 14 | skeleton_only（连接卡） |

## 可后补 / 可跳过的节点

nbec2111540、n853c14522b、n322c2416bc、n4c8bc40c4d 保留极简连接卡（一句话 + 一条入边 + 一条出边），
仍可被跨章节连线题考到。主干贯通不等于删掉这些节点。

## 补充节点（教材未覆盖，考前补充）

以下 4 个节点**不在合成教材大纲里**，是考前补充而非教材内容；单列、不进主干、不提供考频信号。
概念出处统一指向 `references/supplemental-notes.md`（不是教材大纲）。

| 节点 | 标题 | 出处行 | 状态 | 用途 |
|---|---|---|---|---|
| n5739905c21 | 绝对优势 | 2 | supplemental | 与比较优势辨析（比生产率 vs 比放弃的代价） |
| n38077f682f | 需求变动 | 3 | supplemental | 与需求定律辨析（曲线平移 vs 沿曲线移动） |
| n8fc92d6748 | 弹性 vs 斜率 | 4 | supplemental | 澄清弹性是 %ΔQ/%ΔP 的无量纲比值，不是斜率 |
| ne6080aad38 | 无谓损失 | 5 | supplemental | L01 限定：演唱会固定供给、票已售罄时不存在 DWL |

> 说明：重建脚本在 Phase 1 生成骨架后把这 4 个节点合并进 `.build/skeleton.json`；
> 因此 `examples/sample-materials/textbook-outline.txt` 保持原样，不被补充内容污染。
