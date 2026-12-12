# 交付前自检闸全集（命令、判据与逐项核验）

> 交付任务书前**一次跑完**；SKILL.md Verification Checklist 的执行细节在此：可机验的闸给命令，其余给判据与逐项核验。
> 通用纪律：① bash 管道为主口径（git-bash 执行；Windows 原生 shell 用等价管道，**口径不变**）② 凡含 grep 正则的闸——先用一正一负两个样例文件做活体测再启用（显示层转义与变体选择符会骗人，可疑处 `od -c`/码点级复核）③ 闸失败=先修任务书，不是先修口径（口径若与某份任务书冲突，先验证口径再下结论；反过来，任务书与口径冲突时同样先验证口径）④ 闸模式活体测固定样例见 §20。

## 0. 文档主表边界变量

| 变量 | 取值 | 说明 |
|---|---|---|
| `$DOC` | 交付物路径 | |
| 起点 | `^#+ *3\. `（如 `## 3. 验收点表`） | 区间自该标题行**下一行**起 |
| 终点 | `^## (3\.5\|4)([. ]\|$)`（二级标题：`## 3.5 深度维度覆盖表` / `## 4. 判据表`） | 区间止于该标题行**之前**。**禁止用 `^#+ *(3\.5\|4\.)` 类宽匹配**——域子节标题 `### 3.5 …` 会误触发提前截断（反例见 references/pitfalls.md「机算点数前先定计数口径」条） |
| 行形态 | 主表行有**两种**：`\| AC-… \|` 与 `\| ⛔ AC-… / ❓ / ⚠️ / 🚫 / ⏭️ \|`（门槛前缀在 ID 前；⏸️ 不是门槛前缀，任务书状态列出现即返工） | **裸 `^\| AC-` 会把前缀行整批漏计**；口径必须按字段归一化取 ID，而非只认行首形态（反例见 references/pitfalls.md「机算点数前先定计数口径」条） |

**全文档 ID 边界前置（所有计数/悬空/入口/场景闸共用）**：先运行以下函数，任何 `INVALID_ID` 都使后续扫描结果作废；PowerShell 使用 §13 同一可选子字母+负向边界模式。

```bash
check_id_boundaries() {
  awk '{ rest=$0; while (match(rest, /AC-[A-Z0-9]+-[0-9]{3}[A-Z]?/)) {
    token=substr(rest,RSTART,RLENGTH); tail=substr(rest,RSTART+RLENGTH,1)
    if (tail ~ /[A-Z0-9]/) print "INVALID_ID " token > "/dev/stderr"
    rest=substr(rest,RSTART+RLENGTH)
  } }' "$DOC"
}
```

**精确口径（禁止回退裸 grep）**：裸 `grep '^| AC-' $DOC` 会把 ① 各 §3.x 子表头行（`| AC-ID | …`）与 ② §4/判据表等区域的 AC 引用行一并计入。凡计数相关闸一律走区间管道；反例见 references/pitfalls.md「机算点数前先定计数口径」条。

## 1. 主表行数 / 唯一数 / 重号（一次出全）

**scan 函数（全部区间闸共用，含门槛前缀行收集）**：

```bash
scan() {
  awk '/^#+ *3\. /{f=1;next} f && /^## (3\.5|4)([. ]|$)/{f=0} f' "$1" \
  | awk -F'|' '{ id=$2; if (match(id, /AC-[A-Z0-9]+-[0-9]{3}[A-Z]?/)) { token=substr(id,RSTART,RLENGTH); tail=substr(id,RSTART+RLENGTH,1); if (tail ~ /[A-Z0-9]/) print "INVALID_ID " token > "/dev/stderr"; else print token } }'
}
```

（对 `$2` 字段取首个 `AC-域名-###` +可选子字母记号；表头行与非 ID 单元格被排除，门槛前缀行保留，后随额外字母/数字即 INVALID_ID。）

```bash
scan "$DOC" | sort | uniq -c | sort -k1,1 -k2,2
```

判据：① 输出行数=唯一 AC 数=文档所有口径数字 ② `uniq -c` 首列全为 1 ③ stderr 无 `INVALID_ID`。`AC-02-002`、`AC-02-002A`、`AC-02-002B` 是三个不同合法 ID；匹配结果后随字母或数字时（即截断匹配）必须报错，不得静默收集。
Windows PowerShell 等价（口径不变）：见 §13 可复制命令集（区间锁=标题行号，ID 归一=第 2 字段 `-cmatch` 收集，同样覆盖门槛前缀行，勿写死行首形态）。
**双重反例（勿回退）**：不剔表头=计数偏大；只认行首 `^| AC-`=计数偏小——片面的行首口径**两个方向都能错**；反例见 references/pitfalls.md「机算点数前先定计数口径」条。

## 2. 悬空引用（全文 AC 记号 ⊆ 主表 ID 集）

```bash
comm -23 \
 <(grep -oE 'AC-[A-Z0-9]+-[0-9]{3}[A-Z]?' "$DOC" | sort -u) \
 <(scan "$DOC" | sort -u)
```

判据：输出为空。非空行=被引用但主表不存在的 ID（悬空/断号）。
（判据表等区域**有意**引用主表 ID 属合法——它们在右侧集合里，不进差集。）

## 3. 列完整性（主表行管道字段数 = 列数+1）

```bash
awk '/^#+ *3\. /{f=1;next} f && /^## (3\.5|4)([. ]|$)/{f=0} f' "$DOC" \
 | awk -F'|' '{ id=$2; if (match(id, /AC-[A-Z0-9]+-[0-9]{3}[A-Z]?/)) print NF-1 }' | sort | uniq -c
```

判据：单一值 = 表头列数+1（全域轮七列含「向」→ 输出 `8`；六列窄域 → 输出 `7`）。出现第二个取值=某行列数不符。

## 4. 运行时外部规范指针清零（冻结自包含）

```bash
grep -nE '见契约|以.*V[0-9]+\.[0-9]+|见主契约|以主契约为准|主契约原样要求|契约 §|以契约为准|全表见|执行期以.*当前版本|执行侧.*当前版本|当前版本为准' "$DOC"
```

判据：零命中（静态出处、密钥提供方、缺陷台账和项目更严安全红线豁免）。另核任务书头部有静态出处与快照哈希，且状态机/授权/报告/产物/契约规范已内联；仅写指针不算内联。

## 5. 派生依赖清零

```bash
grep -nE 'tests/plans/.*uat|docs/reviews/UAT|执行单元|以.{0,24}(历史任务书|旧版任务书|块书).{0,24}(为基|为准|基底|承接|沿用)|(历史任务书|旧版任务书|块书).{0,24}(作为基底|为基底|承接|沿用)' "$DOC"
```

判据：输出是**候选**，不是机械零命中；命中后判语境。「禁止/不得/禁读/不作基底」与头部 supersede 留痕为安全否定/溯源；真实「作为基底/承接/沿用」才违规。与 §23 共用同一语境判定。
**口径边界（活体测必须覆盖正样例与非违规样例两类，另附三条口径注）**：
- 正样例（须命中）：「以块级任务书为基继续生成」「承接块级任务书 AC 区间沿用」「把两份块级任务书列为执行单元」——依赖语境。
- 非违规样例（可不命中；若候选命中须判安全）：「另派块级深化任务书做增量深化」「历史任务书/契约不作基底」「旧版任务书禁读」「禁止以历史任务书为基底」「不得将历史任务书作为基底」——前瞻、禁止或溯源语境。
- 模式不含裸「块级任务书」词族（会误伤前瞻调度声明）；引用现存文件路径（`tests/plans/…-uat-…` 模式）仍被第一个子模式拦住。
- **窗口宽度用 `{0,24}` 而非 `{0,6}`**：grep 在非 UTF-8 locale 下 `.` 与量词按**字节**计数——每个汉字占 3 字节，6 字节窗口只容 2 个汉字，会漏拦；24 字节同时兼容两种 locale，轻微放宽的误拦由口径边界人工裁决兜底；反例见 references/pitfalls.md「派生依赖正则窗口按字节算」条。
- **台账条目计数用 `grep -w`**：`grep -c 'RUN-X-1'` 会把 `RUN-X-10/1x` 一并计入——`grep -cw 'RUN-X-1'` 才是精确挂链数。

## 6. 零实例残留

先用本机上下文文件里的已知实例名/账号/主机替换占位符再执行：

```bash
grep -rnE '<已知项目名>|<已知主机或IP>|<已知账号默认口令>|ou_[a-f0-9]|oc_[a-f0-9]|/home/<user>|/Users/<user>' "$DOC"
```

判据：零命中（任务书内允许出现目标项目自身名——它是被测对象）。

## 7. 乱码（替换字符）

```bash
grep -nP '\x{FFFD}' "$DOC"; file "$DOC"
```

判据：零命中且编码为 UTF-8。注意：**渲染层显示「乱码感」≠ 文件乱码**——先按 §1 至 §3 结构复核，可疑段 `od -c` 字节级复核后再定论。

`-P` 兜底注：PCRE 支持不是所有 grep 构建都有（macOS BSD grep、部分 BusyBox 报 `grep: -P unsupported`）——改用字节级固定串匹配：`grep -nF "$(printf '\xef\xbf\xbd')" "$DOC"`（U+FFFD 的 UTF-8 字节，任何 grep 构建可用；PS 版见 §13，天然支持 `\uFFFD`）。

## 8. 快照锚可复现

```bash
git cat-file -e <短号> && echo ANCHOR_OK        # 或 git rev-parse --verify <短号>^{commit}
```

判据：可解析才允许写入头部；不可解析的死锚退化为「离线+日期」形态；反例见 references/pitfalls.md「源头快照写了无法解析的提交短号」条。

## 9. 密度机跑（采用「向」列时）

```bash
awk '/^#+ *3\. /{f=1;next} f && /^## (3\.5|4)([. ]|$)/{f=0} f' "$DOC" \
 | awk -F'|' '($2 ~ /AC-/) && ($3 ~ /^[[:space:]]*(正|负)/){v=$3; gsub(/ /,"",v); print v}' | sort | uniq -c
```

判据：负/(正+负) ≥30%。（与计数闸同款按 ID 字段收集——`^\| AC-` 行首形态会把 `| ⛔ AC-…` 前缀行漏计，负例密度被**低估**。）
无「向」列的任务书（窄域六列）跳过本闸，回执改为人工分类数并注明。
全域轮 D1 占比分档复核沿用 test-depth-dimensions.md 口径，人工核对覆盖表 D 行 vs 主表区间。

## 10. 台账→AC 全映射机验

```bash
# 台账镜像先抽出在管条目 ID 清单（按项目台账 ID 命名套用），再逐条回查任务书：
while read -r id; do printf '%s %s\n' "$id" "$(grep -cw "$id" "$DOC")"; done < ledger-ids.txt
```

判据：每条在管条目计数 ≥1（GATE_BLOCKED 挂链/复验锚），或该条目在交付的映射表里带显式 N/A+无 UI 面理由。0 计数且无理由=漏挂，返工。
漏挂是台账映射的最高频隐性缺口；反例见 references/pitfalls.md「台账条目漏挂验收点，靠自觉必漏」条。

## 11. 路由→AC 全映射机验（全域轮强制）

```bash
# 侦察期保存路由清单 routes.txt（router/routes 文件或 DOM 扫描产物），逐条回查任务书：
while read -r route; do grep -qF "$route" "$DOC" || echo "MISSING: $route"; done < routes.txt
```

判据：输出为空。MISSING 逐条处理：补点 / 并入覆盖表 ⏭️（SKIP_EVIDENCED）/N/A+理由。
路由扫描≠覆盖，清单必须对到 AC；反例见 references/pitfalls.md「侦察路由未收口」条。

**环境注（grep 旗标组合兼容性）**：GNU grep 3.0（MSYS 发行版）在 `-c` 与 `-iF`/`-ic` 等多旗标组合时会 Aborted（rc=134）——全集命令只用已验证的旗标形态（`-oE`、`-nE`、`-qF`、`-w`、`-cw`）；需要带计数时用 `grep … | wc -l` 管道代理，勿自行打包多旗标。
**环境注（shell/平台兼容性）**：进程替换 `<(...)`（§2 首用）需要 bash/zsh 执行——POSIX sh（dash）不支持，报 `syntax error near unexpected token`；macOS 自带 BSD 工具链（BSD awk/sort/comm）对命令集内所用语法（`match`/`RSTART`/`gsub`、`-k1,1`、`comm -23`）语义与 GNU 一致（均属 POSIX），全闸无需改写。纯 Windows PowerShell 环境走 §13。

**口径边界（token 反查≠本闸）**：本闸输入=**生成期自挖的 routes.txt**；事后用路由 token 在既成任务书里反查**不能替代本闸**——域名级覆盖（治理/监控域把多个 admin 页并入域线）与 token 级覆盖是两种粒度，token 检索对域名级任务书会零命中造成假阴性——token 反查区分不出这种差距，生成期清单逐条映射才区分得出；反例见 references/pitfalls.md「侦察路由未收口」条。

## 12. 主表唯一数与全文口径数字一致（人工逐处核，2 分钟）

主表唯一数逐一对照**每个**数字落点：头部摘要 / 范围段 / §3 各域标题区间声明 / 深度维度覆盖表分母 / 完成准则 / 汇报模板头 / 产物树（如有）。任何一处对不上=返工；沿用自旧版的旧数字**必须重跑实算**，禁复用。

## 13. Windows PowerShell 等价命令集（纯 PowerShell 环境兜底）

> 适用于无 bash 的 Windows 环境（agent 只有原生 PowerShell）。目标：**口径与 POSIX 版完全一致**——同样的区间锁、同样的第 2 字段 ID 归一、同样收门槛前缀行。两处平台语义差异：① .NET 正则 `{0,24}` 按**字符**计数（非字节），汉字窗口天然精确（POSIX 版的 24 字节放宽在此自动升级）② Windows PowerShell 5.1 读 UTF-8 无 BOM 文件默认按 ANSI 解释会假乱码——所有读取显式 `-Encoding UTF8`/`[Text.Encoding]::UTF8`。`-cmatch` = 大小写敏感匹配，与 POSIX 正则默认一致。
>
> **前置块（每份任务书执行一次，定义变量；后续各闸复用）**：

```powershell
$DOC = "<任务书路径>"
$lines = [IO.File]::ReadAllLines($DOC, [Text.Encoding]::UTF8)
$start = $null; $endIdx = $lines.Count
for ($i = 0; $i -lt $lines.Count; $i++) {
  if ($lines[$i] -match '^#+ *3\. ') { $start = $i + 1; continue }
  if ($null -ne $start -and $lines[$i] -match '^## (3\.5|4)([. ]|$)') { $endIdx = $i; break }
}
$seg = @(); if ($null -ne $start -and $start -lt $endIdx) { $seg = $lines[$start..($endIdx - 1)] }
# 全文档先枚举宽候选并验证完整 token；非法引用必须报错，不得以不匹配代替。
$invalidIds = @()
foreach ($l in $lines) {
  [regex]::Matches($l, 'AC-[A-Z0-9]+-\d{3}[A-Z0-9]*') | ForEach-Object {
    if ($_.Value -cnotmatch '^AC-[A-Z0-9]+-\d{3}[A-Z]?$') { $script:invalidIds += $_.Value }
  }
}
if ($invalidIds.Count) { throw "INVALID_ID: $($invalidIds -join ', ')" }
$ids = @(); foreach ($l in $seg) { $f2 = ($l -split '\|')[1]
  if ($f2 -and ($f2 -cmatch 'AC-[A-Z0-9]+-\d{3}[A-Z]?(?![A-Z0-9])')) { $ids += $Matches[0] } }
```

**§1 计数/重号等价**（判据同 §1：组数=唯一数=文档内所有口径数字；Count 列全 1=零重号）：

```powershell
$ids | Group-Object | Sort-Object Name | Format-Table Count, Name -AutoSize
```

**§2 悬空等价**（判据：空输出）：

```powershell
$known = $ids | Sort-Object -Unique
$refs = $lines | ForEach-Object { [regex]::Matches($_, 'AC-[A-Z0-9]+-\d{3}[A-Z]?(?![A-Z0-9])') } |
  ForEach-Object { $_.Value } | Sort-Object -Unique
$refs | Where-Object { $_ -notin $known }
```

**§3 列完整等价**（判据：单一分布值 = 列数+1）：

```powershell
$seg | ForEach-Object { $f2 = ($_ -split '\|')[1]
  if ($f2 -and ($f2 -cmatch 'AC-[A-Z0-9]+-\d{3}[A-Z]?(?![A-Z0-9])')) { ($_ -split '\|').Count - 1 } } | Group-Object
```

**§4 指针清零等价**（判据：零命中，豁免同 §4）：

```powershell
$lines | Select-String -Pattern '见契约|以.*V[0-9]+\.[0-9]+|见主契约|以主契约为准|主契约原样要求|契约 §|以契约为准|全表见|执行期以.*当前版本|执行侧.*当前版本|当前版本为准'
```

**§5 派生依赖等价**（判据同 §5：输出为候选，按禁止/溯源/真实依赖语境判定，不机械零命中；.NET 正则窗口按字符计数，无需字节放宽）：

```powershell
$lines | Select-String -Pattern 'tests/plans/.*uat|docs/reviews/UAT|执行单元|以.{0,24}(历史任务书|旧版任务书|块书).{0,24}(为基|为准|基底|承接|沿用)|(历史任务书|旧版任务书|块书).{0,24}(作为基底|为基底|承接|沿用)'
```

**§6 零实例等价**（先用本机上下文替换占位符再执行；模式与 §6 的 POSIX 版逐项相同，判据零命中，豁免同 §6）：

```powershell
$lines | Select-String -Pattern '<已知项目名>|<已知主机或IP>|<已知账号默认口令>|ou_[a-f0-9]|oc_[a-f0-9]|/home/<user>|/Users/<user>'
```

**§7 乱码等价**（判据：零命中；.NET 正则原生支持 `\uFFFD`，无 PCRE 依赖）：

```powershell
$lines | Select-String -Pattern '\uFFFD'
```

**§9 密度等价**（判据同 §9：负/(正+负) ≥30%；按第 2 字段收集，门槛前缀行不漏）：

```powershell
$seg | ForEach-Object { $c = $_ -split '\|'
  if ($c[1] -cmatch 'AC-[A-Z0-9]+-\d{3}[A-Z]?(?![A-Z0-9])' -and $c[2] -match '^\s*(正|负)') { $c[2].Trim() } } | Group-Object
```

**§10 台账映射等价**（判据同 §10：逐条 ≥1 或显式 N/A+无 UI 面理由；PS 无 `-w` 旗标，用边界环视等价词边界——`RUN-X-1` 不会误吞 `RUN-X-10`）：

```powershell
Get-Content ledger-ids.txt -Encoding UTF8 | ForEach-Object {
  $id = $_.Trim(); if (-not $id) { return }
  $re = "(?<![A-Za-z0-9_-])" + [regex]::Escape($id) + "(?![A-Za-z0-9_-])"; $n = 0
  foreach ($m in ($lines | Select-String -Pattern $re -AllMatches)) { $n += $m.Matches.Count }
  "{0} {1}" -f $id, $n
}
```

**§11 路由映射等价**（判据：空输出；`Contains`=大小写敏感，与 `grep -qF` 一致）：

```powershell
Get-Content routes.txt -Encoding UTF8 | ForEach-Object {
  $r = $_.Trim(); if (-not $r) { return }
  if (-not ($lines | Where-Object { $_.Contains($r) })) { "MISSING: $r" }
}
```

