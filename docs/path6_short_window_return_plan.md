# A股 Path6：2025/2026 短窗收益竞争路径

Path6 与 Path1-5 独立，alpha pool 为 `short_window_return_max`。目标顺序是 `since_2025_01` / `since_2026_01` CAGR，其次才是 MaxDD、Sharpe、turnover 和成本。路径内短窗领先不等于跨窗口 robust winner；未完成 2017/2020/2023 确认前不进入 A股正式 winner payload。

## 上一轮候选与结果摘要（2026-07-22）

- 本轮为 Path6 首轮，无上一轮历史候选。已实跑 6 个 base id 的 `since_2025_01` / `since_2026_01`，估值截止日均为 `2026-07-21`。
- 路径内 2025 winner 为 `core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`：CAGR `44.63%`、Sharpe `1.0514`、MaxDD `-28.69%`、年换手 `1770.47%`；但 2026 CAGR `-24.21%`，判定 `reject`。
- 路径内 2026 winner 为 `core_explore_80_20_total_mv_winner_core__path6_short_window_weekly_balanced_top4_risk15_v3_weekly`：CAGR `6.94%`、Sharpe `0.3646`、MaxDD `-21.03%`、年换手 `1806.72%`；2025 CAGR `-1.84%`，判定 `reject`。
- 唯一保留观察为 `core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`：2025/2026 CAGR `42.99% / -12.99%`、Sharpe `0.9305 / -0.1518`、MaxDD `-30.78% / -19.54%`、年换手 `665.83% / 600.64%`，判定 `keep_watch`。它显著落后同截止日现有短窗冠军（2025/2026 CAGR `234.38% / 125.46%`），不是 promote。
- `v1/v2/v3/v4/v6` 均为 `reject`；原因是两个目标窗口无法同时维持正收益，且周频形态年换手达 `1597%-2491%`。无 evict 历史快照；这 5 个 ID 不进入 active/watchlist。
- 完整对比见 `results/research/a_share/path6_short_window_scorecard.json`。

## 本轮候选 ID 与命令

- 实验假设：独立短窗 alpha pool、周频快速跟踪和月频集中动量能在不依赖 Path5 事件审计的情况下，同时抬升 2025/2026 CAGR。实际只有月频 `v5` 在 2025 显示弹性，周频高换手假设不成立。
- 实际命令：`.venv/bin/python backtest_marketcap_etf.py --end-date 2026-07-21 --sample-tags since_2025_01,since_2026_01 --only-base-ids core_explore_80_20_equal_weight_winner_core__path6_short_window_monthly_midcycle_top3_risk20_v6,core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_breakout_top3_risk10_v2_weekly,core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly,core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5,core_explore_80_20_total_mv_winner_core__path6_short_window_weekly_balanced_top4_risk15_v3_weekly,core_explore_80_20_total_mv_winner_core__path6_short_window_weekly_breakout_top6_risk25_v1_weekly`。
- 该命令前一次未带 `--end-date` 的尝试被 stale-cache 护栏拒绝：缓存只到 `2026-07-21`，不会把失败尝试计为实验。

## 下一轮 focus 提示

- 主 focus：以月频 `v5` 为唯一 active/watch 种子，先修复 2026 负收益，观察条件是 2026 CAGR 转正、MaxDD 不差于 `-20%`、年换手不高于 `700%`。
- 下轮第一条可执行确认命令：`.venv/bin/python backtest_marketcap_etf.py --end-date 2026-07-21 --sample-tags since_2025_01,since_2026_01 --only-base-ids core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`。
- 待探索候选：`path6_short_window_monthly_3_1_top4_risk25_v7`、`path6_short_window_monthly_3_1_top6_risk30_v8`、`path6_short_window_monthly_3_1_liquidity_guard_v9`、`path6_short_window_monthly_3_1_cost_guard_v10`。先注册再执行，不再扩展已 reject 的周频突破同形参数。

## Focus 候选池

- `short_window_breakout`：`path6_short_window_monthly_breakout_top4_risk20_v11`、`path6_short_window_monthly_breakout_top6_risk25_v12`。
- `short_window_momentum`：`path6_short_window_monthly_3_1_top4_risk25_v7`、`path6_short_window_monthly_3_1_top6_risk30_v8`。
- `concentration_risk`：`path6_short_window_monthly_3_1_cap25_v13`、`path6_short_window_monthly_3_1_cap35_v14`。
- `turnover_cost`：`path6_short_window_monthly_3_1_liquidity_guard_v9`、`path6_short_window_monthly_3_1_cost_guard_v10`。

## 2026-12-29 本轮记录 · ashare_path6

### 上一轮候选与结果摘要

最近可确认研究日期来自历史报告；表内日期为证据下界，非日更同步日期。 NOT RUN：本轮优先完成三线预登记机制验证；未分配本路径回测预算。同步/覆盖完整不算实跑。
评分卡：`results/research/iteration_20261229_01/scorecard.json`；逐线记录：`path_inventory.json`。未运行路径不得复用其他路径结果。

### 本轮候选 ID 与命令

