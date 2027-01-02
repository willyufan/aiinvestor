# Path 8：`domestic_ai_focus` 国产 AI 全栈双核集中策略宪法与实施规范

> **隔离原则**：Path 8 为完全独立的研究与监控策略模块。第一步迭代**不修改** `live_trading_platform.py`、`backtest_marketcap_etf.py`、`backtest_hkconnect.py` 或任何 Path 1～Path 7 赢家评选/实盘产出文件；所有产物统一沉淀至 `results/research/domestic_ai/`。

---

## 1. 策略核心定位：双核极度集中（实盘 4～6 只）

国产 AI 产业链兼具高景气成长与高情绪波动的双重特征：在算力资本开支扩张期呈现强主升浪，但在交易极度拥挤或景气证伪期回撤剧烈。Path 8 通过**双核哑铃结构 + 拥挤度三档仓位切换 + 景气度闸门 + 低换手纪律**，在仅持有 **4～6 只**高纯度核心标的的前提下，力求“主升浪不踏空、过热期降回撤、证伪期守底线”。

| 仓位模块 | 基准权重 | 实盘持股数 | 市场范围 | 产业卡位与种子池规模 |
| :--- | :---: | :---: | :--- | :--- |
| **核心仓 A（进攻核）** | **60%** | **2～3 只** | A 股 | 国产算力硬瓶颈：半导体设备/制造/材料/封装 + 国产算力芯片/存储/整机 + 超节点互联/光模块/AI PCB/液冷/电源（高纯度种子池 **24 只**） |
| **核心仓 B（生态与能源底座）** | **40%** | **2～3 只** | 港股通 + A 股电力/电网 | 港股通 AI 原生大模型 / 国产 GPU / 晶圆制造 / AI 云底座（9 只）+ A 股水电/核电/电网自动化红利底座（6 只），合计 **15 只** |

### 1.1 组合结构硬约束（Step 2 全栈 1+1+1 低换手架构）
1. **极度集中（恒定 6 只，覆盖全栈）**：任意时点目标持仓控制在 **6 只**（核心仓 A 3 只 + 核心仓 B 3 只），红灯/证伪期仅按比例缩减权重、不强行清仓缩减只数，避免档位来回切换导致无谓换手。
2. **核心仓 A 全栈 1+1+1 瓶颈对称**：从三个硬瓶颈子标签（`semi_equip_fab_mat` 半导体设备制造、`domestic_compute_chip` 国产算力芯片、`supernode_interconnect_cooling_power` 超节点互联/液冷/电源）**各精选 1 只领军龙头**，杜绝单一细分赛道（如光模块）超配引发剧烈回撤。
3. **AH 同主体去重**：若核心仓 A 已入选 `688981.SH`（中芯国际 A），核心仓 B 自动跳过 `00981.HK`（中芯国际 H），避免实盘重复暴露同一实体。
4. **核心仓 B 稳定双柱 + 红灯内部权重倾斜**：
   - 席位结构恒定为 **2 只 A 股电力/电网红利底座 + 1 只港股通 AI 模型/芯片制造/云底座**，消除不同灯号之间的跨市场强行换股摩擦；
   - 绿/黄灯期核心仓 B 内部三只等权；红灯/证伪保护期核心仓 B 内部权重自动向 A 股电力/电网红利底座倾斜至 **75% 电力电网 / 25% 港股 AI**，叠加 20%～30% 现金缓冲压降回撤。

---

## 2. 数据来源与离线降级规范（100% 离线可运行）

全部计算严格复用本地 `data_cache/`，不发起任何网络请求：

- **A 股行情与复权**：`data_cache/daily/*.csv`、`data_cache/adj_factor/*.csv`（收益与均线基于 `close * adj_factor` 无前视计算）。
- **全 A 市场总成交额**：聚合 `data_cache/daily/*.csv` 全部 A 股日成交额，并在 `results/research/domestic_ai/market_total_amount_cache.csv` 缓存聚合序列以加速重复运行。
- **A 股基础与财务**：`data_cache/daily_basic/*.csv`、`data_cache/fina_indicator/*.csv`（按决策时刻过滤全部公告版本，再选每个报告期最新可见版本。只有日期的公告从次日可用，缺少公告日的记录排除）。
- **港股通行情**：`data_cache/hkconnect/daily_adj/*.csv`（`forward_adj_close`、`amount`、`turnover_ratio`、`total_mv`）及 `data_cache/hkconnect/basic/stock_hsgt.csv`（集中和混合要求 40 日历史，等权池要求 20 日。直接港股买入在信号日和成交日均须有可买资格，2026-04-16 以前无本地资格证据。调出后可在通道开放日卖出）。
- **市场基准**：`data_cache/index_daily/000300.SH.csv`（沪深 300）。
- **可选 `kb_web` 快照**：通过 `scripts/kb_web_experimental_overlay.py` 点对点加载 `data_cache/kb_web/snapshots/`（快照 as_of、取得时间 fetched_at 和记录 available_at 均须在北京时间决策日 18:00 前可见）。