**§8/§12 无需 PS 版**：§8 是 git 命令，`git` 本身跨 shell 行为一致（直接在 PowerShell 里跑）；§12 是人工逐处核对。

## 14. 产品 AC 入口标签（仅 UI/MACHINE）

产品 AC 主表每行操作列必须以 `[UI]` 或 `[MACHINE]` 开头且互斥；DOC/AUDIT 不得出现在 AC 主表。人类 GUI/TUI/CLI 界面与 HUMAN_API 的身份同归 [UI]；MACHINE 必须另附真实机器/外部系统契约与自身凭据证明。

```bash
awk '/^#+ *3\. /{f=1;next} f && /^## (3\.5|4)([. ]|$)/{f=0} f' "$DOC" \
| awk -F'|' '{ id=$2; if (match(id,/AC-[A-Z0-9]+-[0-9]{3}[A-Z]?/)) {
    op=$4; if ($3 !~ /^ *(正|负) *$/) op=$3; s=op; gsub(/^ +| +$/,"",s);
    n=gsub(/\[UI\]/,"&",s)+gsub(/\[MACHINE\]/,"&",s);
    if (n!=1 || s !~ /^\[(UI|MACHINE)\]/) printf "TAG? %s (tags=%d)\n", substr(id,RSTART,RLENGTH), n } }'
```

判据：每个产品 AC 恰有一个入口标签（无漏标、无双标）；DOC/AUDIT 只在独立审计区。人工抽查 MACHINE 是否有真实机器调用方；「没有 UI」「管理员或运维身份」「习惯用 CLI」都不是标 `[MACHINE]` 的依据，一律拒绝。

PowerShell 等价：使用 §13 的完整 AC-ID 边界，操作列只匹配 `^\s*\[(UI|MACHINE)\]`；另用全文档候选检查防止非法子字母截断。

## 15. GATE_BLOCKED 六类归因与 SKIP_EVIDENCED 通道结论

1. 每条 GATE_BLOCKED 必须且仅有一个主归因：UNREACHABLE/UNAUTHORIZED/OBSERVABILITY_BLOCKED/DEFERRED/BUDGET_EXHAUSTED/OMITTED，并有对应证明。
2. UNREACHABLE 核有限努力证明，不要求换人/换时间；OBSERVABILITY_BLOCKED 核原始错误或结构化尝试记录；BUDGET_EXHAUSTED 核预算快照；DEFERRED 核接受人。
3. 涉及入口存在性/可达性的 SKIP_EVIDENCED，以及涉及入口的 UNREACHABLE/UNAUTHORIZED，必须含「不存在/不可用+原因/未授权」结论；纯 AUDIT 不适用项只核存在性证据，预算/观测/其他归因不得伪造通道结论。
4. 造数返回码不得作产品判定依据。

可选辅助：先收集 GATE_BLOCKED 行，再逐行核六类归因及证明；不能只靠关键词数量判合格。正反样例见 §20 与 §23。

## 16. 场景-AC 双向闭合

**模型自检提示（不依赖脚本）：**

1. 读任务书 §0 场景表：每个 S-ID（S0/G0 除外）是否有八要素？基本流必有；备选/异常按风险档有设计目标，无意义分支 N/A+可核理由，关键档强制异常不得缺，重复凑数同样不合格。
2. 读任务书 §0.1 场景-AC 矩阵：每个 AC 是否至少挂 1 个 S-ID？每个 S-ID（S0/G0 除外）是否至少挂 1 个 AC？矩阵并集是否等于任务书 §3 主表全集？差集逐条列出。
3. 读任务书 §0.2 handoff 矩阵：跨角色/跨块场景是否有交接记录；单角色单块是否有 N/A+理由。
4. 读任务书 §6 执行顺序：是否写「按 S1→Sn 场景执行，场景内基本流→备选流→异常流；域顺序只做 AC 回归」？写「按域顺序执行」=场景降级，返工。

**可选 grep 辅助（不是执行前提）：**

```bash
# 场景表 S-ID（示例：S1/G1/G-APV-IMPORT）；先截 §0 区间，避免匹配正文其他表
awk '/^## 0\./{f=1} /^## 1\./{f=0} f' "$DOC" | grep -nE '^\|[[:space:]]*(S|G)[0-9A-Z-]+[[:space:]]*\|'
# 场景-AC 矩阵内出现的 AC（只截 §0，避免正文其他表误命中）
awk '/^## 0\./{f=1} /^## 1\./{f=0} f' "$DOC" | grep -nE '^\|[[:space:]]*(S|G)[0-9A-Z-]+[[:space:]]*\|.*AC-[A-Z0-9]+-[0-9]{3}[A-Z]?'
```

> 注意：不要对全文裸 grep S/G 行——正文其他表也可能出现 `G1`/`S1` 字样，会误判。先截 §0 区间再匹配。

PowerShell 等价（先运行 §13 前置块取得 `$lines` 并截出 §0 区间；只对应上面第二条命令）：

```powershell
$i0 = ($lines | Select-String -Pattern '^## 0\.' | Select-Object -First 1).LineNumber
$i1 = ($lines | Select-String -Pattern '^## 1\.' | Select-Object -First 1).LineNumber
$sec0 = $lines[($i0-1)..($i1-2)]
$sec0 | Select-String -Pattern '^\|\s*(S|G)[0-9A-Z-]+\s*\|.*AC-[A-Z0-9]+-\d{3}[A-Z]?(?![A-Z0-9])'
```

判据：模型逐条回答「有/无+证据」；任一缺项=场景模型不合格，报告只能 INTERIM。

## 17. 人类 UI 与真机器 MACHINE 主证

1. 人类 GUI PASS 要有判定时截图/DOM；TUI/CLI 要有终端读屏/输出；人类 API 要有调用方可见响应+最终业务结果。
2. GUI 有状态写点有实际控件、适用对话框确认/取消双路径和保存后回显；TUI/CLI 有终端输入/输出，人类 API 有调用方请求响应+最终业务结果；纯只读点不强制 confirm/保存回显。只验确认不得判双路径通过。
3. MACHINE PASS 必须有真实机器调用方的契约响应与内容断言；有状态变更才另核幂等和预期副作用，纯只读不得造副作用。
4. DOC/AUDIT 不判产品功能、不计需求验证分子、不参与 UAT 三态；纯 DOC 只能 coverage-audit。
5. 内部信号先记为 TECH-OBS；无关联 persona 的入口侧承诺失败，不得形成 UAT ❌（FAIL）。
6. 已见结果缺主证最高 PARTIAL；完全无法观察为 OBSERVABILITY_BLOCKED；事后补证不升级。

报告入口证据表分别列人类界面与机器契约；UI PASS 条目数为 0 时写 N/A+理由，条目数大于 0 时，对应主证须 100%，不足则判定为 INTERIM；任一入口 PARTIAL 均 INTERIM。

## 18. G0/SBTM 记录

**模型自检提示：**

1. 报告是否有 G0/S0 记录：时间盒（全域 20min/块级 10min）、四栏笔记（观察/疑问/缺陷/覆盖）、新增 B 点、缺陷、未覆盖项。
2. 是否只是完成准则里的 checkbox，没有实际记录；没有记录=未完成，报告只能 INTERIM。
3. 自由探索是否保持真实用户目标与合理数据语义，不做无意义输入/未授权破坏。

**可选 grep 辅助：**

```bash
grep -nE '\bG0\b|\bS0\b|自由探索|皱眉时刻|观察.*疑问.*缺陷.*覆盖' "$REPORT"
```

> PowerShell 等价必须加 `-CaseSensitive`，并用 `\bG0\b|\bS0\b` 词边界——默认不区分大小写时 `S0` 会误命中 ID/哈希子串；反例见 references/pitfalls.md「词边界与 ID 子串误命中」条。

```powershell
Select-String -Path $REPORT -CaseSensitive -Pattern '\bG0\b|\bS0\b|自由探索|皱眉时刻|观察.*疑问.*缺陷.*覆盖'
```

判据：有实际章节/表格记录且可复核；只有「已执行」或注释提名词语不合格。活体测：真实 `## G0/SBTM 记录` 须命中，哈希子串 `1PUKzS0abc` 不得命中；模式中只允许字面 `\b`，禁止 U+0008 控制符。

## 19. 执行顺序与场景日志

**模型自检提示：**

1. 任务书 §6 是否场景优先；报告是否有 `场景完成表`（S-ID / persona / 基本流 / 备选流 / 异常流 / 交接 / 挂靠 AC / 完成状态 / 证据）。
2. 每个场景是否有一句「作为 <persona>，我 能/不能 完成 <业务目标>」。
3. 是否先场景后 AC 回归；是否出现「先按 AC 表逐条打勾、最后补场景」的倒置。

**可选 grep 辅助：**

```bash
grep -nE '场景完成|场景级结论|按.*场景.*执行|基本流.*备选流.*异常流' "$DOC" "$REPORT"
```

PowerShell 等价：

```powershell
Select-String -Path $DOC,$REPORT -Pattern '场景完成|场景级结论|按.*场景.*执行|基本流.*备选流.*异常流'
```

判据：场景完成表缺项=场景执行未闭环；报告只能 INTERIM。

## 20. 闸回归样例

技能自带正/负样例，位于 `references/gate-samples/`：

| 样例 | 预期 |
|---|---|
| `positive-book.md` + `positive-report.md` | §16 至 §19 全部 PASS（不误伤） |
| `negative-book.md` + `negative-report.md` | §16 至 §19 命中缺口（仍能拦截） |
| `positive-id-subletters.md` | §1 至 §3 收集 002/002A/002B 三个唯一 ID，无重号/悬空 |
| `negative-id-reference.md` | 合法主表 002A+非法引用 002AB 必须输出 INVALID_ID |
| `positive-coverage-ledger.md` | 按表头读设计期第 4 列，尾格不误当桶位 |
| `positive-execution-book.md` + `positive-report-with-gaps.md` | §21 至 §23、§32 通过；合法 FINAL-WITH-GAPS 与静态核对/Case 内抽样不被误杀 |
| `negative-report-waiting.md` | 共同前置 WAITING=1，必须拒绝报告状态和 CLOSED |
| `negative-focus-book.md` | §24 拦截 DOC 冒充 AC、人类 CLI 误 MACHINE、域批吞并、技术信号直判缺陷、SINGLE_WRITER 携带并行接管 schema |
| `positive-focus-book.md` + `positive-focus-report.md` | 合法人类 CLI/API、真机器只读、独立 AUDIT、连续旅程、TECH-OBS 不误伤 |
| `positive-report-final-fail.md` | 全项有证据、UI PASS 条目数为 0、存在 FAIL，仍可 FINAL |
| `negative-parallel-missing-field.md` | PARALLEL_UNATTENDED 仅缺 reconciliationSource 也必须 FAIL |
| `negative-execution-book.md` | §21 至 §23 命中动态指针、沉默授权、全绿停止、全局化局部故障和无保底报告；§32 命中静态冒充动态、抽样跳旅程、批量 OMITTED、G0/DOC 漏做与主证未归档 |
| `coverage-repayment.md` | §25：资金多维 Pairwise+高风险强制格、复验复用 Case、外部审批阻塞归格（把证据映射到计划 Cell、Case、断言） |
| `coverage-permission-governance.md` | §25：角色/资源/操作/租户组合、拒绝格不被抽样吞并、人类与机器入口分别留证 |
| `coverage-user-order.md` | §25：常见用户办单的表单/代办/草稿/审批/幂等/通知状态归格（设计期） |
| `coverage-execution-model.md` | §25：Run 主表/Run-Case 明细、当前有效 Run、次断言聚合、混合终态、无执行 Run 闭合和 FINAL-WITH-GAPS（执行期） |
| `negative-coverage-mapping.md` | §25 分别命中缺 Case、多主 AC、复验换 Case、孤儿证据、重复计数、场景改键、伪穷尽、固定数量、换标签、时序/粒度等 |
| `positive-icon-governance.md` | §26：六值执行就绪、含 closure 的状态登记、四桶桶位合法片段、当前判定与 SUPERSEDED 历史链均合法 |
| `negative-icon-governance.md` | §26 19 行：17 项负例须命中、2 项合法对照须放行（逐项清单见 §26 正反样例） |
| `positive-authorization-autonomy.md` | §27：三层表、开局授权对账卡（下称对账卡）与排除式启动指令一致解释，业务写入归 L1，已请求未答复的 L2 缺口合法 |
| `negative-authorization-autonomy.md` | §27 57 行：46 项负例须命中、11 项合法对照须放行（逐项清单见 §27 正反样例） |
| `positive-retest-writeback.md` | §28：复现记录、复测段、当前判定替代链、台账状态与重签头一致闭环 |
| `negative-retest-writeback.md` | §28 34 行：24 项负例须命中、10 项合法对照须放行（逐项清单见 §28 正反样例） |
| `positive-deliverable-closure.md` | §29：跨轮待办承接映射（新 AC、GATE_BLOCKED 挂链、显式 N/A+理由、范围外·保持 OPEN、携带·保持 OPEN 五种落点，只写条件式预定关闭事件）与执行侧收口/关闭回写（清场/待办/审计/风险接受）一致闭环 |
| `negative-deliverable-closure.md` | §29 45 行：38 项负例须命中、7 项合法对照须放行（逐项清单见 §29 正反样例） |
| `positive-round-contract.md` | §31：轮次 ID=任务书 ID、输入冻结、门禁结果、闭合状态派生、轮次索引与收口回执一致，COMPLETE/GAPPED/UNCLOSED 三值各自合法 |
| `negative-round-contract.md` | §31 28 行：18 项负例须命中、10 项合法对照须放行（逐项清单见 §31 正反样例） |
| `positive-depth-derivation.md` | §37：先建独立 `REQ-ID` 原子条款台账（六类规格单元）再派生域与 AC、颗粒度四维独立分母、入口举证卡 N 行零省略、双向抽样反查留痕与未核实假设清单 |
| `negative-depth-derivation.md` | §37 12 行：10 项负例须命中（模板先行、文件层浅侦察、自证分母、粗颗粒打包、入口卡其余同构、11 维事后贴标签、端点映射掩盖参数与响应缺失、单报比例掩盖缺口、隐性沿用旧骨架、缺双向抽样与无台账标纯未覆盖=0）、2 项合法对照须放行 |

改任何闸后先跑正样例再跑负样例，并实际执行 §23 全部桌面推演。样例为通用虚构内容，零实例残留；校验器先证明负例会被拦截，再采信正例输出。正样例的 §26 内容限于头部字段（执行就绪、结论可用性与图标计数、轮次闭合状态）；完整形态见 `positive-icon-governance.md` 与 `positive-retest-writeback.md`。

## 21. 报告三态与保底闸（G5）

先核 UAT 身份：至少一条真实 persona 产品旅程有定性结论，DOC/AUDIT 不参与。所有模式先核全义务已逐项对账（已执行、合法归因或如实登记执行偏差），再核每个计划产品 AC 为 DONE/合法 GATE_BLOCKED，启用 coverage profile 时计划 Case 也全部终态/归因闭合；SINGLE_WRITER 另核逻辑四态已落 execution-log、无待续/独立可执行项且不创建并行写者契约，PARALLEL_UNATTENDED 才核 READY=0、WAITING=0、DONE+BLOCKED=产品 AC 总数；仍 READY 的 Case 先续跑，无法续跑则转有归因 BLOCKED，不满足则不得进入任何三态，返回调度或按全局支路先转 BLOCKED。随后读报告头 `报告状态` 按分支校验，禁止只看文件名，也不得一律要求未触项为 0：

符号：`P`=执行前锁定的计划操作控件数，`O`=P 中完成有效操作的控件数，`S`=P 中获接受 DEFERRED 的控件数，`G`=其余计划缺口的控件数；恒等式 P=O+S+G，O、S、G 互斥。

| 状态 | 必须满足 |
|---|---|
| FINAL | AC/Case 两层均 GATE_BLOCKED 条目数为 0、PARTIAL 条目数为 0、尚待裁定的 ⏸️（HOLD_DECISION）条目数量为零；UI PASS 条目数为 0 时 N/A+理由，UI PASS 条目数大于 0 时对应主证 100%；计划产物完整；S+G=0 且 O=P |
| FINAL-WITH-GAPS | 不满足 INTERIM 且任一 AC/Case 存在合法外部 GATE_BLOCKED、尚待裁定的 HOLD_DECISION 条目或控件 S/G；GATE_BLOCKED 有合法外部归因（UNAUTHORIZED 须附请求时间戳或明示禁止）或 DEFERRED 接受记录；HOLD_DECISION 要件齐；S/G 有稳定 ID+证据+合法映射；无缺口不得本态 |
| INTERIM | 任一 AC/Case PARTIAL，或任一 AC/Case OMITTED/BUDGET_EXHAUSTED，或任一强制义务未执行且未合法归因、无映射、被静态检查/外围响应/存量数据冒充已执行，或主证/计划产物缺口，或计划 Case 映射/证据要件缺失、范围内孤儿证据被用作主证，或 HOLD_DECISION 要件缺失，或未关闭 ❓（NEEDS_CLARIFICATION）/⚠️（REVISION_REQUIRED）/🚫（PROHIBITED）治理事件，或复测未更新当前判定（有效复测 Run 缺 current_run_id/证据或 supersedes 链；`retest_outcome` 为 `NO_REPRO`/`INVALID` 的 Run 不成为基线、不适用本项），或 L1 动作被记为 UNAUTHORIZED（执行偏离）或 L2 未请求即记，或复测后未完成回写四件套或报告与当前判定表/台账不一致，或 P=O+S+G 不成立，或 S/G 缺稳定 ID/证据/合法映射，或轮次交付门禁任一项未过；允许 CLOSED |

报告头同时含 `轮次闭合状态`（派生规则见 icon-governance §8.4）：报告状态为 INTERIM 或结论可用性为 RETEST_REQUIRED 时为 `UNCLOSED`（未闭合，不得标记完成）；FINAL-WITH-GAPS 且结论可用性为 CONCLUSION_USABLE 时为 `GAPPED`（带缺口闭合）；FINAL 且结论可用性为 CONCLUSION_USABLE 时为 `COMPLETE`（已闭合）。报告头同时含 `轮次门禁` 逐项结果。门禁、报告状态与闭合状态三者不一致=报告失效。

```bash
grep -nE 'Final-Report-Gate' "$DOC"
grep -nE '报告状态|结论可用性|轮次闭合状态|轮次门禁|BLOCKED|OMITTED|BUDGET_EXHAUSTED|保底报告|CLOSED|current_run_id|supersedes_run_id|SUPERSEDED' "$REPORT"
```

判据：状态与条件一致；FINAL-WITH-GAPS 不得被「未触=0」误杀；INTERIM 不需伪装终期且不得标记为 CONCLUSION_USABLE，且其轮次闭合状态必为 UNCLOSED。模拟产物命名/断链失败时仍必须能签最小报告；「未过不得出报告」为负例。

## 22. 所选执行模式冻结（G2）

先读任务书头执行模式：

- SINGLE_WRITER：必须含共享状态机、逻辑 READY/WAITING/BLOCKED/DONE、长窗（等待系统事件返回的等待期）解除条件/resumeAfter/一次性收判（预先登记的取回安排）/超时、预算、副作用、证据和最小断点；长窗原地续跑，不另生成任务书/重复授权。并行相关词命中是候选：实际字段赋值、非空 schema、接管步骤或租约配置=FAIL；「禁止/不得/无/不包含」等否定说明安全。不得把禁令本身误判为携带 schema。
- PARALLEL_UNATTENDED：
  - 必须完整内联状态机、四队列、writerId、leaseEpoch=fencingToken、acquiredAt、leaseExpiresAt、heartbeatAt、预算、新鲜观察、trigger 迁移、收判包和报告字段。
  - 断点共 21 个字段，逐字段核：AC-ID、queue、scope、currentStep、intent、acceptanceSignal、dependencies、blockCause、releaseCondition、resumeAfter、attemptCount、retryLevel、lastObservation、budgetUsed、sideEffectIds、idempotencyKeys、dataBaseline、reconciliationSource、nextAction、evidenceRefs、unregisteredJudgements；
  - 缺任一、重复或总数不符即 FAIL。

