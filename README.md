# Agentic UAT

**UAT by AI agents — 驾驭 AI 执行体完成验收测试，人类只做裁判。**

[English](#english) | [中文](#中文)

---

## English

Agentic UAT is a two-skill methodology package for AI-agent-era user acceptance testing:

- **acceptance-contract-governance** (v1.13.16) turns an intent such as "test feature X thoroughly" into a self-contained, executable acceptance-instruction document. Completion covers every mandatory task-book obligation, not just AC/Case status: prescribed dynamic actions must really happen, generation-time sampling cannot remove execution journeys, and unattributed omissions or misrepresented work leave the round unclosed. It provides AC-ID-based verification points with real entry paths (`[UI]`/`[MACHINE]`), scenario modeling, four live sources of test basis (PRD cross-cut, defect ledger, live UI/endpoint reconnaissance, and eleven-dimension depth analysis), machine-checkable coverage metrics, and a final-report gate. Every task book carries a six-value readiness verdict in its header and uses a governed icon set (8 pre-execution icons only), so a reader can tell at a glance whether it can be executed directly. Its authorization list is written in three tiers — granted by the task book (test-environment business writes and cleanup, effective on launch), itemized confirmation (restarts, undeclared accounts or configuration, real external effects) and always forbidden — so the executor never falls back to read-only by default. The task book can also pre-grant named confirmation items (for example a restart window for service X) in its header, so they execute on launch without a mid-run question. Open items left by the previous round (retest tasks, untouched items, pending rulings) live in a cross-round backlog at a fixed path that the next task book must map item by item. Test-gap entries (retests, untouched items, pending rulings, governance events) are resolved in one of four ways (a new acceptance point, a link to a blocked point, an explicit N/A with one of three allowed reasons, or out-of-scope and kept open); entries closed outside the task-book loop (unsigned risk acceptances, suggestions, residual data, pending backfills) are carried open or taken up as a new acceptance point. "Not in this book's scope" is never written as N/A. Each task book also carries a round contract (inputs, outputs, deliverables, acceptance gate, evidence, report and closure state) and lists every confirmation item before launch, so the operator can grant all listed L2 items in one sentence. Each generated task book (a distinct name) starts a round and gets one row in the round index. Long runs are split into batches, one scenario per batch by default, and each task book declares a continuation driver (self-loop, external trigger or orchestrator) with a self-contained resume prompt; a per-turn checkpoint keeps the batch, next action and resume instruction on disk, so a turn boundary does not end the run. Budget is a cost guardrail, not a stop signal: reaching it only triggers a checkpoint, and only L3 actions, a safety NO_GO, an explicit operator stop or a real host cost ceiling can stop execution. A terminology table keeps the prose in Chinese while every contract literal (states, fields, file names) stays in English, so an executor reads the method in Chinese and machine checks still match. Skill frontmatter follows the same split: the description is one Chinese paragraph with English technical terms, while routing examples and cues carry both Chinese and English utterances; a reproducible lexical routing regression, with manually labeled negative expectations, tie abstention and a held-out set disjoint from tuning probes, showed 8 failures before the change and 0 of 76 after; the lexical layer still cannot reject semantically out-of-domain requests that reuse the same nouns, which is left to the semantic router.
- **simulated-user-acceptance** (v3.13.16) executes that document as real users: at launch it freezes a task-book-wide obligation ledger (AC/Case operations, scenario flows, G0, independent DOC audits, cleanup, required artifacts and completion criteria) and maps each item to the actual action, observable result, evidence and deviation. Source reads, grep output, static branches, gateway rejections or existing data never substitute for prescribed dynamic actions; sampling is frozen before RUNNING and cannot skip any planned Case, AC, scenario flow, journey step or route, and unarchived UI proof downgrades the item to PARTIAL. It provides persona-based end-to-end journeys, bounded interaction control, UI-primary evidence, L1/L2/L3 coverage, blocked-attribution auditing (`UNREACHABLE`/`UNAUTHORIZED`/`OBSERVABILITY_BLOCKED`/`DEFERRED`/`BUDGET_EXHAUSTED`/`OMITTED`), three-state reporting (`FINAL`/`FINAL-WITH-GAPS`/`INTERIM`), and artifact-tree gates. Every retest updates the current judgment immediately and marks the replaced run `SUPERSEDED` (kept for audit, excluded from the current conclusion), and the report header states whether the conclusion is usable or a retest is required. Before running, the executor emits an authorization reconciliation card that lists what is granted, what is pre-granted by the task book header, what is requested asynchronously (with a default alternative) and what is forbidden; the same authorization gap affecting three or more acceptance points triggers one asynchronous request instead of silent UNAUTHORIZED. An explicitly named item in the launch instruction (for example, "you may restart service X") counts as that item's confirmation and is not asked again. Execution never stops to ask: confirmation items run their default alternative path while the request is posted asynchronously, and WAITING is reserved for system events. A retest is a judgment: in the same turn it must write back to the current judgment, the structured reproduction record, the defect ledger and the report (with a re-sign header), and the report's per-item states must equal the current judgment table and the ledger. Every deliverable has a closure row (when it must exist, what it must contain, the gate before sign-off, who consumes it, how it closes); cleanup items end as CLEARED or RESIDUAL with a disposition, and anything left open goes to the cross-round backlog. Backlog entries carry a stable ID and close only on their own closure event (a retest entry closes once its acceptance point registers a verdict; a governance event closes once the next task book is signed with it resolved); an unsigned risk acceptance stays open after its deadline; when the report root is not writable, the fallback leaves a complete pending-backfill package in any authorized location (report, execution log, open items, defects not yet in the ledger) — or, if nothing is writable, a self-contained chat report that the operator carries into the next launch instruction — so the next opening reconciliation backfills the report and registers those items and defects. Reproduction records travel with the defect-ledger entry, and a retest is valid only when the original record is available, the retest build is recorded and a change basis exists; a "no longer reproduces" outcome on the same build never turns a failure green, and every retest re-signs the report header (status, usability, icon counts, gate result, closure state) in place within a report-state family, and reissues it under the new family's file name when the state family changes (old version archived). Confirmation items are raised once before RUNNING and never as blocking questions mid-run; second accounts and remote configuration changes within the scope declared in the task book are granted by default, while restarts stay confirmation items that must be granted before the run. Each round is an independently acceptable delivery: a round is one task book from generation to closure (the task-book name is the round ID), an interruption resumes in the same round, and any retest after closure is a new task book and therefore a new round. The report header carries the delivery-gate result and a derived closure state (`UNCLOSED` / `GAPPED` / `COMPLETE`), and an unsettled round may be CLOSED but is never reported as complete. Execution runs in scenario-sized batches and follows the task book's declared driver, so a long run advances to the next batch without waiting for the operator to say "continue"; each turn ends by writing the next action and a self-contained resume instruction, and with no driver available it records `PAUSED_AT_TURN` and reports "paused, unclosed" instead of completion. A new retest or reverify round defaults to the affected items only, and unarchived evidence or a budget threshold never becomes a reason to sign off early. Entry discipline is explicit: an entry evidence card per acceptance point, entry and UI-form lock at signing (changing an entry means a new round), mixed UI/machine actions split so a configuration step can never be performed through an API, input fidelity tiers where synthetic DOM events cannot prove interaction fidelity, and evidence that does not match the entry form downgrades the item to PARTIAL instead of passing. Entry identity and form are separate axes: GUI/TUI/CLI are human-machine interfaces while an API is a programming contract, so a human using an API is HUMAN_API under [UI] and only a product-delivered machine caller is MACHINE_API under [MACHINE]. Execution runs on an explicit loop (plan, check state, act, record, reconcile) with copy-ready ledgers: an exploration plan card with at least three paths per unknown, progress snapshots, a failure log, a live side-effect ledger, and three closing ledgers (obligations, Cases, defects). A verdict only takes effect when its ledger row is written, a failed item without a reproduction record is downgraded to PARTIAL, verdict changes are logged against frozen criteria, and report numbers come from one source; if any closing ledger is missing or not reconciled object by object the round cannot be CLOSED (zero or not applicable is recorded as one explanatory row). A failure is a candidate, not a verdict: before an item is marked failed the executor must falsify it (retry on a different data sample, state, entry or parameter), align the task book, design document and interface specification, and rule out data, state, entry, parameter, criteria, depth, environment and authorization causes. A candidate that stops failing on a different sample does not become a pass unless a non-product cause is recorded with evidence; otherwise it is repeated and reported as a suspected intermittent issue. Reproduction records carry the counter-evidence, and the report states the counter-evidence coverage and the candidate outcome distribution. The same gate applies to every non-pass verdict - blocked, partial, on-hold and failed alike must be argued with evidence; a block answers four questions first (right entry, parameter and state, layer switched, authorization truly absent, observation channels exhausted), a partial records at least one evidence-recovery attempt (a not-applicable reason is limited to an unrecoverable precondition, a stand-in result or an unavailable observation channel), and every candidate states why its outcome was chosen and what remains untried. Blocks that are exempt by nature - deferred, omitted, a real cost ceiling, an explicit prohibition - are proven by their own evidence and are not forced through retry gates; a block whose argument is unfinished stays a block with a recorded deviation and is never relabelled as partial.

**What it is not**: this is not a framework for testing agent harnesses, and it is not a unit-test generator. It is a methodology for letting AI agents perform user acceptance testing while humans retain judgment.

### How the two skills work together

```text
Your intent             Generation-side governance        Execution-side UAT             Feedback
"Test XX thoroughly" →  acceptance-contract-governance  →  simulated-user-acceptance  →  Project knowledge
                        ├─ Four live test-basis sources     ├─ Real persona journeys       (B hypotheses,
                        ├─ Scenarios + AC-ID points         ├─ UI proof + blocked audit      fixtures/playbooks,
                        ├─ Self-contained task book         ├─ Three-state report            new AC proposals,
                        └─ Thresholds and risk choices      └─ Artifact tree                 next generation)
                        Generation ≠ Execution              Runtime = this task book + this run's evidence
```

The following division of labor has a single source in `references/skill-interface.md` inside the governance skill:

| Concern | Owner | What it means |
|---|---|---|
| Test basis, AC-IDs, and coverage formulas | Governance | `coverage-metrics.md` is the only authority |
| Report states, artifact tree, and evidence naming | Execution | `artifact-conventions.md` is the only authority |
| Rules used during execution | Frozen task-book snapshot | No live skill-version switching; stricter host safety rules always win |
| Generation versus execution | Strictly separated | A task book is generated and reviewed first; generation and execution are never one unreviewed step |

A typical flow is: state an intent such as "test module XX thoroughly" or "test the whole project in depth" → governance produces a self-contained task book → any carrier satisfying task injection, environment reach, and bounded-loop requirements executes it book-in-hand under the execution skill's discipline → the report lands in the artifact tree → lessons return to project-side knowledge and new acceptance-point proposals return to the next generation cycle.

### Coverage and execution model

The package covers both requirement coverage and business-combination coverage. The latter is optional for genuinely independent simple ACs and mandatory when any AC contains joint conditions, an explicit decision table or state transition, a high-risk combination, scenario regrouping, or cross-scenario/reverification traceability.

Terminology: AC = acceptance criterion, Cell = business-condition cell, Case = executable subcase, Run = one execution, and profile = the optional combination-coverage scheme.

- **Design**: current test-basis sources define dimensions, values, and constraints. Each required Cell has at least one primary Case; each Case has one primary Cell and one primary AC. Independent simple ACs use an implicit single-cell `AC=Case` mapping. High-risk boundaries and rejection cells are mandatory; ordinary combinations may use Pairwise or remain documented candidates. Case counts are derived, never preset to targets such as 31 or 64.
- **Execution**: the Run master table records each execution once. Run-Case details hold one `Run×Case` per row with assertion-level verdicts and evidence. The Case status table records executed cases as well as cases with evidence of being unimplemented or not applicable (SKIP_EVIDENCED) and GATE_BLOCKED cases; the latter two categories do not require a product-execution Run. The latest valid FULL Run-Case—one covering all planned assertions for that Case, with `retest_outcome` not `NO_REPRO`/`INVALID`—forms the baseline; later PARTIAL Run-Case details only supplement or downgrade it: partial failures override earlier passes, partial passes cannot flip a case green, and a partial pass without a full baseline is only PARTIAL. REVERIFY uses `reverify_of` to preserve identity.
- **Judgment and evidence**: AC state aggregates all primary and secondary assertions. MIXED states retain the complete cause set, so budget exhaustion and omission cannot disappear into an external-gap classification. Planned references determine whether evidence is mapped; relabeling evidence as `UNMAPPED_OBSERVATION` cannot bypass mapping. Evidence completeness selects `INTERIM`, `FINAL-WITH-GAPS`, or `FINAL`; it does not independently block fallback-report generation or the separate execution-lifecycle marker `CLOSED`, which is not a fourth report state.

### Compatible execution carriers

The skills impose three hard requirements on an execution agent. Any harness satisfying them is a legal carrier:

1. **Task injection**: accepts task text non-interactively through a headless CLI, session API, or script interface, so runs can be scheduled or triggered externally.
2. **Environment reach**: provides file-system read/write access for the artifact tree and at least one UI-driving channel, such as browser automation, desktop input, or delegated human operation.
3. **Bounded loop**: follows fresh observation → authoritative verification → progress-proof retry ladder → hard budget instead of running without bounds.

| Carrier | Carrier form | Status |
|---|---|---|
| OpenCode | Native skill discovery + `opencode run` headless | ✅ Verified; the methodology's home carrier |
| Claude Code | `claude -p` headless + skills + computer use | Architecture-compatible; community reports welcome |
| Codex CLI / ChatGPT | Non-interactive execution mode | Architecture-compatible |
| Gemini CLI | Headless print mode | Architecture-compatible |
| Cursor / Copilot (VS Code) | Agent mode + asynchronous coding agent | Partially architecture-compatible; weaker task injection may require external scheduling wrappers |
| OpenClaw / WorkBuddy / Hermes Agent | Host agents with a CLI or gateway entry | Architecture-compatible |

> **Compatibility caveat**: carriers other than OpenCode are compatible at the architecture level, not battle-tested. First real runs on a new carrier may require carrier-specific SOP additions; contribute those lessons back as project-side playbooks.

### Design tenets

- **Human-first judgment**: human GUI/TUI/CLI interfaces and HUMAN_API workflows stay under [UI] identity; machine callers use their product contract; internal APIs remain auxiliary.
- **Persona journeys first**: scenarios represent real user goals and continuous journeys. AC, scenario, and REVERIFY counts cannot substitute for branch coverage.
- **GUI fidelity**: when a human persona's primary GUI is reachable, real GUI events are mandatory; CLI/API cannot be used merely to ease automation or bypass UI defects.
- **Bounded autonomy**: fresh perception, authoritative verification, progress-proof retries, scoped blocking, and hard budgets ensure every task terminates with a report.
- **Scoped execution profiles**: `SINGLE_WRITER` always includes the autonomous long-task core and one-shot resumption; `PARALLEL_UNATTENDED` adds leases/CAS/fencing only for actual parallel writers or external takeover.
- **Risk-bounded coverage**: high-risk cells are mandatory while ordinary combinations remain risk-sampled; Pairwise is explicitly non-exhaustive and never becomes a hidden full Cartesian product.
- **Portable fixtures**: repayment, permission governance, and user order handling share one schema with domain-specific data kept outside the core methodology.
- **Machine-checkable gates**: coverage, mapping, evidence, encoding, and report truth tables are computed and tested with positive and negative fixtures rather than asserted by prose.
- **Carrier neutrality**: OpenCode is one supported carrier, not a dependency; other agents can execute a frozen task book without owning these skills.
- **Standards alignment**: ISO/IEC/IEEE 29119-3 documentation separation, three-state reporting, and explicit artifact conventions.

### Install

Choose one of three equivalent installation routes.

**Route A — HTTP catalog (native, zero copy)**

Add the catalog URL to `opencode.json(c)`. This release is pinned to `v1.1.1`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["https://cdn.jsdelivr.net/gh/linjz3376/agentic-uat@v1.1.1/catalog/"]
}
```

**Route B — npm**

Windows Command Prompt:

```bat
npm i -g @linjz/agentic-uat@1.1.1
xcopy /E /I "%APPDATA%\npm\node_modules\@linjz\agentic-uat\skills\*" "%USERPROFILE%\.config\opencode\skills\"
```

macOS / Linux:

```sh
npm i -g @linjz/agentic-uat@1.1.1
mkdir -p ~/.config/opencode/skills
cp -R "$(npm root -g)/@linjz/agentic-uat/skills/." ~/.config/opencode/skills/
```

**Route C — git**

```sh
git clone --branch v1.1.1 --depth 1 https://github.com/linjz3376/agentic-uat
# Add this to opencode.json(c):
# "skills": ["/absolute/path/to/agentic-uat/skills"]
```

After installation, an intent such as "test module XX thoroughly" routes to the governance skill for task-book generation; executing that book routes to the execution skill. Any carrier satisfying all three requirements above can execute the frozen book—OpenCode, Claude Code, Codex, or your own harness.

### Repository layout and versions

```text
skills/   The two portable skills in directory form
catalog/  HTTP catalog for Route A: index.json plus the files for each skill
README.md Complete English and Chinese documentation
LICENSE   MIT license
```

- Bundle package version: **1.1.1**
- acceptance-contract-governance: **1.13.16** ([changelog](skills/acceptance-contract-governance/references/changelog.md))
- simulated-user-acceptance: **3.13.16** ([changelog](skills/simulated-user-acceptance/references/changelog.md))

The package semver tracks the bundle. Each skill maintains its own version history in its changelog.

### License

MIT © linjz. See [LICENSE](LICENSE).

---

## 中文

Agentic UAT 是面向 AI 智能体时代的用户验收测试双技能方法学包：

- **acceptance-contract-governance**（v1.13.16）把「重点测 XX」转换为自包含、可直接执行的验收任务书：完成准则覆盖任务书全部强制义务，不只看 AC/Case 状态；指定动态操作必须真实发生，生成期抽样不得删减执行旅程，未合法归因的漏做或冒充已执行都会使轮次未闭合。任务书带真实入口（`[UI]`/`[MACHINE]`）的 AC-ID 验收点、场景建模、测试依据（test basis）四活源（PRD 横切、缺陷台账、现行 UI/端点侦察、十一维深度分析）、机验覆盖度量与收官闸。每份任务书头部带六值执行就绪结论，并只使用受控的 8 个执行前图标，读者一眼即可判断能否直接开测。任务书的授权清单按三层书写——任务书自带授权（测试环境业务写入与清场，启动即生效）、专项确认（重启、未声明的账号或配置、真实外部效果）与恒定禁止——执行侧不会再默认退回只读。任务书头部还可以预授予具名的专项确认项（如服务 X 的重启窗），启动即执行，不在中途发问。上一轮留下的未关闭项（补测任务单、未触项、待裁定）进入固定路径的跨轮待办，下一份任务书必须逐条承接。测试缺口类条目以四种方式之一落定（新验收点、挂 GATE_BLOCKED 链、带三类理由之一的显式 N/A、范围外·保持 OPEN），由任务书循环之外的事件关闭的条目（未签风险接受、下轮建议、残留数据、待补落盘）只携带保持 OPEN 或承接为新验收点；「不在本任务书范围」不得记 N/A。任务书还带一份轮次契约（输入、输出、交付物、验收门禁、证据、报告与闭合状态），并在启动前列出全部待确认事项，操作者可用一句话授予清单内的全部 L2 项。每次生成任务书（命名不同）即一轮的开始，并在轮次索引登记一行。长链任务按场景分批（默认一场景一批），每批带进入/退出条件与判定点；任务书声明续跑 driver（自循环 / 外部触发 / 编排器）与自包含续跑口令，回合收尾把批次、下一动作与续跑指令落盘，回合边界不再等于执行终点。预算只作成本护栏：到达阈值只触发检查点，只有 L3、安全 NO_GO、操作者显式停止或宿主真实成本上限才停止。另附术语三档表：正文用中文、机读契约（状态码、字段名、文件名）保留英文，执行者读中文方法、机算仍对得上字段。frontmatter 同口径：description 中文成段加英文术语，routing 示例与线索中英文并收；可复核的词面路由回归（负例人工标注期望、平票弃权、留出集与调参探针零重叠）显示改动前 8 项失败、改动后 76 项 0 失败；同名词但语义域外的请求词面层不可分，留给语义路由层。
- **simulated-user-acceptance**（v3.13.16）以真实用户身份执行任务书：启动即冻结任务书全义务清单（AC/Case 操作、场景流、G0、独立 DOC 审计、清场、指定产物与完成准则），逐项映射实际动作、入口可见结果、证据与偏差；源码、grep、静态分支、外围拦截或存量数据不得冒充指定动态操作，抽样计划在 RUNNING 前冻结，冻结后不得跳过任何计划 Case、AC、场景流、旅程步骤或路由，UI 主证未归档即降为 PARTIAL。执行面覆盖 persona 端到端旅程、有界交互控制、UI 主证、L1/L2/L3 覆盖、受阻归因审计（`UNREACHABLE`/`UNAUTHORIZED`/`OBSERVABILITY_BLOCKED`/`DEFERRED`/`BUDGET_EXHAUSTED`/`OMITTED`）、三态报告（`FINAL`/`FINAL-WITH-GAPS`/`INTERIM`）与产物树闸门。每次复测都即时更新当前判定，并把被替代的 Run 标为 `SUPERSEDED`（保留审计、退出当前结论）；报告头部写明结论可用还是需要复测。开跑前执行侧先输出开局授权对账卡，列明已授予、任务书头部已预授予、异步请求（附默认替代）与禁止的事项；同一授权缺口影响三个及以上验收点时只发一次异步请求，而不是静默记为未授权。启动指令里点名的专项项（如「可以重启 X 服务」）即视为该项已确认，不再重复请示。执行从不为提问而停下：专项项按默认替代路径继续推进，请求异步发出，WAITING 只留给系统事件。复测是一次判定：同一回合内必须回写当前判定、结构化复现记录、缺陷台账与报告（带重签头），报告逐项状态必须与当前判定表和台账一致。每个交付物都有闭环行（何时必须存在、必含什么、签发前过什么闸、谁消费、如何关闭）；清场项以 CLEARED 或带处置的 RESIDUAL 收尾，所有未关闭项进入跨轮待办。待办条目带稳定 ID，只由对应的关闭事件关闭（补测条目在承接验收点登记判定后关闭，治理事件在新任务书签发且已解决时关闭）；风险接受到期未签仍然保留；报告根不可写时，任一获准位置可写就留下一个完整的待补落盘包（报告、执行日志、未关闭项、未入台账缺陷），全部不可写则回复自含的聊天版、由操作者在下轮启动指令携带全文；下一次开局对账时先出对账卡再补落盘，并把这些条目登记进跨轮待办与缺陷台账。复现记录随缺陷台账条目保存；复测须同时满足原记录可得且前置可重建、复测构建已记录、变更依据可得才成立，同构建「没复现」不改判为通过；每次复测都重签报告头部（报告状态、结论可用性、图标计数、门禁结果、闭合状态）：同一状态族内原地更新，跨状态族按新状态族的文件名重新签发（旧版本归档）。待确认事项在进入 RUNNING 前一次列齐，执行中不做阻塞式提问；任务书声明范围内的第二账号/提权与远端配置默认自动授予，重启仍属专项确认且必须在执行前取得。轮次以任务书为单位：一份任务书从生成到闭合即一轮（任务书命名即轮次 ID），执行中断在同轮续跑，收口后的复验以新任务书开始即新轮次。每轮都是可独立验收的交付整体：报告头写轮次交付门禁结果与派生的闭合状态（`UNCLOSED` / `GAPPED` / `COMPLETE`），未闭合的轮次可以收口但不得被表述为完成。执行按场景批次推进并遵循任务书声明的 driver，长链任务无需操作者反复说「继续」；每回合收尾写下一动作与自包含续跑指令，无 driver 时记为 `PAUSED_AT_TURN` 并报「已暂停·未闭合」，不得写成完成。收口后的补测/复验轮默认只跑受影响项；证据未归档或预算阈值都不再是提前签发的理由。入口纪律成闸：每验收点带入口举证卡，入口与入口形态签发即锁定（改入口等于新轮），混合入口强制拆分（配置动作不得用接口代做），输入保真分级（DOM 合成事件不能证明交互保真），证据与入口形态不一致一律降为 PARTIAL 而不是判通过。入口身份与形态分轴：GUI/TUI/CLI 是人机界面，API 是编程契约；人类用 API 属 HUMAN_API、身份 [UI]，只有产品明确交付的机器调用方才是 MACHINE_API、身份 [MACHINE]。执行按显式循环推进（想、核状态、做、记账、对账），并附可直接复制的账本：每个未知点至少三条路径的探索计划卡、进度快照、失败日志、副作用实时账，以及义务账、Case 账、缺陷账三本收口账。判定只在账本行写入时生效，写不了复现记录的 FAIL 降为 PARTIAL，改判必须锚到冻结判据留痕，报告数字单一来源；三本账任一缺失或未逐对象对账，轮次不得 CLOSED（为 0 或不适用时写一行说明）。失败是候选不是结论：判定为 FAIL 前必须反证（换数据样本、状态、入口或参数重试）、对齐任务书与设计文档及接口规范、排除数据、状态、入口、参数、判据、深度、环境与授权归因；换样本后不再失败的候选，没有非产品归因与证据不得转通过，否则按疑似间歇重复并如实上报；复现记录带反证段，报告写反证覆盖率与候选去向分布。同一道论证闸适用于所有非通过终态：受阻、部分、待定性与失败都必须带证据论证；受阻先答四问（入口参数状态、换层、授权、观测通道），部分至少有一次补证尝试（N/A 理由仅限前置不可重建、替身结果、观测通道不可用），每个候选写清为什么是这个去向、还剩什么没试。天然豁免的受阻（延期、未做、真实成本上限、明示禁止）按各自证明，不强行套重试闸；论证没做完的受阻项仍是受阻并登记偏离，不得改记为部分。

**不是什么**：不是用于搭建测试智能体的框架，也不是单元测试生成器；它是让 AI 执行体完成用户验收测试、由人类保留裁判权的方法学。

### 两技能如何协作

```text
你说出意图             生成侧治理                        执行侧验收                    闭环回灌
「重点测 XX」  →      acceptance-contract-governance → simulated-user-acceptance → 项目侧知识
                     ├─ 四活源挖素材                     ├─ persona 真实连续旅程       （B 表变异假设、
                     ├─ 场景建模 + AC-ID 验收点          ├─ UI 主证 + 受阻归因审计        fixtures/playbooks、
                     ├─ 自包含任务书                     ├─ 三态报告与产物树             新验收点提交、
                     └─ 门槛与风险选择                   └─ 本轮实际执行与证据           下一轮生成）
                     生成任务 ≠ 执行任务                     执行期只看本轮任务书+本轮实测