### 2.1 本地 `daily_basic` 字段缺口与独立增量回填机制
原始 `data_cache/daily_basic/*.csv` 仅持久化 `total_mv`（Path 1～Path 7 依赖口径），`turnover_rate_f`、`ps_ttm`、`pe_ttm` 历史为空。为在不污染 `data_cache/daily_basic/` 的前提下激活满血四因子拥挤度：
1. **独立缓存目录**：通过 `scripts/backfill_domestic_ai_daily_basic.py` 仅针对 Path 8 种子池 30 只 A 股增量拉取完整 `turnover_rate_f / ps_ttm / pe_ttm / circ_mv`，存储至 `results/research/domestic_ai/daily_basic_cache/`；加载层优先叠加该独立缓存，完整启用 `native_turnover_rate_f` 与 `native_ps_pe` 四因子拥挤度。
2. **离线自动降级兜底**：若环境未运行过独立回填（缺少 `daily_basic_cache/`），系统仍 100% 离线可运行：换手率自动回退至总市值换手率代理 `amount * 10 / total_mv`，估值分位按方案 1 自动将剩余 3 项拥挤指标重归一化（`35:25:20 → 43.75% / 31.25% / 25.00%`），并在 JSON/周报显式标注 `turnover_mode` 与 `valuation_mode`。

---

## 3. 核心指标公式

### 3.1 拥挤度指标 `crowding_score`（0～100，基于核心仓 A 近 750 交易日滚动分位）

设 $P_{750}(x_t) \in [0, 100]$ 为序列 $x$ 在截至 $t$ 日的近 750 个交易日（最少 120 个交易日）滚动经验分位数：

1. **成交额占比分位 $C_1$（权重 35%）**：
   $$\text{Share}_t = \frac{\sum_{i \in A_{\text{active}}(t)} \text{Amount}_{i,t}}{\text{TotalMarketAmount}_t}, \quad C_1(t) = P_{750}\!\left(\text{MA}_{20}(\text{Share})_t\right)$$
2. **换手率中位数分位 $C_2$（权重 25%）**：
   $$\text{Turn}_t = \text{MA}_5\!\left(\text{median}_{i \in A_{\text{active}}(t)}(\text{turnover}_{i,t})\right), \quad C_2(t) = P_{750}(\text{Turn}_t)$$
3. **估值中位数分位 $C_3$（权重 20%，缺失日按方案 1 重归一化）**：
   $$\text{Val}_t = 0.6 \cdot P_{750}\!\left(\text{median}(\text{ps\_ttm}_t)\right) + 0.4 \cdot P_{750}\!\left(\text{median}(\text{pe\_ttm}_t)\right)$$
4. **等权净值相对 MA60 乖离分位 $C_4$（权重 20%）**：
   $$\text{Bias}_t = \frac{\text{NAV}^{(A)}_t}{\text{MA}_{60}(\text{NAV}^{(A)})_t} - 1, \quad C_4(t) = P_{750}(\text{Bias}_t)$$

合成公式：
$$\text{crowding\_score}_t = \frac{\sum_{k \in \text{avail}(t)} w_k C_k(t)}{\sum_{k \in \text{avail}(t)} w_k}$$

### 3.2 景气度指标 `prosperity_score`（0～100，基于核心仓 A）

