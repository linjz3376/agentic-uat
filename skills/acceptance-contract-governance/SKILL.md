---
name: acceptance-contract-governance
description: "Use when 交付物是测试验收文档（acceptance contract / test task book）：验收点表（AC-ID 化）、测试任务书（块级/全域）、验收契约及其覆盖对账（test basis 四活源、需求归宿四桶）、验收契约治理（29119-3 拆分、历史污染清理）。范围路由：模块名→块级任务书；全项目/全域/全流程→全域轮。"
license: MIT
compatibility: "Requires filesystem access for .tmp and tests/plans, read access to PRD/design/contract/source, git metadata when available, and network access to the authorized test environment. Executors need a real UI/API channel and a visible browser or foreground desktop window when graphical display is available; credentials must come from a secret source."
metadata:
  version: "1.16.4"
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

**核心目标**：把「测什么」变成**一份自包含的 UAT 任务书——85% 篇幅聚焦业务主菜，任意执行者拿到即可直接执行**：执行者不依赖特定技能，代入真实用户角色模型，从真实入口连续走完业务旅程，一口气测到底，按可见结果判定。

> **术语定义**：真实用户角色模型是描述人类用户或机器调用方的身份、权限、业务目标、使用情境与成功标准的组合，简称「用户角色」；它不等于单纯的权限角色或登录账户。

**两条定位红线**：
- **生成模式（主）**：只产出 1 份自包含任务书，交付即完成（**生成单 ≠ 执行单**）。模板按范围二选一：指令点名模块名，用块级模板 `assets/task-instruction.md`；指令指向全项目、全域、全流程，或范围拿不准，用全域模板 `assets/project-instruction.md`。
- **治理模式（辅）**：仅当指令含「验收契约」锚时启用，对既有常驻主契约做三件事——体检、清历史污染、按 29119-3 做三层四件套拆分（见 `references/pollution-taxonomy.md`）。

> **流程总览**：§1 定目标、深读活源、建条款底稿 → §2 六步生成 → §3 五项自检后交付；参考文件按 §4 索引取用。

## 1 前置确认与活源深读（反模板先行、反浅侦察）

1. **目标明确、必读模板、禁用历史骨架**：
   - **定目标**：多项目并存时先枚举项目目录做匹配；仍有 ≥2 个候选而用户未点名，按路由澄清协议回问（业务语言一句话 + ≤3 选项 + 默认项，一轮最多 3 问）。
   - **记快照**：生成前实测 VCS 状态（落后提交与 diff；无 VCS 记 mtime，离线记离线快照日期），并在任务书头部注明可解析的 commit 短号或日期。
   - **先读模板再落笔**：**动手落笔前必须先 `read` 本技能模板（`assets/task-instruction.md`；全域轮再读 `assets/project-instruction.md`）以及项目侧 `tests/测试说明.md` / `tests/playbooks/`**；严禁凭会话记忆仿写旧骨架。
2. **素材自挖与历史隔离**：现状素材由 agent 全自挖，不向用户要清单。
   - **历史派生素材仅可读**：点名的缺陷台账镜像（只读修复状态/首现时间/编号）、跨轮遗留清单与 `tests/fixtures/`（AI 类必查 golden set）。
   - **禁读**：`tests/plans/` 与 `tests/reports/` 目录级禁读；仅任务书头部点名的缺陷台账镜像与跨轮遗留文件除外，不打开其他报告，**零实例残留**；也不得沿用会话记忆里的旧域骨架与点数上限。
3. **打开正文深读，先在 `.tmp/` 建独立条款底稿**：
   - **什么不算侦察**：仅列出文件名/大小或 Controller/Mapping 数量不算侦察！
   - **怎么做**：必须打开 PRD、设计文档、接口规范与前后端源码正文，抽齐六类规格单元——**查询筛选与列表规则、实体字段规格、层次状态与操作规则、契约公共头与请求参数、响应与输出结构、业务枚举与状态值域全集**——落入 `.tmp/req-ledger-<topic>-<date>.md`（`REQ-ID` + 精确章节/表号/行号）。
   - **底稿放哪**：**底稿留在 `.tmp/` 做推导与抽查，不塞进任务书正文挤占篇幅。**
   - **同步盘点**：造数通道（页面/API/CLI 三选一，给出结论，禁写「没找到」）与「本轮未核实假设清单」。
   - **无 PRD 时**：按 `references/source-reconciliation.md` §4 区分「有设计」与「设计均缺」走降级分支并声明，均不得回退历史基底。

