---
id: nf0d8b98e7b
title: 需求价格弹性
locator:
  source: examples/sample-materials/textbook-outline.txt
  line: 13
  kind: outline
one_liner: 涨价 1%，需求量掉百分之几
exam_signal: unknown
exam_evidence: 大纲末尾仅有通用习题/答案段，无章节级考核线索，无法据此判定考频（属推断，可改）
status: enriched
inferred: false
prerequisites:
  - id: n74e9e27b99
    why: 需求定律给出方向，弹性给出幅度
    concept_locator: outline L9
    relation_inferred: true
downstream:
  - id: n8fc92d6748
    how: 学弹性时必须区分弹性与斜率（补充节点，教材未覆盖）
    concept_locator: references/supplemental-notes.md L4（补充节点，教材未覆盖）
    relation_inferred: true
confusable:
  - id: n4c8bc40c4d
    difference: 价格弹性对价格变，收入弹性对收入变；二者并列，不是先后依赖
    concept_locator: outline L13-L14
    relation_inferred: true
  - id: n8fc92d6748
    difference: 弹性是 %ΔQ/%ΔP 的无量纲比值，斜率是 ΔP/ΔQ；线性需求曲线斜率恒定而弹性处处不同
    concept_locator: references/supplemental-notes.md L4（补充节点，教材未覆盖）
    relation_inferred: true
---

## 定位

第3章，目录第 13 行。

## 向上

建立在需求定律（n74e9e27b99）之上。

## 向下

接"弹性与斜率"（n8fc92d6748，补充节点）：弹性不是斜率，曲线更平坦不等于弹性更大；线性需求曲线斜率恒定而弹性处处不同。收入弹性（n4c8bc40c4d）是并列应用，不是从价格弹性推出。

## 横向

跟收入弹性（n4c8bc40c4d）区分自变量；跟"弹性 vs 斜率"（n8fc92d6748）区分比值与斜率。

## 考频信号

unknown。大纲末尾仅有通用习题/答案段，没有章节级考核线索，无法据此判定考频；未使用讲义的出现次数。此为推断，可改。