1. **基本面质量与改善 $F_t$（权重 45%）**——基于截至 $t$ 日点对点可见的最新一期 `fina_indicator` 计算池内中位数：
   - **毛利率水平与趋势（30%）**：池内最新 `grossprofit_margin` 中位数绝对锚定分（映射区间 `[15%, 55%] → [0, 100]`）与相对过去 4 期均值改善幅度（`[-5pct, +5pct] → [0, 100]`）按 50/50 合成；
   - **经营现金流质量（25%）**：池内 `ocf_to_or` 中位数映射（`[-10%, +30%] → [0, 100]`）；
   - **盈利能力 ROE（25%）**：池内 `roe` 中位数映射（`[0%, 20%] → [0, 100]`）与相对过去 4 期均值变化（`[-4pct, +4pct] → [0, 100]`）按 60/40 合成；
   - **资产负债率稳健度（20%）**：反向映射，池内 `debt_to_assets` 中位数映射（`[75% → 0, 25% → 100]`）。
2. **市场资金验证 $M_t$（权重 35%）**：
   - **站上 MA60 广度（55%）**：核心仓 A 有效标的中收盘价高于 60 日均线的比例 $\times 100$；
   - **相对基准 60 日超额动量（45%）**：核心仓 A 等权 60 日收益率减去沪深 300 同期 60 日收益率，经线性截断映射 `[-20%, +20%] → [0, 100]`。
3. **可选 `kb_web` 盈利上修/业绩超预期/风险层 $K_t$（权重 20%）**：
   - 当存在 `as_of <= signal_date` 且覆盖核心仓 A 的有效快照时，取覆盖标的 `strategy_score * 100` 均值；
   - 无有效快照覆盖时，自动按 `45:35` 重归一化为 `56.25% * F_t + 43.75% * M_t`。

---

## 4. 三档红黄绿灯仓位切换与证伪保护

状态判定按**风控严格度优先**顺序执行：

| 优先级 | 信号灯状态 | 触发条件 | 核心仓 A 目标权重 | 核心仓 B 目标权重 | 现金权重 | A/B 目标只数 |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| 1 | **证伪保护 (`FALSIFIED`)** | `prosperity_score < 35` | **30%**（上限） | **40%**（偏电力红利防御） | **30%** | 3 + 3（按比例缩权） |
| 2 | **红灯 (`RED`)** | `crowding_score >= 80` | **35%**（上限） | **45%**（偏电力红利防御） | **20%** | 3 + 3（按比例缩权） |
| 3 | **绿灯 (`GREEN`)** | `crowding_score <= 30` 且 `prosperity_score >= 50` | **75%** | **25%** | **0%** | 3 + 3（按比例调权） |
| 4 | **黄灯 (`YELLOW`)** | 其余常态（`30 < crowding < 80` 或低拥挤但景气 `35 <= prosperity < 50`） | **60%** | **40%** | **0%** | 3 + 3 |

---

## 5. 个股打分与低换手纪律（Step 2 优化版）

1. **月频评估与漂移容忍带**：每月最后一个交易日盘后运行打分与灯号判断；信号在下一可交易日收盘执行。仅在标的不变、灯号未变、防御上限和现金下限满足时应用单票 5 个百分点容忍带。停牌冻结数量，恢复报价时补记跨停牌收益，受阻订单顺延至可交易收盘。
2. **个股绝对锚定综合评分（0～100，消除市值偏置与短期追高）**：
   - **核心仓 A（各细分 1 只）**：基本面质量改善（50%）+ 中长期产业周期风险调整动量（40%，120/250 日收益波动比 + MA120 趋势 + 120 日回撤韧性，并对高于 MA60 超过 40% 的短期过热施以抑制）+ 低波稳健度（10%）；有 `kb_web` 覆盖时融合其 `strategy_score` 权重 15%。
   - **核心仓 B**：
     - A 股电力/电网（2 只）：基本面稳健度（40%）+ 中长期趋势与回撤防御（40%）+ 低波动加权（20%）；
     - 港股通 AI 模型/芯片制造/云（1 只）：纯中长期风险调整趋势与回撤韧性（100%），取消超大市值加权偏置，让高景气大模型与国产芯片制造龙头能公平胜出。
3. **低换手双重确认门槛（>15 分）**：
   - 同一细分席位内，新候选需**连续 2 个月领先原持仓 > 15 分**，或**单月领先 > 25 分**（明确格局切换），才执行 1-for-1 换股，避免单月噪音引发来回换手。