## 2 生成工作流（6 步写出厚实好用的任务书）

1. **真实用户场景建模（紧随 `.tmp/` 底稿，先于 AC）**：
   - **写透八要素**：按真实业务目标为每个 S-ID 写清八要素——①用户角色/账户别名 ②动机与目标 ③真实入口 ④起点→连续基本流 ⑤适用备选流 ⑥异常流与恢复成对 ⑦跨角色交接 ⑧最终可见结果——并建场景-AC 矩阵。
   - **排好顺序**：场景顺序综合风险与依赖；AC 队列只作覆盖索引。
   - **两条硬要求**：①禁止 `G-DOM`/管理员场景吞并整域 AC；②配 G0/S0 自由探索（逐页走完涉验页面与控件清单、四栏笔记，不设时长上限）。
   - **控件级计划**：每个涉验控件给稳定 `control_id`，筛选、按钮、分页档位、弹窗确认/取消、行操作分别列示；P 按唯一 control_id 计数，禁止只按页面或区域粗合并。
   - **全域轮**：补全全部侦察路由与长尾管理页清单。
2. **十一维事前加钻（D1 永远先行）**：
   - **逐维发问**：用 `references/test-depth-dimensions.md` 对 `.tmp/` 六类规格单元逐维事前加钻，产出增量断言（禁写完 AC 后事后贴标签）。
   - **边界与组合**：按 `references/test-depth-dimensions.md` 的边界派生规则从候选 B 点锁定本轮计划并挂接 AC；B 点必须原子化，任一计划子项未执行或缺主证则该 B 点不计完成，不得事后缩减计划抬高执行率；条件 ≥4 时用 Pairwise，须标「非穷尽」，高风险拒绝格全部执行，未选组合记入残余风险。
   - **异常流**：以 `references/exception-baseline.md` 为底座，并从源码与文档提炼项目特异变异假设（表 B）写入任务书 §4.3。
3. **验收点推导与内联入口实证**：
   - **入口二选一**：每条产品 AC 操作列的首令牌互斥为 `[UI]` 或 `[MACHINE]`——`[UI]` 指人类入口（GUI/TUI/CLI 与非界面 `HUMAN_API`）；`[MACHINE]` 须同时满足产品交付机器调用方、自有凭据、公开契约三个条件，「无页面」「接口方便」都不构成标 `[MACHINE]` 的理由。**界面配置+接口判定等混合入口必须拆为两条 AC**；纯文档对账放独立 `AUDIT-ID` 表，不进产品 AC 与通过率。
   - **HUMAN_API 严格准入**：仅限产品公开文档明确交付给人类技术用户、作为日常非界面入口的 API；GUI 背后的内部管理接口、浏览器抓包/会话重放、造数或排障后端接口均不算。GUI 可达时同业务 AC 必须走 GUI；入口实证列标 GUI/TUI-CLI/HUMAN_API/MACHINE，HUMAN_API 附公开契约与日常使用依据，不得用它抬高 UI 数量或绕过 GUI 主证。
   - **入口实证直接写进 AC 主表 1 列**：逐行写实页面路由/控件/输入通道或端点 DTO 锚（**严禁「其余同构/同上/略」**）；GUI 写点写明实际控件、confirm/alert 双路径与回显，硬判据控件以目标构建实测渲染为锚，只有同版生效源码分支时标源码推断入 ASM，注释、下线或不可达分支不得写成必点硬判据，动态显隐按相应角色与前置实测；机器入口锚定端点、公共头、错误码与响应结构，负向预期区分框架拦截与业务校验，有效需求或公开契约承诺的特定业务码必须精确断言，未核实推测码入 ASM 或用拒绝写入、无脏数据等行为作锚。**生成期实证只证明侦察当时可达，不是执行期产品结果，执行者仍须重新完成真实动作并留当刻主证。**
   - **全域轮**：沿用公共模板主表，必须含「向（正/负）」「入口实证与主证要求」「辅证/门槛/风险档」逻辑字段，负向 AC 必挂正向基线。
