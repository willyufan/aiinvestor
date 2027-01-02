# A股 Path 7 暴跌适应与防守杠铃研究计划

## 2026-08-12 首轮（端点 2026-08-11）

### 上一轮候选与结果摘要

- 新建独立 Path 7，先验证现金 + Path 3 周频进攻 sleeve。`cash70_weekly30_v1` 五窗口 MaxDD 为 `-9.75%/-8.68%/-8.37%/-7.41%/-7.40%`，但 2020 CAGR 仅 `0.98%`、2026 CAGR `-4.67%`，`reject`；`cash50_weekly50_v2` 回撤放大且 2026 CAGR `-6.92%`，`reject`。假设“长期高现金本身可成为可投资防守路径”不成立。
- `cash50_static_fast_pulse_v3` 将慢趋势压仓移除，常态50%进攻、快跌时15%；五窗口 MaxDD 约 `-11.35%/-10.94%/-10.19%/-7.91%/-7.90%`，但 2020 CAGR仅 `2.50%`、2026 `-1.40%`。判定 `keep_watch`：进入 active 观察位，不是强稳定 winner；其价值是证明动态脉冲优于长期低仓，但现金并非足够好的防守资产。v1/v2 从 active 移除并保留历史快照；Path 7 未进入 A股 Path1-4 winner / robust / tracked 体系。

### 本轮候选 ID 与命令

- IDs：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`、`...cash50_weekly50_fast_combined_v2_defbar`、`...cash50_static_fast_pulse_v3_defbar`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-base-ids core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar,core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_weekly50_fast_combined_v2_defbar,core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`；scorecard：`results/research/a_share/crash_resilience_scorecard_20260812.json`。

### 下一轮 focus 提示

- 下一轮把现金防守腿替换为可交易的质量/低波防守篮子，再与 20%-30% Path 3 周频进攻 sleeve 组合；先确保防守腿自身 since_2020 / since_2023 CAGR 为正，再验证 2026 7月 MaxDD。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-base-ids core_explore_80_20_equal_weight_winner_core__path7_quality_lowvol70_weekly30_fast_pulse_v4_defbar,core_explore_80_20_equal_weight_winner_core__path7_quality_lowvol60_weekly40_fast_pulse_v5_defbar`（需先实现双 sleeve 权重合成）。

### Focus 候选池

- `defensive_sleeve`：`quality_lowvol70_weekly30_v4`、`quality_lowvol60_weekly40_v5`；`crash_pulse`：`pulse15_1w_v4`、`pulse25_1w_v5`。
- `recovery_control`：`immediate_recovery_v4`、`two_week_recovery_v5`；`capacity_cost`：`quality_top20_equal_v4`、`quality_top30_capped_v5`。

## 2026-12-29 本轮记录 · ashare_path7

### 上一轮候选与结果摘要

最近可确认研究日期来自历史报告；表内日期为证据下界，非日更同步日期。 NOT RUN：本轮优先完成三线预登记机制验证；未分配本路径回测预算。同步/覆盖完整不算实跑。
评分卡：`results/research/iteration_20261229_01/scorecard.json`；逐线记录：`path_inventory.json`。未运行路径不得复用其他路径结果。

### 本轮候选 ID 与命令

冻结诊断候选：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`。

```sh
NOT RUN；恢复命令（仅在有新证据/新增端点时执行）：
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --end-date 2026-12-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-base-ids core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar,core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar
```

### 下一轮 focus 提示

`defensive_sleeve`：停止新增相邻参数，改为固定候选的风险阶段、持仓、费用或容量诊断；无新结构证据不重复回测。 预期只在同截止、同窗口、同成本下产生新解释；若优势仅单股/单阶段或仍触发3pp/5pp/0.3护栏，停止该机制。未实现项先实现并验收，不将回放当新增实验。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --end-date 2026-12-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-base-ids core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar,core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar
```

### Focus 候选池

以下是已有ID的诊断对照池，不是允许复活reject或相邻扩参；各focus在固定股票/权重/阶段/成本维度取相应审计，新增结构先写假设。
- `defensive_sleeve`：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`。
- `crash_pulse`：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`。
- `recovery_control`：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`。
- `capacity_cost`：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`。

explore universe保留定义与历史；本轮不扩active池。HK entry10归档1条，其它无新evict；Path7旧计划中的未实现质量防御腿需先实现与验收，不能当作已注册命令。

## 2026-12-30 本轮记录 · ashare_path7

### 上一轮候选与结果摘要

`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`：**reject**；完整同窗指标/差值在本轮scorecard。 上轮承诺落实及相对上轮变化：旧现金/脉冲机制新端点确认失败；v3中窗CAGR1.24%/0.93%、2026 -0.26%，reject，停止现金比例/脉冲邻值。兑现最久未跑轮换。下一轮先实现质量低波防守腿+冻结30%周频进攻的双sleeve独立runner；先验防守腿2020/2023 CAGR为正，再验五窗DD与收益代价。未实现，不能给虚构ID回测命令。

### 本轮候选 ID 与命令

候选/参照：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20261230_01/replay_path7_fixed.py
```