4. **排雷与结构性双杀止损（无视 15 分门槛，强制卖出）**：
   - **排雷一票否决**：`kb_web` `risk_penalty >= 0.8`、或 A 股财务严重恶化（最新 `roe < -15%` 且 `ocf_to_or < -20%`、或 `debt_to_assets > 85%`）；
   - **结构性双杀止损**：高波动 AI 算力龙头避免使用浅层 `-25%` 止损造成底部洗出；仅当持仓相对高点回撤 **≥ 45%** 且跌破 **MA120** 且综合评分 **< 35**（基本面与长期趋势双杀）时强制止损，中短期组合回撤则由红灯/证伪保护仓位切换统一对冲。

---

## 6. 季度人工复核规则（Quarterly Governance）

每季度财报季结束后（1 月、5 月、9 月、11 月首个周末）执行一次人工复核，更新 `results/research/domestic_ai/universe_registry.json` 并保留变更审计记录：

1. **纯度核查**：核验核心仓 A 标的国产算力/半导体设备/超节点相关营收占比是否持续提升；若主业漂移至低毛利外包或纯消费电子，移出种子池。
2. **新龙头纳新**：核查新上市且已稳定交易 ≥ 60 个交易日（港股须已纳入港股通）的国产 GPU、大模型、光互联、先进封装或算力电源领军企业，从 `watchlist_backup` 或新股中优中选优，保持 A 池 **20～25 只**、B 池 **10～15 只** 的精简上限。
3. **数据健康检查**：检查 `data_cache/daily_basic` 是否已补齐历史 `turnover_rate_f`/`ps_ttm`/`pe_ttm`，以及 `kb_web` 快照是否需要按季归档刷新。
4. **回测偏差复盘**：对比季度实盘/模拟周报与静态等权基线的超额收益及换手成本，严禁在单季回撤后随意放宽红灯阈值或删除止损纪律。

---

## 7. ETF 实盘执行版（`etf_dynamic_overlay`）

为解决 39 只全池等权实盘调仓与港股通门槛摩擦，Path 8 同步提供 **7 只高流动性场内 ETF 实盘执行层**（信号仍由 24 只高纯度核心仓 A 硬瓶颈个股计算，A 股账户一站式成交、免印花税、双边佣金万二）：
- **核心仓 A ETF（4 只）**：`512480.SH` 半导体 ETF、`588200.SH` 科创芯片 ETF、`159516.SZ` 半导体设备 ETF、`515880.SH` 通信 ETF（按有效上市标的等权承接核心仓 A 目标仓位）；
- **核心仓 B ETF（3 只）**：`513180.SH` 恒生科技指数 ETF、`159611.SZ` 电力 ETF、`512890.SH` 红利低波 ETF（绿/黄灯等权；红灯/证伪期内部权重倾斜至 **75% 电力+红利低波 / 25% 恒生科技** + 20%～30% 现金）。
- 独立缓存目录：`results/research/domestic_ai/etf_cache/`（通过 `scripts/backfill_domestic_ai_etfs.py` 增量维护，0 侵入 `data_cache/`）。

---

## 8. 混合执行版：A 股 ETF + 港股集中 3 只（`hybrid_a_etf_hk_dynamic`）

结合 A 股 ETF 低摩擦分散与港股通硬核 AI/芯片集中锐度：
- **核心仓 A（100% A 股算力 ETF 等权）**：`512480.SH` 半导体 ETF、`588200.SH` 科创芯片 ETF、`159516.SZ` 半导体设备 ETF、`515880.SH` 通信 ETF（免印花税，规避 A 股个股轮动失误）；
- **核心仓 B（A 股电力/红利 ETF + 港股通 AI/芯片精选 3 只）**：
  - 绿/黄灯期：B 内部 **50% 电力/红利 ETF（`159611.SZ` + `512890.SH`）+ 50% 港股精选 3 只**（黄灯下形成整体 `60% A股算力ETF / 20% A股电力红利ETF / 20% 港股AI精选3只`）；
  - 红灯/证伪期：B 内部倾斜至 **75% 电力/红利 ETF + 25% 港股精选 3 只** + `20%～30%` 现金，港股侧严格沿用 `stock_hsgt` 入通日校验、连续 2 月 `>15` 分确认换股与 `-45%+破MA120+<35` 双杀止损。


## 9. 回测和看板口径