冻结诊断候选：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`。

```sh
NOT RUN；恢复命令（仅在有新证据/新增端点时执行）：
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --end-date 2026-12-28 --sample-tags since_2025_01,since_2026_01 --only-base-ids core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly,core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5
```

### 下一轮 focus 提示

`short_window_breakout`：停止新增相邻参数，改为固定候选的风险阶段、持仓、费用或容量诊断；无新结构证据不重复回测。 预期只在同截止、同窗口、同成本下产生新解释；若优势仅单股/单阶段或仍触发3pp/5pp/0.3护栏，停止该机制。未实现项先实现并验收，不将回放当新增实验。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --end-date 2026-12-28 --sample-tags since_2025_01,since_2026_01 --only-base-ids core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly,core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5
```

### Focus 候选池

以下是已有ID的诊断对照池，不是允许复活reject或相邻扩参；各focus在固定股票/权重/阶段/成本维度取相应审计，新增结构先写假设。
- `short_window_breakout`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`。
- `short_window_momentum`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`。
- `concentration_risk`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`。
- `turnover_cost`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`。

explore universe保留定义与历史；本轮不扩active池。HK entry10归档1条，其它无新evict；Path7旧计划中的未实现质量防御腿需先实现与验收，不能当作已注册命令。

## 2026-12-30 本轮记录 · ashare_path6

### 上一轮候选与结果摘要

NOT RUN：三线新假设、A1估值缺陷修复与最久未跑Path7/HK7优先，未分配本路径新增订单实验；禁止以覆盖/同步充数。 上轮承诺落实及相对上轮变化：只竞争2025/2026两窗。下一轮先复核周频回踩与月度两股篮子的实际风险阶段/费用归因；本轮共享估值修复影响未独立验证的结果不进正式跨窗赢家。不新增相邻topN。

### 本轮候选 ID 与命令

候选/参照：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`。

```sh
# NOT RUN；以下只作精确恢复/补缺，不计新增实验。
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --end-date 2026-12-28 --sample-tags since_2025_01,since_2026_01 --only-base-ids core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly,core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5
```

### 下一轮 focus 提示

`short_window_breakout`：只竞争2025/2026两窗。下一轮先复核周频回踩与月度两股篮子的实际风险阶段/费用归因；本轮共享估值修复影响未独立验证的结果不进正式跨窗赢家。不新增相邻topN。 相同截止/窗口/成本比较；涉及未实现结构先写实现与验收，不把当前恢复命令冒充新实验。支持/否定：中窗CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即不得晋级；若仅个股/单阶段贡献支持，保留观察，重复无改善停止。下一步诊断输入的恢复命令：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --end-date 2026-12-28 --sample-tags since_2025_01,since_2026_01 --only-base-ids core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly,core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5
```

### Focus 候选池

本轮不扩active；以下既有候选按focus执行对应信号/风险/成本诊断。规划中的质量防守腿/冻结订单约束尚未实现，不能直接调用不存在ID。
- `short_window_breakout`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；验证任务：只竞争2025/2026两窗。下一轮先复核周频回踩与月度两股篮子的实际风险阶段/费用归因；本轮共享估值修复影响未独立验证的结果不进正式跨窗赢家。不新增相邻topN。
- `short_window_momentum`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；验证任务：只竞争2025/2026两窗。下一轮先复核周频回踩与月度两股篮子的实际风险阶段/费用归因；本轮共享估值修复影响未独立验证的结果不进正式跨窗赢家。不新增相邻topN。
- `concentration_risk`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；验证任务：只竞争2025/2026两窗。下一轮先复核周频回踩与月度两股篮子的实际风险阶段/费用归因；本轮共享估值修复影响未独立验证的结果不进正式跨窗赢家。不新增相邻topN。
- `turnover_cost`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；验证任务：只竞争2025/2026两窗。下一轮先复核周频回踩与月度两股篮子的实际风险阶段/费用归因；本轮共享估值修复影响未独立验证的结果不进正式跨窗赢家。不新增相邻topN。

没有新active/evict；reject停止同形扩参并保留历史；HK entry10和A3 hold0仍archive。正式window winner/robust/tracked角色不变。

## 2026-12-31 本轮记录 · ashare_path6

### 上一轮候选与结果摘要

**NOT RUN**；本轮保留三线探索与最久未跑Path4/HK1/3，未为本路径分配新增机制订单；A1 cohort/Path2补缺不计探索。 本轮兑现/调整：只竞争2025/2026两窗。下一轮先复核周频回踩与月度两股篮子的实际风险阶段/费用归因；本轮共享估值修复影响未独立验证的结果不进正式跨窗赢家。不新增相邻topN。

### 本轮候选 ID 与命令

候选/参照：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`。以下为恢复/诊断命令，不计新增实验；复现前改用新唯一output-dir，保留本轮快照。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --end-date 2026-12-30 --sample-tags since_2025_01,since_2026_01 --only-base-ids core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly,core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5
```

### 下一轮 focus 提示

