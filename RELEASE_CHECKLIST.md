# 发布前清单

> **当前状态**：仓库尚未创建，`chillchill416/textbook-to-mentor` 公开访问返回 404，因此 README 中的安装命令 `npx skills add chillchill416/textbook-to-mentor -g` **暂时不可用**。按发布计划，命令文字保持不变并在 README 中标注了可用性；建仓并公开后即可生效。

按顺序完成以下五项：

## 1. 创建公开仓库

- 在 GitHub 创建 `chillchill416/textbook-to-mentor`，设为 **Public**（私有仓库无法被 `npx skills add` 匿名安装，也达不到 GitHub 影响力目标）。
- 把本地仓库推送到 `main` 分支；确认根目录有 `SKILL.md`（skills CLI 要求根目录或标准 skills/ 容器目录下有 SKILL.md）。
- 核验：`curl -s -o /dev/null -w '%{http_code}' https://api.github.com/repos/chillchill416/textbook-to-mentor` 应返回 `200`。

## 2. 验证安装命令能发现 1 个 skill

```bash
npx skills add chillchill416/textbook-to-mentor --list
```

预期输出包含：`Found 1 skill` → `textbook-to-mentor`。如发现 0 个或多个，先检查 SKILL.md 的 frontmatter 与仓库目录结构，不要发布。

再做一次真实全局安装验证（可在临时 HOME 中做，避免污染本机）：

```bash
npx skills add chillchill416/textbook-to-mentor -g -y
npx skills list
```

## 3. 确认 `.internal/` 不在安装包里

- 内部决策文档已移到工作区外的 `_internal_docs/POSITIONING.md`（不随本仓库发布），仓库内不应再有 `.internal/`。
- `npx skills add` 会复制整个 skill 目录（只排除 `metadata.json`、`.git/`、`__pycache__/`、`__pypackages__/`），**不要依赖 .npmignore**。
- 安装后核验：

```bash
find ~/.agents/skills/textbook-to-mentor -name 'POSITIONING.md' -o -name '.internal'
# 预期：无输出
```

## 4. 提交 skills.sh 收录

- 仓库公开且 `--list` 验证通过后，到 [skills.sh](https://skills.sh) 提交仓库地址 `chillchill416/textbook-to-mentor`。
- 确认目录页能展示该 skill 及第 2 步中的 description。

## 5. 挂 CI badge

- 确认 `.github/workflows/validate.yml` 在 `main` 上跑绿（三步：rebuild_sample.sh、validate_bundle.py、`npx --yes skills-ref validate .`）。
- 在 README 顶部加入 CI badge，指向 `https://github.com/chillchill416/textbook-to-mentor/actions/workflows/validate.yml/badge.svg`。

---

完成五项后，把本文件保留在仓库中作为发布记录；后续每次发版按此清单复核一遍。
