# 覆盖度量口径（唯一权威）

> 本文件是覆盖公式**唯一权威源**：ACG 生成时读取并把公式内联进任务书冻结快照；SUA 自检 #15 至 16 使用内联公式，不另定义分子分母。技能不依赖 Python/Node/Shell；机算优先，工具缺失时手工对账并留痕，不得虚构结果。

## 0. 条目分层（先于四桶与三度量）

- `PRODUCT`：含产品行为、用户结果或真实机器调用方契约，进入产品 AC、四桶与三度量。
- `AUDIT`：仅需文档/清单/证据一致性核对，无产品行为，使用 AUDIT-ID 进独立 coverage-audit，按已核/未核对账；**不进入产品四桶、需求覆盖率分母/分子、未触率或 UAT 三态**。
- `MIXED`：同时含产品行为与文档承诺，拆成产品 AC 与 AUDIT-ID 两个链接，分别判定，不得互相计分。
- 已交付且无冲突的 AUDIT 条目可以是「已核」，不得因无产品 AC 落入「纯未覆盖」。

## 1. 三度量（执行期，审计节机算）

| 度量 | 公式 | 分子细则 | 分母细则 |
|---|---|---|---|
| 需求覆盖率 | 本轮实际发生产品验证的需求源条目数 / 需求源条目总数 | 对账表「执行期落判」证明至少一个承接**产品 AC（UI/MACHINE）**实际为 ✅（PASS）/❌（FAIL）/PARTIAL/⏸️（HOLD_DECISION）；DOC/AUDIT 永不计入。只有设计期「覆盖」桶或全部 AC 仍 GATE_BLOCKED 不得计入。HOLD_DECISION 有实测观察可计入，⏭️（SKIP_EVIDENCED）不计 | 覆盖对账表逐条登记的需求源条目总数 |
| UI 证据覆盖率 | 有判定时附有**对应入口主证**的 UI PASS 数 / UI PASS 数 | 判定时的 GUI 截图/DOM、TUI/CLI 终端读屏/输出或人类 API 调用方可见响应+最终业务结果；事后补证不计 | 全部 UI PASS 数；0 时 N/A+理由；大于 0 且低于 100%→INTERIM |
| 未触率 | 归因审计后仍为 GATE_BLOCKED 的唯一 AC 数 / AC 总数 | GATE_BLOCKED 六类归因全部计入，包括转为 UNREACHABLE 后仍 GATE_BLOCKED 的项；只有补测后已不再 GATE_BLOCKED 才剔除 | §3 主表全集唯一数（scan 口径） |

**SKIP_EVIDENCED 不计入需求覆盖率分子**。SKIP_EVIDENCED 是「有证据的未实现/不适用」声明：它闭合该点（收官闸意义的终态归宿），但产品侧验证未发生，不构成覆盖率意义的落判。此细则把执行侧的「有终态落判」收窄为「有产品验证落判」——按前者算是 45/45，按后者算是 38/45。

示例：设计期四桶为 45 条需求＝覆盖 34＋⏭️ 7＋⏸️ 4＋纯未覆盖 0。若执行期落判为：覆盖桶 34 条均有产品 AC 判定、⏸️ 桶 4 条均已实测并判定为 HOLD_DECISION，则需求覆盖率＝(34+4)/45＝84.4%。另 7 条 SKIP_EVIDENCED 为产品未实现，不压测试责任，也不垫高覆盖率。

分母为 0 → 写 N/A+理由；机算优先，工具缺失手工对账留痕。三度量仅作审计，报告首节必须逐关键 persona 写业务目标、实际连续旅程及完成/失败/受阻的定性结论，不新增旅程通过率 KPI。

执行期对账表固定列：`需求条目 | 条款出处 | 承接 AC | 设计期桶位 | 执行期落判 | 是否计入分子`。执行期落判必须来自本轮实际 AC 状态，不得直接复制设计期桶位。

## 2. 设计期度量（仅 PRODUCT 条目，生成期头部/回执）

AUDIT 条目不进入本节四桶，独立报告已核/未核数；MIXED 先拆链接。