### 下一轮 focus 提示

`defensive_sleeve`：旧现金/脉冲机制新端点确认失败；v3中窗CAGR1.24%/0.93%、2026 -0.26%，reject，停止现金比例/脉冲邻值。兑现最久未跑轮换。下一轮先实现质量低波防守腿+冻结30%周频进攻的双sleeve独立runner；先验防守腿2020/2023 CAGR为正，再验五窗DD与收益代价。未实现，不能给虚构ID回测命令。 相同截止/窗口/成本比较；涉及未实现结构先写实现与验收，不把当前恢复命令冒充新实验。支持/否定：中窗CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即不得晋级；若仅个股/单阶段贡献支持，保留观察，重复无改善停止。下一步诊断输入的恢复命令：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20261230_01/replay_path7_fixed.py
```

### Focus 候选池

本轮不扩active；以下既有候选按focus执行对应信号/风险/成本诊断。规划中的质量防守腿/冻结订单约束尚未实现，不能直接调用不存在ID。
- `defensive_sleeve`：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`；验证任务：旧现金/脉冲机制新端点确认失败；v3中窗CAGR1.24%/0.93%、2026 -0.26%，reject，停止现金比例/脉冲邻值。兑现最久未跑轮换。下一轮先实现质量低波防守腿+冻结30%周频进攻的双sleeve独立runner；先验防守腿2020/2023 CAGR为正，再验五窗DD与收益代价。未实现，不能给虚构ID回测命令。
- `crash_pulse`：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`；验证任务：旧现金/脉冲机制新端点确认失败；v3中窗CAGR1.24%/0.93%、2026 -0.26%，reject，停止现金比例/脉冲邻值。兑现最久未跑轮换。下一轮先实现质量低波防守腿+冻结30%周频进攻的双sleeve独立runner；先验防守腿2020/2023 CAGR为正，再验五窗DD与收益代价。未实现，不能给虚构ID回测命令。
- `recovery_control`：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`；验证任务：旧现金/脉冲机制新端点确认失败；v3中窗CAGR1.24%/0.93%、2026 -0.26%，reject，停止现金比例/脉冲邻值。兑现最久未跑轮换。下一轮先实现质量低波防守腿+冻结30%周频进攻的双sleeve独立runner；先验防守腿2020/2023 CAGR为正，再验五窗DD与收益代价。未实现，不能给虚构ID回测命令。
- `capacity_cost`：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`；验证任务：旧现金/脉冲机制新端点确认失败；v3中窗CAGR1.24%/0.93%、2026 -0.26%，reject，停止现金比例/脉冲邻值。兑现最久未跑轮换。下一轮先实现质量低波防守腿+冻结30%周频进攻的双sleeve独立runner；先验防守腿2020/2023 CAGR为正，再验五窗DD与收益代价。未实现，不能给虚构ID回测命令。

没有新active/evict；reject停止同形扩参并保留历史；HK entry10和A3 hold0仍archive。正式window winner/robust/tracked角色不变。

## 2026-12-31 本轮记录 · ashare_path7

### 上一轮候选与结果摘要

**NOT RUN**；本轮保留三线探索与最久未跑Path4/HK1/3，未为本路径分配新增机制订单；A1 cohort/Path2补缺不计探索。 本轮兑现/调整：旧现金/脉冲机制新端点确认失败；v3中窗CAGR1.24%/0.93%、2026 -0.26%，reject，停止现金比例/脉冲邻值。兑现最久未跑轮换。下一轮先实现质量低波防守腿+冻结30%周频进攻的双sleeve独立runner；先验防守腿2020/2023 CAGR为正，再验五窗DD与收益代价。未实现，不能给虚构ID回测命令。

### 本轮候选 ID 与命令

候选/参照：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`。以下为恢复/诊断命令，不计新增实验；复现前改用新唯一output-dir，保留本轮快照。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20261230_01/replay_path7_fixed.py
```

### 下一轮 focus 提示

`defensive_sleeve`：旧现金/脉冲机制新端点确认失败；v3中窗CAGR1.24%/0.93%、2026 -0.26%，reject，停止现金比例/脉冲邻值。兑现最久未跑轮换。下一轮先实现质量低波防守腿+冻结30%周频进攻的双sleeve独立runner；先验防守腿2020/2023 CAGR为正，再验五窗DD与收益代价。未实现，不能给虚构ID回测命令。 先固定截止/窗口/成本/可见性，再验证；CAGR损失>3pp、DD恶化>5pp或Sharpe下降>0.3不得晋级。未实现机制先实现PIT/同目标集合/资金/NAV验收，不创建虚构可执行ID。无独立OOS/成本/容量证据最多keep_watch；连续三轮无信息增量停止邻值扩参。

### Focus 候选池

- `defensive_sleeve`：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`；固定此二者做该focus的机制诊断，非新增相邻参数授权。

