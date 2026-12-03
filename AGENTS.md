# agentic-uat 仓库规则

## 结构与镜像

- `skills/` 是两个技能的正本；`catalog/` 是逐字镜像（目录名随技能：ACG 用 `references/`，SUA 用 `reference/`）。修订两侧同步，内容逐字一致。
- 本机技能安装目录是部署副本：修订后必须回灌，三处（skills、catalog、部署）同版本同内容，禁止同号不同内容。

## 版本锁步

- `acceptance-contract-governance`（ACG，主版本 1）与 `simulated-user-acceptance`（SUA，主版本 3）的次版本与修订号恒等：ACG 1.x.y ↔ SUA 3.x.y；主版本各自独立。
- 任一技能的内容修订（含单侧小修）都在同一批次内双步进两技能版本，并在两份 changelog 置顶条目互注对应版本（「与 SUA x.y.z 同步」/「与 ACG x.y.z 同步」）。
- 版本落点每次全部更新：两个 `SKILL.md` frontmatter `metadata.version`、两份 changelog 置顶条目号、README 中英文版本行、`catalog/index.json`、`catalog/` 镜像。

## 常驻文件

- `SKILL.md` 正文行数与 frontmatter 字段限制按全局 AGENTS.md「文档治理通则」执行。
- frontmatter 书写格式不为压缩行数改写；改 `description` 或 `routing` 前先跑路由回归（train 与 held-out）。

## 提交

- 技能批次的提交信息：`acg <版本> + sua <版本>: <批名>`。
- `package.json` 的 npm 包版本独立演进；修改它或执行 `npm publish` 须 owner 当轮单独确认。
