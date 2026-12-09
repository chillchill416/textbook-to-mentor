# 概念大纲图（演示样例）

> Phase 1 产出的是**可纠正的章节大纲**，不是依赖图。
> 虚线均为结构边：contains（包含）/ order（同级顺序）；真正的依赖边须在 Phase 2 补上关系出处后生成。
> 本图为合成样例，不来自任何真实教材。

```mermaid
flowchart TD
  n2d7b591fb9["第1章 稀缺与选择"]
  nb0f97bccd2["稀缺性"]
  nb5172a28fa["机会成本"]
  nbec2111540["次优用途"]
  n853c14522b["沉没成本"]
  n29563fac4f["比较优势"]
  nf47b08c8aa["第2章 需求与供给"]
  n74e9e27b99["需求定律"]
  n322c2416bc["供给定律"]
  ne0e3542c5f["均衡价格"]
  n54f44e3282["第3章 弹性"]
  nf0d8b98e7b["需求价格弹性"]
  n4c8bc40c4d["收入弹性"]
  n38077f682f["需求变动"]
  n5739905c21["绝对优势"]
  n8fc92d6748["弹性 vs 斜率"]
  ne6080aad38["无谓损失"]
  n2d7b591fb9 -.->|nesting| nb0f97bccd2
  n2d7b591fb9 -.->|nesting| nb5172a28fa
  nb5172a28fa -.->|nesting| nbec2111540
  nb5172a28fa -.->|nesting| n853c14522b
  n2d7b591fb9 -.->|nesting| n29563fac4f
  nf47b08c8aa -.->|nesting| n74e9e27b99
  nf47b08c8aa -.->|nesting| n322c2416bc
  nf47b08c8aa -.->|nesting| ne0e3542c5f
  n54f44e3282 -.->|nesting| nf0d8b98e7b
  n54f44e3282 -.->|nesting| n4c8bc40c4d
  n2d7b591fb9 -.->|chapter_order| nf47b08c8aa
  nf47b08c8aa -.->|chapter_order| n54f44e3282
  nb0f97bccd2 -.->|chapter_order| nb5172a28fa
  nb5172a28fa -.->|chapter_order| n29563fac4f
  n29563fac4f -.->|chapter_order| n74e9e27b99
  n74e9e27b99 -.->|chapter_order| n322c2416bc
  n322c2416bc -.->|chapter_order| ne0e3542c5f
  ne0e3542c5f -.->|chapter_order| nf0d8b98e7b
  nf0d8b98e7b -.->|chapter_order| n4c8bc40c4d
  nbec2111540 -.->|chapter_order| n853c14522b
```