4. **判据量化、同层同义、冲突分类与编号挂链**：
   - **模糊词量化**：预期里的模糊词（「明确/正常/流畅/合理」）全进判据表量化，或显式标「人工判定」（AI 类配 golden set，见 `references/ac-id-rules.md`）；判据须与设计/接口规范三方对齐。
   - **四条判据红线**：①UI 判据不得由接口上限/默认值外推；②建议/可选不得独立 FAIL；③不做项不得外推成功能必须存在；④同一 AC 不得豁免与强制并存。
   - **版本与冲突**：多版本文档以最新业务版本为主判据并注明旧版过时；冲突/偏离逐条归入五类并落对应归宿——有效源冲突→HOLD、实现偏离→FAIL、旧版过时→按新版、真值未明→入 ASM、任务书外推→返工；头部需求归宿四桶、冲突登记类型与 AC 状态须一致，禁止把实现偏离洗成 HOLD。
   - **编号与挂链**：已有域续号，或开新域 `AC-<域>-###`；未修缺陷标 `⛔` 链台账编号（不复制状态）；收尾核对在管台账与全域路由全映射。
5. **内联极简自包含执行规程**：
   - **环境前置与通道**：标明**广域前置与可执行性硬闸**（影响整类入口的账号、契约测试主体、造数通道，开局一次清障）。凡依赖账号/夹具/阈值/控制台/大数据量，均写具体通道、输入、授权、影响上限、清理与证据，并逐条标「已实测」或「源码推断」（推断者入未核实假设）。
   - **通道的三条要求**：①缺陷台账与跨轮遗留里已记录的可行通道、绕行办法必须原样带入，并再写一条备用通道（可为后端接口等机器通道）；②「可创建/预置/数据不足记 ◐」不算通道，未落实者列启动前专项前置，不得预设 PARTIAL 又以 FINAL 为目标；③**零预设出口**——禁写「某资源不可用则记 `⛔`/`◐`」，只写不可用时的现场构造通道。
   - **回写与放权**：头部列明回写载体（项目知识载体与跨轮待办路径）并默认授权收口追加；写明默认放权与全局配置就地恢复——测试环境声明内可逆写入与清场先干后记、不请示；造数/排障改全局配置也须用后立即恢复并在下一独立 AC 前回读；优雅重启须提前获批；生产/明文密钥/裸杀/共享删除/改代码 git 永不碰。
   - **可见窗口载体优先与实证**（随书冻结）：有图形显示环境时优先有头可见浏览器/前景桌面窗口；开局及换驱动/换窗口/重连先做窗口可见性探针，`headless=False` 不算证据；GUI 主证须为关联该窗口的判定时刻渲染截图，DOM 只作辅证；禁静默无头，禁批脚本退出码代判。
   - **最小执行协议**：内联模板 §5——不可中断与按场景顺序的队列/日志流水线、队列清零前不停、严禁退出与动作直连、过程留痕、主证及时判读与输出摘要化、开局先重申执行纪律、开局清障与放权、真实执行与主证、状态三问裁决、判 FAIL 前先排除自身、缺陷逐条可复现——保证任何执行者拿书即可干到底；排障与判定质量的生成期细则归验收技能；任务书内联执行必需规则后，运行时不依赖该技能，外部规范指针为 0。
