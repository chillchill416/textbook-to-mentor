---
# 版权红线：本节点全部 relation_evidence 的逐字引用合计 ≤25 字，one_liner 必须原创。
# 这是写作规则，validate_bundle.py 不检查引用长度与原创性。id 由标题派生，不是顺序号。
id: <stable-slug>
title: <教材原术语>
locator:
  source: <指向真实存在的素材文件，如 examples/sample-materials/textbook-outline.txt>
  line: <目录行号 / page / slide / timestamp 任选其一，必须非空>
  kind: outline            # page | slide | timestamp | outline
one_liner: <能直接念出来的生活语言，不许复述教材定义>
exam_signal: medium        # high | medium | low | unknown
exam_evidence: <只写 AUTHORITATIVE 素材的课后题/例题/复习页/小结线索，不写出现次数>
status: enriched           # skeleton_only | enriched
inferred: false
prerequisites:
  - id: <node-id>
    why: <为什么理解它之前必须先懂这个>
    concept_locator: <概念出处：页码/行号/时间戳>
    relation_inferred: true
    relation_evidence: <仅当 relation_inferred: false 时必填：原文明示因果的句子 + 定位>
downstream:
  - id: <node-id>
    how: <它能推出什么>
    concept_locator: <概念出处>
    relation_inferred: true
    relation_evidence: <仅当 relation_inferred: false 时必填>
confusable:
  - id: <node-id>
    difference: <混在哪里，必须说清边界>
    concept_locator: <概念出处>
    relation_inferred: true
    relation_evidence: <仅当 relation_inferred: false 时必填>
connection_card:            # status: skeleton_only 且判为"可后补/可跳过"时必填
  one_liner: <一句话>
  inbound:
    id: <node-id>
    relation_inferred: true
  outbound:
    id: <node-id>
    relation_inferred: true
cycle_confirmed: true       # 仅当环形依赖经人工确认后填写
starting_point: true        # 仅起点节点且 prerequisites 留空时填写，正文"向上"段须写明这是起点
---

## 定位

<!-- 一句说清这个点在整张图的哪个位置：从哪来、分叉到哪 -->

## 向上

<!-- 为什么需要它。每条判断带定位；skeleton_only 节点不要写这一段 -->

## 向下

<!-- 它能推出什么。每条判断带定位；skeleton_only 节点不要写这一段 -->

## 横向

<!-- 最容易跟谁混，混在哪里。带定位；skeleton_only 节点不要写这一段 -->

## 考频信号

<!-- 冲刺模式追加：AUTHORITATIVE 素材里的课后题/例题/复习页/小结线索与可能考法；无线索标 unknown，不得据此跳章 -->