```

以下分工以治理技能内 `references/skill-interface.md` 为单源：

| 关注点 | 归属 | 含义 |
|---|---|---|
| test basis、AC-ID、覆盖公式 | 生成侧治理 | `coverage-metrics.md` 是唯一权威 |
| 报告三态、产物树、证据命名 | 执行侧验收 | `artifact-conventions.md` 是唯一权威 |
| 执行期使用的规范 | 本轮任务书冻结快照 | 不追随外部技能最新版本；宿主更严安全规则始终优先 |
| 生成任务与执行任务 | 严格分离 | 任务书先生成并经评审再执行；生成与执行不合并为一步 |

典型流程：你说「重点测 XX 模块」或「全项目深度测一遍」→ 治理技能产出自包含任务书 → 任意满足任务注入、环境可达和有界循环三项要求的执行体拿着任务书，按执行侧纪律完成验收 → 报告落产物树 → 经验回灌项目侧知识库，新验收点提交给下一轮生成。

### 覆盖与执行模型

本包同时度量需求覆盖与业务组合覆盖。彼此独立的简单 AC 可使用轻量路径；任一 AC 存在联合条件、显式判定表或状态转换、高风险组合、场景重分组、跨场景或复验归格时，则必须展开组合覆盖 profile。

术语：AC＝验收点，Cell＝业务条件组合格，Case＝执行子用例，Run＝一次执行，profile＝组合覆盖方案。

- **设计期**：以当前 test basis 定义维度、取值和约束。每个必需 Cell 至少有一个主 Case，每个 Case 固定一个主 Cell 和一个主 AC；独立简单 AC 以隐式单格 `AC=Case` 简并。高风险边界与拒绝格必须执行，普通组合可 Pairwise 或保留为带残余风险的候选格。Case 数量由选择结果派生，禁止先定 31 或 64 条再倒推覆盖。
- **执行期**：Run 主表一行记录一次执行；Run-Case 明细一行一个 `Run×Case`，逐断言保存判定和证据；Case 状态表记录已执行 Case，也记录有证据证明未实现或不适用的 SKIP_EVIDENCED Case 与 GATE_BLOCKED Case；后两类不要求产品执行 Run。以最近一次覆盖该 Case 全部计划断言的有效 Run-Case 明细（FULL，完整断言执行，且复测 Run 的 `retest_outcome` 不是 `NO_REPRO`/`INVALID`）作为基线；较晚的 Run-Case 明细（PARTIAL，部分断言执行）只补充或降级——部分 FAIL 覆盖旧 PASS，部分 PASS 不能整体改判为通过，无完整基线的部分 PASS 只能是 PARTIAL。复验（REVERIFY）通过 `reverify_of` 保持原 Case 身份。
- **判定与证据**：AC 当前状态聚合主、次全部断言；混合判定（MIXED）保留完整原因（cause）集合，预算耗尽和遗漏不得被掩盖为合法的外部缺口。计划引用决定证据是否必须归格，不得通过改标 `UNMAPPED_OBSERVATION` 绕过归格要求。证据完整性决定 `INTERIM`、`FINAL-WITH-GAPS` 或 `FINAL`，但不额外阻止保底报告或独立执行生命周期结果 `CLOSED`；`CLOSED` 不是第四种报告状态。

### 兼容执行载体

技能对执行体只有三项硬要求，任一 harness 满足即成为合法载体：

1. **任务注入**：支持 CLI headless、会话 API 或脚本接口等非交互任务文本注入，使窗口与触发器可以按计划执行。
2. **环境可达**：支持文件系统读写产物树，并至少提供一种 UI 驱动通道，例如浏览器自动化、桌面输入或委托真人操作。
3. **有界循环**：遵守新鲜感知 → 权威求证 → 进展证明重试阶梯 → 硬预算，而不是无界自由运行。

| 载体 | 形态 | 状态 |
|---|---|---|
| OpenCode | 原生技能发现 + `opencode run` headless | ✅ 已实证，方法学的原生载体 |
| Claude Code | `claude -p` headless + skills + computer use | 架构兼容，欢迎社区实测反馈 |
| Codex CLI / ChatGPT | 非交互执行模式 | 架构兼容 |
| Gemini CLI | Headless print 模式 | 架构兼容 |
| Cursor / Copilot（VS Code） | Agent 模式 + 异步 coding agent | 部分架构兼容；任务注入较弱时可能需要外部调度包装器 |
| OpenClaw / WorkBuddy / Hermes Agent | 带 CLI 或 gateway 入口的宿主 agent | 架构兼容 |

> **兼容性说明**：OpenCode 之外的载体仅经过架构层核对，尚非实战验证。新载体首次真实执行可能需要补充专属 SOP，欢迎将这些经验回灌为项目侧 playbook。

### 设计原则

- **人类判断优先**：人类 GUI/TUI/CLI 界面与 HUMAN_API 工作流始终归 [UI] 身份；真实机器调用方使用产品契约；内部 API 只作辅证。
- **persona 旅程优先**：场景表达真实用户目标与连续旅程，AC、场景和 REVERIFY 数量都不能替代分支覆盖。
- **GUI 拟真**：人类 persona 的日常主 GUI 可达时必须使用真实 GUI 事件，不得为自动化省事或绕过 UI 缺陷改用 CLI/API。
- **有界自主**：新鲜感知、权威求证、进展证明重试、最小作用域阻塞和硬预算，确保每个任务都能终止并出报告。
- **执行模式分域**：`SINGLE_WRITER` 始终包含自主长任务内核和一次性汇总判定；只有真实并行写者或外部接管才由 `PARALLEL_UNATTENDED` 增加租约、CAS（比较并交换）和 fencing（隔离旧写者）。
- **风险有界覆盖**：高风险格必须执行，普通组合按风险抽样；Pairwise 明确非穷尽，不得暗中退化为全笛卡尔积。
- **可移植夹具**：履约还款、权限治理、用户办单共用同一 schema，行业数据留在通用内核之外。
- **机验质量闸**：覆盖、映射、证据、编码和报告真值表均由正反夹具计算验证，而不是仅靠文字声明。
- **载体中立**：OpenCode 是受支持载体之一而非依赖；其他 agent 不安装本技能也能执行冻结任务书。
- **标准对齐**：对齐 ISO/IEC/IEEE 29119-3 文档分层、三态报告和显式产物约定。

### 安装

以下三种方式等价，任选其一。

**方式 A：HTTP catalog（原生零拷贝）**

在 `opencode.json(c)` 中加入 catalog 地址。本发布固定为 `v1.1.1`：

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["https://cdn.jsdelivr.net/gh/linjz3376/agentic-uat@v1.1.1/catalog/"]
}
```