完整证据：`results/research/iteration_20261231_01/scorecard.json`、`path_inventory.json`。无新增active/evict/archive；reject停止同形搜索并保留历史定义。

## 2027-01-01 本轮记录 · ashare_path7 · 20270101_01

### 上一轮候选与结果摘要

上轮状态NOT RUN，最后有效实跑2026-12-30。 上轮候选/参照`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar` / `core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`，判定`NOT RUN`；关键证据与原待办：旧现金/脉冲机制新端点确认失败；v3中窗CAGR1.24%/0.93%、2026 -0.26%，reject，停止现金比例/脉冲邻值。兑现最久未跑轮换。下一轮先实现质量低波防守腿+冻结30%周频进攻的双sleeve独立runner；先验防守腿2020/2023 CAGR为正，再验五窗DD与收益代价。未实现，不能给虚构ID回测命令。 本轮 **NOT RUN / NOT RUN**。本轮预算用于国产AI风险校准、A5事件与HK4/6配权结构，未实现该路径新机制；保留下一实现任务，不以同步充数。 原始数据、scorecard及相对上轮调整见本轮报告；历史定义不删除。

### 本轮候选 ID 与命令

候选/参照：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`。下列为本轮诊断/补缺或未运行的恢复输入命令，不充作探索。复现前复制本轮脚本及冻结配置至新的唯一运行目录并调整输出路径，不覆盖冻结证据。HK新ID仅在隔离runner内存注册，不能直接传正式backtest入口。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20261230_01/replay_path7_fixed.py
```

### 下一轮 focus 提示

`defensive_sleeve`：旧现金/脉冲机制新端点确认失败；v3中窗CAGR1.24%/0.93%、2026 -0.26%，reject，停止现金比例/脉冲邻值。兑现最久未跑轮换。下一轮先实现质量低波防守腿+冻结30%周频进攻的双sleeve独立runner；先验防守腿2020/2023 CAGR为正，再验五窗DD与收益代价。未实现，不能给虚构ID回测命令。 未实现候选先完成实现和验收，candidate_id=null，不编造命令。2020/2023 CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即禁止晋级；新机制的预登记支持条件未达到也不算支持。缺独立OOS/完整费用/容量最多观察，连续3轮无实质改善停止相邻扩参。

### Focus 候选池

- `defensive_sleeve`：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`；以此二者做明确机制诊断/参照，不授权邻值扫参。

证据：`results/research/iteration_20270101_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270101.md`。正式active/evict/archive新增均0；HK5无效干预仅归档本轮研究定义，不改正式弱观察位。

## 2027-01-02 本轮记录 · ashare_path7 · 20270102_01

### 上一轮候选与结果摘要

上轮候选/参照`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar` / `core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`，状态NOT RUN、判定NOT RUN，证据`results/research/iteration_20270101_01/scorecard.json`。 本轮**NOT RUN / NOT RUN**。本轮优先三线新假设与逾期A3/HK5联接；未分配新机制回测，既有方向维持停止/待实现，不能用同步/旧窗口充配额。 同截止关键指标与差值见本轮scorecard；未跑不覆盖原结论。

### 本轮候选 ID 与命令

候选/参照：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`。以下仅补缺或NOT RUN的精确恢复输入，不计新实验；复现前复制runner至新唯一目录并调整输出，保留本轮冻结证据；归档ID仅诊断，不恢复active。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20261230_01/replay_path7_fixed.py
```

### 下一轮 focus 提示

`defensive_sleeve`：旧现金/脉冲机制新端点确认失败；v3中窗CAGR1.24%/0.93%、2026 -0.26%，reject，停止现金比例/脉冲邻值。兑现最久未跑轮换。下一轮先实现质量低波防守腿+冻结30%周频进攻的双sleeve独立runner；先验防守腿2020/2023 CAGR为正，再验五窗DD与收益代价。未实现，不能给虚构ID回测命令。 相比上轮：该路径本轮未推进，继续而非假称落实；下一轮按逾期排序。 未实现ID保持null。中窗CAGR下降>3pp、DD恶化>5pp或Sharpe下降>0.3不得promote，独立OOS/费用/容量缺失最多观察。

### Focus 候选池

- `defensive_sleeve`：`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`、`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`；只用于明确机制诊断，不授权邻值扩参。

证据：`results/research/iteration_20270102_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270102.md`。新增正式active/evict/archive均0；旧归档状态保持，历史快照保留。