| 度量 | 内容 | 闸 |
|---|---|---|
| 需求归宿分布（四桶） | 覆盖 / ⏭️ / ⏸️ / 纯未覆盖 各机验数 | 必须以生成 AC 前先从活源正文抽取的独立 `REQ-ID` 原子条款台账为分母（不落明文台账不得写「纯未覆盖=0」）；四桶计数与头部声明逐桶一致；**纯未覆盖必须为 0**（ACG G4 P1）；回执七项摘要必报 |
| 颗粒度覆盖四维报数（透明分母） | ①条款覆盖（已归宿 `REQ-ID` / 台账总数）②字段与筛选覆盖（有具体约束断言项 / 活源抽取总数）③枚举与状态值域覆盖（已覆盖值或显式分组 / 活源全集数）④契约参数与响应结构覆盖（已验证公共头、入参与响应结构项 / 契约定义总数） | 每维同时报分子与独立分母（不适用标 N/A+理由），**禁止只报百分比或只报负向占比掩盖绝对缺口**；只作盲区暴露与深度透明度指标，不设产品质量及格线 |

**反自证分母硬闸（防恒真 0 缺口）**：
- 严禁以 AC 列表充当需求分母（把 N 条 AC 逐条改写一句冒充 N 条需求，从而恒得「覆盖 N / 纯未覆盖 0」）；
- 严禁把多项原子规格（如 20 个表单字段的必填/长度/只读、10 个筛选项、8 个公共头或全部枚举值）整段压缩成 1 条粗颗粒「需求」吞并；
- 正常深度任务书的 `REQ-ID` 原子条款总数独立于 AC 数（通常 ≥ 产品 AC 总数；允许单条 AC 聚合多个紧密同表单字段断言，但每个被聚合的 `REQ-ID` 必须逐条映射到具体 AC 及其对应断言，且执行期须逐子项验证留证）。违反任一条=自证分母造假，直接返工。

四桶定义（设计期口径）：

- **覆盖**：≥1 个产品 AC（UI/MACHINE）承接该需求条目；DOC/AUDIT 不算产品验证；
- **⏭️**：产品未实现/不适用，标记为 SKIP_EVIDENCED **且带声称出处 + 侦察证据**（缺任一 → 桶位无效，视同纯未覆盖）；
- **⏸️**：源间口径冲突，需求记 ⏸️ 桶 **且进冲突登记表**（任务书 §8 或等价节，缺登记 → 桶位无效）；承接 AC 在任务书期为 ○（PLANNED），实测后判定为 HOLD_DECISION；
- **纯未覆盖**：无任何承接且无上述任一理由——**出现即返工**。

## 3. 机验算法

### 3.1 需求归宿四桶计数

1. 仅定位 PRODUCT 需求对账表，先按表头取得「设计期桶位」列号，逐产品需求行读取该列，禁止按尾格猜；AUDIT 表不进入本算法。
2. 桶位列归一化：去注释与空白→覆盖/⏭️/⏸️；无 AC 且无合法桶位=纯未覆盖。
3. 执行期另读「执行期落判」「是否计入分子」列；尾格仅是分子判定，不得当设计期桶位。
4. 判定：四桶计数==头部声明，且总数==PRODUCT 需求行数。AUDIT 另算已核/未核。六列正例 `需求/出处/AC/设计期桶位/执行期落判/是否计入` 必须可读。

### 3.2 §3.5 深度表并集闭合（含同域缩写展开）

1. 主表全集 = self-check-gates §1 scan 口径（区间扫描 + 门槛前缀行收集）；
2. §3.5 各行按 `AC-<域>-<基号><接续令牌>*` 抽取，接续令牌两种：
   - `~NNN` 区间 → 展开为基号至 NNN 的**全号段**（`AC-IMP-201~218` = 201 至 218 逐号展开）；
   - `/NNN` 列举 → 追加该号（`AC-IMP-202/210/215` = {202, 210, 215}）；
3. 取并集 U_D，**双向**对账：
   - 主表有而 U_D 无 = **漏标维度** → 返工；
   - U_D 有而主表无 = **幽灵标注** → 返工。