- 四个窗口均截取自 2019-12-31 决策、2020 年首个交易日开始执行的连续模拟账户。各窗口含期初估值锚点，收益、回撤和换手只计窗口内事件。单边换手按买卖两侧金额较大值除以交易前净值，含初始建仓和现金腿。
- 港股持仓用估值时已公布的上一欧洲参考日 HKD/CNY 汇率折成人民币。独立缓存来自 Frankfurter 的 ECB 参考汇率。港股印花税按交易日期区分 2021-08-01 及 2023-11-17 两次调整。ETF 有报价的日期要求逐日配对有效复权因子。
- 注册表在 2026-12-11 冻结。个股和 ETF 历史结果均为事后篮子回溯。纯 ETF 动态版也继承个股信号的选池偏差。每次发布保留按复核日期命名的注册表；同一复核日期不得覆盖成不同版本。冻结后的模拟观察写入 `forward_observations.csv`。只追加实际发布的估值日；漏发或换池时重新以 1 建立观察段，过去发布的数值保留。
- 看板同时列出月度决策、当日灯号预览与收盘漂移后的模拟仓位。月中预览不累计换股确认。每日任务在两市原始行情检查后运行 `.venv/bin/python scripts/refresh_domestic_ai.py --end-date YYYY-MM-DD --with-backfill`。完整发布前校验四窗口、四视图、月度重放、期末权重和图表；GET 只读取已发布版本。

## 2026-12-29 本轮记录 · domestic_ai_focus

### 上一轮候选与结果摘要

wide_corr_25_covdiag25四窗×原/双成本/剔除新易盛 reject；中窗DD较父策略恶化0.59/0.74pp。ref_raw_25与wide_corr_25只作冻结强参照，不计新实验。
评分卡：`results/research/iteration_20261229_01/scorecard.json`；逐线记录：`path_inventory.json`。未运行路径不得复用其他路径结果。

### 本轮候选 ID 与命令

冻结诊断候选：`ref_raw_25`、`wide_corr_25`。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/domestic_ai/experiments/20261229_01/risk_shrink.py wide_corr_25
```

### 下一轮 focus 提示

`risk_covariance_diagnostic`：停止协方差收缩比例扫描和相关配权扩参。下一实验先实现协方差配对样本/缺项/PSD/实际风险日志，冻结ref_raw_25与wide_corr_25，验收每次缩仓可复算且无未来信息；再以新增月份前向观察。当前命令仅可复现，不作为下一轮探索配额。 预期只在同截止、同窗口、同成本下产生新解释；若优势仅单股/单阶段或仍触发3pp/5pp/0.3护栏，停止该机制。未实现项先实现并验收，不将回放当新增实验。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/domestic_ai/experiments/20261229_01/risk.py ref_raw_25 wide_corr_25
```

### Focus 候选池

以下是已有ID的诊断对照池，不是允许复活reject或相邻扩参；各focus在固定股票/权重/阶段/成本维度取相应审计，新增结构先写假设。
- `risk_covariance_diagnostic`：`ref_raw_25`、`wide_corr_25`。
- `fixed_budget_comparison`：`ref_raw_25`、`wide_corr_25`。

explore universe保留定义与历史；本轮不扩active池。HK entry10归档1条，其它无新evict；Path7旧计划中的未实现质量防御腿需先实现与验收，不能当作已注册命令。

## 2026-12-30 本轮记录 · domestic_ai_focus

### 上一轮候选与结果摘要

`wide_corr_25_totalcny25`：**reject**；完整同窗指标/差值在本轮scorecard。 上轮承诺落实及相对上轮变化：由已选矩阵缺项/PSD诊断转实际冻结订单约束。总风险候选收益/回撤改善，但7/1有1只不可交易持仓使实际风险26.19%、剔除300502后26.57%，触发预登记26%上限，reject。下一轮先实现冻结持仓与可交易部分的风险合成，验证不可行时明确记录而非虚称硬上限；不扫描预算邻值。

### 本轮候选 ID 与命令

