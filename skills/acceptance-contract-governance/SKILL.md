---
name: acceptance-contract-governance
description: "Use when 交付物是测试验收文档（acceptance contract / test task book）：验收点表（AC-ID 化）、测试任务书（块级/全域）、验收契约及其覆盖对账（test basis 四活源、需求归宿四桶）、验收契约治理（29119-3 拆分、历史污染清理）。范围路由：模块名→块级任务书；全项目/全域/全流程→全域轮。"
license: MIT
metadata:
  version: "1.14.2"
  author: "linjz"
  platforms: "linux, macos, windows"
  tags: [qa, uat, acceptance, contract, test-plan, governance]
  category: [qa, uat, test-plan]
  routing:
    intents: [generate, revise]
    artifacts: [acceptance-contract, test-task-book, test-plan, coverage-report]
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
      - 深度测试
      - 全面测试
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
      - 全项目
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
      # 技能自身治理话题不注入（评审隔离）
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

**核心目标**：把测试意图变成**一份高业务密度、可直接执行的自包含 UAT 任务书**——让执行者（任意 AI agent，无需依赖特定技能）以真实用户角色模型（persona）从真实入口连续走完业务旅程，按入口可见结果判定，不反复请示。

**两条设计铁律**：
- **80% 篇幅留给业务主菜**：任务书正文聚焦真实用户场景、可执行步骤、具体字段/筛选/枚举/公共头/响应结构断言与量化判据；每条执行规范全书**只写一次**，消灭模板复读。原子条款底稿（`REQ-ID`）留在生成期工作文件 `.tmp/req-ledger-<topic>-<date>.md` 供推导与抽样核查，不塞进任务书正文吃掉篇幅；入口形态与可达实证直接落入 AC 主表 1 列，不另造百行重复表。
- **双模式与职责隔离**：**生成模式（主）**只产出 1 份自包含一次性任务书（**生成单≠执行单**，交付即完成）；**治理模式（辅）**仅在指令含「验收契约」锚时，对既有常驻契约体检、清历史污染与做 29119-3 三件套拆分（见 `references/pollution-taxonomy.md`）。范围路由：模块名→块级模板（`assets/task-instruction.md`）；全项目/全域/全流程/拿不准→全域模板（`assets/project-instruction.md`）。

## 1 前置闸门与活源深读（反模板先行）

- **目标项目与新鲜度核验**：多项目并存时先枚举目录并用任务信号匹配，≥2 候选未点名按澄清问题协议回问（业务语言+≤3 选项+默认项，一轮最多 3 问）；生成前实测 VCS 落后提交数与源头 diff（无 VCS 记 mtime，离线记离线快照日期），头部注明真实可解析短号或日期。
- **素材自挖与目录白名单**：现状素材全部自挖，不向用户要清单。测试侧仅可读缺陷台账镜像、bugQueue、跨轮待办（`backlog.md`/台账节）、轮次索引（`rounds.md`）与 `tests/fixtures/`（AI 类必查 golden set）；`tests/plans/` 与 `<项目>/tests/reports/<日期>-*/` 目录级禁读，**零实例残留**。
- **四活源正文深读（防文件层浅侦察与旧骨架污染）**：
  1. 先打开 PRD、系统设计、接口规范与现行前端/后端源码正文，按六类原子规格单元（**查询筛选与列表规则、实体字段规格、层次状态与操作规则、契约公共头与请求参数、响应与输出结构、业务枚举与状态值域全集**）抽取独立于 AC 的 `REQ-ID` 原子条款底稿至 `.tmp/req-ledger-<topic>-<date>.md`（附章节/表号/源码行号）；只列文件名或 Mapping 数量不算完成侦察。
  2. 完成 `.tmp/` 条款底稿后再派生域划分与 AC，禁止先画固定 AC 格子反找依据，禁止先按上下文/记忆沿用上一轮域骨架与点数上限，禁止把 AC 1:1 改写充当需求分母自证「纯未覆盖=0」。无 PRD 走 `references/source-reconciliation.md` §4 降级分支并声明。
  3. 同步盘点造数通道（页面/API/CLI 可用性与授权，禁把「没找到」写成 GATE_BLOCKED）与「本轮未核实假设清单」（基于源码/文档推断、待执行侧开局登录实测确认的前提）。