只用首号匹配的正则会把 `AC-IMP-201` 至 `218` 这类区间误读为单点 201、把 `203/204` 误读为 203；反例见 `references/pitfalls.md`「AC-ID 区间与并号裸正则展开」条。**本闸禁止单条正则直接判定**：凡含正则的闸，先用一条正例和一条反例做活体测（见 `references/self-check-gates.md` 通用纪律②）。

### 3.3 按需业务覆盖 profile：Cell、Case、Run 与证据

只要任一 AC 存在至少两个需联合判定的业务条件、显式判定表/状态转换、高风险组合、场景重分组，或需跨场景/复验归格（把证据映射到计划 Cell、Case、断言），就必须在相应范围展开本节；触发看业务判定关系，不看 AC 文本拆分结果，禁止把联合判定拆成表面独立 AC 绕过。仅当全任务所有 AC 均无任一触发时才允许整份任务书 N/A，并逐项留证明；混合任务（部分 AC 触发的任务）中其余独立 AC 按隐式单格处理（一个 AC 即一个 Cell）。业务维度、值和约束只存在于任务书实例，技能核心不得硬编码还款、权限、办单或任何行业字段。

### 实体与身份

| 实体 | 必备语义与稳定性 | 计数口径 |
|---|---|---|
| Cell-ID | 一个经约束裁剪后的有效条件组合；含来源、风险、选择方式、计划/候选归宿。语义或预期改变时新建并留对照映射表 | 只作设计覆盖格，不直接算执行通过 |
| Case-ID | 一个可执行子用例；固定 **1 个主 Cell+1 个主 AC**，另有数据/前置/步骤/预期。可有次 Cell/次 AC，但须逐断言映射 | 每个唯一 Case 只计一次执行子用例；次关联不重复计数 |
| S-ID | 真实 persona 连续旅程及步骤映射 | 不是组合覆盖主键；场景重排只改映射，不改 Cell/Case/AC |
| Run-ID | Run 主表一行一次实际执行，含 run_kind、reverify_of、retest_outcome、环境、判据哈希和时间；Run-ID 唯一，不写跨 Case 总 verdict | REVERIFY 链接原 Run，复用原 Case/AC 并新建本轮 Run，不生成新设计覆盖 |
| Run-Case 明细 | 一行一个 `Run-ID×Case-ID`，含主 AC/主 Cell、逐断言 verdict 和证据；联合键唯一 | 允许一个 Run 多 Case，但每个 Case 独立判定；无产品执行的 SKIP_EVIDENCED/GATE_BLOCKED 可在 Case 状态表以 Run=N/A 闭合 |
| Evidence | 引用 Run-Case 联合键及 assertion；无产品执行的 SKIP_EVIDENCED/GATE_BLOCKED 引用 Case 状态记录和归因/存在性证明 | 无有效映射不得计入覆盖；文件数量不等于 Case 数 |

ID 建议采用 `CELL-/CASE-/RUN-<域>-<序号>` 等稳定键，Case/Cell 不嵌入 S-ID、日期或 REVERIFY 前缀；Run 可另带时间戳。AC 子字母仍只用于验收点插项，不得充当 Case 变体。`AC=Case` 表示整份任务书未启用本节时，一个 AC 即一个 Cell、一个 Case，不必另建显式 Cell 文档；混合任务中的独立 AC 也以隐式单格纳入统一对账，不得出现无主 Cell 的显式 Case。

一个 Cell 可由多个 Case 支撑，一个主 AC 也可由多个 Case 支撑；同一主 AC 不得用单个通过样本吞掉其他计划 Case 或次断言。AC/Case 当前判定必须聚合所有主/次关联断言，并保留其余未闭合项，禁止选择性取样。

### 生成与选择契约

