---
name: acceptance-contract-governance
description: "Use when 交付物是测试验收文档：生成、修订或评审块级/全域 UAT 任务书、验收点表与覆盖对账（四活源、需求归宿四桶），或治理验收契约（29119-3 拆分、历史污染清理）。模块名→块级任务书；全项目/全域/全流程→全域轮。仅用于生成、修订、评审与治理，不用于执行测试。"
license: MIT
compatibility: "Requires filesystem access for .tmp and tests/plans, read access to PRD/design/contract/source, git metadata when available, and network access to the authorized test environment. Executors need a real UI/API channel and a visible browser or foreground desktop window when graphical display is available; credentials must come from a secret source."
metadata:
  version: "1.16.6"
  author: "linjz"
  platforms: "linux, macos, windows"
  tags: "qa, uat, acceptance, contract, test-plan, governance"
  category: "qa, uat, test-plan"
  routing:
    intents: "generate, revise"
    artifacts: "acceptance-contract, test-task-book, test-plan, coverage-report"
    examples:
      - 生成一份全项目测试任务书（全域轮）
      - 生成模拟用户验收测试任务书
      - 给这个模块安排测试任务（块级）
      - 修订现有任务书并补齐覆盖
      - 这份任务书的验收点够不够全
      - 验收契约体检与历史污染清理
      - generate a UAT task book for this module
      - generate a full-project acceptance task book
      - review whether the acceptance points are complete
    cues:
      - 任务书
      - 任务指令
      - 测试计划
      - 测试任务
      - 验收契约
      - 验收点
      - UAT
      - 全域
      - 够不够全
      - 缺陷台账
      - task book
      - test task book
      - acceptance contract
      - generate a task book
      - generate a UAT task book
      - generate a full-project acceptance task book
      - review the acceptance points
      - review whether the acceptance points
      - acceptance points
      - acceptance tests
      - test plan
      - 输出测试任务书
      - 验收任务书
    negative_examples:
      # 执行路由归 simulated-user-acceptance——本技能只管生成与治理
      #（执行这份任务书/跑一遍=eval 实证专证据，不可裁）
      - 执行任务书
      - 执行这份任务书
      - 按任务书执行
      - 跑任务书
      - 跑一遍
      - 返回执行结果
      # 技能自身维护请求对 ACG 降权，不是全局禁用；OpenCode 等元技能仍可路由，混合任务按主动作选择主技能
      - 修订技能
      - 技能评审
      - revise the skill
      - execute the task book
      - run the acceptance tests
      # 域外请求（翻译成英文=heldout 实证专证据，不可裁）
      - 翻译成英文
      - translate into English
      - translate the task book into English
      - 把任务书翻译成英文
---
# 验收契约与测试任务书治理（Acceptance Contract Governance）

**核心目标**：把「测什么」变成**一份自包含的 UAT 任务书——85% 篇幅聚焦业务主菜，任意执行者拿到即可直接执行**：执行者不依赖特定技能，代入真实用户角色模型，从真实入口连续走完业务旅程，一口气测到底，按可见结果判定。

> **术语定义**：真实用户角色模型是描述人类用户或机器调用方的身份、权限、业务目标、使用情境与成功标准的组合，简称「用户角色」；它不等于单纯的权限角色或登录账户。

**两条定位红线**：
- **生成模式（主）**：只产出 1 份自包含任务书，交付即完成（**生成单 ≠ 执行单**）。模块名用 `assets/task-instruction.md`；全项目、全域、全流程或范围不明用 `assets/project-instruction.md`。
- **治理模式（辅）**：仅当指令含「验收契约」锚时启用，对既有常驻主契约体检、清历史污染、按 29119-3 做三层四件套拆分（见 `references/pollution-taxonomy.md`）。

> **流程与分工**：§1 定目标、深读活源、建底稿 → §2 六步生成 → §3 五项自检后交付。主文只保留规则所有权与硬门禁；操作细节按 §4 必读，任务书必须完整内联模板，不因主文压缩增加运行时外部指针。

## 1 前置确认与活源深读（反模板先行、反浅侦察）