## 2 生成工作流（8 步从底稿到交付）

1. **原子条款底稿（`.tmp/`）**：深读活源正文，落 `REQ-ID` 六类规格单元底稿，分清 `PRODUCT`、`AUDIT`（纯文档对账用 `AUDIT-ID` 独立审计，不进产品 AC、需求分子或 UAT 三态）、`MIXED`（拆产品 AC 与 AUDIT）。
2. **场景建模（紧随底稿，先于 AC）**：按真实业务目标建 S-ID 八要素（persona/动机/目标/入口/起止状态/连续基本流/备选流/异常流+恢复/交接/最终结果）、场景-AC 矩阵与跨角色 handoff；基本流必有，异常与恢复成对；禁止 `G-DOM`/管理员场景吞并整域 AC；配 G0 自由探索（全域 20 分钟/块级 10 分钟、四栏笔记）。任务书 §6 必写「按 S1→Sn 场景顺序执行，域顺序只做 AC 回归」。
3. **深度设计与按需组合覆盖**：以十一维检查表（`references/test-depth-dimensions.md`，D1 内容对比先行）对六类规格单元**事前加钻**（禁写完 AC 后事后贴标签），标关键/标准/探索档（关键档与高风险至少 2 组数据+2 种状态；安全/越权/资金/不可逆禁抽样降格；条件 ≥4 用 Pairwise+高风险强制格，未选候选入残余风险）。任一 AC 含联合条件、判定表/状态机、高风险组合或复验归格时，按 `references/coverage-metrics.md` §3.3 展开 `Cell→Case`；全 AC 无触发才 N/A 留证。
4. **验收点推导与入口内联实证**：每条产品 AC 操作列首令牌互斥为 `[UI]`（人类 GUI/TUI/CLI 界面或非界面 `HUMAN_API`）或 `[MACHINE]`（产品明确交付机器调用方+自有凭据+公开契约；禁「没有页面/接口方便」理由）。**界面配置+接口判定等混合入口必须拆为两条 AC**。入口形态与可达实证直接写进 AC 主表「入口实证」列（逐条写实，禁「其余同构/同上/略」）；GUI 写明实际控件、对话框双路径与回显，机器入口锚定 DTO 端点与关键字段。全域轮强用含「向（正/负）」列并覆盖全部侦察路由。
5. **判据量化与编号门槛**：模糊词进判据表量化或标「人工判定」（执行者看图语义判定，非真人介入），AI 类配 golden set（`references/ac-id-rules.md`），判据须与设计/接口规范三方对齐（冲突进冲突表、AC 保持 `○` 实测后落 `⏸️`）。已有域续号或开 `AC-<域>-###`；未修缺陷挂 `⛔` 链台账（复验锚仅引 RR-ID），收尾完成**台账→AC 全映射**与**跨轮待办→AC 全承接**（测试缺口类四落点：新 AC/挂链/三类合法 N/A/范围外保持 OPEN，全域轮无范围外；外部关闭类仅携带保持 OPEN 或新 AC）。
6. **B0 广域前置、三层授权与长链真驱动内联**：
   - 区分**广域前置**（影响 ≥20% AC 或整类入口，B0 必须打通或取铁证才准进 B1）与局部前置；
   - 按三层授权写清 §2.1（不留占位符：四条件动作及声明内第二账号/可回滚远端配置归 L1；优雅重启恒 L2 且只认执行前授权；L3 恒禁）；内联对账卡、零中断（禁批间请示与阻塞式提问，WAITING 只给系统事件）、L2 默认替代与同因升级；
   - 声明**可见窗口载体优先**（有图形显示环境优先有头可见浏览器/前景桌面窗口，禁静默无头）、默认 `SINGLE_WRITER`（仅真实并行/接管内联 `assets/parallel-unattended-appendix.md`）、小步批次表（**3–5 条 AC/批**，含每批会话/遮罩 2 步仪式与 `tooling/ui-quirks.md` 复用）、**两阶段硬隔离与回复前停止闸**（阶段 A `RUNNING` 纯执行取证，`STOP_GATE` 实算 `READY > 0` 且无硬停止时严禁进入 `JUDGING/REPORTING`、严禁创建 `interim-report` 或写收口回执；仅 `READY == 0` 或硬停止解锁阶段 B 集中判定签发）与**B0 强制物化外部续跑守护**（多批次或 AC >10 必调宿主定时/automation 建每 5–10 分钟守护并记 `trigger_id`，`CLOSED` 时删除；获准时支持 3–5 条小批子代理隔离上下文）。