1. **维度表**：`dimension | values | source | constraints/applicability`；每维取值必须来自当前 test basis/现行侦察，约束裁剪须留来源，禁止为了凑数制造非法组合。
2. **Cell 表**：`Cell-ID | condition tuple | source | risk | selection | PLANNED/CANDIDATE/EXCLUDED+理由`。安全、越权、资金、不可逆项，以及关键档/高风险的边界、非法转换和明确拒绝格按计划强制项处理；普通边界、普通拒绝格和其他高维组合可按风险进入 Pairwise 或 CANDIDATE，Pairwise 标「非穷尽」，候选格进入残余风险，不得重新制造指数级全量。
3. **Case 表**：`Case-ID | primary Cell | primary AC | secondary Cell/AC+断言 | S-ID/步骤 | 数据/前置 | 预期`。每个必需 Cell 至少一个主 Case；缺一格即生成返工。Case 数由已选 Cell 和必要数据实例派生，**禁止先指定 Case 总数再倒推覆盖**。
4. **计划锁定**：执行前冻结必需 Cell、计划 Case、主 AC 和选择理由；新增实测观察不得静默改计划分母。范围/test basis 改变回生成侧修订，候选未选项不冒充 OMITTED。
5. **D1 至 D11 与业务矩阵正交**：前者回答使用哪些测试技术与深度，后者回答哪些业务条件组合被选中；不得用十一维打勾替代 Cell 归格，也不得用 Cell 数量替代内容保真、权限或安全深度。

### 执行、复验与阻塞归格

- **Run 主表**：一行一次执行，`Run-ID | run_kind | reverify_of | retest_outcome | environment | criteriaHash | observed_at`；Run-ID 唯一，run_kind 仅 INITIAL/REVERIFY/EXPLORATORY，不写跨 Case 总 verdict；`retest_outcome` 复测 Run 必填（PASS/STILL_FAIL/PARTIAL/NO_REPRO/INVALID，非复测为 null）。
- **Run-Case 明细**：一行一个 `Run-ID×Case-ID`，联合键唯一，记录主 AC/主 Cell、`AC-ID#assertion=verdict` 集合和证据；一个 Run 可服务多个 Case，但每个 Case 独立 verdict/evidence，禁止单行多值 Case 或共享一个总判定。Evidence 引用联合键+assertion，重复复用也须逐断言登记。
- **Case 状态表**：
  - `Case-ID | currentRun-ID/N/A | current verdict | proof/解除条件`。
  - PASS/FAIL/PARTIAL/HOLD_DECISION 必须有实际 Run-Case 和对应主证（跨轮未复现的复验例外：新轮当前判定记为 FAIL，`current_run_id` 写旧轮基线 `<轮次 ID>:<Run-ID>` 作身份索引，本轮 `retest_outcome=NO_REPRO` 的复测 Run 是本轮实测依据，旧轮证据只经台账 RR（复现记录）条目引用归格、不计本轮执行覆盖分子；引用旧轮 PASS/FAIL 结论而不在本轮执行才是跨轮拼接）；
  - SKIP_EVIDENCED 可以无产品执行 Run 但须有存在性/通道证据；
  - GATE_BLOCKED 可以 Run=N/A，以归因证明和解除条件闭合，DEFERRED/OMITTED 不得被迫伪造执行 Run。
- **当前有效 Run 与部分复验**：
  - 同一冻结 Case、同环境和判据哈希下，以本轮 observed_at 最新且映射/主证要件完整的 **FULL 有效 Run-Case**（FULL Run 指断言全部执行的 Run）作为当前基线（`retest_outcome` 为 `NO_REPRO`/`INVALID` 的复测 Run 不参与基线选择）；
  - 用于整体替换基线的复验必须覆盖该 Case 全部计划断言。
  - 较晚 PARTIAL Run-Case（较晚 PARTIAL Run 指晚于当前基线的 PARTIAL Run）只补充或降级当前断言，部分 PASS 不得把旧 FAIL 整体改判为通过，但任何有效部分 FAIL 必须覆盖旧 PASS 并阻止对应 Case/AC PASS，其他 PARTIAL/HOLD_DECISION/GATE_BLOCKED 也按优先级进入报告。
  - Case 状态指针保留最新 FULL 基线 Run，后续部分 Run-Case 和断言明细全部入台账；
  - 无完整基线时部分 PASS 只能形成 PARTIAL，不得伪装完整通过。
  - 所有 Run 保留，INITIAL FAIL→FULL REVERIFY PASS 可取后者，INITIAL FAIL→PARTIAL PASS 仍取 FAIL，INITIAL PASS→FULL/PARTIAL FAIL 均取 FAIL；
  - 无效新 Run 只记缺口，不能任意挑选旧结论。