1. **目标、快照与模板**：多项目先枚举匹配，仍有 ≥2 个候选且用户未点名时，按路由协议一轮最多 3 问（业务语言、≤3 选项、含默认项）。生成前实测 VCS 状态与 diff；无 VCS 记 mtime，离线记日期，头部写可解析 commit 短号或日期。落笔前必须 `read` 块级模板（全域再读全域模板）及项目 `tests/测试说明.md`、`tests/playbooks/`，同时抽取允许写入的路径、内容类型与禁止事项，禁凭会话记忆仿写旧骨架。
2. **素材自挖与历史隔离**：现状素材不向用户要清单。历史派生素材仅可读点名的缺陷台账镜像（修复状态、首现时间、编号）、跨轮遗留和 `tests/fixtures/`（AI 类 golden set）；`tests/plans/`、`tests/reports/` 目录级禁读，仅头部点名的台账与遗留例外，其他报告不打开，零实例残留，不沿用旧域骨架或点数上限。
3. **正文深读与独立底稿**：只列文件名、大小或 Mapping 数不算侦察。必须打开 PRD、设计、接口规范及前后端源码，抽齐六类规格单元——查询筛选与列表规则、实体字段、层次状态与操作、公共头与请求参数、响应结构、业务枚举与状态值域全集——写入 `.tmp/req-ledger-<topic>-<date>.md`（`REQ-ID` + 精确章节/表号/行号），底稿留 `.tmp/` 推导抽查，不塞入正文。同步盘点造数通道（页面/API/CLI 三选一，禁写「没找到」）与未核实假设 ASM；无 PRD 时按 `references/source-reconciliation.md` §4 区分有设计与设计均缺，不回退历史基底。

## 2 生成工作流（六步）

1. **场景建模与控件计划**：按真实业务目标为每个 S-ID 写透八要素——用户角色/账户别名、动机目标、真实入口、连续基本流、适用备选流、异常流与恢复、跨角色交接、最终可见结果——并建场景-AC 矩阵。顺序综合风险与依赖，AC 队列只作覆盖索引；禁止 `G-DOM`/管理员场景吞并整域；G0/S0 逐页走完涉验页面与控件并写四栏笔记，不设时长上限。每个控件给稳定 `control_id`，筛选、按钮、分页档位、弹窗确认/取消、行操作分别列示，P 按唯一 ID 计数；全域补齐全部侦察路由与长尾管理页。
2. **十一维事前加钻**：D1 永远先行，按 `references/test-depth-dimensions.md` 对底稿逐维派生增量断言，禁止事后贴标签。B 点原子化并挂 AC，任一子项未执行或缺主证不计完成；条件 ≥4 用 Pairwise 且标非穷尽，高风险拒绝格全做，未选组合记残余。以 `references/exception-baseline.md` 为底座，从源码与文档提炼项目特异变异假设写入任务书 §4.3。
3. **AC 推导与入口实证**：产品 AC 首令牌互斥 `[UI]`（GUI/TUI/CLI 与严格准入的 `HUMAN_API`）或 `[MACHINE]`（真实机器调用方 + 自有凭据 + 公开契约）；界面配置与接口判定拆分，纯文档对账用独立 `AUDIT-ID`。HUMAN_API 仅限公开交付给人类技术用户的日常非界面 API，内部管理接口、抓包重放、造数排障接口不算；GUI 可达必须走 GUI。主表逐行写实路由/控件/通道或端点 DTO，禁止「其余同构/同上/略」；生成期实证不抵扣执行期动作与主证。
   - GUI 硬判据控件以目标构建实测渲染为锚，只有同版生效源码分支时标源码推断入 ASM；注释、下线、不可达分支不作必点判据，动态显隐按角色与前置实测。负向接口区分框架拦截与业务校验，公开契约承诺的特定业务码精确断言，未核实推测码入 ASM 或用拒绝写入、无脏数据等行为作锚。全域沿用公共主表字段，负向挂正向基线，并完整内联公共 §1、§2、§4、§5、§6。