**方式 B：npm**

Windows 命令提示符：

```bat
npm i -g @linjz/agentic-uat@1.1.1
xcopy /E /I "%APPDATA%\npm\node_modules\@linjz\agentic-uat\skills\*" "%USERPROFILE%\.config\opencode\skills\"
```

macOS / Linux：

```sh
npm i -g @linjz/agentic-uat@1.1.1
mkdir -p ~/.config/opencode/skills
cp -R "$(npm root -g)/@linjz/agentic-uat/skills/." ~/.config/opencode/skills/
```

**方式 C：git**

```sh
git clone --branch v1.1.1 --depth 1 https://github.com/linjz3376/agentic-uat
# 在 opencode.json(c) 中加入：
# "skills": ["/absolute/path/to/agentic-uat/skills"]
```

安装后，「重点测 XX 模块」会路由到治理技能生成任务书；执行该任务书会路由到执行技能。任何满足上述三项要求的载体都能执行冻结任务书，包括 OpenCode、Claude Code、Codex 或自建 harness。

### 仓库结构与版本

```text
skills/   两个可移植技能的目录形态
catalog/  方式 A 的 HTTP catalog：index.json 与各技能文件
README.md 可独立阅读的中英文完整文档
LICENSE   MIT 许可证
```

- 整包版本：**1.1.1**
- acceptance-contract-governance：**1.13.16**（[变更记录](skills/acceptance-contract-governance/references/changelog.md)）
- simulated-user-acceptance：**3.13.16**（[变更记录](skills/simulated-user-acceptance/references/changelog.md)）

整包按语义化版本（semver）演进，两个技能分别在各自变更记录中维护独立版本历史。

### 许可

MIT © linjz，详见 [LICENSE](LICENSE)。