- **REVERIFY 身份**：
  - `reverify_of` 指向原 Run；
  - 每条新 Run-Case 必须与原 Run 中同 Case 明细的 AC/Cell 一致，原 Run 可含其他 Case，复验可选子集但不得改变身份。
  - 跨轮原 Run 只作身份索引，当前判定和覆盖计入只来自本轮有效 Run（跨轮未复现的复验例外见上文「Case 状态表」条）。
- **证据与次关联**：证据可复用，但每次复用须映射到相同事实支持的断言；多条件同时命中时，次 AC 只有在结果能区分其独立贡献或另有独立可观察断言时才可挂接，若结果已能由主条件完全解释，只归主因，不得叠加次规则的计入。改 S-ID、报告目录或文件名均不改变 Case 身份。
- **引用决定证据分类**：凡被计划 Run-Case、Case 状态、AC 判定、报告主证表或覆盖分子引用的证据，均为计划关联证据，必须完整归格；事后改标 `UNMAPPED_OBSERVATION` 或撤销声明不能豁免。只有 run_kind=EXPLORATORY、Case/AC/Cell=N/A 且无任何计划引用的观察，才是合法 UNMAPPED_OBSERVATION；非 EXPLORATORY 且完全无计划引用的普通附件记为 UNREFERENCED_ARTIFACT，也不计入覆盖，但同样不机械改变三态。任何附件一旦被计划引用即自动重归待归格证据，映射不全为孤儿、不计入覆盖，充作主证则 INTERIM。
- **阻塞与探索**：已点名的复杂/高风险分支必须有 Cell/AC/Case 或合法 EXCLUDED 依据；GATE_BLOCKED 挂在具体 Case，保留归因、解除条件和残余风险。探索发现属于当前范围且确认需要新增覆盖时，转生成侧评审并列探索转化债务，未转化前不得宣称该域覆盖完整；候选未选项不冒充 OMITTED。
- **CLOSED 与报告解耦**：CLOSED=全义务已逐项对账（已执行、合法归因或如实登记执行偏差）+ AC/Case 均终态或有归因 GATE_BLOCKED、判定登记完成、缺口已记录、保底报告已签发；全量对账不等于全部执行，证据完整性影响三态，不作为额外 CLOSED 条件。未对账，或存在执行偏差但未登记，不得 CLOSED；无执行偏差时登记「无」。执行期新发现设计缺 Cell/Case 时登记生成缺陷，能映射则映射并归因，不能修复则 INTERIM+CLOSED，不制造无出口。仍 READY 的 Case 先续跑，无法续跑则转有归因 BLOCKED 后再报告。

### 当前断言与 AC 聚合

Case 先聚合自身全部计划断言，AC 再聚合所有以它为**主或次 AC** 的计划断言；次断言不增加 Case 分母，但其当前失败必须阻止对应 AC PASS。用于 AC 展示的优先级如下，未被选中的状态仍保留在断言/Case 台账并参与报告，不得丢弃：

| 当前断言集合 | AC 展示状态 | 报告处理要点 |
|---|---|---|
| 任一 FAIL | ❌ | 产品反例成立；其余 PARTIAL/GATE_BLOCKED/HOLD_DECISION 仍分别决定 INTERIM/FINAL-WITH-GAPS |
| 无 FAIL，任一 PARTIAL | PARTIAL | INTERIM |
| 无 FAIL/PARTIAL，任一 HOLD_DECISION | ⏸️ | 要件齐可 FINAL-WITH-GAPS，缺要件 INTERIM |
| 无上述，任一 GATE_BLOCKED | GATE_BLOCKED（可为混合通过+阻塞） | 不得写成 PARTIAL；MIXED（即混合通过+阻塞）必须附完整 cause 集合（归因集合）与断言链接，缺明细保守判 INTERIM，含 BUDGET_EXHAUSTED 或 OMITTED 的必为 INTERIM，其余按类别判定 |
| 无上述，任一 SKIP_EVIDENCED | ⏭️ | 可闭合，并仍可按原三态规则进入 FINAL，但不计执行覆盖，不宣称领域验证完整 |
| 全部相关计划断言均 PASS | ✅ | 只有这一情形允许 AC PASS；次断言失败或未闭合不得豁免 |

