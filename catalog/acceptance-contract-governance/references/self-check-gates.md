# 交付前自检闸（6 大硬闸 G1–G6 与机验参考）

> 交付任务书前**一次跑完**。本文件把原 37 道重叠细闸合并精简为 **6 大高信噪比硬闸（G1–G6，P1 缺一返工）+ 1 项偏离标注基准（G7，P2 低于基线如实写原因）**。技能不依赖 Python/Node/Shell，任何命令都是可选辅助；凡用 grep 正则先过一正一负样例活体测。

## 1. 交付前 6 大硬闸（P1 必过，缺一返工）

### G1 活源深读、反自证分母与全映射（防生成深度不足）
- **目标与新鲜度**：多项目已明确，源头 VCS commit 短号经 `git cat-file -e` 可解析（或离线日期/mtime 声明）。
- **正文深读与 `.tmp/` 独立 `REQ-ID` 底稿**：已打开 PRD/设计/契约/源码正文抽齐六类规格单元（筛选列表、实体字段、层次操作、契约公共头与参数、响应结构、枚举值域全集），落 `.tmp/req-ledger-<topic>-<date>.md`（不塞进正文吃篇幅）；禁止停留在文件名/Mapping 列表层，禁止先画 AC 格子反找依据或凭上下文沿用旧域骨架与点数上限。
- **反自证分母与颗粒度四维**：需求四桶（覆盖/⏭️/⏸️/纯未覆盖=0，仅 PRODUCT，AUDIT 用 `AUDIT-ID` 独立）必须以 `.tmp/` 独立 `REQ-ID` 底稿为分母（无底稿禁写纯未覆盖=0，禁 AC 1:1 改写充当需求或整段粗打包吞并字段）；头部与回执必报颗粒度四维独立分子分母（条款、字段与筛选、枚举与状态值域、契约参数与响应结构）。
- **双向抽样反查与未核实假设**：正向从底稿随机抽 ≥10 条 `REQ-ID` 核到具体 AC 断言/桶位，反向从 §3 抽 ≥10 条 AC 核到精确条款锚+控件/端点（总数 <10 全抽），任一落空即返工；未在目标环境登录实测确认的推断逐条入「本轮未核实假设清单」。
- **三全映射与派生依赖清零**：①在管缺陷台账→AC 逐条挂链/复验锚或无 UI 面 N/A；②跨轮待办→AC 逐条承接（测试缺口类四落点，全域轮无范围外；外部关闭类仅携带保持 OPEN 或新 AC）；③全域轮全部侦察路由与长尾管理页、支持格式白名单逐项落点；④正文零历史任务书依赖语境（否定/溯源语境安全）。

### G2 真实旅程、入口实证与可见窗口优先
- **真实旅程与场景顺序**：至少一条真实 persona 产品旅程（动机/起点/连续基本流/适用备选与异常恢复/交接/最终可见结果）；场景完成与 AC 矩阵分开；禁 `G-DOM`/管理员场景吞并整域 AC；G0/S0 含时间盒与四栏笔记；§6 必写「按 S1→Sn 场景顺序执行，域顺序只做 AC 回归」。
- **入口互斥、拆分与零豁免实证**：产品 AC 操作列首令牌互斥为 `[UI]`（含人类 GUI/TUI/CLI 与非界面 `HUMAN_API`）或 `[MACHINE]`（产品交付机器调用方+自有凭据+公开契约；禁「没有页面/接口方便/GUI 无法驱动」理由）；混合入口（界面配置+接口判定）已拆为两条 AC；AC 主表「入口实证与主证要求」列逐行写实，**行数等于产品 AC 数且零「其余同构/同上/略」**；入口随书冻结，证据须与入口形态同类。
- **可见窗口载体优先与真实操作**：任务书冻结 `carrier_mode=VISIBLE_WINDOW` 优先（有图形显示环境优先有头可见浏览器/前景桌面窗口，禁静默无头，合法降级须登记原因且桌面端无无头降级）；交互保真断言必用真实输入事件（公开 UI 驱动语义须同一渲染控件+未调内部方法+五项等效证明；DOM 合成事件禁作交互保真主证）；禁批脚本退出码代判；有状态写点验对话框双路径与回显；造数返回码不作判定依据。