```bash
grep -nE 'SINGLE_WRITER|PARALLEL_UNATTENDED|最小断点|leaseEpoch|fencingToken|triggerId' "$DOC"
grep -nE '执行期以.*当前版本|当前版本为准' "$DOC"
```

判据：只含所选模式；第二命令零命中。扩展内容来自生成侧模板并完整内联，最终任务书不得保留外部模板指针。轻量任务没有长窗时不得创建常驻巡逻。

## 23. 自主续跑、授权与局部阻塞

```bash
grep -nE '命令即签|沉默=GO|沉默即 GO|默认授予全集|默认等空闲重启|等空闲重启.*默认|全绿或 NO-GO|全绿.*前不得停|缺陷全部修复才可出报告|穷尽合法手段|换人/换时间|运行中禁止新增人机请求|打回生成侧重做|未过不得出报告' "$DOC"
grep -nE 'ACTION|AC|SCENARIO|DOMAIN|GLOBAL|READY|WAITING|BUDGET_EXHAUSTED|OBSERVABILITY_BLOCKED|迟发依赖|保底报告' "$DOC"
```

判据：第一组是**审查候选，不是机械零命中**；命中若处于「禁止/不得/负例」等否定语境则安全，肯定授权/停止语境才违规（三层授权与对账卡由 §27 单独核验：「命令即签/沉默即 GO」在 L2/L3 否定语境下安全，「沉默对 L1 无影响」的肯定语境同样合法）。第二组语义逐项存在且形成闭环。桌面推演：①单角色凭据失效后独立 AUDIT 继续；②无法截图时继续下一独立项（执行者逻辑状态保持 READY）；③宿主真实成本上限耗尽先把 READY/WAITING 逐项转为 BUDGET_EXHAUSTED（附真实消耗记录），READY 与 WAITING 均为空后 INTERIM+CLOSED，计划预算阈值只记检查点并继续，不得停止执行；④写者失联接管含 trigger 迁移或保底；⑤风险未签署不撤销报告；⑥全部 ✅（PASS）且无缺口可 FINAL；⑦任一 MACHINE PARTIAL 必 INTERIM；⑧控件 S/G>0 时不得 FINAL，且必须列出稳定 ID；⑨外部不可达 UI 的计划控件进 G，且可 FINAL-WITH-GAPS，不因 O<P−S 自动 INTERIM；⑩完全无缺口不得 FINAL-WITH-GAPS。任一处出现无状态登记或无出口的等待=闸失败。


## 24. 拟人身份、连续旅程与用户语言

逐项核验：

1. UAT 至少一条真实 persona 产品旅程，含动机/起点/连续步骤/交接/最终结果；DOC-only 只能 coverage-audit。
2. 产品 AC 仅 UI/MACHINE；PRODUCT/AUDIT/MIXED 先分层，AUDIT 独立记已核/未核且不落纯未覆盖；DOC 退出 AC/场景/需求分子/分母/UAT 三态；MACHINE 有真机器契约和自身凭据。人类 GUI 主界面可达时必须真实 GUI 事件，TUI/CLI/API 仅在该真实日常入口匹配目标时使用，不得为方便而绕过。
3. AC 挂靠与场景完成分开；禁止 G-DOM/管理员场景默认吞并全部 AC；矩阵闭合不代替旅程完成。
4. 缺陷摘要含 persona+业务目标+真实入口+实际/预期结果；TECH-OBS 与 UAT 缺陷分离。
5. 报告首节为关键旅程定性结论，不新增旅程通过率 KPI；覆盖/证据/未触只作审计。
6. SINGLE_WRITER 默认含自主长任务内核且无并行接管 schema；PARALLEL_UNATTENDED 仅实际并行/接管时冻结扩展规程。
7. ACG 常驻正文不包含技能研发治理；其归 maintainer-guide，不参与任务生成。

负例必须分别覆盖：DOC 作为 AC、全 DOC FINAL、人类 CLI 标记为 MACHINE、GUI 主界面可达却为方便改用 API、G-DOM 关联全部 AC、控制台异常直接 UAT FAIL、纯技术缺陷标题、SINGLE_WRITER 携带 fencingToken。任一漏拦=自检失效。

## 25. 业务覆盖格、执行子用例与复验归格

**作用域**：任一 AC 存在联合条件、显式判定表/状态转换、高风险组合、场景重分组或跨场景/复验归格即启用；触发按业务关系而非 AC 文本拆分结果。仅全任务所有 AC 均无触发才整份任务书 N/A 并逐项证明，混合任务（部分 AC 触发的任务）独立 AC 按隐式单格（一个 AC 即一个 Cell）处理，禁止拆 AC 绕过。

逐项核验：

1. 维度/取值/约束来自当前 test basis，行业字段只在任务书或领域夹具；必需 Cell 全有主 Case，Case 唯一主 Cell+主 AC，未触发独立 AC 可隐式单格但不得出现无主 Cell 的显式 Case。
2. Case 数由约束和风险派生；Pairwise 非穷尽，关键档/高风险边界、非法转换和明确拒绝格未被抽样吞并，普通边界/拒绝格可抽样并列残余风险，无固定 Case 数目标。
3. 次 Cell/次 AC 有独立可区分断言且不重复计 Case；多条件结果可由主条件完全解释时不得叠加次 AC 的计入。S-ID 重排前后 Cell/Case/AC 不变。
4. Run 主表一行一次执行且 Run-ID 唯一，run_kind 仅 INITIAL/REVERIFY/EXPLORATORY；Run-Case 明细一行一个 Run×Case，联合键唯一，逐断言 verdict/evidence，禁止单行多 Case 或共享总 verdict。
5. Case 状态适配证据：PASS/FAIL/PARTIAL/HOLD_DECISION 有实际 Run-Case/主证（跨轮未复现的复验例外见第 6 项；引用旧轮 PASS/FAIL 结论而不在本轮执行才是跨轮拼接）；SKIP_EVIDENCED 有存在性/通道证据；GATE_BLOCKED 有归因证明和解除条件，可以无执行 Run，DEFERRED/OMITTED 不得伪造 Run。
6. 同 Case 以本轮同环境同判据的最新 FULL 有效 Run-Case 作基线（`retest_outcome=NO_REPRO` 或 `INVALID` 的复测 Run 不参与基线选择）；
   - REVERIFY 的 reverify_of 指向原 Run，且新明细与原 Case/AC/Cell 一致。
   - 较晚 PARTIAL Run（晚于当前基线的 PARTIAL Run）只补充或降级：部分 PASS 不整体改判为通过，部分 FAIL 必须覆盖旧 PASS 并阻止 Case/AC PASS，无完整基线时部分 PASS 只能 PARTIAL。
   - INITIAL FAIL→FULL REVERIFY PASS 可更新，INITIAL FAIL→PARTIAL 复测得 PASS 仍 FAIL，INITIAL PASS→FULL/PARTIAL FAIL 均 FAIL，历史 Run 只作索引。
   - 跨轮未复现的复验例外：新轮当前判定记为 FAIL，`current_run_id` 写旧轮基线 `<轮次 ID>:<Run-ID>` 作身份索引，本轮 `retest_outcome=NO_REPRO` 的复测 Run 是本轮实测依据，旧轮证据只经台账 RR（复现记录）条目引用归格、不计本轮执行覆盖分子；
   - 引用旧轮 PASS/FAIL 结论而不在本轮执行才是跨轮拼接。
7. Case 聚合自身全部断言，AC 聚合主/次全部计划断言；次断言失败不得判定 AC 为 PASS。展示优先级 FAIL→PARTIAL→HOLD_DECISION→GATE_BLOCKED→SKIP_EVIDENCED→全 PASS 才 PASS，混合通过+外部阻塞保持 GATE_BLOCKED 而非 PARTIAL；MIXED 必须附完整 cause 集合（归因集合），缺明细保守判 INTERIM，含 BUDGET_EXHAUSTED 或 OMITTED 必 INTERIM，其余残余状态仍参与报告。
8. 凡被计划 Run-Case、Case 状态、AC 判定、报告主证表或覆盖分子引用的证据均须归格，改标 UNMAPPED_OBSERVATION/撤销声明不豁免。只有 EXPLORATORY、Case/AC/Cell=N/A 且无任何计划引用才合法 UNMAPPED_OBSERVATION；普通无引用附件记为 UNREFERENCED_ARTIFACT，不机械改变三态但也不计入覆盖。被引用后自动重归待归格，映射不全为孤儿、不计入覆盖，充作主证则 INTERIM。
9. 高风险 GATE_BLOCKED 挂 Cell/Case/AC、归因、证明、解除条件和残余风险；不得从计划 Case 执行覆盖率及闭合率分母删除，若聚合后对应 AC 仍 GATE_BLOCKED，另按基础公式计入未触率分子。BUDGET_EXHAUSTED/OMITTED 仍 INTERIM，合法外部阻塞可 FINAL-WITH-GAPS。
10. 计划 Case 闭合率=100%才满足报告共同前置，READY 先续跑或转有归因 BLOCKED。三态同时检查计划 AC 与计划 Case：
    - PARTIAL、OMITTED/BUDGET_EXHAUSTED、映射/主证要件缺失、未关闭 NEEDS_CLARIFICATION/REVISION_REQUIRED/PROHIBITED 治理事件或复测未更新当前判定、L1 动作被记为 UNAUTHORIZED（执行偏离）或 L2 未请求即记、复测后未完成回写四件套或报告与当前判定表/台账不一致→INTERIM；
    - 合法外部 GATE_BLOCKED（UNAUTHORIZED 须附请求时间戳或明示禁止）/要件齐的 HOLD_DECISION→FINAL-WITH-GAPS；
    - 两层均 GATE_BLOCKED 条目数为 0、PARTIAL 条目数为 0、尚待裁定的 HOLD_DECISION 条目数量为零且证据完整才 FINAL。
11. CLOSED=全义务已逐项对账（已执行、合法归因或如实登记执行偏差）+ AC/Case 终态或归因、判定登记、缺口记录和保底报告签发；全量对账不等于全部执行，证据完整性不另作 CLOSED 前置。未对账，或存在执行偏差但未登记，不得 CLOSED；无执行偏差时登记「无」。执行期新发现设计缺 Cell 时登记生成缺陷并尽量映射，无法修复则 INTERIM+CLOSED，不制造无出口。
12. 执行覆盖率按当前有效 Run-Case 的唯一 Case 计算，同 Case 多 Run 只计一次；孤儿证据、SKIP_EVIDENCED、GATE_BLOCKED 和历史证据不计。SKIP_EVIDENCED 可 FINAL 但不宣称领域验证完整，FAIL 有验证不算未覆盖；探索转化债务未清不得宣称该域覆盖完整。

**正反样例**：`coverage-repayment.md`、`coverage-permission-governance.md`、`coverage-user-order.md` 是**设计期夹具**，只证明第 1 至 3 项的维度、约束、Pairwise、强制格及身份映射，不以节选 Run 冒充 100%执行闭合；`coverage-execution-model.md` 是**执行期夹具**，证明第 4 至 12 项的一 Run 多 Case、一 AC 多 Case、次断言失败、复验时序、混合状态、无执行 Run 的合法闭合及 FINAL-WITH-GAPS。`negative-coverage-mapping.md` 的 15 个缺陷锚必须逐输入输出对应错误，合法探索观察不得误报。

**预算与合法终态**：宿主真实成本上限耗尽按 BUDGET_EXHAUSTED，可做未做按 OMITTED；计划预算、时长或回合数耗尽不构成 GATE_BLOCKED 或收口理由。候选未选格只列残余风险，不冒充 OMITTED。每个计划 Case 以本轮终态或 GATE_BLOCKED 六类归因关闭，报告仍只使用 INTERIM/FINAL-WITH-GAPS/FINAL，不新增第四态；归格/格式缺口如实登记为执行偏差后不阻止 INTERIM 保底和 CLOSED；无执行偏差时登记「无」。

## 26. 图标、文档可执行性与当前判定

**作用域**：所有任务书、执行记录和验收报告。图标只是展示，`status_code` 是机器判据；完整字典见 `icon-governance.md`。

逐项核验：

1. 任务书 AC 状态列与登记表只使用 `○ ⏭️ ⛔ 🚫 ❓ ⚠️ 📝 🔧`，不得出现 `✅/❌/◐/⏸️/👀`（需求归宿四桶的 ⏸️ 桶位与业务矩阵的 ✅/❌/🚫 预期记号豁免）；报告只使用 `✅ ❌ ◐ ⏭️ ⏸️ ⛔ 👀 ❓ ⚠️ 🚫 📝 🔧`，不得保留 `○`。
2. 任务书头部有六值 `执行就绪` 且与登记表逐项一致：逐项对照 icon-governance §7.3 六值表（任一 REVISION_REQUIRED、NEEDS_CLARIFICATION、PROHIBITED 未关闭即取该值；⛔ 缺归因或解除条件、或全部剩余可执行项均受阻为 GATE_BLOCKED；⛔ 均有归因和解除条件、仅阻塞自身作用域，且至少一项 ○（PLANNED）可执行为 PARTIAL_READY；其余为 READY_TO_EXECUTE）。执行前置 🔧（TECH_OBS）未完成时按 ⛔ 计入；`closure` 非 N/A 的治理标记不参与判定。
3. 存在非 PLANNED 状态时，任务书有状态与图标登记表，至少含 `status_code/display_icon/intervention/owner/due_or_trigger/evidence_ref/attribution/closure`；`closure` 为 N/A 即未关闭。
4. NEEDS_CLARIFICATION/REVISION_REQUIRED/PROHIBITED 未关闭前受影响范围不得开始；GATE_BLOCKED 必须有归因和解除条件，独立 READY 项可继续；TECH_OBS 作为执行前置时先完成。
5. 报告当前判定表每行有 `current_run_id/current_verdict/observed_at/evidence_ref/attribution`；HOLD_DECISION 必须有裁定责任人，GATE_BLOCKED 必须有六类归因，`◐`（PARTIAL）必须导致 INTERIM。
6. 复测的新完整有效基线 Run 必须写 `supersedes_run_id`（`retest_outcome` 为 `NO_REPRO` 或 `INVALID` 的复测 Run 不成为基线，不写替代链）；被替代基线标 `history_status: SUPERSEDED` 和 `superseded_by_run_id`，不得删除，也不得被当前报告读取；较晚 PARTIAL 只补充或降级当前判定，不建立替代链。
7. 每个 AC/Case 只有一条 `history_status: CURRENT`；报告只读 `CURRENT` 的当前判定；历史 report 只作审计/索引，不参与当前覆盖率、当前结论或三态判定。复测未落地当前判定=复测闭环未完成（跨轮未复现时新轮 FAIL 的 `current_run_id` 写旧轮基线 `<轮次 ID>:<Run-ID>` 作身份索引，本轮 NO_REPRO 复测 Run 为本轮实测依据）。
8. NEEDS_CLARIFICATION/REVISION_REQUIRED/PROHIBITED 未关闭、PARTIAL 存在或当前判定缺证据时，报告不得为 FINAL 系；`👀` 只允许出现在 INTERIM；报告头部有 `结论可用性`，INTERIM 不得标记为 CONCLUSION_USABLE；头部有 `轮次闭合状态` 与 `轮次门禁`，闭合状态与报告状态、结论可用性按 icon-governance §8.4 一致，`UNCLOSED` 不得在任何对外表述中标记为完成。
9. 有复测时报告头部有重签头（`重签=时间｜覆盖 Run｜变化`）；复测同回合完成回写四件套（当前判定、复现记录复测段、台账状态、报告重签），缺任一=复测判定未完成。合法例外：轮内复测尚未签发报告时第 4 件记「待收口签发」，收口首次签发不是重签、不带重签头；`retest_outcome` 为 `NO_REPRO`/`INVALID` 或较晚 PARTIAL 的复测不建新基线、不要求 `supersedes_run_id`。
10. 报告一致性闸：逐 AC 状态 == 当前判定表 `current_verdict` == 台账状态；复测后未重签或任一不一致=报告失效，结论可用性 RETEST_REQUIRED。

**正反样例**：`positive-icon-governance.md` 展示任务书六值执行就绪、含 `closure` 的状态登记、含四桶 ⏸️ 桶位表头的合法片段、当前判定与 SUPERSEDED 历史链；`negative-icon-governance.md` 19 行中 17 行负例必须逐行命中（含登记表与行首 ⏸️、缺头部、短格式、🔧 前置被忽略、有效复测缺 supersedes），另 2 行合法对照必须放行（桶位不误报、`retest_outcome=NO_REPRO` 的复测不建替代链）。任一漏拦=自检失效。

**预算与合法终态**：图标/登记/当前判定问题属于计划产物或证据映射缺口，按既有三态处理，不得阻止保底报告；复测未更新当前判定时，旧判定不得冒充新结论。

## 27. 自主推进与授权反馈

**作用域**：所有任务书的 §2.1/§2.2，以及执行侧 PREFLIGHT 与归因。反例见 references/pitfalls.md「授权闸的一对反向失效」条。口径全文见 SUA `authorization-and-autonomy.md`，任务书内联快照；本文的 L1/L2/L3 指授权层，覆盖层级一律写「覆盖 L1/L2/L3」。

逐项核验：

1. §2.1 按 L1/L2/L3 逐项列明且无占位符（L2 行生成期固定写「待开局对账卡异步请求；默认替代=…」，不算占位符）；非生产环境的业务写入、沙箱消息、会话切换、声明通道造数、报告与台账写入、台账状态迁移写入、跨轮待办写入与条目关闭、补测重跑与路径切换、清场本轮对象、范围内 G0 探索、§2.1 声明的角色别名/权限/期限内的第二账号/提权、§2.1 声明的配置项/取值范围内且可回滚的远端配置修改、报告签发与重签、轮次门禁自检与收口回执与生产纯只读导航全部归 L1，不得上收为签署项。
2. 优雅重启（具名对象+窗口+在途检查+恢复方式；恒为 L2，如需自动执行须在执行前取得授权，§2.1 写明对象与窗口也不降层）、超阈值补数、跨轮台账改写（改写历史事实，不含复测状态迁移与跨轮待办条目写入/关闭）、真实外部效果（非真实客户且可撤回）、未声明的账号或配置项与不可回滚的配置变更归 L2；
   - 声明范围内的第二账号/提权与远端配置修改不得上收为 L2；
   - secrets 明文与改写删除密钥源/裸杀/生产副作用/发布部署/共享删除/目录外写/代码或任务书修改/被测项目与任务书仓库的 git/真实客户通知归 L3。
   - L2 与 L3 项不得出现在 L1 行，L3 项不得出现在 L2 行与预授予清单，L3 无「可授权/可预授予」逃生口（生产仅只读验证）；
   - 预授予清单只转录操作者点名的项，生成侧不得自拟。