`short_window_breakout`：只竞争2025/2026两窗。下一轮先复核周频回踩与月度两股篮子的实际风险阶段/费用归因；本轮共享估值修复影响未独立验证的结果不进正式跨窗赢家。不新增相邻topN。 先固定截止/窗口/成本/可见性，再验证；CAGR损失>3pp、DD恶化>5pp或Sharpe下降>0.3不得晋级。未实现机制先实现PIT/同目标集合/资金/NAV验收，不创建虚构可执行ID。无独立OOS/成本/容量证据最多keep_watch；连续三轮无信息增量停止邻值扩参。

### Focus 候选池

- `short_window_breakout`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `short_window_momentum`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `concentration_risk`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `turnover_cost`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；固定此二者做该focus的机制诊断，非新增相邻参数授权。

完整证据：`results/research/iteration_20261231_01/scorecard.json`、`path_inventory.json`。无新增active/evict/archive；reject停止同形搜索并保留历史定义。

## 2027-01-01 本轮记录 · ashare_path6 · 20270101_01

### 上一轮候选与结果摘要

上轮状态NOT RUN，最后有效实跑2026-12-28。 上轮候选/参照`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly` / `core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`，判定`NOT RUN`；关键证据与原待办：只竞争2025/2026两窗。下一轮先复核周频回踩与月度两股篮子的实际风险阶段/费用归因；本轮共享估值修复影响未独立验证的结果不进正式跨窗赢家。不新增相邻topN。 本轮 **NOT RUN / NOT RUN**。本轮预算用于国产AI风险校准、A5事件与HK4/6配权结构，未实现该路径新机制；保留下一实现任务，不以同步充数。 原始数据、scorecard及相对上轮调整见本轮报告；历史定义不删除。

### 本轮候选 ID 与命令

候选/参照：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`。下列为本轮诊断/补缺或未运行的恢复输入命令，不充作探索。复现前复制本轮脚本及冻结配置至新的唯一运行目录并调整输出路径，不覆盖冻结证据。HK新ID仅在隔离runner内存注册，不能直接传正式backtest入口。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --end-date 2026-12-31 --sample-tags since_2025_01,since_2026_01 --only-base-ids core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly,core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5
```

### 下一轮 focus 提示

`short_window_breakout`：只竞争2025/2026两窗。下一轮先复核周频回踩与月度两股篮子的实际风险阶段/费用归因；本轮共享估值修复影响未独立验证的结果不进正式跨窗赢家。不新增相邻topN。 未实现候选先完成实现和验收，candidate_id=null，不编造命令。2020/2023 CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即禁止晋级；新机制的预登记支持条件未达到也不算支持。缺独立OOS/完整费用/容量最多观察，连续3轮无实质改善停止相邻扩参。

### Focus 候选池

- `short_window_breakout`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `short_window_momentum`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `concentration_risk`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `turnover_cost`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；以此二者做明确机制诊断/参照，不授权邻值扫参。

证据：`results/research/iteration_20270101_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270101.md`。正式active/evict/archive新增均0；HK5无效干预仅归档本轮研究定义，不改正式弱观察位。

## 2027-01-02 本轮记录 · ashare_path6 · 20270102_01

### 上一轮候选与结果摘要

上轮候选/参照`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly` / `core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`，状态NOT RUN、判定NOT RUN，证据`results/research/iteration_20270101_01/scorecard.json`。 本轮**NOT RUN / NOT RUN**。本轮优先三线新假设与逾期A3/HK5联接；未分配新机制回测，既有方向维持停止/待实现，不能用同步/旧窗口充配额。 同截止关键指标与差值见本轮scorecard；未跑不覆盖原结论。

### 本轮候选 ID 与命令

候选/参照：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`。以下仅补缺或NOT RUN的精确恢复输入，不计新实验；复现前复制runner至新唯一目录并调整输出，保留本轮冻结证据；归档ID仅诊断，不恢复active。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --end-date 2026-12-31 --sample-tags since_2025_01,since_2026_01 --only-base-ids core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly,core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5
```

### 下一轮 focus 提示

`short_window_breakout`：只竞争2025/2026两窗。下一轮先复核周频回踩与月度两股篮子的实际风险阶段/费用归因；本轮共享估值修复影响未独立验证的结果不进正式跨窗赢家。不新增相邻topN。 相比上轮：该路径本轮未推进，继续而非假称落实；下一轮按逾期排序。 未实现ID保持null。中窗CAGR下降>3pp、DD恶化>5pp或Sharpe下降>0.3不得promote，独立OOS/费用/容量缺失最多观察。

### Focus 候选池

- `short_window_breakout`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；只用于明确机制诊断，不授权邻值扩参。
- `short_window_momentum`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；只用于明确机制诊断，不授权邻值扩参。
- `concentration_risk`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；只用于明确机制诊断，不授权邻值扩参。
- `turnover_cost`：`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`、`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`；只用于明确机制诊断，不授权邻值扩参。

证据：`results/research/iteration_20270102_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270102.md`。新增正式active/evict/archive均0；旧归档状态保持，历史快照保留。