### G3 判据量化、编号唯一与组合覆盖归格
- **AC-ID 精确闭合**：按 §2 `scan` 口径机算 §3 主表唯一 AC 数，零重号、零悬空引用、零非法截断 ID（如 `AC-02-002AB`），与头部/范围/覆盖表/回执逐处一致；表格列数统一。
- **判据可判定与条款追溯**：模糊词全进判据表量化或标「人工判定」（AI 类配 golden set），判据三方对齐（冲突进冲突表、AC 保持 `○`）；负向 AC 必挂正向基线（无基线记 `⏭️` 不计负向分母）；十一维事前加钻并集双向闭合 §3 主表（含 `~NNN`/`/NNN` 展开），D1 不得仅数数量，D3 矩阵 `🚫` 格无空洞。
- **按需组合覆盖**：任一 AC 含联合条件/判定表/状态转换/高风险组合或复验归格即展开 `Cell→Case`（全无触发才整书 N/A 留证）；每必需 Cell ≥1 主 Case、Case 固定 1 主 Cell+1 主 AC，禁先定 Case 数目标，Pairwise 标非穷尽且不吞高风险拒绝格。

### G4 自主执行、B0 广域前置与长链真驱动
- **B0 广域前置与外部守护硬关门**：明确列出全部广域前置（主/低权账号、契约主体、造数与告警通道），写明 B0 未全清障或无铁证禁入 B1；多批次/AC >10 写明 B0 必调宿主定时/调度机制物化每 5–10 分钟续跑守护并记真实 `trigger_id`（`CLOSED` 删除）。
- **三层授权与零中断**：§2.1 逐项列明无占位符（四条件动作及声明内账号/可回滚配置归 L1；优雅重启恒 L2 只认执行前授权；L3 恒禁无逃生口；预授予/整档仅转录操作者原话）；内联对账卡、零中断（禁批间请示与阻塞式提问，WAITING 只给系统事件）、L2 默认替代与同因聚合升级（≥3 条或 ≥10% AC 或最后阻塞）；明确错误后 60 秒禁中断。
- **两阶段硬隔离、小步批次与长链防爆**：按 **3–5 条 AC/批** 拆批（禁 20 条一大批），内联每批开局 2 步仪式（1 秒查会话+清遮罩）与 `tooling/ui-quirks.md` 复用；内联两阶段硬隔离与回复前停止闸（阶段 A `RUNNING` 纯执行取证，`STOP_GATE` 实算 `READY > 0` 且无四类硬停止时严禁进入 `JUDGING/REPORTING`、严禁创建 `interim-report` 或输出收口回执与总结回复，仅 `READY == 0` 或硬停止解锁阶段 B）及长链防爆二选一（获准子代理小批隔离 / 禁用子代理外部守护接力）；内联五种合法回合结束、`EARLY_EXIT`/`PAUSED_AT_TURN` 禁 CLOSED 口径与预算护栏（预算只触发检查点，不停止）。
- **所选模式冻结**：`SINGLE_WRITER` 含逻辑四态/长窗收判/最小断点且**不带租约/CAS/fencing**；仅真实并行/接管才内联 `PARALLEL_UNATTENDED` 完整 21 断点字段（含 `reconciliationSource`）与租约/接管契约。

