# agentic-uat 仓库规则

## 结构与镜像

- `skills/` 是两个技能的正本；`catalog/` 是逐字镜像（目录名随技能：ACG 用 `references/`，SUA 用 `reference/`）。任何修订两侧同步、内容逐字一致。
- 本机技能安装目录（如 OpenCode 的 skills 目录）是部署副本：发布修订后必须回灌/下发，三处（skills、catalog、部署）同版本必须同内容，禁止同号不同内容。

## 版本锁步（owner 2026-12-03 立）

- `acceptance-contract-governance`（ACG，主版本 1）与 `simulated-user-acceptance`（SUA，主版本 3）的**次版本+修订号恒等**：ACG 1.x.y ↔ SUA 3.x.y（如 1.12.0 ↔ 3.12.0）；主版本各自独立，不要求相等。
- 任一技能的内容修订（含单侧小修）都在同一批次内**双步进**两技能版本，并在两份 changelog 置顶条目互注对应版本（「与 SUA x.y.z 同步」/「与 ACG x.y.z 同步」）；禁止单侧独走造成后两位脱钩。
- 版本落点清单，每次发布全部更新：两个 `SKILL.md` frontmatter `metadata.version`、两份 changelog 置顶条目号、README 中英文版本行、`catalog/index.json`、`catalog/` 镜像。

## 常驻体量闸（2026-12-03 改定）

- 技能 `SKILL.md` 正文行数与 frontmatter 字段级限制（`name`、`description` 字符数）的口径在全局 AGENTS.md「文档治理通则·体量闸」，由主校验器机验；正文行数上限是 owner 经验值，本仓库不复制数字，避免双源。
- frontmatter 书写格式是 GitHub 渲染与路由评测（train 与 held-out）的既定结果，不为例行瘦身改写；改 `description`/`routing` 须先跑路由回归。

## 提交

- 提交信息沿用既有形态：`acg <版本> + sua <版本>: <批名>`。
- `package.json` 的 npm 包版本独立演进，修改它及执行 `npm publish` 须 owner 当轮单独确认。