报告三态同时检查计划 AC 与计划 Case 两个集合，按 SUA `references/artifact-conventions.md` §4.3 顺序判定表取首个命中：任一 PARTIAL、OMITTED/BUDGET_EXHAUSTED、映射或主证要件缺失、治理事件未关闭等，先判 INTERIM；仅余合法外部 GATE_BLOCKED（UNAUTHORIZED 须附请求时间戳或明示禁止）、要件齐的 HOLD_DECISION 时为 FINAL-WITH-GAPS；无缺口才 FINAL。FAIL 与 SKIP_EVIDENCED 不单独阻止 FINAL，但任一 AC 或 Case 的残余 GATE_BLOCKED/HOLD_DECISION 都不能被另一层的 PASS 抵消。基础未触率仍只按原 AC 公式计算。

### 派生度量（不与基础三度量混用）

**必需 Cell**=计划锁定的 PLANNED Cell，包含高风险 MANDATORY（计划强制项）格与本轮选中的 Pairwise/边界/状态格；CANDIDATE/EXCLUDED 不进入其分母，但分别保留残余风险或排除理由，禁止执行后改列以美化指标。

| 度量 | 公式/清单 | 口径 |
|---|---|---|
| 必需格归格率 | 至少有 1 个主 Case 的必需 Cell 数 / 必需 Cell 总数 | 生成期须=100%；分母 0 时 N/A+未启用理由 |
| 计划子用例执行覆盖率 | 当前有效 Run-Case 有本轮有效产品验证的唯一计划 Case 数 / 计划 Case 总数 | PASS/FAIL/PARTIAL/HOLD_DECISION 可计入；同一 Case 多 Run 只计一次，SKIP_EVIDENCED、GATE_BLOCKED 和无映射证据不计；不是产品质量及格线 |
| 计划子用例闭合率 | 已达本轮终态或 GATE_BLOCKED 六类归因的计划 Case 数 / 计划 Case 总数 | 报告共同前置=100%；外部阻塞仍按既有三态处理 |
| 高风险未覆盖格 | 无有效执行证据的必需高风险 Cell 清单 | 必须逐格展示 Cell/Case/原因/解除条件，不得被平均覆盖率隐藏 |
| 孤儿证据数 | 被任一计划 Run-Case、Case 状态、AC 判定、报告主证表或覆盖分子引用但缺有效映射的证据数 | 覆盖计入=0，改标签不豁免；无任何计划引用的合法探索观察另列，不混入分子 |
| 探索转化债务 | 范围内已确认新风险但未完成 Cell/AC/Case 评审的观察数 | 阻止「该域覆盖完整」声明，不反向篡改已冻结任务书执行结论 |

SKIP_EVIDENCED 可闭合 Case 但不计执行覆盖率，高风险未覆盖格须单列其「有证据未实现/不适用」性质；SKIP_EVIDENCED 仍可按原三态进入 FINAL，但不得据此宣称领域产品验证完整。FAIL 有有效产品验证，不属于未覆盖格，只表示产品结果不满足预期。GATE_BLOCKED、未执行与 SKIP_EVIDENCED 不得混写成同一种产品或执行结论。

持续维护的是当前维度模型、映射和未覆盖债务，不是继承历史 PASS。每轮仍从当前 test basis 重建冻结快照；历史 profile/报告仅在独立治理的对照映射表中作派生对照，不作生成基底，历史证据不自动成为本轮证据，禁止跨轮拼接任何上述比例。