### G5 图标、当前判定、三态收官与自包含安全
- **图标与就绪**：头部写六值 `执行就绪` 与 8 图标计数（任务书 AC 状态列与登记表禁 `✅ ❌ ◐ ⏸️ 👀`，需求四桶 `⏸️` 桶位与矩阵 `✅/❌/🚫` 豁免），非 `○` 项入登记表；报告禁 `○`，写 `结论可用性`、RG1–RG10 与派生 `轮次闭合状态`（`UNCLOSED` 禁称完成）。
- **三本账、非 PASS 论证与复测闭环**：内联三本账闭合闸、非 PASS 论证闸（FAIL 三关+矩阵+含反证段 RR、非豁免 GATE_BLOCKED 三关+四问、PARTIAL 补证、HOLD_DECISION 规范关、OMITTED 逐项举证）、9 列当前判定表与 `SUPERSEDED` 替代链、复测有效性三前置、复测回写四件套与报告一致性闸。
- **三态与保底报告**：完整内联 `INTERIM → FINAL-WITH-GAPS → FINAL` 顺序判定（禁收窄为「未触=0 才 FINAL」），格式缺口不阻保底报告（两级载体补落盘）；跨轮待办固定路径 `backlog.md` 与 `rounds.md` 入树外说明。
- **自包含与安全红线**：运行时规范外部指针清零（静态出处/哈希、缺陷台账、密钥提供方、宿主更严红线豁免）；任意 agent 读内嵌执行者手册即可开测；零凭据明文、零实例残留、UTF-8 零乱码（`U+FFFD`）。

### G6 业务密度与精干体检
- 任务书正文 **80% 篇幅聚焦真实场景、具体步骤、精确字段/筛选/枚举/契约断言与判据**；每条执行规范全书只写一次，不把 `.tmp/` 完整条款底稿或重复模板套话堆进正文；全文无「继承 `assets/task-instruction.md`」残留指针。

### G7 深度与密度基准（P2 偏离标注）
- D1 占比按域分档（内容型 ≥40%、防线型 D1 ≥15% 且 D3+D9 ≥50%、流程型 D1 ≥25% 且 D5 ≥20%）；负向占比 ≥30%（窄域 ≤8 点免百分比）；低于基线时如实标注偏离原因，不标注且低于基线=返工。

## 2. 可选机验命令参考（POSIX bash / PowerShell 口径一致）

**核心规则**：§3 区间自 `^#+ *3\. ` 下一行起，止于 `^## (3\.5|4)([. ]|$)` 之前（禁宽匹配误截 `### 3.5` 子节）；按第 2 字段归一化抽 `AC-[A-Z0-9]+-[0-9]{3}[A-Z]?`（保留门槛前缀行，排除表头，后随额外字母/数字报 `INVALID_ID`）。