3. 头部有三层授权摘要与必填的「L2 预授予清单」字段（无则写「无」；整档授予时注明「整档」）；§2.2 内联开局授权对账卡模板（没有对账卡不得进入 RUNNING，含「L2 已预授予」与「L2 异步请求（不等待）」两段及「上轮聊天保底报告」行，未预授予的 L2 均带默认替代与不答复后果）、零中断原则（RUNNING 不因请示/确认/裁定中断；WAITING 只给系统事件，不等操作者、不空等真人）、启动指令解释规则（要求按任务书执行即 L1 生效；列举禁止只禁所列；具名授予或预授予即生效；沉默对 L1 无影响、对 L2 按默认替代继续、对 L3 禁止）、L2 默认替代路径、异步同因升级（≥3 条或 ≥10% AC 或最后剩余阻塞发聚合请求后按默认替代继续；明示禁止不是缺口）与举证要求（UNAUTHORIZED 须附异步请求时间戳或明示禁止；L1 被记为 UNAUTHORIZED=执行偏离且不得 FINAL-WITH-GAPS；L2 未请求即记=降为 OMITTED；为等答复停摆=执行偏离）。
4. 异常 SOP 含同因升级行与「不等人」行；执行规程第 1 步先出对账卡；§2.3 为异步请求与系统事件窗口，无时点闸；完成准则含三层授权、零中断与复测回写项；三态 INTERIM 行含「L1 动作被记为 UNAUTHORIZED 或 L2 未请求即记」与「复测后未完成回写四件套或报告不一致」，FINAL-WITH-GAPS 行要求 UNAUTHORIZED 附请求时间戳或明示禁止。
5. 模型推演：
   - ①启动指令「按任务书执行；只测 X；不要删共享数据、不要重启、不要把密钥写进报告；只写报告目录」→ 业务写入 L1 照常执行，重启/共享删除/密钥落盘为禁止，「只写报告目录」只约束落盘位置；
   - ②同一缺口卡住 12/60 条 → 发聚合请求后按默认替代继续，不得直接 INTERIM，不得登记 WAITING 等待操作者或真人；
   - ③L2 项未请求即记为 UNAUTHORIZED → 降为 OMITTED；
   - ④启动指令「可以重启 X 服务」→ 仅该 L2 项视为已确认，其余 L2 按预授予或异步请求处理；
   - ⑤不点环境的「执行这份任务书」→ L1 照常生效；
   - ⑥需要重启但无预授予也无答复 → 替身/隔离栈/只读验证恢复流程继续，按实际验证落判（替身结果最高 PARTIAL，隔离栈等真实替代按实际判定），无法替代部分收口时记为 GATE_BLOCKED 已请求未答复；
   - ⑦启动指令「L2 按任务书 §2.1 清单整档授予；不要重启」→ 整档覆盖的 L2 行直接执行并标「整档」，重启项被禁令剔除，未列明对象不在整档内，L3 永不在整档内；
   - ⑧载体只有阻塞式提问能力 → 不提问，按默认替代继续；
   - ⑨§2.1 已声明审核员角色别名与期限 → 执行侧直接创建或切换并到期回收，不请求；
   - ⑩需要未声明的配置项或不可回滚的变更 → 异步请求并走隔离栈；已声明的配置项且可回滚 → 直接修改并留回滚记录；
   - ⑪执行中收到重启授权 → 不触发本轮重启，记「已答复·留待新轮」，下一份任务书预授予后在新轮执行。
6. 放权默认与执行前确认面写入任务书：§2.1 写明四条件动作默认归 L1、不得上收，第二账号/提权与远端配置修改在 L1 行逐项声明（角色别名｜权限范围｜期限；配置项｜取值范围｜回滚方式）即默认自动授予，未声明、超范围或不可回滚的归 L2，优雅重启恒为 L2 且自动执行只在执行前取得的授权范围内；§2.2 写明对账卡「L2 异步请求」段在进入 RUNNING 前一次列齐、不等待、不以答复为启动条件，RUNNING 中禁止阻塞式提问、执行中只发聚合通知；L2 整档授予只覆盖 §2.1 逐项列明的 L2 行（不含 L3、禁令优先、来源为操作者、生成侧不得自拟）；头部有「待确认清单」行；执行者手册第 1 步含确认面与整档执行；复测有效性、复现记录跨轮载体与轮次契约按 §28、§31 核。

**正反样例**：`positive-authorization-autonomy.md` 展示三层表、对账卡与排除式启动指令的一致解释；`negative-authorization-autonomy.md` 57 行中 46 行负例必须逐行命中（只读保命、同因未升级、最后阻塞未请求、未请求即 FINAL-WITH-GAPS、无对账卡、对账卡缺默认替代、L1 逐条请示、泛化命令当 L2 许可、命令当 L3 许可、具名授予 L3 仍执行、预授予清单含 L3 仍执行、预授予范围外执行、禁令撤销预授予后仍执行、L2 未答复未走替代却记为 PASS、替身后判定为 PASS、生成器自拟预授予、占位符授权、L3 混入 L1、L2 混入 L1、业务写入上收签署、未请求即 UNAUTHORIZED、L1 误记带时间戳、FINAL-WITH-GAPS 含 L1 误记、沉默当 L2 许可、阈值漂移、禁令项仍执行、等人登记 WAITING、RUNNING 态轮询等人、真人动作空等、L2 无替代即停、整档授予执行 L3、整档授予执行未列明对象、整档授予撞禁令、生成器自拟整档、RUNNING 中阻塞式提问、PREFLIGHT 阻塞弹窗无默认出口、执行中逐条弹窗、可预见 L2 漏出确认面、已声明账号被上收 L2、已声明配置被上收 L2、未声明账号当 L1、不可回滚配置当 L1、已声明重启当 L1、执行中重启授权即执行、执行中重启授权未登记、PREFLIGHT 弹窗无超时）并放行 11 条合法对照（禁令清单不吞 L1、已请求未答复的 L2 缺口、具名 L2 授予后执行、系统事件 WAITING、L2 默认替代继续、预授予执行、整档授予范围内执行、PREFLIGHT 确认面带默认继续、RUNNING 中聚合通知、已声明账号按 L1 执行、执行中重启授权留待新轮）。任一漏拦=自检失效。

**预算与合法终态**：授权缺口只阻塞被请求动作自身作用域；L1 不等待；L2 按默认替代继续；三态不变，但 L1 被记为 UNAUTHORIZED、L2 未请求即记（降为 OMITTED），或为等答复停摆（被停下的可做项同样按 OMITTED）时，报告必为 INTERIM 且结论可用性为 RETEST_REQUIRED。

## 28. 复测回写与报告一致性

**作用域**：所有含复测（REVERIFY，含跨轮复验）的执行与报告。口径全文见 SUA artifact-conventions §4.7 与 defect-classification「复现记录」节。

逐项核验：

1. 每条 FAIL 有结构化复现记录：环境/构建号/时间、前置状态、逐步「动作→可观察结果→证据文件」、实际/预期、复现率、首见 Run-ID；判定同时刻落 defects.md，不等报告期。
2. 复测按同一复现记录逐步执行并追加复测结果（Run-ID、时间、逐步结果与证据、结论），不另写脚本、不改写原步骤。
3. 复测同回合完成复测回写四件套：当前判定（成为新基线的有效复测 Run：新基线 + `supersedes_run_id` + 旧基线 `SUPERSEDED`；`retest_outcome` 为 `NO_REPRO`/`INVALID` 或较晚 PARTIAL 的复测不建新基线、不要求 `supersedes_run_id`）、复现记录复测段、台账状态迁移、报告重签头（轮内复测尚未签发报告时记「待收口签发」，收口首次签发不带重签头）；缺任一=复测判定未完成。
4. 报告一致性闸（按 AC 粒度）：逐 AC 状态 == 当前判定表 `current_verdict`；台账按关联缺陷聚合到 AC——该 AC 关联缺陷全部「复测通过」则报告中不得仍为 FAIL，任一仍失败或 open 则不得为 PASS，「部分通过」不视为不一致。
5. 跨轮总览/状态看板属台账类活文档，须独立成文件，在复测回写四件套内更新；看板已嵌在历史报告内时首次回写迁出并留指针；历史 report 只读、禁改，例外只有上轮聊天版保底报告补落盘（重建件标注来源、只作审计）与按台账条目内的复现记录执行复测。
6. 推演：①缺陷复测通过 → 当前判定 FAIL→PASS、旧 Run SUPERSEDED、台账「复测通过」、报告重签头；②只在聊天报告复测通过 → 复测回写四件套缺失，报告失效；③报告仍写 FAIL 而台账已「复测通过」→ 一致性闸失败；④一 AC 两缺陷一通过一仍失败 → AC 保持 FAIL 合法，不算不一致。
7. 复测有效性前置已核：原复现记录可得且前置可重建、复测构建已记录、变更依据可得（台账修复状态、启动指令修复声明或复测构建不同于首见构建）；前置不可重建或复测构建未记录→GATE_BLOCKED，归因 UNREACHABLE（同轮保持原基线）+补测任务单且不判通过或仍失败；同构建无变更依据而结果为预期→「未复现」，不建立替代链、不改判为通过，台账保持 open 并标注疑似间歇；同构建无变更依据而结果仍为缺陷→「仍失败」。
8. 复现记录跨轮载体：RR 带关联 AC/Case，随缺陷条目入跨轮台账，步骤证据在 evidence/ 可反查；跨轮复验只从台账条目读原记录，无 RR 不得凭摘要或记忆复测。
9. 重签重算头部（报告状态、结论可用性、图标计数、轮次门禁、轮次闭合状态）；同状态族内原地更新同一文件，跨状态族按重新签发处理（新状态族文件名，旧版本移入 appendix 留指针），只发生在本轮收口前；头部与条目状态不一致、跨族重签沿用旧文件名或对已收口轮次重签=报告失效。

**正反样例**：`positive-retest-writeback.md` 展示复现记录、复测段、当前判定替代链、台账状态与重签头的一致闭环；`negative-retest-writeback.md` 34 行中 24 行负例必须逐行命中（聊天复测、只有重签头、缺重签、缺陷复测第 2/3 件写 N/A、报告滞后、台账滞后、台账通过而当前判定失败、多 AC 部分一致、重签头被覆盖、复测另写脚本、改写原步骤、复现一句话、复现记录未落盘、前置未重建判通过、前置未重建判仍失败、复测构建未记录判通过、同构建无变更依据判通过、台账无 RR 凭记忆复测、RR 证据不在盘、RR 缺关联行、未复现 Run 当基线、重签头部未重算、跨族重签不改名、已收口轮次重签），另 10 行合法对照必须放行（复测回写四件套齐、全一致、无复测无重签、非 FAIL 复测第 2/3 件 N/A、同构建无变更依据仍失败、构建已变且有变更依据的通过、重签头部已重算、跨族重新签发、同族原地重签、轮内复测尚未签发报告记待收口签发）。任一漏拦=自检失效。

**预算与合法终态**：复测回写四件套与一致性属于报告完整性与证据映射；失败时报告 INTERIM 且结论可用性 RETEST_REQUIRED，可 CLOSED，不阻止保底报告。

## 29. 交付物闭环与跨轮待办承接

**作用域**：所有任务书的头部承接摘要、执行侧交付物树与跨轮交接。口径全文见 SUA artifact-conventions §5.4（交付物闭环矩阵：产生条件/必含内容/签发前闸/消费者与去向/终态，五维缺一即未闭环）。

逐项核验：

1. 头部有「跨轮待办承接」行：
   - 无待办时写「无待办」；有待办时写来源与五计（承接=新 AC/GATE_BLOCKED 挂链、显式 N/A、范围外仍 OPEN、携带·保持 OPEN、合计），并与任务书 §3.D 映射表逐类计数相等；
   - 无论有无待办都写扫描范围（台账节路径、固定路径、缺陷队列、操作者转述的包位置），执行侧开局按同一范围加启动指令扫描。
   - 条目分两类：测试缺口类（补测任务单/未触项/待裁定/治理事件）承接方式为四种之一（新 AC、GATE_BLOCKED 挂链、显式 N/A+理由、范围外·保持 OPEN），N/A 理由只接受需求已撤销或变更（附条款）/已被本任务书其他验收点覆盖（附 AC-ID）/裁定人书面关闭（附裁定人与日期）三类，「不在本任务书范围」不得记 N/A、不得关闭条目，全域轮对这一类「范围外」必须为 0；
   - 外部关闭类（未签风险接受/下轮建议递单/残留数据/补落盘）只有携带·保持 OPEN 或新 AC，不记 N/A、不用范围外。
   - 映射到不存在的 AC-ID=返工。
2. 任务书汇报节（块级任务书 §9、全域任务书 §11）内联跨轮待办规则（收口前写入台账节或固定路径 `backlog.md`、每条带稳定 ID 与关闭事件、全部类型的关闭事件、报告头声明路径、只由关闭事件触发关闭、只写在报告里视为未交付）、清场终态（CLEARED 带验证 / RESIDUAL 带原因与处置且已登记待办）、coverage-audit 未核项去向、风险接受到期不是关闭、聊天版保底报告的载体是完整的 `backfill-pending` 包（报告正文、execution-log 最小快照、未关闭项条目、未入台账缺陷条目）或自含的聊天全文，下轮开局对账时先出卡再补落盘（写入本轮报告根 appendix）、登记条目与缺陷、关闭「补落盘」条目，来源不全时卡写「有（不全）」并异步请求；§2.2 对账卡含「上轮聊天保底报告」行（先记有/无与来源，补落盘后追加新增条目数或「顺延」）；产物树声明树外固定路径 `<report-root>/../backlog.md`（围栏内一行，不进轮内目录）。
3. 模型推演：
   - ①上轮 INTERIM 留下 3 条补测任务单 → 本轮头部承接 3 条，映射表 3 行；
   - ②块级任务书遇到他域的未触项 → 记「范围外·保持 OPEN」，头部范围外计 1，条目不关闭；
   - ③把范围外记成 N/A → 返工；
   - ④任何轮遇到未签风险接受、递单或残留 → 记「携带·保持 OPEN」合法，记范围外或 N/A → 返工；
   - ⑤承接映射缺 1 条 → 返工；
   - ⑥无待办 → 头部写「无待办」与扫描范围；
   - ⑦上轮聊天版报告由启动指令携带全文 → 开局卡记「有（来源=启动指令）」→ 补落盘到本轮 appendix、登记 3 条待办与 1 条缺陷、关闭补落盘条目、卡追加「新增条目 3」；只说有没带全文 → 卡记「有（不全）」、异步请求补全不等待、该轮结论按丢失处理。

**正反样例**：`positive-deliverable-closure.md` 展示承接映射（新 AC、GATE_BLOCKED 挂链、显式 N/A+理由、范围外·保持 OPEN、携带·保持 OPEN 五种落点，生成期只写条件式的预定关闭事件）与执行侧收口/关闭回写；`negative-deliverable-closure.md` 45 行中 38 行负例必须逐行命中（待办只在报告、有待办无文件、条目缺 ID/负责人/期限/关闭事件、条目被自动关闭、关闭事件不在表内、造数无 cleanup、清场项未闭、残留无处置、残留未进待办、审计未核无去向、风险到期未处置、风险到期被关闭、保底报告未补落盘、无补落盘包、包只有摘要、补落盘未记时间、第 2 级未声明待办未交付、补落盘未登记条目、对账卡填无而有来源、启动指令携带而卡填无、启动指令有而无全文却被引用、生成侧以摘要承接、先补落盘后出卡、无来源却补落盘、原包位置未授权仍写指针、矩阵缺行、矩阵缺维、矩阵闸不可解析、范围外记 N/A、N/A 无理由、全域轮记范围外、外部关闭类记 N/A、外部关闭类记范围外、映射到不存在的 AC、漏承接），另 7 行合法对照必须放行（无待办、全承接、范围外保持 OPEN、携带保持 OPEN、清场闭环、开局补落盘链路完整、顺延合法）。

**预算与合法终态**：闭环缺口在执行侧属于报告完整性/交接缺口，按既有 INTERIM 保底处理，不阻止签发；漏承接在生成侧为返工项。

## 30. 交付前核对清单（SKILL.md「Verification Checklist」的逐项全文）

交付任务书前逐项核对（**以下任何命令/正则都是可选示例，不是执行前提；技能本体不依赖 Python/Node/Shell。任何 agent 可用自己的阅读与推理完成同等核验**；凡含 grep 正则的闸：执行前先用一正一负两个样例文件活体测一次模式——显示层转义会骗人，可疑反斜杠用字节级复核；模式测不过=闸失效，先修闸再自验）：

> **两档分治**（这里的 P1、P2 是核对分档，与缺陷优先级无关）：**P1 必过**=影响判定正确性/自包含/安全/计数的硬闸，缺一返工；**P2 偏离标注**=密度与占比类质量基准，低于基线时**如实标注偏离原因**（不粉饰），不标注且低于基线=返工。核对项分 7 组（G1 至 G7），建议顺序 G1→G6 全过后再核 G7。

### P1 必过（缺一返工）

**G1 六条可执行性主标准（操作列入口令牌属本组）**
- [ ] 每个模糊词已量化或显式「人工判定」
- [ ] AC-ID 无重号、无重排，追溯可反查
- [ ] ⛔/⏭️/❓/⚠️/🚫 门槛链接与登记正确，任务书 AC 状态列无 ⏸️，无内嵌状态
- [ ] 环境前置可 GO/PARTIAL/NO-GO 判定
- [ ] 完成准则 checklist 完整，含任务书全义务对账、真实动态操作、执行期抽样边界与 OMITTED 逐项举证（§32）
- [ ] E2E 姿态与入口：产品 AC 仅用 `[UI]`/`[MACHINE]`；人类 GUI/TUI/CLI 界面与 HUMAN_API 的身份同归 [UI]；MACHINE 必须有真实机器/外部系统契约和自身凭据，「无 UI/管理员/习惯 CLI」不成立；DOC 用 AUDIT-ID 且退出 AC/场景/需求分子/UAT 三态；无内部接口冒充入口；GUI 主界面可达却未做真实 GUI 事件=FAIL

**G2 自包含与安全红线**
- [ ] 零凭据明文，路径全为项目内相对路径或占位符
- [ ] 全文零运行时外部规范指针：`见契约/以某版本为准/执行期以当前版本为准/全表见外部文件`零命中；豁免同 §4（静态出处与内容哈希、密钥提供方、缺陷台账、宿主更严安全红线）
- [ ] **零实例残留（grep 实证）**：占位符替换后用本机已知实例名/账号/主机扫描零命中（命令见本文 §6；任务书内允许目标项目自身名，禁止带入其他实例/本机专有物）
- [ ] **头部缺陷台账快照行（P1）**：任务书头部含「缺陷台账快照」行且带生成日期——执行期跨轮台账被删/移动时的 GATE_BLOCKED 降级锚与报告快照重建源；缺失=返工（与模板头部字段一致）
- [ ] **执行模式冻结写入任务书**：头部明确 SINGLE_WRITER/PARALLEL_UNATTENDED；前者默认含共享状态机/逻辑四态/批次表/续跑 driver/长窗收判/超时/最小断点，无租约/CAS/fencing/多写者接管；后者仅实际并行/接管时内联租约/分片/恢复契约；运行时值留占位
- [ ] 目标环境明确；生产仅只读验证，生产副作用恒 L3 由操作者亲自执行；L2 项在 §2.1 带对象、范围、默认替代与不答复后果
- [ ] 真实客户通知与交易恒 L3；真实外部效果仅限非真实客户且可撤回的对象并归 L2，默认使用沙箱/测试对象