候选/参照：`wide_corr_25_totalcny25`、`wide_corr_25`。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/domestic_ai/experiments/20261230_01/risk_total.py wide_corr_25_totalcny25
```

### 下一轮 focus 提示

`risk_covariance_diagnostic`：由已选矩阵缺项/PSD诊断转实际冻结订单约束。总风险候选收益/回撤改善，但7/1有1只不可交易持仓使实际风险26.19%、剔除300502后26.57%，触发预登记26%上限，reject。下一轮先实现冻结持仓与可交易部分的风险合成，验证不可行时明确记录而非虚称硬上限；不扫描预算邻值。 相同截止/窗口/成本比较；涉及未实现结构先写实现与验收，不把当前恢复命令冒充新实验。支持/否定：中窗CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即不得晋级；若仅个股/单阶段贡献支持，保留观察，重复无改善停止。下一步诊断输入的恢复命令：

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/domestic_ai/experiments/20261230_01/risk_total.py wide_corr_25_totalcny25
```

### Focus 候选池

本轮不扩active；以下既有候选按focus执行对应信号/风险/成本诊断。规划中的质量防守腿/冻结订单约束尚未实现，不能直接调用不存在ID。
- `risk_covariance_diagnostic`：`wide_corr_25_totalcny25`、`wide_corr_25`；验证任务：由已选矩阵缺项/PSD诊断转实际冻结订单约束。总风险候选收益/回撤改善，但7/1有1只不可交易持仓使实际风险26.19%、剔除300502后26.57%，触发预登记26%上限，reject。下一轮先实现冻结持仓与可交易部分的风险合成，验证不可行时明确记录而非虚称硬上限；不扫描预算邻值。
- `fixed_budget_comparison`：`wide_corr_25_totalcny25`、`wide_corr_25`；验证任务：由已选矩阵缺项/PSD诊断转实际冻结订单约束。总风险候选收益/回撤改善，但7/1有1只不可交易持仓使实际风险26.19%、剔除300502后26.57%，触发预登记26%上限，reject。下一轮先实现冻结持仓与可交易部分的风险合成，验证不可行时明确记录而非虚称硬上限；不扫描预算邻值。

没有新active/evict；reject停止同形扩参并保留历史；HK entry10和A3 hold0仍archive。正式window winner/robust/tracked角色不变。

## 2026-12-31 本轮记录 · domestic_ai_focus

### 上一轮候选与结果摘要

`wide_corr_25_frozenexec25` **keep_watch**；同窗口scorecard含CAGR/Sharpe/MaxDD/turnover及差值。 本轮兑现/调整：冻结实现与参数，先建立12/31之后新数据的研究前向观察；仅在有新完整月份时做同端点重选及实际风险核验。历史四窗不能充作独立OOS。 无新增月份不反复刷新以凑实验；连续三次观察无实质改善archive。不改预算邻值。

### 本轮候选 ID 与命令

候选/参照：`wide_corr_25_frozenexec25`、`wide_corr_25_totalcny25`。以下为真实隔离实验；复现前改用新唯一output-dir，保留本轮快照。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/domestic_ai/experiments/20261231_01/risk_total.py wide_corr_25_frozenexec25 wide_corr_25_totalcny25
```

### 下一轮 focus 提示

`frozen_execution_oos`：冻结实现与参数，先建立12/31之后新数据的研究前向观察；仅在有新完整月份时做同端点重选及实际风险核验。历史四窗不能充作独立OOS。 无新增月份不反复刷新以凑实验；连续三次观察无实质改善archive。不改预算邻值。 先固定截止/窗口/成本/可见性，再验证；CAGR损失>3pp、DD恶化>5pp或Sharpe下降>0.3不得晋级。未实现机制先实现PIT/同目标集合/资金/NAV验收，不创建虚构可执行ID。无独立OOS/成本/容量证据最多keep_watch；连续三轮无信息增量停止邻值扩参。

### Focus 候选池

- `frozen_execution_oos`：`wide_corr_25_frozenexec25`、`wide_corr_25_totalcny25`；固定此二者做该focus的机制诊断，非新增相邻参数授权。

完整证据：`results/research/iteration_20261231_01/scorecard.json`、`path_inventory.json`。无新增active/evict/archive；reject停止同形搜索并保留历史定义。

## 2027-01-01 本轮记录 · domestic_ai_focus · 20270101_01

### 上一轮候选与结果摘要

上轮状态RUN，最后有效实跑2026-12-31。 上轮候选/参照`wide_corr_25_frozenexec25` / `wide_corr_25_totalcny25`，判定`keep_watch`；关键证据与原待办：冻结实现与参数，先建立12/31之后新数据的研究前向观察；仅在有新完整月份时做同端点重选及实际风险核验。历史四窗不能充作独立OOS。 无新增月份不反复刷新以凑实验；连续三次观察无实质改善archive。不改预算邻值。 本轮 **RUN / keep_watch**。执行实现仍合规；未来硬上限明确否定。相对totalcny25后20日波动中位数/P90基本相同，未支持投影提高未来风险预测能力；相对wide父版尾部有所改善。保持keep_watch，不晋级。 原始数据、scorecard及相对上轮调整见本轮报告；历史定义不删除。

### 本轮候选 ID 与命令

候选/参照：`wide_corr_25_frozenexec25`、`wide_corr_25_totalcny25`。本轮真实隔离实跑。复现前复制本轮脚本及冻结配置至新的唯一运行目录并调整输出路径，不覆盖冻结证据。HK新ID仅在隔离runner内存注册，不能直接传正式backtest入口。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/domestic_ai/experiments/20270101_01/risk_total.py wide_corr_25_frozenexec25 wide_corr_25_totalcny25
.venv/bin/python results/research/iteration_20270101_01/path8_calibration.py
PYTHONPATH=. .venv/bin/python results/research/iteration_20270101_01/path8_risk_decomposition.py
```