```bash
# 1. ID 边界检查 + 唯一数与重号检查（输出行数=唯一 AC 数，首列全 1=零重号）
scan() {
  awk '/^#+ *3\. /{f=1;next} f && /^## (3\.5|4)([. ]|$)/{f=0} f' "$1" \
  | awk -F'|' '{ id=$2; if (match(id, /AC-[A-Z0-9]+-[0-9]{3}[A-Z]?/)) {
      tok=substr(id,RSTART,RLENGTH); tail=substr(id,RSTART+RLENGTH,1);
      if (tail ~ /[A-Z0-9]/) print "INVALID_ID " tok > "/dev/stderr"; else print tok } }'
}
scan "$DOC" | sort | uniq -c | sort -k1,1n

# 2. 悬空引用（空输出=通过）
comm -23 <(grep -oE 'AC-[A-Z0-9]+-[0-9]{3}[A-Z]?' "$DOC" | sort -u) <(scan "$DOC" | sort -u)

# 3. 入口标签互斥（每产品 AC 操作列恰有 1 个 [UI] 或 [MACHINE] 首令牌）
awk '/^#+ *3\. /{f=1;next} f && /^## (3\.5|4)([. ]|$)/{f=0} f' "$DOC" \
| awk -F'|' '{ id=$2; if (match(id,/AC-[A-Z0-9]+-[0-9]{3}[A-Z]?/)) {
    op=($3 ~ /^ *(正|负) *$/)?$4:$3; gsub(/^ +| +$/,"",op);
    n=gsub(/\[UI\]/,"&",op)+gsub(/\[MACHINE\]/,"&",op);
    if (n!=1 || op !~ /^\[(UI|MACHINE)\]/) print "TAG?", substr(id,RSTART,RLENGTH) } }'

# 4. 运行时外部指针 + 入口省略词 + 乱码 + 快照锚可解析
grep -nE '见契约|以主契约为准|全表见|当前版本为准|继承.*task-instruction|其余同构|以下类推' "$DOC"
grep -nF "$(printf '\xef\xbf\xbd')" "$DOC"
git cat-file -e <短号> && echo ANCHOR_OK

# 5. 派生依赖候选（按否定/溯源/真实依赖语境裁决；窗口 {0,24} 兼容 UTF-8 字节）
grep -nE 'tests/plans/.*uat|执行单元|以.{0,24}(历史任务书|旧版任务书|块书).{0,24}(为基|基底|沿用)' "$DOC"

# 6. 台账与路由全映射 + 负向密度（有「向」列时）
while read -r id; do printf '%s %s\n' "$id" "$(grep -cw "$id" "$DOC")"; done < ledger-ids.txt
while read -r r; do grep -qF "$r" "$DOC" || echo "MISSING: $r"; done < routes.txt
awk '/^#+ *3\. /{f=1;next} f && /^## (3\.5|4)([. ]|$)/{f=0} f' "$DOC" \
| awk -F'|' '($2~/AC-/)&&($3~/^[[:space:]]*(正|负)/){gsub(/ /,"",$3); print $3}' | sort | uniq -c
```

PowerShell 等价要点：读文件一律 `-Encoding UTF8` / `[Text.Encoding]::UTF8`；AC-ID 用 `-cmatch 'AC-[A-Z0-9]+-\d{3}[A-Z]?(?![A-Z0-9])'`；词边界用 `(?<![A-Za-z0-9_-])...(?![A-Za-z0-9_-])`；乱码匹配 `\uFFFD`；`G0/S0` 检索加 `-CaseSensitive` 与 `\bG0\b|\bS0\b`。

## 3. 回归样例索引（`references/gate-samples/`）

修改任何规则或闸门后，须核对对应正反样例（通用虚构，零实例残留）：
- **生成深度与条款闭合（G1）**：`positive-depth-derivation.md`、`negative-depth-derivation.md`（12 行：10 负例 + 2 合法对照）。
- **场景、拟人聚焦与入口纪律（G2）**：`positive-book.md`、`negative-book.md`、`positive-report.md`、`negative-report.md`、`positive-focus-book.md`、`negative-focus-book.md`、`positive-focus-report.md`。
- **ID 边界与覆盖对账/组合归格（G3）**：`positive-id-subletters.md`、`negative-id-reference.md`、`positive-coverage-ledger.md`、`coverage-repayment.md`、`coverage-permission-governance.md`、`coverage-user-order.md`、`coverage-execution-model.md`、`negative-coverage-mapping.md`（15 行）。
- **自主推进、授权与长链执行（G4）**：`positive-authorization-autonomy.md`、`negative-authorization-autonomy.md`（57 行：46 负例 + 11 对照）、`positive-execution-book.md`、`negative-execution-book.md`、`negative-parallel-missing-field.md`。
- **图标、复测、交付物闭环、三态与轮次（G5）**：`positive-icon-governance.md`、`negative-icon-governance.md`（19 行：17 负例 + 2 对照）、`positive-retest-writeback.md`、`negative-retest-writeback.md`（34 行：24 负例 + 10 对照）、`positive-deliverable-closure.md`、`negative-deliverable-closure.md`（45 行：38 负例 + 7 对照）、`positive-round-contract.md`、`negative-round-contract.md`（28 行：18 负例 + 10 对照）、`positive-report-with-gaps.md`、`positive-report-final-fail.md`、`negative-report-waiting.md`。