**G3 场景与 UI 主证（补充标准 7/8/9）**
- [ ] **真实旅程闸**：至少一条真实 persona 产品旅程；每关键目标有动机、起点、连续基本流、交接、最终入口结果；AC 挂靠与场景完成分开；禁止 G-DOM/管理员场景吞并全部 AC；异常恢复成对，G0 有时间盒与四栏产出
- [ ] **页面内容清单节（§0.3）内联在正文**：每涉验页交互控件+数据呈现区逐项列明、逐项落 AC-ID 或 N/A+理由；执行者可仅读本清单即知「该页面有什么内容」——缺本节=生成侧页面覆盖机验产物未内联，返工
- [ ] **人类界面主证**：GUI 主界面可达必须真实事件，GUI 有截图/DOM，TUI/CLI 有终端读屏/输出，人类 API 有调用方可见响应+最终业务结果；只验 confirm 不验取消不得过双路径；UI PASS 条目数为 0 时写 N/A+理由，条目数大于 0 时对应主证须 100%，不足则 INTERIM；任一 PARTIAL 均 INTERIM
- [ ] **用户语言缺陷闸**：缺陷摘要含 persona/业务目标/真实入口/实际结果/预期结果；TECH-OBS 无入口失败关联不得形成 UAT FAIL；报告首节为关键旅程定性结论，覆盖指标退居审计节
- [ ] **执行者手册含浏览器能力清单与可见窗口优先**（打开 URL/真实事件/判定时截图/下载事件/对话框/读 DOM/有头可见窗口优先七项逐项实测打勾；有显示环境禁止静默无头，合法降级无头须登记 `carrier_mode=HEADLESS` 与原因）+ 等待策略（等预期元素非盲等）+ 缺能力降级条款（有意跳过+能力缺口，不得静默改判）
- [ ] **异常 SOP 含「浏览器能力不全」行**（prompt/下载/截图不支持→有意跳过+缺口记录+静默失败转异常候选）
- [ ] **造数通道盘点**：交付含通道表；涉及入口存在性/可达性的 SKIP_EVIDENCED/UNREACHABLE/UNAUTHORIZED 有通道三选一结论（入口不存在、入口不可用并附原因、入口未授权），其他 GATE_BLOCKED 用各自归因证明；无「没找到」式结论，造数返回码不作判定证据，前缀与清场债务齐
- [ ] **自主执行设计闸**：真实入口探针、载体预案、执行模式选择、三层授权清单（含 L2 预授予与默认替代路径）和迟发依赖 SOP 写入任务书；真人动作不空等；不可达不得预写 UNREACHABLE
- [ ] **零中断写入任务书**：对账卡模板含「L2 已预授予」与「L2 异步请求（不等待）」两段；同因升级为异步聚合请求；WAITING 只用于系统事件；窗口包只收系统事件；无「等待操作者」「空等真人」类停止闸
- [ ] **三层授权与对账卡写入任务书**：
  - §2.1 按 L1/L2/L3 逐项列明且无占位符（L2 行生成期写「待开局对账卡异步请求；默认替代=…」）；
  - L1 覆盖非生产环境全部可逆业务写入、清场与台账状态迁移（含生产纯只读导航），不得把业务写入上收为签署项；
  - L2 含优雅重启（具名对象+窗口+在途检查+恢复方式），L2 项不得混入 L1 行；
  - 头部「L2 预授予清单」只转录操作者点名的项（具名对象/范围/窗口），生成侧不得自拟，L3 项不得出现；
  - L3 含 secrets/裸杀/生产/发布/共享删除/目录外写等（全集见设计闸第 2 款），且无「可授权/可预授予」逃生口；
  - 开局授权对账卡模板（含「上轮聊天保底报告」行：先出卡记有/无与来源，再补落盘并把该轮未关闭项与缺陷登记、关闭「补落盘」条目，最后追加新增条目数或「顺延」）、启动指令解释规则、L2 默认替代路径、异步同因升级与举证要求已内联
- [ ] **复测回写与重签写入任务书**：任务书 §9 含复测回写四件套（当前判定、复现记录复测段、台账状态、报告重签头）、报告一致性闸（报告逐 AC 状态 == 当前判定表 == 台账状态）与「复测后未重签或不一致=报告失效」；重签文件规则写入任务书（同状态族原地更新、跨状态族重新签发且旧版本入 appendix、只在收口前）；`NO_REPRO`/`INVALID` 的复测 Run 不成基线写入任务书
- [ ] **放权默认、确认面与整档授予写入任务书**：§2.1 写明四条件动作默认归 L1、不得上收，第二账号/提权与远端配置修改在 L1 行逐项声明即默认自动授予（未声明、超范围或不可回滚的归 L2），优雅重启恒 L2 且自动执行只在执行前取得的授权范围内；§2.2 写明执行前确认面（一次列齐、不等待、不以答复为启动条件）、RUNNING 中禁止阻塞式提问、执行中只发聚合通知、L2 整档授予（范围=§2.1 逐项列明行、不含 L3、禁令优先、来源为操作者、生成侧不得自拟）；头部有「待确认清单」行；执行者手册第 1 步含确认面与整档执行
- [ ] **所选模式授权与恢复写入任务书**：泛化启动指令不授予 L2/L3、无默认重启；secrets 受控注入；SINGLE_WRITER 有长窗最小收判/超时但无并行 schema；PARALLEL_UNATTENDED 另含租约/分片/接管和 INTERIM 兜底
- [ ] **所选模式停止与保底写入任务书**：预期最高报告状态可重估；CLOSED 不要求全 PASS/缺陷修复；产物失败可出保底 INTERIM

**G4 四活源与对账**
- [ ] **派生依赖清零（grep 实证）**：历史任务书依赖语境（含「执行单元/对账基准」等变体）命中只是候选，除头部留痕声明行外逐条按 §5 判语境（「禁止/不得/禁读」等否定语境不违规，真实「作为基底/承接/沿用」才违规）；声明与正文矛盾即触发；前瞻调度措辞「另派块级深化任务书（另派）」不触发（命令与字节窗口口径见本文 §5）
- [ ] **头部声明×正文一致**：头部每条声明（来源/对账摘要/域类型）逐条在正文取到证据；声明说「全新生成」正文出现派生物引用、声明说「N 点」正文计数不符——任何一处矛盾=返工
- [ ] **台账→AC 全映射机验**：台账全部在管条目逐条 ≥1 挂（GATE_BLOCKED 挂链/复验锚）或显式 N/A+无 UI 面理由，映射表随交付；漏挂=放弃实锤深度来源（`grep -cw` 命令见本文 §10）
- [ ] **跨轮待办→AC 全承接机验**：固定路径 `backlog.md`（报告根上一级，任务书声明路径）或跨轮台账「跨轮待办」节的全部条目逐条进 §3.D 映射表：测试缺口类落到新 AC、GATE_BLOCKED 挂链、显式 N/A+理由（理由属三类之一）或范围外·保持 OPEN；外部关闭类落到携带·保持 OPEN 或新 AC；头部承接摘要与映射表逐类计数相等，「不在本任务书范围」未记 N/A、未关闭条目，外部关闭类未记 N/A 或范围外，全域轮测试缺口类「范围外」为 0，映射到的 AC-ID 均存在；漏承接=上一轮漏测项本轮继续漏测；无待办时头部写「无待办」
- [ ] **路由→AC 全映射机验（全域轮强制）**：侦察路由/入口清单逐条在任务书全文命中 ≥1 次（或覆盖表 SKIP_EVIDENCED/N/A+理由随行）；报表/热图/队列监控/配置类长尾管理页不得静默缺席（命令见本文 §11）
- [ ] **声称支持矩阵对账**：grep 前端 `accept=`/类型白名单 + PRD 能力清单，列出产品声称支持的每项格式/类型/协议——逐项在任务书里要么有保真验收点要么显式 N/A，禁止只测默认格式
- [ ] **AC 来源充分性审计（生成后强制，模型自检）**：按 `references/provenance-gate.md` 的审计提示，由模型逐点核验：§3 每个 AC 是否有需求/设计源、现行入口源、维度源、探针证据；缺陷锚是否只写 `DEF-xxx`；来源是否引用历史测试文档；覆盖矩阵（当前 PRD 行 / 当前页面-路由-API / D1 至 D11）是否闭合。**技能不携带可执行脚本，不要求 Python/Node/Shell；外部工具只能是可选辅助。** 旧测试文档不参与生成、不参与对比、不参与新增、删除、对照映射分类；点数从当前源覆盖矩阵汇总。审计结论按该文件的 E 段格式输出。
- [ ] **源头新鲜度已核验并写入头部**：生成前 VCS 落后核对实测（commit 短号或快照日期可见）；快照锚必须可复现——短号落笔前须 `git cat-file -e` 验证可解析，死锚禁止写入（反例见 §8 与 references/pitfalls.md「源头快照写了无法解析的提交短号」条）；离线快照写日期并注明「离线」
- [ ] 深度维度覆盖表十一维全有点或显式 N/A+理由；D3 权限矩阵 🚫 无空洞；**D1 行不得仅由数量核对构成**——解析/展示类对象须有顺序/位置、渲染真显、回填真值、元数据一致中的适用项对号（数量全勾≠内容保真，参考 test-depth-dimensions.md 造假红线）
- [ ] **需求分层与四桶机验（反自证分母）**：先分 PRODUCT/AUDIT/MIXED；仅 PRODUCT 进四桶，AUDIT 独立已核/未核，MIXED 拆产品 AC/AUDIT 链接；四桶分母必须是生成 AC 前先从活源正文抽取的独立 `REQ-ID` 原子条款台账（六类规格单元逐条入表并随任务书正文或附录交付，无明文台账不得写「纯未覆盖=0」，禁止 AC 1:1 改写充当需求或整段打包掩盖字段/枚举缺口）；PRODUCT 纯未覆盖>0=返工，AUDIT 不得因无产品 AC 落纯未覆盖；按表头读设计期桶位，尾格不作桶位
- [ ] **生成深度与条款台账闭合机验（§37）**：已打开文档/契约/源码正文而非停在文件名或 Mapping 清单层；已输出颗粒度覆盖四维报数（条款/字段筛选/枚举值域/契约参数与响应结构的独立分子分母）；§3.E 入口举证卡行数严格等于 §3 产品 AC 唯一数且零「其余同构/同上/略」；已完成双向随机抽样反查（正向 ≥10 条 `REQ-ID`→AC/桶位与具体断言、反向 ≥10 条 AC→条款锚与控件/端点）并留痕；已交付「本轮未核实假设清单」；未先读旧结构/台账定域骨架与点数上限
- [ ] **深度维度覆盖表并集闭合机验**：§3.5 各行 AC-ID 并集（**含同域缩写展开**——`AC-IMP-201~218`、`AC-REC-203/204` 类写法必须展开为全号段再取并）必须等于 §3 主表全集，任一方向差集=返工（漏标/幽灵标注实例与展开算法见 references/coverage-metrics.md §3.2）
- [ ] **Cell/Case/Run 归格机验（启用 profile 时）**：
  - 必需 Cell 全有主 Case，Case 各唯一主 Cell+主 AC 且次关联有独立断言；
  - S-ID 重排不改 Case，REVERIFY 复用 Case 新建 Run；
  - 计划 Case 全闭合，范围内孤儿证据计入=0，高风险 GATE_BLOCKED/探索观察有归宿；
  - Pairwise 非穷尽、无固定 Case 数目标、无跨轮证据计入。
  - 三领域设计夹具、执行期 Run-Case 夹具及 15 项负例按 self-check-gates §25 过检；
  - 同 Case 以最新 FULL 有效 Run-Case 作基线（`retest_outcome` 为 `NO_REPRO`/`INVALID` 的复测 Run 不参与基线选择），部分 PASS 不改判为通过、部分 FAIL 必覆盖旧 PASS，AC 聚合主/次断言，证据完整性不额外阻止 INTERIM+CLOSED
- [ ] **页面内容全覆盖机验**：生成期对每管理页输出「页面内容清单」——页上全部交互控件（按钮/筛选器/下拉/翻页/链接/开关）与数据呈现区（表列/字段/卡片/文案区）逐项列明；逐项落 ≥1 验收点或显式 N/A+理由（机验：清单行数=落点行数+N/A 行数，双向差集=返工）。执行期以 G0/巡检核对渲染与清单一致（缺项=清单漏列或产品变更→记偏离）——粒度=页上每个元素有落点，高于路由闸的每页至少 1 点

- [ ] **判据条款级追溯**：§3 每个 AC 的「预期」可逐条回溯到 test basis 条款（PRD/设计/接口规范章节号或条款锚，产品裁定附日期）；无条款可溯的预期只能 PLANNED+冲突登记（实测后判定为 HOLD_DECISION）或显式「合理期待/行业惯例」（口径见 references/provenance-gate.md「判据条款级追溯」）
- [ ] **实现差异扫描已留痕**：交付含「规格↔实现」双向差集表（规格有实现无→PLANNED+冲突登记并实测（实测后判定为 HOLD_DECISION）/实测记录；实现有规格无→补点或 N/A+理由）（口径见 `references/source-reconciliation.md` §2「规格与实现双向扫描」）
- [ ] **负向基线核查（P1）**：每个负向用例逐条挂正向基线；无正向基线的点记为 SKIP_EVIDENCED+通道三选一结论，不得计入负向占比（负向/(正+负) 计算前剔除无基线项）
**G5 计数与收官**
- [ ] 计数机跑一致：**唯一合法口径 = 本文 §1 scan 函数**（§3 区间扫描+门槛前缀行收集，口径见 §1）；scan 出的唯一 AC-ID 数必须等于文档头部/范围段/§3 标题/覆盖表分母/完成准则/汇报模板的每一个数字；旧版段头数字必须重跑不复用
- [ ] **收官与保底闸内嵌**：先过 UAT 身份/真实旅程闸，DOC-only 只能 coverage-audit；再按 INTERIM→FINAL-WITH-GAPS→FINAL 校验；任一 PARTIAL 或未关闭 NEEDS_CLARIFICATION/REVISION_REQUIRED/PROHIBITED 必 INTERIM，合法 HOLD_DECISION、合法外部 GATE_BLOCKED 或 S/G 可 FINAL-WITH-GAPS，FINAL 需 S+G=0、O=P；格式失败不阻止保底报告
- [ ] **图标与当前判定闸**：任务书头部有六值 `执行就绪` 与图标计数，非 PLANNED 项有状态/图标/干预/责任人/证据/归因登记；任务书 AC 状态列无 `✅/❌/◐/⏸️/👀`（需求归宿四桶 ⏸️ 桶位豁免），报告无 `○`；报告头部有 `结论可用性`，当前判定有 `current_run_id` 与证据，复测有 `supersedes_run_id`，旧基线 Run 标记为 `SUPERSEDED` 且不参与当前报告
- [ ] **轮次契约与闭合状态写入任务书**：头部有「轮次 ID（=任务书 ID）」「轮次索引路径」与「轮次契约」行；汇报节内联轮次定义（每次生成任务书即一轮开始、命名不同即不同轮次）、五阶段表、七要素表、交付门禁 RG1 至 RG10、闭合状态派生表、六条边界规则与轮次索引；报告头字段含 `输入=`、`轮次门禁`、`轮次闭合状态`；完成准则含轮次门禁、收口回执与「未闭合不得标记完成」；执行者手册含输入冻结与收口回执
- [ ] **所选规范冻结快照（P1）**：
  - 拟人旅程、授权、收官、产物、用户报告、缺陷和所选模式条款完整内联，附静态出处+哈希；
  - SINGLE_WRITER 必带自主长任务内核，并按 §33 内联批次表、续跑驱动器（driver，含 `resume_prompt` 要件）、每回合七项收尾字段、持续推进义务与回合五种结束、PAUSED_AT_TURN 与预算护栏语义，按 §34 内联入口举证卡与证据同类规则，按 §35 内联执行循环与账本规格（探索计划卡、进度快照、失败日志、副作用账、义务账、Case 账、缺陷账、判定变更账），按 §36 内联非 PASS 论证闸（FAIL 三关即反证关、规范关、归因关，连同探测矩阵；非豁免 GATE_BLOCKED 四问即入口参数状态、换层、授权、观测通道；PARTIAL 补证；去向理由），不多带并行接管 schema；无动态当前版本指针或外部执行依赖

**G6 任意 Agent 可执行**
- [ ] 任意 Agent 可执行：文档内嵌执行者手册（角色代入/工具要求/执行规程/判定纪律/降级路径），不依赖执行侧拥有特定技能
- [ ] 执行工具平台无关：不要求 OpenCode、特定浏览器驱动、固定凭据变量名或某个专用执行技能；工具要求写成可替代能力，缺工具时提供安全降级路径
- [ ] 拟人纪律内嵌：真实 persona 从动机到最终结果连续走真实入口；人类 GUI/TUI/CLI 界面与 HUMAN_API 均归 [UI] 身份，但 GUI 主界面可达时必须真实 GUI 事件，MACHINE 只给真机器调用方；源码/DB/日志仅辅证；多账户隔离；清场仅限本轮精确对象
- [ ] 多角色账户覆盖：按场景列出账户别名—角色/权限—用途映射；涉及多角色时分别用对应权限账户执行正反向旅程，验证跨角色边界；不得要求整轮只用一个账户，也不得用高权限账户代替低权限角色；仅单角色系统可声明单账户并给依据

### P2 偏离标注（低于基线=如实写偏离原因；不标注且低于基线=返工）

**G7 深度与密度基准**
- [ ] D1（内容判定与对比）占比**按域类型分档达标**（内容型 ≥40%/防线型 D1≥15% 且 D3+D9≥50%/流程型 D1≥25% 且 D5≥20%，见 test-depth-dimensions.md）；低于基线时**如实标注偏离原因**，不粉饰数字
- [ ] **密度机跑（采用「向」列时）**：负向/(正+负) ≥30%（awk 命令与门槛前缀行收集口径见本文 §9；与计数闸同款按 ID 字段收集）

## 31. 轮次契约、交付门禁与闭合状态

**作用域**：所有任务书的轮次契约行与汇报节（块级任务书 §9.2、全域任务书 §11.2），以及执行侧的输入冻结、收口门禁与对外表述。口径全文见 SUA artifact-conventions §5.6 与 icon-governance §8.4。

逐项核验：