## 3.4 输出图标、执行就绪与结论可用性

图标只作展示，`status_code` 是机器判据；不得为文档级结论新造图标含义。任务书与报告必须在头部给出文字码结论和现有图标计数，使读者无需翻全文即可判断能否执行、结论是否可用、是否需要复测。

#### 3.4.1 任务书执行就绪

任务书头部必须含六值 `执行就绪=<READY_TO_EXECUTE|PARTIAL_READY|NEEDS_CLARIFICATION|REVISION_REQUIRED|PROHIBITED|GATE_BLOCKED>`，并附图标计数：`○/⏭️/⛔/🚫/❓/⚠️/📝/🔧`。按顺序取首个命中：

1. 任一未关闭 `⚠️ REVISION_REQUIRED` → `REVISION_REQUIRED`，受影响范围不得执行。
2. 任一未关闭 `❓ NEEDS_CLARIFICATION` → `NEEDS_CLARIFICATION`，受影响范围不得执行。
3. 任一未关闭 `🚫 PROHIBITED` → `PROHIBITED`，先移除、改范围或改走替身/沙箱等效样例；恒定禁止项（L3）不得以授权解除。
4. 任一 `⛔ GATE_BLOCKED` 缺归因/解除条件，或全部剩余可执行项均受阻 → `GATE_BLOCKED`。
5. `⛔`（GATE_BLOCKED）均有归因和解除条件且仅阻塞自身作用域，至少一项 PLANNED 可执行 → `PARTIAL_READY`。
6. 其余：全部可执行项为 PLANNED，至少一条真实 persona 产品旅程，SKIP_EVIDENCED 均有存在性证据 → `READY_TO_EXECUTE`。

执行前置 `🔧`（TECH_OBS）未完成时按 GATE_BLOCKED 计入判定（缺解除条件为 GATE_BLOCKED，有解除条件且仅阻塞自身作用域为 PARTIAL_READY）；`closure` 非 N/A 的治理标记视为已关闭，不参与判定。

任务书 AC 状态列禁止出现 `✅/❌/◐/⏸️/👀`；源冲突不得预写 `⏸️`，只能写 `○ + 冲突登记 + 默认处置 + 裁定责任人`，执行后再判定为 HOLD_DECISION。需求归宿四桶的 `⏸️` 桶位是需求处置分类，承接 AC 在任务书期仍为 PLANNED。

#### 3.4.2 报告结论可用性与复测

报告头部必须含两值 `结论可用性=<CONCLUSION_USABLE|RETEST_REQUIRED>`，并附 12 图标计数：`✅/❌/◐/⏭️/⏸️/⛔/👀/❓/⚠️/🚫/📝/🔧`。按顺序取首个命中：

1. 任一 `◐ PARTIAL`、活动 `👀 WAITING`、`PAUSED_AT_TURN` 待续、未关闭 NEEDS_CLARIFICATION/REVISION_REQUIRED/PROHIBITED、孤儿证据被用作主证、计划 Case 映射/证据要件缺失、GATE_BLOCKED（归因 OMITTED/BUDGET_EXHAUSTED）、FAIL 缺三关或反证段、复测后未重签或报告与当前判定表/台账不一致，或报告状态为 INTERIM（含仅因轮次交付门禁未过） → `RETEST_REQUIRED`，报告状态按既有规则为 INTERIM。
2. 任一 `⏸️ HOLD_DECISION` 缺待定性/默认建议，或 GATE_BLOCKED 缺六类归因或（非豁免类）缺四问答案或 N/A 理由，或 PARTIAL 缺补证尝试或 N/A 理由 → `RETEST_REQUIRED`。
3. 无上述缺口，且报告状态为 FINAL 或 FINAL-WITH-GAPS → `CONCLUSION_USABLE`。FAIL 有完整证据时仍为可用结论，不因为产品失败而要求复测。