6. **双向抽样反查、落盘与回执**：
   - **落盘**：`<项目>/tests/plans/<topic>-uat-<date>.md`；报告目录与任务书同名（`tests/reports/<任务书名>/`），回测都在这个文件夹里覆盖更新。
   - **双向随机抽样反查**：对 `.tmp/` 底稿，正向抽 ≥10 条 `REQ-ID`，核到具体 AC 断言/桶位；反向抽 ≥10 条 AC，核到精确条款锚与控件/端点（总数 <10 全抽）；任一落空即返工。任务书附录保留紧凑全量 `REQ-ID → 归宿桶位/AC-ID/断言锚` 映射与抽样记录，禁止省略号或区间简写；底稿原文仍留 `.tmp/`。
   - **跨轮承接**：上轮已确认缺陷、已执行专项和遗留阻塞逐项进入承接矩阵，标明复验、回归或 N/A 客观依据及本轮 AC；未复验必须写原因与下轮入口，不得因重构任务书或改编号静默消失。
   - **交付回执只讲本次任务书**：总点数、入口分布（UI/MACHINE，并细分 GUI/TUI-CLI/HUMAN_API/MACHINE）、D1 与负向占比（低于基线如实写偏离）、场景数、基于 `.tmp/` 独立底稿的需求四桶（覆盖/⏭️/⏸️/纯未覆盖=0）与**颗粒度四维独立分母**（条款/字段筛选/枚举值域/契约参数与响应结构）、双向抽样结论、本轮未核实假设清单、需启动前确认的专项清单（如重启）。

## 3 交付前 5 项自检（详见 `references/self-check-gates.md`）

1. **活源深读与反自证**：`.tmp/` 六类规格底稿独立于 AC（禁 AC 1:1 改写充当需求）；四桶纯未覆盖=0；颗粒度四维有独立分母；双向抽样零落空；任务书附录全量 REQ-ID 映射零省略，跨轮已确认问题与专项承接无静默丢失；台账/路由/格式矩阵全映射；无历史任务书基底。
2. **业务主菜饱满与入口写实**：85% 篇幅聚焦真实场景、具体步骤与量化判据；场景八要素与交接齐；执行手册含最小执行协议（按场景顺序的队列/日志流水线、状态三问裁决），AC 队列不拆散旅程；产品 AC 仅 `[UI]`/`[MACHINE]`、混合入口已拆、AC 表「入口实证」列逐行写实零「其余同构」，且未把生成期侦察写成执行结果；HUMAN_API 具备公开交付与日常使用依据，内部管理接口未混入；控件清单逐项有稳定 control_id。
3. **编号、判据与深度**：AC-ID 按精确 `scan` 口径零重号零悬空、与全文数字一致；模糊词全量化；十一维并集双向闭合验收点主表；D3 权限 `🚫` 格无空洞；计划 B 点原子化且无未执行子项计满分；D1 与负向占比低于基线已标原因；每条冲突/偏离有类型、有效判据与预期状态，需求归宿四桶/冲突登记/AC 一致；无接口外推 UI、建议硬化或自相矛盾，无未说明的完全重复 AC 行与注释控件/推测错误码硬判据。
4. **自包含与安全红线**：零凭据明文、零实例残留、零运行时外部规范指针、UTF-8 零乱码、commit 短号可解析；任意 agent 拿文档即可按冻结入口连续实测到底，拟人要求不被误读为机械逐键或非幂等盲重试；账号/夹具/阈值/控制台/大数据量均有标明已实测或源码推断的通道（含备用机器通道）或已列启动前专项前置；未实测路由仅入 ASM；全局配置用后即恢复并回读。
5. **纯干活无早退诱因**：文档内不含任何教执行者中途签半成品报告、每批停顿汇报、退出或等待的内容，也不含已退役的平行账本、批次退场、门禁状态机或把 `.tmp/` 完整底稿塞进正文的繁文缛节。

## 4 参考索引（按需取用）

- 生成与覆盖：`references/source-reconciliation.md`、`references/coverage-metrics.md`、`references/test-depth-dimensions.md`、`references/exception-baseline.md`、`references/ac-id-rules.md`。
- 交付与治理：`references/executable-standards.md`、`references/self-check-gates.md`、`references/pitfalls.md`、`references/pollution-taxonomy.md`、`references/skill-interface.md`、`references/gate-samples/`。
- 模板：`assets/task-instruction.md`、`assets/project-instruction.md`、`assets/project-skeleton.md`。版本历史见 `references/changelog.md`。