1. 轮次定义写入任务书：头部有「轮次 ID（=任务书 ID）」「轮次索引路径」与「轮次契约」行；任务 ID 全局唯一、不复用；汇报节写明每次生成任务书即一轮的开始、命名不同即不同轮次，内联五阶段表、七要素表、交付门禁 RG1 至 RG10、闭合状态派生表、六条边界规则与轮次索引。
2. 输入冻结写入任务书：执行者手册第 1 步写明输入在进入 RUNNING 时冻结并记入 execution-log 头部 `输入=…`，并在轮次索引填启动时间与报告根；异常 SOP 有「轮中被测构建、环境或数据变更」「执行中任务书内容需要变更」「执行中断」三行（偏离登记、不修改任务书、同轮续跑）。
3. 报告头字段写入任务书：`输入=`、`轮次门禁=通过 N/未过 M（未过项 ID）`、`轮次闭合状态` 与报告状态、结论可用性同列；派生表三行（INTERIM→UNCLOSED、FINAL-WITH-GAPS→GAPPED、FINAL→COMPLETE）与未签发→UNCLOSED 写明。
4. 未闭合不得标记完成写入任务书：UNCLOSED 时运行状态可 CLOSED，对外只写「已收口·未闭合」并列未闭合项、原因与关闭事件；活动 `PAUSED_AT_TURN` 不得 CLOSED、只写「已暂停·未闭合」，未补救 `EARLY_EXIT` 不得 CLOSED；收口回执末行 `轮次闭合状态=<值>`；完成准则含对应两条。
5. 边界规则写入任务书：一份任务书、一个轮次、一个报告根，中断续跑属同轮、轮内补测与跨轮补测之分（收口后的补测与复验由新任务书开新轮）、任务书换版即换轮、跨轮交接只经台账类活文档、复验任务书最小字段、轮次索引（每轮一行、只改本轮行、不可写时声明待登记）；补测/复验轮的影响面分析写入任务书（共享旅程步骤、共享数据、共享接口、共用权限与缓存），高风险、安全、资金、不可逆域的关联 AC 不得以「未受影响」排除。
6. 模型推演：
   - ①INTERIM+RETEST_REQUIRED 报告且运行状态 CLOSED → 闭合状态 UNCLOSED，回执写「已收口·未闭合」并列补测任务单；
   - ②FINAL-WITH-GAPS+CONCLUSION_USABLE → GAPPED，回执附缺口清单供验收方接受或退回；
   - ③RG8 未过（待办只写在本轮报告）而报告标记为 FINAL → 报告失效，降为 INTERIM；
   - ④已收口轮后到达 L2 答复 → 由承接的新任务书开新轮、新报告根，不重开旧轮；
   - ⑤执行中被测构建变更 → 复测部署修复造成的只登记新构建号，其余登记偏离，受影响 AC 实测后判定为 HOLD_DECISION，其余继续；
   - ⑥头部闭合状态手改为 GAPPED 而报告为 INTERIM → 与派生表不符，报告失效；
   - ⑦执行中断后恢复 → 同轮同报告根按最小断点续跑，不另建报告根、不重复授权；
   - ⑧同日对同一模块重新生成任务书 → 新命名即新轮次，旧轮次索引行不改；
   - ⑨执行中需要改判据 → 不修改任务书，登记 REVISION_REQUIRED，由生成侧重新生成新命名任务书。

**正反样例**：`positive-round-contract.md` 展示轮次 ID、输入冻结、门禁结果、三种闭合状态、轮次索引与收口回执的一致形态；`negative-round-contract.md` 28 行中 18 行负例必须逐行命中（无任务书开轮、静默换构建、两轮共用报告根、重开已收口轮、跨轮拼接、闭合状态与派生不符、手改闭合状态、未闭合称完成、带缺口隐瞒、门禁未过却 FINAL、门禁结果缺失、待办只在报告、未闭合项无清单、复用任务书 ID、收口后不开新任务书即复验、已启动轮次里修改任务书、轮次索引漏登记、改写他轮索引行），另 10 行合法对照必须放行（轮次自含、INTERIM 收口未闭合、新任务书开新轮、构建变更已登记、带缺口且附清单、门禁全过已闭合、新命名即新轮、中断同轮续跑、索引待登记已声明、跨轮未复现身份索引）。任一漏拦=自检失效。

**预算与合法终态**：门禁核查计入报告预留预算；真实成本上限耗尽时至少出保底报告并记为 UNCLOSED。合法终态只有三值：UNCLOSED（INTERIM，可 CLOSED，不得标记完成）、GAPPED（FINAL-WITH-GAPS）、COMPLETE（FINAL）；本闸不新增报告状态，格式问题不阻止保底报告。

**适用边界与失效条件**：适用于一切 UAT 轮次；当执行环境原生提供按轮封装的交付包、轮次登记与闭合状态登记时，本闸第 1 至 5 项与轮次索引进退役评审。

## 32. 任务书忠实执行与真实动态操作

**作用域**：所有 UAT 任务书的完成准则与执行者手册，以及执行记录、证据、场景完成表和报告；DOC-only 只复用独立义务对账，不套本节的 UAT 三态、RG 或轮次闭合。生成期代表抽样与执行期逐项履行必须分开；AC/Case 有状态不等于任务书全部强制内容已执行。

逐项核验：

1. 进入 RUNNING 前有全义务清单：AC/Case 的指定前置、操作与主次断言；场景基本流、适用备选/异常流、恢复与交接；G0/SBTM、独立 DOC AUDIT、环境与清场义务、指定产物和完成准则。每项以稳定义务 ID 记录「原文锚→计划动作→实际动作→实际结果（产品入口或审计/交付）→证据→状态/偏差」，不得只凭 AC/Case 行数声称任务书完成。DOC 仍不进产品 AC、场景或需求分子，其计划交付缺口只影响交付门禁。
2. 注入、构造、调用、点击、输入、触发、并发、切换、恢复等指定动态操作有真实动作和动作后可观察结果；源码阅读、grep、日志语句、静态分支、实现存在性、外围拦截响应或存量数据不得冒充。任务书本就要求静态核对的，可在合法 DOC/预声明辅证范围留静态证据，但不得升格为 persona 产品主证。
3. 等效替代必须证明同入口、同前置、同动作语义、同断言与同证据强度并登记；否则按未执行。测试套件全部通过时必须逐断言核对并归格，只有套件名或总 PASS 数不能覆盖指定动作或缺失分支。
4. 生成期可在候选 Cell、Case、组合和输入层按风险抽样，并在进入 RUNNING 前冻结计划与残余风险；计划冻结后不得再以抽样为由跳过任何计划 Case、AC、场景流、旅程步骤或路由，高风险、安全、资金、不可逆项按任务书必做。
5. OMITTED 逐项记录原操作、未做原因、补做尝试（未尝试则如实标执行偏离）与无法补做依据（条件和预算仍具备时写 N/A，不伪造外部阻碍），不得批量归因；外部不可达、未授权、观测受限、已接受延期、预算耗尽分别改归对应 GATE_BLOCKED 类。仍能执行却未尝试=执行偏离。
6. UI PASS 的该形态主证（GUI=截图/DOM，TUI/CLI=终端读屏/输出，人类 API=调用方可见响应+最终业务结果）在判定时落入本轮 evidence/ 并可反查；未归档一律 PARTIAL、不计 UI 主证覆盖，事后补证不升级原判定。
7. UAT 轮次中，任一强制义务未执行且未合法归因、无映射或被降格冒充已执行=INTERIM+RETEST_REQUIRED+UNCLOSED；其他独立义务继续。合法外部 GATE_BLOCKED 表示指定动作未完成、未形成有效产品判定，不得记为已执行；归因尝试、观察和有限努力另行如实保留，未关闭治理事件不得进 FINAL 系。DOC-only 不套上述后果，义务仅记已核/未核+去向，未核项进跨轮待办或显式 N/A+理由。
8. 模型推演：①指定注入 resolve/reject/throw，实际只贴 then/catch 源码 → 未执行，不得 EXECUTED/PASS；②指定两个大小附件，实际只读实现 → 未执行；③84 条 AC 中 34 条可做项未执行且批量 OMITTED、无逐项记录 → 执行偏离，不得收口为充分执行；④S1 只走列表/筛选/详情，未走新建→发布→下游取用 → 关键旅程未完成；⑤截图只在聊天里未落 evidence/ → UI PASS 降为 PARTIAL；⑥合法 DOC/辅证项指定静态源码核对 → 静态证据合法但不升格产品主证；⑦Pairwise 只减少组合输入，但全部旅程步骤与必需 Cell 已执行 → 合法。

**正反样例**：`positive-execution-book.md` 末尾「任务书忠实执行正例」展示合法静态核对、真实动态辅证与产品入口、生成期抽样并冻结、全义务对账与主证归格；`negative-execution-book.md` 末尾「任务书忠实执行负例」逐条拦截静态冒充动态、抽样跳旅程、批量 OMITTED、G0/DOC 漏做、主证未归档和外围响应冒充服务行为。任一漏拦或误伤合法静态核对=自检失效。

**预算与合法终态**：本闸不要求全 PASS，合法外部 GATE_BLOCKED 与 FAIL 仍可进入相应报告状态；指定动作未完成须如实写未完成，归因尝试与有限努力另行保留，全部强制义务有执行、合法归因或执行偏差登记。格式与归格问题不阻止 INTERIM 保底报告，但未对账不得 CLOSED，也不得把轮次标为已闭合或把任务书声称为全部完成。

## 33. 长链批次、续跑驱动与预算语义

**作用域**：所有长链 UAT 任务书（多场景/多 AC/预计跨多个回合）的 §0 或 §6，以及执行侧的 execution-log、断点、续跑与收口表述。口径全文见 SUA artifact-conventions §6.5。

逐项核验：

1. 批次表写入任务书：默认一个场景一个批次，每批有批次 ID、场景、范围（S/AC/Case）、进入条件、退出条件、判定点与产物；同一连续旅程不得拆批，跨场景交接单独成批或归目标场景。
2. 批次串行：每个批次退出前须同时满足：该批 AC/Case 已有终态或合法归因、判定已写入当前判定表、证据已归格、`cleanup_debt` 已更新、下一批的 `next_action` 已写；下一批随即开始，批次之间不重复授权、不重新规划。
3. driver 写入任务书并物化：写明 `type`（self_loop / external_trigger / orchestrator）、自包含 `resume_prompt`、`cadence`、`owner`、`fallback`；`resume_prompt` 含轮次 ID、报告根、execution-log 路径与「读断点后继续，不重新规划、不重复授权、不重跑已判定项」。`external_trigger` 须在 PREFLIGHT 实际创建并验证（记录触发器 ID、下次触发时间、验证证据），失败立即改 `self_loop`，不得等待。
4. 每回合收尾七项写入任务书并内联进模板与自检：`batch=`、`state=`、`next_action=`、`resume=`、`remaining_obligations=`、`evidence_landed=`、`cleanup_debt=`；不得以「请说继续」作收尾。
5. 持续推进义务：只要还有 READY 批次且剩余项不全是系统事件 WAITING，不得结束回合；回合只允许五种结束（清单与限制以 SUA artifact-conventions §6.5 为准，任务书内联于 §0.4）：
   - ①全部批次退出或合法归因；
   - ②仅剩系统事件 WAITING 且一次性收判已登记；
   - ③硬停止（L3 动作、安全 NO_GO、操作者显式停止、宿主真实成本上限；其中 L3 动作，或执行剩余项所需的通道不可用，只在全部剩余项都受影响时才可结束回合）；
   - ④宿主强制中断（上下文压缩、会话被切断、宿主执行通道断开），此时写 `PAUSED_AT_TURN`；
   - ⑤调度续跑（driver 已物化并验证，且下一回合触发已登记）。不属于这五种的结束记执行偏离 `EARLY_EXIT`，报告 INTERIM、轮次 UNCLOSED；补救指后续回合按断点续跑完成全部剩余可执行项或合法归因并登记，未补救前 RG2/RG3 不得通过且不得 CLOSED，补救完成后 RG2/RG3 可过并允许 CLOSED，但历史执行偏离不消除、报告仍 INTERIM、轮次仍 UNCLOSED。严禁以汇报阶段进度、询问是否继续、请示是否先修缺陷再续测、建议精简步骤或等待非 L2 确认等任何无故中断请示交还控制权。
   - 第 ⑤ 种另有限制：本回合已推进全部可推进项且有真实进展才可用；相同 READY 项无新观察不得连续两次按第 ⑤ 种结束；活动调度续跑不得 CLOSED 或 FINAL 系。进度汇报必须与继续执行同回合。
6. 宿主强制中断或无法继续推进且无可用 driver 时：写 `turn_boundary=PAUSED_AT_TURN`（单回合仍可按 `self_loop` 推进时不得借口未配外部触发器写入），对外只写「已暂停·未闭合」；活动 `PAUSED_AT_TURN` 不得 CLOSED、不得 FINAL 系，RG2 不得通过；只有续跑解除后才进入收口判定。
7. 预算语义：到达阈值只触发检查点并继续；只有 L3、安全 NO_GO、操作者显式停止、宿主真实成本上限才停止；`BUDGET_EXHAUSTED` 只用于宿主真实成本上限并附真实消耗与剩余项，计划预算、时长或回合数不得作为 GATE_BLOCKED 或收口理由。
8. 子代理 handoff：字段固定为 batch_id、scope、frozen_criteria_ref、auth_snapshot、obligation_subset、evidence_dir、judgment_table、exit_condition、next_batch；子代理只回结论、判定表与证据路径，主执行者保留总台账并核证据可反查。
9. 模型推演：
   - ①任务书写 20 小时预算，执行 13 分钟即以其为收口理由且未耗尽 → 预算误用，收口无效；
   - ②只有 RUNNING/断点、没有 driver → 回合结束即停，属长链缺陷；
   - ③84 AC 的任务书整份只设一个批次、上下文压缩后义务丢失 → 批次切分缺失；
   - ④场景批次间等待操作者确认 → 违反批次串行；
   - ⑤无 driver 时把 PAUSED_AT_TURN 写成完成或 CLOSED → 违规；
   - ⑥按场景拆子代理但 handoff 复制历史报告正文 → 违规；
   - ⑦仍有 READY 批次，执行者以「先汇报进度」结束回合 → EARLY_EXIT，报告 INTERIM；
   - ⑧声明 external_trigger 但未创建触发器就停下等待 → 物化缺失，改 self_loop 继续；
   - ⑨触发器已物化并验证、下一回合触发已登记、七项字段齐，按 resume 结束回合 → 合法调度续跑，不是 EARLY_EXIT。
10. 防偏航：持续推进不得驱动降级入口（GUI 改为 CLI/API）、减少主次断言、跳过异常与恢复、拆碎证据或测试套件全部通过冒充旅程完成；冲突时保判定质量并记合法归因。单场景短任务的批次表与 driver 可写一行 N/A（self_loop）。

**正反样例**：`positive-execution-book.md` 的批次表与 driver 段落展示合法形态；`negative-execution-book.md` 的「长链中断负例」拦截预算当停止令、无 driver、整份任务书单批与 PAUSED_AT_TURN 冒充完成。

**预算与合法终态**：本闸不新增报告状态；PAUSED_AT_TURN 不是终态，活动时只能 INTERIM 且不得 CLOSED。批次、driver、持续推进与预算护栏缺口属交付门禁缺口，不得通过 FINAL 系；本节为交付前必检项，与 §30 的 P1 checklist 一并执行。

## 34. 入口举证、入口锁定与证据同类

**作用域**：所有任务书的验收点表（§3 与入口举证卡节）、执行者手册、执行记录与报告主证表。口径全文见 SUA SKILL「入口互斥定义」「GUI 拟人硬闸」「证据同类闸」。本节为交付前必检项，与 §30、§33 一并执行。

逐项核验：

1. 入口举证卡写入任务书（零豁免）：**§3.E 入口举证卡行数必须严格等于 §3 产品 AC 唯一数**——N 条产品 AC 必须 N 行独立举证、逐行唯一 AC-ID，严禁写「其余同构」「同上」「见示例」「以下类推」「批量省略」等任何省略写法（出现即 P1 返工）；每行含 persona 日常入口形态、UI 可驱动性证据（分形态：GUI=路由/控件/可见结果/输入通道，TUI/CLI=终端读屏与命令回显，人类 API=调用方请求响应可见性，纯只读 GUI 写只读无写控件，MACHINE 写 N/A 并填理由列）、MACHINE 理由与「无 UI 或 UI 非该角色日常入口」举证、混合入口拆法、禁项核对。
2. MACHINE 理由合法性：不得写「没有页面」「接口方便」「自动化省事」「GUI 无法驱动」；必须是产品明确交付的机器调用方 + 自有凭据 + 公开契约。
3. 混合入口拆分：配置/操作在 UI、判定在接口的**拆成两个 AC**（每 AC 只有一个互斥入口首令牌，不允许一个 AC 内两段不同入口）；配置 AC 标记为 `[UI]`，不得用接口代做；判定 AC 按调用方身份定级，人类调用方标记为 `[UI]`（人类 API 形态），机器调用方才标记为 `[MACHINE]`；不得先接口造配置再把整条记为 MACHINE。
4. 入口即判据：入口标识与入口形态随任务书冻结；执行期更改=新任务书开新轮；入口标错只登记 REVISION_REQUIRED 并冻结该 AC，不得改标继续；入口不可驱动按六类归因（UNREACHABLE 须有限证明、UNAUTHORIZED、OBSERVABILITY_BLOCKED、获接受 DEFERRED、真实成本上限 BUDGET_EXHAUSTED），本可执行却未做=OMITTED/执行偏离；不换通道完成同一 AC；造数返回码不作通过依据；接口代做后补页面回显不算 UI 通过。
5. 输入保真度：交互保真类断言（焦点、逐键、键盘、悬停、拖拽、对话框）必须真实输入事件；**公开 UI 驱动语义**须同时满足——作用于同一渲染控件、属驱动器对该控件公开的 UI 语义操作（如文件控件 set_input_files）、未直接调用组件内部方法/事件处理器/前端业务函数、继承等效替代五项证明（同入口、同前置、同动作语义、同断言、同证据强度）；直接调用组件内部方法不算 UI 操作，记执行偏离；`evaluate` 派发 DOM 合成事件不得作交互保真主证，其余用途登记降级。
6. 证据同类：GUI 形态主证只能是页面截图/DOM 与页面文案，接口响应只进辅证；TUI/CLI 用终端读屏，人类 API 用调用方可见响应；MACHINE 只认调用方契约证据；证据类型与入口形态不匹配一律 PARTIAL 并登记，不得判通过。
7. 机检一致性与可见窗口载体优先：逐 AC 核对入口标识、入口形态、证据类型、动作来源与载体形态；`entry_form`、`evidence_kind`、`input_fidelity`、`action_origin`、`equivalence_ref` 随当前判定登记，`carrier_mode`（`VISIBLE_WINDOW|HEADLESS`）随 execution-log 登记；人类 GUI/TUI 优先采用可见窗口载体执行，有图形显示环境下静默改用无头模式记执行偏离（仅无显示环境、物理不支持或操作者显式指定方可降级无头并登记原因与能力差异，桌面端无无头降级）；GUI 配接口主证、MACHINE 配页面截图、合成事件充当交互保真主证、接口代做后补页面回显或批脚本退出码代判均判不合格。
8. 模型推演：
   - ①UI 导入 AC 用 curl 调 import 接口 → 接口代 UI，改为 GATE_BLOCKED；
   - ②UI 排序 AC 用 list 接口看字段 → 同上；
   - ③配置在明细树填值、判定在 query 接口 → 混合入口未拆成两个 AC；
   - ④GUI 无法驱动就改标 MACHINE 或入口标错直接改标 → 执行期改判据，违规；
   - ⑤用驱动器对该文件控件公开语义操作 set_input_files、满足五项等效证明且页面行可见 → 可登记等价真实操作；
   - ⑥直接调用组件内部 upload 方法后截图 → 不算 UI 操作，记偏离；
   - ⑦evaluate 派发 DOM 事件后判焦点/逐键断言通过 → 输入保真不足，降为 PARTIAL；
   - ⑧接口导入后补页面回显截图 → 动作来源不符，不得判通过；
   - ⑨人类运维用 curl 做验收 → 形态 HUMAN_API、身份 [UI]，不得标记为 MACHINE，也不得称作界面操作；
   - ⑩把 API 当作 UI 形态 → 形态错误，UI 仅含 GUI/TUI/CLI。

**正反样例**：`positive-execution-book.md` 的入口举证与证据同类行展示合法形态；`negative-execution-book.md` 的「入口纪律负例」逐条拦截接口代 UI、混合入口不拆、执行期换入口、合成事件冒充真实输入。

**预算与合法终态**：本闸不新增报告状态；入口不可驱动是合法 GATE_BLOCKED，不得以接口替代把它变成通过。

## 35. 执行循环、三本账与判定原子性