7. **落盘、图标就绪与双向抽样反查**：按唯一轮次 ID 落 `<项目>/tests/plans/<topic>-uat-<date>.md`（复验默认最小范围并留影响面分析）。签发六值 `执行就绪`（任务书只用 8 图标 `○ ⏭️ ⛔ 🚫 ❓ ⚠️ 📝 🔧`，禁 `✅ ❌ ◐ ⏸️ 👀`，口径见 `references/icon-governance.md`）。对 `.tmp/` 条款底稿执行**双向随机抽样反查**（正向 ≥10 条 `REQ-ID`→AC 具体断言/桶位，反向 ≥10 条 AC→精确条款锚+控件/端点；总数 <10 全抽），任一落空即返工。
8. **交付回执与轮次登记**：任务书签发即轮次开始，在 `rounds.md` 追加一行。回执只讲本次交付物，带核心数字摘要、需求四桶（基于 `.tmp/` 独立台账分母，无台账禁写纯未覆盖=0）、**颗粒度四维独立分母**（条款/字段筛选/枚举值域/契约参数与响应结构）、双向抽样结果、本轮未核实假设清单与**待确认清单（执行前一次性确认）**，按就绪写「任务书已交付·轮次可启动」或「生成阶段未闭合」。

## 3 交付前 6 大硬闸（G1–G6）

交付前逐项核对 `references/self-check-gates.md` 合并精简后的 **6 大硬闸**（P1 缺一返工；G7 密度/D1 占比低于基线如实标注偏离原因）：
- **G1 活源深读与反自证**：`.tmp/` 独立 `REQ-ID` 六类规格底稿、颗粒度四维独立分母、双向抽样反查零落空、未核实假设清单、零派生依赖与零旧骨架隐性污染、台账/待办/路由全映射。
- **G2 真实旅程与入口实证**：至少一条真实 persona 旅程、场景八要素与交接齐、按场景顺序执行、产品 AC 仅 `[UI]`/`[MACHINE]`、混合入口已拆、AC 表「入口实证」列逐行写实零省略、可见窗口优先已冻结。
- **G3 判据、编号与组合归格**：AC-ID 唯一无悬空、模糊词已量化、判据条款级可溯、按需 Cell/Case 归格无固定数量目标。
- **G4 自主执行、B0 关门与长链**：B0 广域前置已标明、三层授权无占位符、L2 预授予仅转录操作者原话、批次表+反收尾+长链真驱动+预算护栏齐、仅内联所选模式且零运行时外部指针。
- **G5 图标、三态、轮次与自包含**：六值 `执行就绪` 与 8 图标合规、9 列当前判定与复测回写四件套齐、三态与 RG1–RG10 门禁内联、任意 agent 可执行且零实例残留/零凭据明文。
- **G6 业务密度体检**：任务书正文 80% 聚焦业务场景、操作步骤与判据断言，无重复粘贴官僚长段。

## 4 参考索引（按需取用）

- 生成与覆盖：`references/source-reconciliation.md`、`references/coverage-metrics.md`、`references/test-depth-dimensions.md`、`references/exception-baseline.md`、`references/ac-id-rules.md`。
- 交付闸与样例：`references/self-check-gates.md`（G1–G6 合并硬闸与可选机验命令）、`references/executable-standards.md`、`references/provenance-gate.md`、`references/icon-governance.md`、`references/gate-samples/`。
- 治理与协作：`references/pollution-taxonomy.md`、`references/skill-interface.md`、`references/pitfalls.md`、`references/terminology.md`。
- 模板：`assets/task-instruction.md`（块级精干骨架）、`assets/project-instruction.md`（全域增量骨架）、`assets/parallel-unattended-appendix.md`（并行接管块）、`assets/project-skeleton.md`（常驻契约骨架）。
- 版本历史见 `references/changelog.md`。