### 下一轮 focus 提示

`risk_calibration`：先在冻结成交权重下，用信号日前已知的历史市场压力期重估协方差，分别报告个股波动/相关性压力与可行风险，不改变权重；只做一次预登记模型诊断，不注册邻值候选。实现signal_date切片、未来数据禁止、方差可加总及空持仓验收后，再对四窗/当前强参照比较。 未实现候选先完成实现和验收，candidate_id=null，不编造命令。2020/2023 CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即禁止晋级；新机制的预登记支持条件未达到也不算支持。缺独立OOS/完整费用/容量最多观察，连续3轮无实质改善停止相邻扩参。

### Focus 候选池

- `risk_calibration`：`wide_corr_25_frozenexec25`、`wide_corr_25_totalcny25`；以此二者做明确机制诊断/参照，不授权邻值扫参。

证据：`results/research/iteration_20270101_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270101.md`。正式active/evict/archive新增均0；HK5无效干预仅归档本轮研究定义，不改正式弱观察位。

## 2027-01-02 本轮记录 · domestic_ai_focus · 20270102_01

### 上一轮候选与结果摘要

上轮候选/参照`wide_corr_25_frozenexec25` / `wide_corr_25_totalcny25`，状态RUN、判定keep_watch，证据`results/research/iteration_20270101_01/scorecard.json`。 本轮**RUN / keep_watch**。压力矩阵召回提高但误报远超20pp，连续风险MAE恶化，不接入择时、不扫窗口/预算。冻结交易策略仍keep_watch。 同截止关键指标与差值见本轮scorecard；未跑不覆盖原结论。

### 本轮候选 ID 与命令

候选/参照：`wide_corr_25_frozenexec25`、`wide_corr_25_totalcny25`。以下本轮真实新假设/机制诊断实跑；复现前复制runner至新唯一目录并调整输出，保留本轮冻结证据；归档ID仅诊断，不恢复active。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270102_01/path8_stress.py
PYTHONPATH=. .venv/bin/python results/research/iteration_20270102_01/path8_error_diagnosis.py
```

### 下一轮 focus 提示

`risk_error_decomposition`：停止该压力包络预测方向。下一次只做对称风险误差归因确认：同冻结四策略和实际成交，固定先波动后相关及反向顺序各做一遍，报告顺序敏感性及均分交互项；先验方差可加总≤1e-10、零方差/空仓和未来注入负例，不改权重/信号，不注册交易ID。独立前向等待12/31信号真实执行及完整20日。 相比上轮：兑现已承诺的退出/风险诊断，依据结果停止无效预测或扩参。 未实现ID保持null。中窗CAGR下降>3pp、DD恶化>5pp或Sharpe下降>0.3不得promote，独立OOS/费用/容量缺失最多观察。

### Focus 候选池

- `risk_error_decomposition`：`wide_corr_25_frozenexec25`、`wide_corr_25_totalcny25`；只用于明确机制诊断，不授权邻值扩参。

证据：`results/research/iteration_20270102_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270102.md`。新增正式active/evict/archive均0；旧归档状态保持，历史快照保留。