**作用域**：所有 UAT 任务书的执行者手册与账本规格、执行记录、报告与覆盖表的数字来源。口径全文见 SUA `references/execution-ledgers.md`。本节为交付前必检项，与 §30、§33、§34 一并执行。

逐项核验：

1. 执行循环写入任务书：想→核→做→记→对；探索型未知点先写探索计划卡（至少三条路径）再动手；未知点不等操作者，写卡、选路径、留痕、继续。
2. 计划卡与归因：仅执行期探索型阻塞（UNREACHABLE、OBSERVABILITY_BLOCKED、入口存在性与可达性）要求三条路径记录（路径 3 可为排除依据），与既有 UNREACHABLE 有限证明同义（路径 1 两次无进展+换层、路径 2 换路径尝试、路径 3 再尝试或排除依据）；DEFERRED、OMITTED、BUDGET_EXHAUSTED、明示禁止、通道三选一、任务书期与挂链 GATE_BLOCKED、缺 RR 或复测不成立的 GATE_BLOCKED 豁免，不得被错拦或补造记录。
3. 状态纪律：动作前状态核查四维（对象、账号与权限、数据前置、页面与模态），不符才界面复位，不逐动作回已知路由；进度快照在每 20 动作、页面跳转、失败后、压缩恢复后落盘；非 GUI 形态核凭据、对象标识与前置数据。
4. 不可逆动作：先按 §2.1 与三层授权表逐项定层（共享删除与真实客户通知属 L3 恒不执行；沙箱测试消息与声明内可回滚的远端配置属 L1；超阈值补数、声明范围之外的账号或配置属 L2），再写可恢复性证明并验证恢复路径；证明只决定执行顺序与清场；副作用账即 cleanup-list 实时段，状态用 PENDING/CLEARED/RESIDUAL，无造数写「无造数」。
5. 失败记账：观察到不符先记异常候选，先归类（DATA/STATE/ENTRY/PARAM/CRITERIA/DEPTH/ENV/AUTH/PRODUCT）再重试，同类失败不重复同一路径；计划卡只指向候选 ID，不双写。
6. 三本账：义务账每个 OB-ID 一行、Case 账为 Case 状态表每计划 Case 一行（GATE_BLOCKED 为归因行，未启用 profile 写不适用+理由）、缺陷账为每条判过 FAIL 的 AC/Case（含已被复测替代者）一份 RR；逐对象对账——行数等于计划对象数，或 N=0/不适用有一行说明；缺失或未逐对象对账不得 CLOSED；本闸不改变硬停止与保底路径，紧凑行或聊天版内联行即满足。
7. 判定原子性：无账本行的判定=未判定，不进报告计数，分组摘要不算对账；缺 RR 的 FAIL 降为 PARTIAL 并登记「RR 待补」异常候选；账本载体为 execution-log、defects.md、coverage-table 与当前判定表，任务书本体不改。
8. 判定变更与单一来源：改判追加变更行、锚到冻结判据、原因用 NEW_EVIDENCE/CORRECTION/RULING；报告头、覆盖表、台账数字同源，多处手改=报告失效。
9. 自检触发器：批次退出、失败后、每 20 动作、收口前执行固定六问，作用域批次中为本批次、退出与收口为整份任务书，不依赖外部追问；补不了记执行偏离，报告 INTERIM。
10. 模型推演：
    - ①义务账 0 行只有分组摘要 → 对账不成立，不得 CLOSED；
    - ②计划 Case 无状态行却报执行数 → 数字无账可查，报告失效；
    - ③多数 FAIL 没有 RR → 降为 PARTIAL 并登记 RR 待补；
    - ④单页 401 判全局阻断 → 违反三路径与最小作用域；
    - ⑤撞一次就判定为 GATE_BLOCKED → 计划卡路径不足；
    - ⑥切账号前只备份令牌未验证恢复 → 不可逆动作无恢复证明；
    - ⑦GATE_BLOCKED 改为 PASS 只因「这次能跑通」 → 变更行缺冻结判据锚；
    - ⑧全 PASS 轮缺陷账 0 行 → 写一行 N=0 即视为已对账，不拦 FINAL；
    - ⑨DEFERRED 项被要求补三条路径 → 错拦，豁免类按各自证明。

**正反样例**：`positive-execution-book.md` 的账本规格行展示合法形态；`negative-execution-book.md` 的「账本与判定负例」拦截摘要代账、无账判定、缺 RR、静默改判。

**预算与合法终态**：本闸不新增报告状态；三本账是记账完整性闸，与执行完整性分开。

## 36. 纠正回路与非 PASS 论证闸

**作用域**：所有 UAT 任务书的判据与入口锚、执行者手册的非 PASS 论证规程、缺陷账与报告指标。口径全文见 SUA `references/execution-ledgers.md` §5 与 `references/defect-classification.md`「异常候选与非 PASS 论证闸」。本节为交付前必检项，与 §30、§33 至 §35 一并执行。

逐项核验：

1. 非 PASS 是论证后的结论：任务书写明观察到不符先登记异常候选（现象加数据、状态、入口、参数、判据五维快照），不得直接判定为 FAIL；先想后判：遇到问题先归类并列出至少两个可能原因，逐个排除后再定去向，不得一次观察就定终态。任何去向写去向理由（为什么是这个终态、还剩什么没试）。
2. 反证关写入任务书：判定为 FAIL 前在任务书指定前置与冻结入口形态之内做附加探测，至少换一维重试（数据样本、对象状态或参数；换入口仅限纠正到任务书冻结的入口）；换维后不复现不等于通过，转为 PASS 必须有非产品归因与证据并锚到冻结判据；无法归因者按疑似间歇处理，重复执行至可计算复现率——再次复现且齐备三关、五维探测矩阵与有效 RR 者判定为 FAIL 并标注疑似间歇，后续未再复现或探测/取证不齐者判定为 PARTIAL 并标注疑似间歇，对应 AC 均不得判定为 PASS；对负向、边界与安全 AC，失败样本本身就是判据对象。
3. 规范关写入任务书：任务书判据、设计文档（任务书头部声明的快照）、接口或页面规范三方对齐；不一致先登记冲突行并把待定性缺陷入库，相关 AC 实测后判定为 HOLD_DECISION，任务书判据本身写错才记为 REVISION_REQUIRED，不判产品失败。
4. 归因关写入任务书：默认归因不是产品，先检查现象是否由 DATA、STATE、ENTRY、PARAM、CRITERIA、DEPTH、ENV、AUTH 之一引起并逐一排除——对 FAIL，排除八类后才归 PRODUCT；对非豁免 GATE_BLOCKED，过三关用于排除执行侧自身失误并确认外部阻塞真实成立（授权类候选的反证形态为尝试默认替代路径），再答全四问后落入对应阻塞归因。
5. 非 PASS 统一论证：
   - 按终态分别论证——FAIL 过三关加探测矩阵；
   - 非豁免 GATE_BLOCKED 过三关（排除执行侧失误、确认外部阻塞成立）加四问；
   - PARTIAL 须有补证尝试或合法 N/A 理由；
   - HOLD_DECISION 过规范关。
   - GATE_BLOCKED 四问：入口、参数、状态用对了吗；在界面与契约之间换过层吗；授权真的没有吗（任务书默认与 L1 清单）；观测通道都试过吗。
   - 不适用项写 N/A 加理由视为答全；
   - 答不全不得据此收口，先退回候选继续；
   - 到批次退出或收口仍未完成时，该 AC 仍记为 GATE_BLOCKED 并附归因、另登记执行偏离；
   - 探索型 GATE_BLOCKED 另需计划卡三条路径；
   - 授权类候选的反证形态=默认替代路径尝试。
   - GATE_BLOCKED 豁免类归因（DEFERRED、OMITTED、BUDGET_EXHAUSTED、明示禁止、通道三选一、任务书期与挂链 GATE_BLOCKED、缺 RR 或复测不成立的 GATE_BLOCKED）按各自证明，不适用三关与四问。
   - 以 PARTIAL 收尾前必须补证：至少一次补证或换层复测并记录；
   - N/A 理由仅限前置状态不可重建（含 RR 待补且原状态不可复现）、替身结果、观测通道不可用，判定时没有留证不属于 N/A 理由，须重跑补证；
   - 执行中初判 PARTIAL 时允许暂未补证，但不迟于本批次退出前必须完成补证或登记上述合法 N/A 理由；
   - 逾期未补即构成「能补而未补」的执行偏离，不得用 PARTIAL 收尾；
   - 探测矩阵某一维受阻同样只判定为 PARTIAL，并记下受阻维度的归因。
6. 探测矩阵写入任务书：判定为 FAIL 前逐维留记录——数据≥2 组（正例加边界）、状态≥2 种、入口 1 次 DTO 或路由核对、参数按 DTO 字段逐项（GUI/TUI/CLI 按表单字段或命令参数逐项）、判据 1 次三方对齐；不适用写 N/A 加类别与理由，未能探测不算 N/A，该 AC 只判定为 PARTIAL 并记下受阻维度的归因；缺记录不得判定为 FAIL。
7. 生成侧前置：DTO 只管调用形状，业务规则与必填以需求源为准，DTO 与需求源不一致记实现差异；AC 操作列写明端点与关键字段锚；判据三方对齐，对齐锚记入判据表，不一致进冲突登记；关键档与高风险 AC 计划至少 2 组数据与 2 种对象状态，单状态或无状态对象写 N/A 加理由、不得凑数。
8. 缺陷账要件：RR 含反证段（带证据文件）与五维核对；缺则 RR 无效，已入台账的条目标 INVALID 并移入候选节、该 FAIL 降为 PARTIAL 并补做；与「RR 待补」区分。
9. 报告指标：反证覆盖率（带反证段与证据的 FAIL ÷ 全部 FAIL，FAIL 为 0 时 N/A）为合规检查必须 100%；候选去向分布由候选表直接计数，用于观察纠正回路是否在运转。
10. 模型推演：
    - ①一组明细数据解析失败，7 个类型全报错即判 7 条产品缺陷 → 数据维样本不足，换样本后全部解析成功，属误判；
    - ②把 AC 指定的按单号查询当成导出测 → 入口维未核对 DTO；
    - ③用已发布政策试明细编辑，提示「已发布不支持」判成「没有录入表单」 → 状态维未前置确认，换样本不换结论；
    - ④AC 文字写「缺编号应返回成功」，实测成「缺列清空」 → 判据维读错；
    - ⑤只数到 2 个弹窗就判「模板建不了」，第 3 个弹窗才是入口 → 深度不足；
    - ⑥接口规范未标必填而 AC 写死必填 → 判据冲突先登记 HOLD_DECISION，不判产品失败；
    - ⑦换状态后不复现且有证据表明原样本状态违反 AC 前置 → 归因 STATE 转为 PASS；无法归因 → 按疑似间歇重复后判定为 FAIL 或 PARTIAL，其 AC 不得判定为 PASS；
    - ⑧换样本后不再失败就直接判通过 → 间歇缺陷被洗成通过，违规；
    - ⑨照任务书模板抄写 RR 却没有反证与五维核对行 → RR 无效，降为 PARTIAL 补做。

**正反样例**：`positive-execution-book.md` 的纠正回路行展示合法形态；`negative-execution-book.md` 的「纠正回路负例」逐条拦截一次观察即判定为 FAIL、失败默认归产品、未核对 DTO、判据冲突不登记，以及一次观察即记为 GATE_BLOCKED、无补证尝试即记为 PARTIAL、去向无理由。

**预算与合法终态**：本闸不新增报告状态；未经三关的 FAIL 无效并降为 PARTIAL，补做后经判定变更账恢复。

## 37. 生成深度与条款台账闭合闸（反形式合规）

**作用域**：所有生成模式任务书（块级与全域轮）的活源深读、原子条款台账、颗粒度四维报数、入口举证卡零豁免、双向抽样反查与未核实假设清单，以及执行侧开局核实与报告范围限定声明。口径全文见 `references/source-reconciliation.md` §1、`references/coverage-metrics.md` §2 与 `references/provenance-gate.md` C/D/E 节。本节为交付前必检项，与 §30、§33 至 §36 一并执行。

逐项核验：

1. **正文深读，禁止文件层浅侦察**：列出文档文件名/大小/修改时间、Controller 数量或 Mapping 列表不算完成侦察；必须实际打开文档与源码正文，抽齐六类原子规格单元——①查询筛选与列表规则 ②实体字段规格（必填/长度/格式/枚举/默认值/只读/联动）③层次、状态与操作规则（前置拦截/级联与物理逻辑删除/树层级）④契约公共参数与请求头（鉴权/签名/时间戳/防重放/版本/幂等）⑤响应与输出结构（外层/主对象/嵌套明细/导出列结构）⑥业务枚举与状态值域全集。
2. **先原子条款台账（`REQ-ID`），后分域与 AC**：先产出独立于 AC 的明文 `REQ-ID` 台账（含规格单元类型、原文摘要、优先级、精确出处：章节/表号/页码或源码行号），并落入任务书正文对账节或附录；再由台账向下推导域划分、场景与 AC。无明文条款台账不得宣称「纯未覆盖=0」。
3. **反自证分母**：严禁以 AC 集合 1:1 改写充当需求分母（恒真「纯未覆盖=0」），严禁把多项字段/筛选项/公共头/枚举整段压缩成 1 条粗颗粒条款掩盖缺口。单条 AC 允许聚合多个紧密同表单字段断言，但每个被聚合的 `REQ-ID` 须逐条映射到具体 AC 及对应断言，且执行期须逐子项验证留证。
4. **颗粒度覆盖四维透明报数**：头部摘要与交付回执除四桶与负向占比外，必须同时报出四维分子与独立分母（不适用标 N/A+理由）：①条款覆盖 ②字段与筛选覆盖 ③枚举与状态值域覆盖 ④契约参数与响应结构覆盖；禁止只报单一百分比掩盖绝对缺口，也不设产品质量及格线。
5. **十一维事前加钻**：D1 至 D11 必须对已抽取的六类规格单元逐维事前加钻产出增量断言，禁止先写完一批 AC 再事后分摊贴标签宣称「十一维全覆盖」。
6. **入口举证卡零豁免**：§3.E 行数严格等于 §3 产品 AC 唯一数，逐行唯一 AC-ID，禁止「其余同构」「同上」「见示例」「以下类推」「批量省略」等写法。
7. **双向随机抽样反查（留痕交付）**：正向从 `REQ-ID` 台账按域随机抽 ≥10 条（总数 <10 全抽），逐条验证能否落到具体 AC-ID 的具体步骤与约束断言（或合法 ⏭️/⏸️ 桶位与证据）；反向从 §3 主表随机抽 ≥10 条 AC（总数 <10 全抽），逐条验证能否指到具体 `REQ-ID` 章节/表号/行号与真实控件/端点；任一落空、悬空或仅剩笼统表述即返工。
8. **未核实假设清单与防结构隐性污染**：生成期基于源码/文档推断但尚未登录目标环境实测确认的前提，逐条入「本轮未核实假设清单」（假设｜来源｜执行期核验入口或 AC）；完成 `REQ-ID` 台账抽取前不得先用缺陷台账、上下文或记忆中的旧域骨架、旧编号段与点数上限框定本轮范围。
9. **执行侧联动闭环**：执行侧开局将「未核实假设清单」纳入首步点验；聚合多字段/多枚举的 AC 须逐子项留证（未逐子项验证最高 PARTIAL）；执行期发现任务书存在显著生成深度缺口时登记 `⚠️`（REVISION_REQUIRED）或探索转化债务与递单，报告明确声明「本轮结论仅在已测条款/字段/枚举范围内成立，未覆盖项不代表无缺陷」。

**正反样例**：`positive-depth-derivation.md` 展示独立 `REQ-ID` 原子条款台账（六类规格单元）、颗粒度四维独立分母、入口举证卡 N 行零省略、双向抽样反查明细与未核实假设清单；`negative-depth-derivation.md` 12 行中 10 项负例必须逐行命中（模板先行反填依据、文件层浅侦察、AC 1:1 自证分母、粗颗粒打包吞并字段、入口卡写其余同构、11 维事后贴标签、端点映射掩盖公共头与响应缺失、单报比例掩盖绝对缺口、隐性沿用旧域骨架、缺双向抽样且无台账标纯未覆盖=0），另 2 项合法对照必须放行（单 AC 合法聚合紧密同表单字段且 `REQ-ID` 逐条映射与逐子项断言、极窄复验轮总数 <10 全量双向回溯）。任一漏拦或误伤=自检失效。

**预算耗尽行为、合法终态与报告映射**：生成期触犯第 1 至 8 项任一硬缺口属 P1 返工，不得签发 READY 系任务书；执行期若因任务书深度缺口登记未关闭 `⚠️`（REVISION_REQUIRED），报告按既有三态落 `INTERIM`（结论可用性 `RETEST_REQUIRED`，轮次 `UNCLOSED`）；若仅存在已登记的合法残余风险或探索转化债务（不回改已冻结任务书），不阻塞 `CLOSED` 与保底报告，报告须附「结论仅在已测范围内成立」限定声明；宿主真实成本上限耗尽仍按 `BUDGET_EXHAUSTED`→`INTERIM` 保底处理，不新增报告状态。

**适用边界与失效条件**：适用于所有产品 UAT 任务书生成与复核；DOC-only 审计任务只适用文档条目独立清单，不强求字段/枚举/响应结构四维；总条款 <10 的极窄复验轮以全量双向回溯替代抽样。当项目具备机读结构化需求/契约真源且由自动化校验器直接完成条款/字段/枚举/参数到 AC 的 100% 机算闭合时，第 7 项人工双向抽样条款进入退役评审。

## 主文本下沉细则：工作流细则、交付回执与收官闸

### 工作流 12 步细则