复测（REVERIFY）必须实时落地：判定同时刻新建 Run，`run_kind=REVERIFY`、`reverify_of` 指向原 Run，Run-Case 明细逐断言写入。Case 当前判定按最新 FULL 有效基线更新（`retest_outcome` 为 `NO_REPRO` 或 `INVALID` 的复测 Run 不参与基线选择）：新基线写 `supersedes_run_id`，旧基线标 `history_status: SUPERSEDED` 并写 `superseded_by_run_id`；较晚 PARTIAL 只补充或降级当前判定，不建立替代链。历史 Run、证据和旧判定只追加保留、不删除不改写，但只有 `CURRENT` 记录参与当前覆盖率、当前结论和三态判定。字段与判定链见 `icon-governance.md` §9。复测成立须过有效性前置（原复现记录可得且前置可重建、复测构建已记录、变更依据可得），「未复现」不建立替代链、不改判为通过。

报告头部同时含派生的 `轮次闭合状态=<UNCLOSED|GAPPED|COMPLETE>`（icon-governance §8.4）：INTERIM 或 RETEST_REQUIRED 为未闭合、FINAL-WITH-GAPS 为带缺口闭合、FINAL 为已闭合。该字段不新增报告状态，不参与任何覆盖度量的分子分母；未闭合不得标记完成。

## 4. 防钻空子与禁用口径

- **产品质量不设及格线**：需求覆盖率只报数，不设「≥X% 产品通过」线——产品未实现会压低需求覆盖率，设线只会迫使执行者虚标 SKIP_EVIDENCED、乱挂 HOLD_DECISION。**唯一例外是证据完整性**：UI PASS 必须有判定时 UI 主证，这是报告可信度合规闸，不是产品质量分数，也不要求功能全 PASS；
- SKIP_EVIDENCED 虚标拦截 = §2 出处+证据双要件；HOLD_DECISION 虚标拦截 = §2 登记表要件；桶位无效视同纯未覆盖（返工）；
- 禁止以历史任务书的需求条数为分母（派生口径不作 basis）；禁止跨轮拼接覆盖率；禁止把 SKIP_EVIDENCED 计入需求覆盖率分子（§1）。
- **反自证与颗粒度红线**：禁止以 AC 集合冒充需求分母（恒真「纯未覆盖=0」）；禁止无明文 `REQ-ID` 台账就宣称未覆盖为 0；禁止只报单一百分比（如负向占比）而不报条款/字段筛选/枚举值域/契约参数与响应结构的独立分子分母；禁止把端点级映射（列出全部 Mapping）冒充参数级、公共头级、枚举级与响应结构级覆盖。
- 禁止以 AC 数、场景数、截图数或 REVERIFY 数冒充业务组合覆盖；禁止把 Pairwise 样本写成穷尽组合，禁止先指定子用例总数再倒推 Cell。
- 禁止一次执行向多个 Case/AC 重复计数而无逐断言映射；主 Case/主 AC 用于去重，次关联必须能指出共享事实支持的不同断言。
- 禁止将范围内孤儿证据计入任何覆盖分子，禁止将未归格 GATE_BLOCKED、待验或探索观察写成已覆盖；合法外部缺口可以 FINAL-WITH-GAPS，但不得写成无缺口。
- 禁止以 UNMAPPED_OBSERVATION 标签覆盖既有计划引用，禁止忽略次断言失败，禁止绕过最新 FULL 基线与部分 Run 时序选择有利的旧判定；所有历史 Run 留痕，当前判定只按冻结时序规则聚合。

## 5. 设计期 vs 执行期分工总表

| 层 | 度量/闸 | 归属 |
|---|---|---|
| 设计期 | 需求归宿四桶（纯未覆盖=0、桶位要件） | ACG G4 P1，属于设计完整性闸 |
| 执行期 | FINAL/FINAL-WITH-GAPS/INTERIM | SUA §6 唯一判定；FINAL 才要求 GATE_BLOCKED 条目数为 0 |
| 执行期 | UI PASS 主证 100%，不足则 INTERIM | SUA §5 #12 至 14，属于证据完整性闸 |
| 执行期 | 三度量按公式报数 | SUA §5 #15 至 16；需求覆盖率不设产品质量线，工具缺失可手工对账留痕 |