4. **判据、冲突与编号**：模糊词量化进判据表或标人工判定（AI 类 golden set），任务书/设计/接口三方对齐。四条红线：①UI 判据不得由接口上限/默认值外推；②建议/可选不得独立 FAIL；③不做项不得外推为必须存在；④同一 AC 不得豁免与强制并存。多版本以最新业务版本为主，冲突按有效源冲突→HOLD、实现偏离→FAIL、旧版过时→按新版、真值未明→ASM、任务书外推→返工，需求四桶、冲突登记与 AC 状态一致。AC-ID 续号或开新域 `AC-<域>-###`，未修缺陷标 `⛔` 链台账编号，不复制流动状态。
5. **自包含执行规程与回写分域**：写清广域前置与开局一次清障；账号、夹具、阈值、控制台、大数据量均给通道、输入、授权、影响上限、清理与证据，标「已实测」或「源码推断」。已记录通道与绕行办法原样带入并加备用通道；「可创建/预置/数据不足记 ◐」不算通道，未落实列启动前专项前置，禁设「资源不可用则记 `⛔`/`◐`」出口，只能写现场构造通道。
   - **放权与安全**：测试环境声明内可逆写入、造数与清场先干后记；全局配置用后立即恢复并在下一独立 AC 前回读；优雅重启须预批，生产、明文密钥、裸杀、共享删除、改代码 git 永不碰。有显示环境优先可见窗口，开局/换驱动/换窗口/重连做探针，`headless=False` 不算证据；GUI 主证为关联窗口的判定截图，DOM 只作辅证，禁静默无头和批脚本退出码代判。
   - **最小执行协议**：完整内联模板 §5——不可中断、场景顺序队列与单行日志、队列清零前不停、动作直连、开局纪律与清障放权、真实执行与主证、输出摘要与 `OBSERVE`、状态三问、FAIL 反证、缺陷可复现、终报清场与收口；不建平行账本，不中途出报告，运行时外部规范指针为 0。
   - **回写分域**：正式产物按任务书与报告目录落盘；未关闭项、复测入口及仅供下轮的经验默认只追加 `.tmp/uat-cross-round-backlog-<topic>-<date>.md`；项目长期知识文档仅在项目规程或 owner 独立授权的路径与内容类型内追加长期有效事实，生成器不得自我授权，未授权只读且不构成收口缺口，不得覆盖文档禁止记录的缺陷、日志、轮次状态或残留台账。生成阶段只声明不写入。
6. **追溯、落盘与交付**：任务书落 `<项目>/tests/plans/<topic>-uat-<date>.md`，报告目录为 `tests/reports/<任务书名>/`，回测覆盖更新。对底稿正抽、反抽各 ≥10 条（总数 <10 全抽），正向核 REQ 到 AC/桶位，反向核 AC 到条款与控件/端点，零落空；附录保留全量 `REQ-ID → 归宿桶位/AC-ID/断言锚` 与抽样记录，禁省略号或区间简写。上轮缺陷、专项与阻塞逐项进入承接矩阵，标复验、回归或 N/A 依据及本轮 AC，未复验写原因与下轮入口。回执只讲本次任务书：总点数、GUI/TUI-CLI/HUMAN_API/MACHINE 分布、D1 与负向占比、场景数、需求四桶、颗粒度四维独立分母、双向抽样、ASM 与启动前专项。

## 3 交付前 5 项自检（细则见 `references/self-check-gates.md`）

1. **活源与追溯**：底稿独立于 AC，禁 AC 1:1 改写；四桶纯未覆盖=0，颗粒度四维有独立分母，双向抽样零落空，全量 REQ 映射零省略；台账、路由、格式矩阵与跨轮事项全承接，无历史任务书基底。
2. **业务主菜与入口**：85% 篇幅聚焦真实场景、步骤与量化判据，场景八要素与交接齐；最小执行协议完整，AC 队列不拆旅程；入口互斥、混合入口已拆、入口实证逐行写实，HUMAN_API 合规，控件均有稳定 control_id，生成期侦察未冒充执行结果。
3. **编号、判据与深度**：AC-ID 按 `scan` 零重号零悬空且与全文数字一致；模糊词量化，十一维并集闭合，D3 权限 `🚫` 无空洞，B 点无未执行子项计满分，D1 与负向偏离已标原因；冲突归宿一致，无接口外推 UI、建议硬化、未说明重复 AC、注释控件或推测错误码硬判据。
4. **自包含与安全**：零凭据明文、零实例残留、零运行时外部规范指针、UTF-8 零乱码，commit 可解析；通道与备用机器通道可执行或列启动前专项，未实测路由仅入 ASM；全局配置用后恢复回读；跨轮默认仅 `.tmp/`，项目长期文档须独立授权且内容相符，未授权只读且不构成收口缺口。
5. **零早退与零官僚**：无中途签半成品、每批停顿汇报、退出或等待口径，无平行账本、批次退场、门禁状态机或把 `.tmp/` 完整底稿塞入正文。

## 4 参考索引（对应动作发生时必读）

- 生成与覆盖：`references/source-reconciliation.md`、`references/coverage-metrics.md`、`references/test-depth-dimensions.md`、`references/exception-baseline.md`、`references/ac-id-rules.md`。
- 交付与治理：`references/executable-standards.md`、`references/self-check-gates.md`、`references/pitfalls.md`、`references/pollution-taxonomy.md`、`references/skill-interface.md`、`references/gate-samples/`。
- 模板：`assets/task-instruction.md`、`assets/project-instruction.md`、`assets/project-skeleton.md`。版本历史见 `references/changelog.md`。