1. **需求深读与原子条款台账（先于一切分域与 AC）**：打开 PRD、系统设计、接口规范与现行界面/端点源码正文（禁止停在文件名清单或 Mapping 数量层），按六类规格单元（筛选与列表规则、实体字段规格、层次状态与操作规则、契约公共头与请求参数、响应与输出结构、枚举与状态值域全集）逐条抽取独立于 AC 的 `REQ-ID` 原子条款台账（附章节/表号/页码或源码行号）并整理「本轮未核实假设清单」；有歧义先自己查证，仍无法确定且影响判据真值时按澄清问题协议回问，不猜。未完成 `REQ-ID` 台账抽取前，禁止先画域/AC 格子、禁止先按旧域骨架或缺陷台账定点数上限。
2. **场景建模（紧随台账，先于 AC 推导）**：基于 `REQ-ID` 原子条款台账产出 S-ID 八要素、场景-AC 矩阵和 handoff 矩阵；全部验收点挂靠至少一个场景。基本流必有；标准档以备选/异常各 2 条为设计目标，关键档覆盖全部强制异常，确无意义分支写 N/A+可核理由，禁止重复凑数。**异常流来源=异常基线库强制项+建议匹配项+表 B 特异项；异常状态与恢复成对。** 全域按真实业务目标拆分域内与跨块旅程，禁止用域级场景吞并该域全部 AC；纯技术检查另列 TECH-OBS，DOC 对账独立。
3. **覆盖依据表先行（scope-first）**：每域一行「域→需求出处→条目类型（PRODUCT/AUDIT/MIXED）→风险档→计划点数→来源类别→动作数与实际耗时预算」；AUDIT 不进产品四桶，MIXED 拆产品 AC 与 AUDIT 链接；有 PRD 时覆盖认 PRD 出处，无 PRD 时认现行侦察+用户口述+可点名惯例，历史契约永不作基底。scope 与预算锁定后才写点，任何「已有块级任务书所以少写」的理由均无效。**路由→验收点全覆盖（全域轮强制）**：每条路由/入口有 AC 或显式 SKIP_EVIDENCED/N/A+理由；风险抽样只裁行为组合，不得让路由和页面静默缺席。
4. **深度设计（风险有界）**：走十一维检查表，D1 功能正确性永远先行；各维有点或 N/A+理由。D1 分档与负向 30% 是核对分档 P2 的质量基线，低于时写偏离原因，不得同时称「硬性不得交付」。D2 先产候选再按关键/标准/探索档选择本轮计划；共享字段跨 AC 去重，业务条件达到 4 个时以成对组合（Pairwise）与高风险组合替代指数级全量。关键档与高风险 AC 计划至少 2 组数据（正例加边界）与 2 种对象状态，单状态或无状态对象写 N/A 加理由，不得凑数；一个样本失败只能说明这个样本；标准档的换维探测（换数据样本、对象状态或参数重试）在执行期按 ❌（FAIL）前三关进行，不要求生成期计划。安全/越权/资金/不可逆项不得抽样降格。负向 AC 必须挂靠一条正向基线 AC；没有基线的负向项按 SKIP_EVIDENCED 并附通道结论处理，不计入负向分母。任一 AC 有联合条件、判定表/状态转换、高风险组合、场景重分组或跨场景/复验归格时按 `coverage-metrics.md §3.3` 启用并冻结维度、约束、Cell 与 Case，禁止拆分 AC 规避；只有全部 AC 都无触发时才可整份任务书标 N/A，且须逐项证明，其余独立 AC 按隐式单格处理。必需格全有主 Case，Pairwise 标非穷尽，关键档与高风险的边界格和拒绝格强制执行，普通项按风险抽样；Case 数由选择结果派生，不得先定目标；D1 至 D11 与业务矩阵正交。覆盖表生成时回填真实 AC-ID，留白=返工；交付附风险档、计划/候选分母、预算和残余风险。
5. **验收点推导**：列表成表，每点一行，列依次为 AC-ID、操作（首令牌是入口标识 `[UI]` 或 `[MACHINE]`，其后是可直接执行的命令或路径）、预期（可机判）、回显验证、数据源验证（可选辅证）、门槛标注（模板见 assets/task-instruction.md §3 列结构；加一列「向（正/负）」后共七列——全域轮强制采用，负向占比由人工点数改为可机算；机跑命令见本文 §9；窄域小任务可省「向」列维持六列，省略时回执中的负向占比按人工点数计算并注明）。**产品 AC 操作列首令牌只能是 `[UI]` 或 `[MACHINE]`**，逐行互斥且无缺省；DOC 对账移独立 AUDIT 表。操作列落笔前先做 **入口实况侦察**：UI 点逐个确认引用的页面/按钮/控件存在、路由可达、文案口径（如大小限制、权限提示）与预期一致；GUI 有状态写点按适用性写 confirm/alert/prompt 与保存后回显；TUI/CLI 写终端输入/输出，人类 API 写调用方请求/响应和最终业务结果；纯只读点不强制对话框或保存回显。机器入口点确认端点/命令存在、鉴权、错误码集合；有状态变更时确认幂等要求——端点返回 200 只证明后端可达，不证明用户能够用到该功能，也不证明契约正确。**每点附入口举证卡**（persona 日常入口形态、UI 可驱动性证据、MACHINE 理由与举证、混合入口拆法），缺卡即返工。
6. **判据量化**：预期里的每个模糊词（「明确/正常/合理」）必须进判据表换成量化阈值，或显式标注「人工判定」；AI/LLM 类问题必须配 golden set 条目（结构见 `references/ac-id-rules.md`）。
7. **AC-ID 分配**：已有验收域续号；全新功能开新域 `AC-<域>-###`；规则见 `references/ac-id-rules.md`。
8. **门槛标注**：验收点依赖未修缺陷时，标记为 GATE_BLOCKED 并逐条链接台账条目（缺陷台账为单一事实源，状态不内嵌），复验锚 AC 的操作列只引用 RR-ID、不复制历史步骤；探索性无实现时标记为 SKIP_EVIDENCED；需求源口径冲突进冲突登记表（需求归宿四桶记 ⏸️ 桶位），任务书 AC 状态保持 PLANNED、不预写 HOLD_DECISION（定义为已执行有观察、标准冲突待裁定，实测后作出判定，与 SUA「缺陷、终态与有限归因」及 coverage-metrics 一致）。台账登记时 **P2 及以上缺陷必须附 test basis 条款引用**，缺失引用降 P3——引用是定级输入，不是事后补注。**台账→验收点全映射闭环（强制）**：生成收尾时把台账全部在管条目逐条对到 ≥1 个验收点（GATE_BLOCKED 挂链 / 复验锚 / 显式 N/A+无 UI 面理由），映射表随交付——台账是实测得到的失效模式清单，漏挂一条就少一次成本最低的深度来源。**跨轮待办→验收点全承接闭环（强制）**：生成收尾时把跨轮待办全部条目逐条落到映射表并在头部写承接摘要。测试缺口类（补测任务单/未触项/待裁定/治理事件）承接方式只有四种（新 AC / GATE_BLOCKED 挂链 / 显式 N/A+理由 / 范围外·保持 OPEN），N/A 理由只接受需求已撤销或变更（附条款）、已被本任务书其他验收点覆盖（附 AC-ID）、裁定人书面关闭（附裁定人与日期）三类，「不在本任务书范围」必须走「范围外·保持 OPEN」且不得关闭条目，全域轮对这一类没有「范围外」出口；外部关闭类（未签风险接受/下轮建议递单/残留数据/补落盘）承接方式只有两种（携带·保持 OPEN / 新 AC），不记 N/A、不用范围外，任何轮都合法。漏承接一条=上一轮漏测的项本轮继续漏测。
9. **环境前置与所选执行模式成段**：可达性、健康、账号与依赖逐项映射到受影响的旅程，只有全部剩余项受影响或安全/证据整体失真才 GLOBAL_NO_GO。所有任务书内嵌用户模型卡、连续旅程、用户判据、授权、预算和报告规范；SINGLE_WRITER 默认加入共享状态机、逻辑四态、长窗收判、最小断点、批次表（默认一场景一批次，含进入/退出条件、范围与判定点）和续跑 driver（type/resume_prompt/cadence/owner/fallback）；PARALLEL_UNATTENDED 仅实际并行/接管时加写者租约、CAS、fencing、分片归并与恢复契约。环境前置写预期最高报告状态及重估规则。
10. **完成准则 checklist**：进入 RUNNING 前把任务书全部强制内容冻结为义务清单，不只 AC/Case——指定前置/操作/主次断言、场景基本流与适用备选/异常流+恢复/交接、G0/SBTM、独立 DOC AUDIT、环境清场、指定产物与完成准则均逐项有稳定义务 ID 和「原文锚→计划动作→实际动作→实际结果（产品入口或审计/交付）→证据→状态/偏差」映射。
    - DOC 仍不进产品 AC、场景或需求分子，其计划交付缺口只影响交付门禁；DOC-only 只做独立义务对账并写已核/未核+去向，不套 UAT 三态、RG 或轮次闭合状态。
    - 指定动态操作必须实际发生；源码阅读、grep、静态分支、外围响应或存量数据不得冒充注入、构造、调用、点击、触发、并发与恢复。生成期可在候选 Cell、Case、组合和输入层按风险抽样，并在进入 RUNNING 前冻结计划与残余风险；计划冻结后不得再以抽样为由跳过任何计划 Case、AC、场景流、旅程步骤或路由。
    - OMITTED 逐项记录原操作、未做原因、补做尝试（未尝试则如实标执行偏离）与无法补做的依据（条件与预算仍具备时，该依据写 N/A，不得伪造外部阻碍），外部原因改归对应 GATE_BLOCKED 类。UI PASS 主证判定时必须归档到 evidence/。
    - 本轮运行状态达到 CLOSED 的条件是：上述义务已全量对账，每个 AC 有合法终态或有归因的 GATE_BLOCKED；启用 coverage profile 时每个计划 Case 也须终态/归因闭合，判定登记、缺口记录和保底报告签发完成。UAT 轮次中，任何强制义务未执行且未合法归因、无映射或被降格冒充已执行=INTERIM+RETEST_REQUIRED+UNCLOSED；合法 GATE_BLOCKED 表示指定动作未完成、未形成有效产品判定，不得记为已执行，归因尝试、观察和有限努力另行如实保留。证据映射/主证完整性只影响三态，不作额外 CLOSED 前置，无法修复时 INTERIM 也可 CLOSED。FAIL/PARTIAL/HOLD_DECISION 可结束本轮；缺陷修复、风险接受、经验回灌是后续独立闭环，不得作为停止或签发报告的前置。
    - 批次须全部退出或合法归因，无 `PAUSED_AT_TURN` 待续、无未补救 `EARLY_EXIT`；仍有 READY 批次且剩余项不全是系统事件 WAITING 时不得结束回合（已创建并登记下一回合触发的调度续跑除外，但须本回合有真实进展、相同 READY 项不得连续两次调度、活动中的调度续跑不得 CLOSED），违反记为 `EARLY_EXIT`，未补救前不得 CLOSED；活动 `PAUSED_AT_TURN` 不得 CLOSED，对外只写「已暂停·未闭合」。预算只是成本护栏，未实际耗尽不得以预算、时长或回合数收口。入口标识与入口形态未在执行期更改，混合入口已拆分；GUI 形态未用接口主证判通过，合成事件未冒充交互保真主证；证据类型与入口形态不一致项已降为 PARTIAL。任务书内联执行循环与账本规格（探索计划卡、进度快照、失败日志、副作用账、义务账、Case 账、缺陷账、判定变更账）；收口前过三本账闭合闸：三本账逐对象对账（行数等于计划对象数，或 N=0、不适用时有一行说明），缺失或未逐对象对账不得 CLOSED，无账本行的判定不计入报告。执行者手册内联非 ✅（PASS）论证闸（FAIL 三关与探测矩阵；非豁免 GATE_BLOCKED 三关与判定前必答的四问，豁免类按各自证明；◐（PARTIAL）补证或 N/A 理由；HOLD_DECISION 规范关；去向理由必填），观察到不符先登记异常候选并先想后判，默认归因不是产品，换维后不复现不等于通过。
    - 轮次以任务书为单位：每次生成任务书即一轮的开始，任务书命名不同即不同轮次（轮次 ID=任务书 ID）；每轮是独立交付整体，报告头写轮次交付门禁结果与派生的 `轮次闭合状态`（UNCLOSED/GAPPED/COMPLETE），未闭合不得标记完成（口径见 SUA artifact-conventions §5.6，任务书内联）。
11. **落盘与轮次 ID**：任务书文件名与任务 ID 即轮次 ID，全局唯一、不复用（同日重生成追加 `-2`、`-3`；复验任务书命名 `<topic>-uat-reverify-<date>`）；每次生成任务书即一轮的开始，收口后的补测与复验同样以生成新任务书开新轮，且默认最小范围——只写受影响 AC/Case 及其旅程步骤，未受影响项在承接映射表登记台账状态，只有判据、范围或环境变更才全量；影响面分析必须留痕（共享旅程步骤、共享数据、共享接口、共用权限与缓存），高风险、安全、资金、不可逆域的关联 AC 不得以「未受影响」排除。路径 `<项目>/tests/plans/<topic>-uat-<date>.md`（骨架见 `assets/task-instruction.md`；全项目/跨块范围用 `assets/project-instruction.md`——全域任务书**自带各域深度内联**（范围与深度都只由 PRD+十一维推导；「另派块级深化任务书」是全域任务书之后的增量深化，不是替代、更不是减点理由），在深度内联之上再做全域轮独有的加钻（追加测试深度）：跨块集成旅程、块间缝隙查漏与全域覆盖对账）。
12. **图标与当前判定**：按 `references/executable-standards.md`「自包含铁律与图标硬闸（细则）」签发头部执行就绪、状态登记与当前判定表，字典见 `references/icon-governance.md`。

### 交付后与收官闸细则

任务书由执行者按内嵌手册执行；`simulated-user-acceptance` 等通用指南可辅助但不是依赖。执行中任务卡与缺陷流程遵循任务书自带规程；可复用产物回写执行资产；新验收点交维护人。**本技能交付即完成，不跟进执行。**

**生成单≠执行单**：用户要「prompt/任务书」时只生成不执行。派单 prompt 只写纪律/授权/红线，执行知识全在任务书内自包含；凭据永不入 prompt。
- **交付回执带七项核心数字摘要**：总点数/十一维完备（有无 N/A）/D1 占比/负向占比/场景数（含基本/备选/异常流计数）/UI 点数与 UI 主证要求/**需求归宿分布（以独立 `REQ-ID` 原子条款台账为分母的覆盖/⏭️/⏸️/纯未覆盖四桶机验数，无明文台账不得写「纯未覆盖=0」，口径见 references/coverage-metrics.md）**；另附**颗粒度四维透明报数**（条款/字段筛选/枚举值域/契约参数与响应结构的分子与独立分母，禁止只报比例）、**双向抽样反查结论**（正向抽 ≥10 条条款→AC/桶位与具体断言、反向抽 ≥10 条 AC→条款锚与控件/端点）、**本轮未核实假设清单**，以及五项附加数字：新增点来源统计、**入口分布（`[UI]`/`[MACHINE]`）**、关键旅程数及完成/失败/受阻结论数、**L2 预授予清单提示审阅（只转录操作者点名项，无则写「无」）**、**跨轮待办承接数（承接=新 AC/GATE_BLOCKED 挂链、显式 N/A、范围外仍 OPEN、携带·保持 OPEN、合计；无待办写「无待办」）**；DOC 审计数另列但不计 AC/需求分子；GATE_BLOCKED 点另报通道结论分布（不存在/不可用/未授权）。占比低于基线时如实标注偏离原因，不粉饰数字。**回执只讲本次交付物本身**：用户问「多少点」就直接报本次任务书的数——不主动给跨文件汇总、版本演进对比、历史计数（历史是留痕不是叙事素材，用户问差异时才给）；来源统计只描述本次各点的出处类别，不谈旧版点数变化。
- 回执另单列**待确认清单（执行前一次性确认）**：§2.1 全部 L2 行（重启、超阈值补数、未声明的账号或配置项等）与平台物理强制项/真人动作，附建议授予语句（逐项或整档；重启如需自动执行只能由此在执行前取得）——操作者在启动指令中一次授予，执行期即无同类请示。
- **任务书签发即轮次开始**（阶段 ①）：签发时在轮次索引追加一行（轮次 ID=任务书 ID、类型、生成日期、执行就绪；未获写授权或不可写时在头部声明「轮次索引待登记」）。**生成阶段闭合口径**：执行就绪为 READY 系且 P1 闸全过、跨轮待办逐条承接、待确认清单已呈报、轮次索引已登记或已声明待登记，回执才写「任务书已交付·轮次可启动」；否则任务书照常签发并登记轮次索引行（执行就绪如实写非 READY 值），回执写「任务书已交付·生成阶段未闭合：<执行就绪>」并列未关闭的 NEEDS_CLARIFICATION/REVISION_REQUIRED/PROHIBITED/GATE_BLOCKED 清单——两种情况都只是任务书交付，不是轮次完成。

**收官闸（Final-Report-Gate）**：UAT 身份前置=至少一条真实 persona 产品旅程有完成/失败/受阻结论；DOC 不进 AC/需求分子/三态。
- 所有模式共同前置=全义务已逐项对账（已执行、合法归因或如实登记执行偏差），每个计划产品 AC 为 DONE 或 GATE_BLOCKED 六类归因（UNREACHABLE、UNAUTHORIZED、OBSERVABILITY_BLOCKED、OMITTED、BUDGET_EXHAUSTED、DEFERRED），启用 coverage profile 时计划 Case 也全部终态/归因闭合；SINGLE_WRITER 另核逻辑四态已落 execution-log、批次全部退出或合法归因、无 `PAUSED_AT_TURN` 待续、无未补救 `EARLY_EXIT`、无待续/可执行独立项且不创建并行写者契约，PARALLEL_UNATTENDED 才核 READY=0、WAITING=0、DONE+BLOCKED=产品 AC 总数。仍 READY 的 Case 先续跑，无法续跑则转有归因 BLOCKED。
- 顺序判定（条件全文与顺序以 SUA artifact-conventions §4.3 为准，任务书内联）：①任一 AC/Case PARTIAL、任一 FAIL 缺三关或反证段、任一 AC/Case OMITTED/BUDGET_EXHAUSTED、任一强制义务未执行且未合法归因或无映射、或被静态检查/外围响应/存量数据冒充已执行、轮次交付门禁任一项未过、`PAUSED_AT_TURN` 待续、`EARLY_EXIT`、主证/计划产物缺口、计划 Case 映射/证据要件缺失或范围内孤儿证据被用作主证、HOLD_DECISION 缺待定性/默认建议、P=O+S+G 不成立、S/G 缺稳定 ID/证据/合法映射、未关闭 NEEDS_CLARIFICATION/REVISION_REQUIRED/PROHIBITED 治理事件或复测未更新当前判定、L1 动作被记为 UNAUTHORIZED（执行偏离）或 L2 未请求即记、复测后未完成回写四件套或报告与当前判定表/台账不一致→INTERIM；②不满足①，且任一 AC/Case 存在合法外部 GATE_BLOCKED（UNAUTHORIZED 须附请求时间戳或明示禁止）、要件齐的 HOLD_DECISION 条目或控件 S/G，全部 GATE_BLOCKED 为 UNREACHABLE/UNAUTHORIZED/OBSERVABILITY_BLOCKED 或获接受 DEFERRED、S/G 有同类合法映射→FINAL-WITH-GAPS；
  ③否则 AC/Case 两层均 GATE_BLOCKED 条目数为 0、PARTIAL 条目数为 0、尚待裁定的 HOLD_DECISION 条目数为 0，UI PASS 条目数为 0 时主证覆盖率写 N/A+理由、大于 0 时对应入口主证为 100%，计划产物完整、S+G=0 且 O=P→FINAL。FAIL 不阻止 FINAL；完全没有缺口时不得判 FINAL-WITH-GAPS。`final-report.md` 承载 FINAL 与 FINAL-WITH-GAPS，不得因未触项为 0 而否定后者。
- 报告头写轮次交付门禁十项（RG1 至 RG10）结果与派生的 `轮次闭合状态`：INTERIM 或 RETEST_REQUIRED 为 UNCLOSED（未闭合，运行状态可 CLOSED 但不得标记完成，对外只写「已收口·未闭合」；活动 `PAUSED_AT_TURN` 不得 CLOSED，只写「已暂停·未闭合」）、FINAL-WITH-GAPS 为 GAPPED（带缺口闭合，可独立验收）、FINAL 为 COMPLETE（已闭合）；门禁未过而报告为 FINAL 系，或头部与派生表不符，均为报告失效。INTERIM 可 CLOSED；产物失败仍出保底报告，无人签署也不阻止出报告。模板内嵌本闸及锚。
- 报告第一节逐 persona 写「业务目标｜实际连续路径｜完成/失败/受阻｜入口可见结果｜主证」，不新增旅程通过率 KPI；需求/证据/未触指标退居审计节。TECH-OBS 无 persona 入口失败关联时不得形成 UAT FAIL。

**【定义权归属】**报告三态、产物树核心约束、缺陷与证据命名归 SUA；ACG 只在生成期读取并内联冻结快照。产物优先级：SUA 核心约束 > 任务书合法的产物 profile/扩展 > 默认布局。出处为静态元数据，不是运行时读取指令；外部后续变更不追溯修改已签发报告。
