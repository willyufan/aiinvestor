# 沪港通 Path 2 研究计划

## 2026-10-13T01:29:50.071355+08:00 hkconnect_path2

### 上一轮候选与结果摘要

上轮记录：[{"candidate_id": "hkconnect_path2_mechanism_20261008_manual", "decision": "reject", "evidence": "results/research/a_share/research_iteration_scorecard_20261010.json", "key_delta": {"since_2020_01": {"cagr": 0.030396090000000014, "sharpe_ratio": 0.16414242, "max_drawdown": -0.05031298000000001, "average_annual_turnover": -0.4816295300000002, "cumulative_trading_cost": 0.00603969}, "since_2023_01": {"cagr": 0.02330762, "sharpe_ratio": 0.23838939999999997, "max_drawdown": 0.04256493, "average_annual_turnover": -0.4371323699999996, "cumulative_trading_cost": 0.0008627100000000026}}}, {"candidate_id": "hkconnect_path2_theme_hybrid_control_20261010", "decision": "reject", "evidence": "results/research/a_share/research_iteration_scorecard_20261010.json", "key_delta": {"since_2020_01": {"cagr": -0.018768420000000008, "sharpe_ratio": -0.07026900999999997, "max_drawdown": 0.007641210000000009, "average_annual_turnover": -0.002894999999999648, "cumulative_trading_cost": -0.0038073299999999977}, "since_2023_01": {"cagr": -0.01598363, "sharpe_ratio": -0.043027089999999935, "max_drawdown": 0.007641210000000009, "average_annual_turnover": 0.015588640000000709, "cumulative_trading_cost": -0.0009672399999999977}}}, {"candidate_id": "hkconnect_path2_fixed_cohort_base_20261012", "decision": "reject", "evidence": "results/research/a_share/research_iteration_scorecard_20261012.json", "key_delta": {"since_2020_01": {"cagr": -0.017150739999999998, "sharpe_ratio": -0.05957807999999998, "max_drawdown": 0.01105449, "average_annual_turnover": -0.05819899000000017, "cumulative_trading_cost": -0.003924669999999998}, "since_2023_01": {"cagr": -0.013777330000000004, "sharpe_ratio": -0.026877810000000002, "max_drawdown": 0.01565314000000001, "average_annual_turnover": -0.05545318999999971, "cumulative_trading_cost": -0.001070309999999998}}}]；最近三轮证据见10/09、10/10、10/12 scorecard。当前参照 `hkconnect_path2_theme_entry11_20261007`。 五窗当前CAGR：since_2017_01 13.40%（2026-10-12）, since_2020_01 17.65%（2026-10-12）, since_2023_01 22.53%（2026-10-12）, since_2025_01 36.80%（2026-10-12）, since_2026_01 14.67%（2026-10-12）。

### 本轮候选 ID 与命令

取消base/hybrid比例族；冻结entry10/entry11。近窗不同实际持仓段主导，下一轮先检查03328/00857贡献跨年度与入口/退出事件，不做事后股票过滤。

`hkconnect_path2_theme_entry10_20261006`：keep_watch；中窗CAGR落后2.05/1.49pp，近窗高2.60pp；跨窗收益晋级假设不支持，近窗贡献主要来自独有持仓段，保留观察但不扩entry参数。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --only-strategy-ids hkconnect_path2_theme_entry10_20261006,hkconnect_path2_theme_entry11_20261007 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-10-12 --output-dir results/research/hkconnect/experiments/executed_20261013
```

### 下一轮 focus 提示

取消base/hybrid比例族；冻结entry10/entry11。近窗不同实际持仓段主导，下一轮先检查03328/00857贡献跨年度与入口/退出事件，不做事后股票过滤。

第一条可执行命令：

```sh
.venv/bin/python -c 'import json; s=json.load(open("results/research/a_share/research_iteration_scorecard_20261013.json")); print(json.dumps(s["executed_attribution"]["hkconnect_path2"], ensure_ascii=False, indent=2))'
# 在新结构诊断通过前只读贡献；冻结回放命令见本轮候选段。
```

下一轮实现任务、验收、证伪与停止规则见本轮scorecard.next_priority；没有新策略ID，先实现诊断，条件回放不计为承诺新增。

### Focus 候选池

explore保留历史，active不扩张；reject/archive只作显式冻结诊断，不因rotation复活常规刷新。

- `high_return_monthly`：`hkconnect_path2_theme_entry10_20261006`, `hkconnect_path2_theme_entry11_20261007`, `hkconnect_path2_fixed_cohort_base_20261012`；仅在该focus有可证伪新证据时探索。
- `biweekly_breakout`：`hkconnect_path2_theme_entry10_20261006`, `hkconnect_path2_theme_entry11_20261007`, `hkconnect_path2_fixed_cohort_base_20261012`；仅在该focus有可证伪新证据时探索。
- `elasticity_cost_control`：`hkconnect_path2_theme_entry10_20261006`, `hkconnect_path2_theme_entry11_20261007`, `hkconnect_path2_fixed_cohort_base_20261012`；仅在该focus有可证伪新证据时探索。

证据：`results/research/a_share/research_iteration_scorecard_20261013.json`；未执行回放、历史复核和同步均不冒充新增。


## 2026-10-12T01:22:55.151898+08:00 沪港通 Path2

### 上一轮候选与结果摘要

`hkconnect_path2_theme_hybrid_control_20261010` reject；`hkconnect_path2_mechanism_20261008_manual` reject。10/10未实跑的路径仍引用10/09历史证据，不计本轮实验。

### 本轮候选 ID 与命令

`hkconnect_path2_fixed_cohort_base_20261012`：new_fixed_cohort_weight_ablation，五窗同10/09，reject。严格固定父目标集合/目标敞口/截断前排名母体后，相对entry10中窗仅+0.33/+0.11pp，2026低1.49pp；未满足各增1pp。正式entry11中窗低1.72/1.38pp，reject，不做配权比例搜索。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_hk_fixed_cohort.py --output-dir results/research/hkconnect/experiments/fixed_cohort_20261012 --end-date 2026-10-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --reference-id hkconnect_path2_theme_entry11_20261007 --only-strategy-ids hkconnect_path2_theme_entry10_20261006,hkconnect_path2_fixed_cohort_base_20261012,hkconnect_path2_theme_entry11_20261007
```

正式window winner/robust/tracked身份未变；无新active/evict/archive，新HK仅隔离runner进程定义。历史快照保留。

### 下一轮 focus 提示

固定父目标集合base配权收益条件未满足则停止此配权族；转entry10/entry11的2026股票贡献，不以短窗增益复活权重扫描。

下一轮第一条可执行命令（诊断或精确补缺；固定端点无新假设不重复回测）：

```sh
.venv/bin/python scripts/strategy_phase_attribution.py --backtest-root results/research/hkconnect/experiments/fixed_cohort_20261012 --candidate-id hkconnect_path2_fixed_cohort_base_20261012 --reference-id hkconnect_path2_theme_entry10_20261006 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-10-09 --output-json results/research/a_share/research_iteration_hk_attribution_next.json
```

最高优先实现任务、验收与证伪条件：见本轮scorecard.next_priority及研究报告；先完成逐日实际股票贡献重构，不把不存在的策略ID写成执行命令。

### Focus 候选池

explore保留历史/诊断定义；active/watchlist不增加。已reject配置仅作冻结归因对照，不能因轮换复活。

- `high_return_monthly`：`hkconnect_path2_theme_entry10_20261006`、`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_fixed_cohort_base_20261012`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `biweekly_breakout`：`hkconnect_path2_theme_entry10_20261006`、`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_fixed_cohort_base_20261012`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `elasticity_cost_control`：`hkconnect_path2_theme_entry10_20261006`、`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_fixed_cohort_base_20261012`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。

证据：`results/research/a_share/research_iteration_scorecard_20261012.json`；历史阶段诊断单列，不计新回测。

## 2026-10-10T01:20:51.572988+08:00 沪港通 Path2

### 上一轮候选与结果摘要

`hkconnect_path2_mechanism_20261008_manual` reject。按真实scorecard判定；旧plan顶部的手动轮reject标签不覆盖10/09资金修复后结论。

### 本轮候选 ID 与命令

- `hkconnect_path2_theme_hybrid_control_20261010` reject；冻结entry10只换既有hybrid，预期2020/2023净CAGR各增1pp、2026损失不超过2pp并保住稳定性；正式参照为本轮实际entry11。；相对entry10中窗仅+0.17/-0.11pp，换手与成本略升；不满足预登记，不把相对较弱父策略小幅改善当晋级。停止混合比例探索。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_hybrid_control_20261010,hkconnect_path2_theme_entry10_20261006,hkconnect_path2_mechanism_20261008_manual
```

- `hkconnect_path2_mechanism_20261008_manual` reject；同截止日复核完全base对照，区分hybrid结果与中窗收益/近窗损失的既有风险收益折衷。；相对当前entry11 2020 MaxDD恶化5.03pp、2026净CAGR低10.55pp；保持reject，不继续此配权族。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_hybrid_control_20261010,hkconnect_path2_theme_entry10_20261006,hkconnect_path2_mechanism_20261008_manual
```

### 下一轮 focus 提示

guard focus `high_return_monthly`；停止hybrid比例扩张；下一轮先实现固定父策略目标股票集合、仅调整集合内权重的隔离runner，区分配权与持仓路径混杂。

```sh
.venv/bin/python -c 'import json; s=json.load(open('"'"'results/research/a_share/research_iteration_scorecard_20261010.json'"'"')); print(json.dumps(s['"'"'hk_model_set_diagnostic'"'"'],ensure_ascii=False,indent=2))'
```

晋级禁止使用未齐窗口；固定端点无新假设不重复回测。无新active/evict/archive。

### Focus 候选池

两层口径：explore保留诊断定义，active/watchlist不增加。下列为具体冻结诊断对照；已reject配置仅作机制归因/成本敏感性基线，不能复活为新候选。未实现候选先做实现验收。

- `high_return_monthly`：`hkconnect_path2_theme_entry10_20261006`、`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_theme_hybrid_control_20261010`；先验该focus的信号/状态/成本来源。
- `biweekly_breakout`：`hkconnect_path2_theme_entry10_20261006`、`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_theme_hybrid_control_20261010`；先验该focus的信号/状态/成本来源。
- `elasticity_cost_control`：`hkconnect_path2_theme_entry10_20261006`、`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_theme_hybrid_control_20261010`；先验该focus的信号/状态/成本来源。

下一轮隔离fixed-cohort runner尚未实现；实现任务、同日五窗支持/证伪与停止规则见本轮scorecard.next_priority.hkconnect。不把计划ID写成可执行命令。

## 2026-10-09 资金修复后机制确认 2026-10-09T02:49:05.774972+08:00

### 上一轮候选与结果摘要

- `hkconnect_path2_mechanism_20261008_manual`：reject；此前资金约束阻断，收益差只诊断；本轮同配置资金修复后验证，详情见20261008_manual与本轮scorecard。

### 本轮候选 ID 与命令

- `hkconnect_path2_mechanism_20261008_manual`：corrected_engine_parameter_confirmation；reject；2020/2023 CAGR差 +5.11/+3.87pp；中窗正式参照护栏失守。 当前引擎数值未达到预登记统计条件。
```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_mechanism_20261008_manual,hkconnect_path1_biweekly_hybrid,hkconnect_path2_mechanism_20261008_manual,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7
```

### 下一轮 focus 提示与第一条命令

- hkconnect_path2 focus `high_return_monthly`：完全base配权已触发2020 MaxDD护栏，停止此形态。下一轮先验hybrid实际公式，再实现一项冻结entry10的隔离hybrid对照；新ID尚未实现，不写执行命令；先执行现有gross/net诊断。 当前正式身份保持；指标/详情更新；无新增active或evict。
```sh
.venv/bin/python -c "import json; s=json.load(open('results/research/a_share/research_iteration_scorecard_20261009.json')); print(json.dumps(s['hk2_gross_net_attribution'],ensure_ascii=False,indent=2))"
```

- 下一轮最高优先级：`hkconnect_path2_theme_hybrid_control_20261010`尚未实现，只是设计。下一轮先实现冻结entry10配置、只把signal配权换成既有hybrid映射的一项隔离对照；先确认实际hybrid公式与归一化，不继续entry/hold/caution相邻搜索。
- 实现验收：['注册隔离hybrid配置，不加入自动active；保留原base消融和正式signal父策略', '验收只改weight_mode、实际池/持仓/风控/成本/信号同源，五窗同截止日并检查资金恒等式', '实现后才写含新ID的可执行回测命令；当前只提供已实现对照命令']
- 预期/证伪/停止：若风险收益折衷来自配权，hybrid应保存一部分中窗增量，同时修复2020回撤与2026gross缺口。2020/2023任一CAGR下降>3pp、MaxDD恶化>5pp或Sharpe下降>0.3即reject；另外2026净CAGR落后父策略>2pp，或中窗净增不足1pp，不支持该机制。这项有明确对照依据的hybrid验证若仍破坏中窗或近窗，停止当前配权族，转持仓收益归因，不扫描更多混合比例。
```sh
.venv/bin/python -c "import json; s=json.load(open('results/research/a_share/research_iteration_scorecard_20261009.json')); print(json.dumps(s['hk2_gross_net_attribution'],ensure_ascii=False,indent=2))"
```

### Focus 候选池

旧扩参池保留为历史；本轮把各focus映射为两个具体冻结配置的机制/成本诊断对照，非继续相邻扩参。轮换时须先完成该focus的诊断验收；有新可证伪依据才设计下一项，不能为了配额复活reject。

- hkconnect_path2 `high_return_monthly`：`hkconnect_path2_mechanism_20261008_manual`、`hkconnect_path2_theme_entry10_20261006`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path2 `biweekly_breakout`：`hkconnect_path2_mechanism_20261008_manual`、`hkconnect_path2_theme_entry10_20261006`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path2 `elasticity_cost_control`：`hkconnect_path2_mechanism_20261008_manual`、`hkconnect_path2_theme_entry10_20261006`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。

证据与收轮反思见本轮报告和scorecard。

## 2026-10-08 手动反思轮：机制诊断与停止无效扩参

### 上一轮候选与结果摘要

- 沪港通 Path2：`hkconnect_path2_theme_hold7_20261008` reject。旧首命令取消/延后，原因是需要区分机制和执行混杂。

### 本轮候选 ID 与命令

- `hkconnect_path2_mechanism_20261008_manual` reject；冻结path2_theme排序、持仓与风控，仅改变权重映射signal→base；验证信号强度配权/市值混合的收益与换手贡献。 父策略假设支持=False；正式角色不变。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_mechanism_20261008_manual,hkconnect_path1_biweekly_hybrid,hkconnect_path2_mechanism_20261008_manual,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7
```


### 下一轮 focus 提示与第一条命令

- 沪港通 Path2：先执行机制/资金/成本归因，停止无依据的相邻扩参；任何新ID先实现并预登记支持/证伪条件。

```sh
.venv/bin/python -c 'import pandas as pd; d=pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path2_mechanism_20261008_manual__since_2023_01/turnover.csv'"'"'); print(d.groupby(d.get('"'"'event_type'"'"',pd.Series('"'"'rebalance'"'"',index=d.index))).two_way_turnover.agg(['"'"'count'"'"','"'"'sum'"'"','"'"'mean'"'"']))'
```

### Focus 候选池

既有focus池保留；本轮追加的是已实现的诊断对照池，不宣称诊断命令是新增回测。

- hkconnect_path2 `high_return_monthly`：`hkconnect_path2_mechanism_20261008_manual`、`hkconnect_path2_theme_entry10_20261006`；先归因后决定继续/停止，不默认扩大active池。

反思与证据见 `docs/research_iteration_20261008.md` 手动轮与 `results/research/a_share/research_iteration_scorecard_20261008_manual.json`；新增预算12、coverage另计、正式身份冻结。


## 2026-10-08 迭代：12个真实新参数实验

### 上一轮候选与结果摘要

- hkconnect_path2：`hkconnect_path2_breakout_cashoff_monthly` reject; `hkconnect_path2_theme_entry11_20261007` keep_watch。上轮完整指标见 research_iteration_scorecard_20261007.json。

### 本轮候选 ID 与命令

- `hkconnect_path2_theme_hold7_20261008`，new_parameter，`reject`。假设：相对当前robust只改月频主题持仓6→7只，检验中窗稳健性与2026弹性；停止只改买入分位。

- 参数变化：`{"max_holdings": {"candidate": 7, "reference": 6}}`。

- 2020/2023 CAGR差 -1.17/-4.73pp，MaxDD差 +2.47/+2.47pp；2020/2023触发稳定性阈值，停止同形扩参。 假设验证支持：False。

- window winner/robust/tracked变化：False；停止同形扩参；新HK reject退出active保留历史定义。

已执行完整五窗增量命令（候选与同端点参照）：

```sh

AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_hold16_20261008,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_hold7_20261008,hkconnect_path2_theme_entry11_20261007,hkconnect_path3_theme_hold6_20261008,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_liquidity_hold14_20261008,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_pullback_hold28_20261008,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_hold30_20261008,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7

```

- 本轮开局artifact robust已是entry11（前次缓存刷新建立）；以当前真实身份作参照，不把夜间机械换位算本轮promote。

- Path2 blocking 592/832需优先精确增量修复，故预算按规则回落到12（A股5/HK7），未达常规24–36；补缺20-ID与既有事件复核另计。全部12目标path都有review/设计/首命令，Path5只复核已审计篮子。

- explore保留历史定义；A股active不扩张，HK新增前按五窗最差minCAGR各淘汰1个；本轮reject退出刷新、历史不删。

### 下一轮 focus 与第一条命令

- hkconnect_path2 focus `high_return_monthly`：检验中窗净收益、回撤及换手；下一轮第一条竞争命令：

```sh

AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_breakout_concentrated_monthly,hkconnect_path2_breakout_monthly,hkconnect_path2_theme_entry11_20261007

```

### Focus 候选池

- hkconnect_path2 `high_return_monthly`：`hkconnect_path2_breakout_concentrated_monthly`、`hkconnect_path2_breakout_monthly`。
- hkconnect_path2 `biweekly_breakout`：`hkconnect_path2_breakout_concentrated_biweekly`、`hkconnect_path2_breakout_concentrated_monthly`。
- hkconnect_path2 `elasticity_cost_control`：`hkconnect_path2_breakout_concentrated_biweekly`、`hkconnect_path2_breakout_concentrated_monthly`。

## 2026-10-07 迭代：12个新参数与15个首次形态确认

### 上一轮候选与结果摘要

- hkconnect_path2 上轮：`hkconnect_path2_breakout_cashoff_biweekly` reject；`hkconnect_path2_theme_entry10_20261006` keep_watch。上一轮细项见 research_iteration_scorecard_20261006.json。

- `hkconnect_path2_breakout_cashoff_monthly`：`reject`；2020/2023 CAGR差 -4.26/-6.22pp，MaxDD差 -23.86/-8.68pp。2020/2023触发稳定性阈值，停止同形扩参。

- `hkconnect_path2_theme_entry11_20261007`：`keep_watch`；2020/2023 CAGR差 +2.00/+1.40pp，MaxDD差 +0.17/-1.29pp。稳定性阈值通过，但净改善、成本或近窗仍需确认。

### 本轮候选 ID 与命令

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay,hkconnect_path1_biweekly_hybrid,hkconnect_path2_breakout_cashoff_monthly,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_caution74_20261007,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_entry11_20261007,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_theme_caution88_20261007,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_liquidity_entry13_20261007,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_frozen_caution12_20261007,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_caution78_20261007,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_defensive_caution58_20261007,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- `hkconnect_path2_breakout_cashoff_monthly`（parameter_confirmation）假设：相对正式robust确认hkconnect_path2_breakout_cashoff_monthly形态；按high_return_monthly检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"risk_caution_exposure": {"candidate": 0.7, "reference": 0.9}, "risk_off_exposure": {"candidate": 0.0, "reference": 0.65}, "risk_off_rule": {"candidate": "and", "reference": "or"}, "sell_exit_percentile": {"candidate": 0.22, "reference": 0.18}, "signal_family": {"candidate": "path2_breakout", "reference": "path2_theme"}, "weight_cap": {"candidate": 0.28, "reference": 0.25}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 明确参数差异：{"risk_caution_exposure": {"candidate": 0.7, "reference": 0.9}, "risk_off_exposure": {"candidate": 0.0, "reference": 0.65}, "risk_off_rule": {"candidate": "and", "reference": "or"}, "sell_exit_percentile": {"candidate": 0.22, "reference": 0.18}, "signal_family": {"candidate": "path2_breakout", "reference": "path2_theme"}, "weight_cap": {"candidate": 0.28, "reference": 0.25}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- `hkconnect_path2_theme_entry11_20261007`（new_parameter）假设：相对当前robust只改买入分位10→11%，检验入口广度而非继续cap扩参。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.11, "reference": 0.1}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：部分支持，仍需成本/近窗复核。

- 因Path2覆盖阻断618/832，将本轮竞争预算收缩至12个新参数+15个首次形态确认+1历史复核（A股14/HK14）；20补缺IDs、参照与事件复核另计。新参数与既有探索形态分开计数，补缺/历史复核不计有效新增；判定和身份变化以本轮scorecard为准。

- 开局当前artifact的robust为entry10（2026-10-06缓存刷新已换位）；本轮以开局实际身份作同窗参照，既有entry09晋级历史不冒充本轮变化。

- explore universe保留定义和历史；active/watch按本轮判定管理，reject/归档记录详见本轮scorecard；保留定义与历史，不扩大active池。

- 正式身份变化：[]；其余window winner/robust/tracked身份未变。

### 下一轮 focus 与第一条命令

- hkconnect_path2 focus `high_return_monthly`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_entry11_20261007,hkconnect_path2_breakout_concentrated_biweekly,hkconnect_path2_theme_entry10_20261006`。

### Focus 候选池

- hkconnect_path2 `high_return_monthly`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_breakout_concentrated_biweekly`。
- hkconnect_path2 `biweekly_breakout`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_breakout_concentrated_biweekly`。
- hkconnect_path2 `elasticity_cost_control`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_breakout_concentrated_biweekly`。

## 2026-10-06 迭代：2个新参数与18个形态确认

### 上一轮候选与结果摘要

- hkconnect_path2 上轮：`hkconnect_path2_breakout_balanced_biweekly` reject；`hkconnect_path2_theme_entry09_20261005` promote。上一轮细项见 research_iteration_scorecard_20261005.json。

- `hkconnect_path2_breakout_cashoff_biweekly`：`reject`；2020/2023 CAGR差 -16.90/-20.57pp，MaxDD差 -36.21/-19.13pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path2_theme_entry10_20261006`：`keep_watch`；2020/2023 CAGR差 +0.89/+2.44pp，MaxDD差 +1.07/-0.18pp。稳定性阈值通过，但净改善、成本或近窗仍需确认。

### 本轮候选 ID 与命令

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_cashoff_weekly_overlay,hkconnect_path1_biweekly_hybrid,hkconnect_path2_breakout_cashoff_biweekly,hkconnect_path2_theme_entry09_20261005,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff45_turnover8_exit42,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v14_sleeve_rebalance,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v15_sleeve_rebalance`。

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_entry10_20261006,hkconnect_path2_theme_entry09_20261005`。

- `hkconnect_path2_breakout_cashoff_biweekly`（parameter_confirmation）假设：相对正式robust确认hkconnect_path2_breakout_cashoff_biweekly形态；按high_return_monthly检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.1, "reference": 0.09}, "rebalance_frequency": {"candidate": "biweekly", "reference": "monthly"}, "risk_caution_exposure": {"candidate": 0.7, "reference": 0.9}, "risk_off_exposure": {"candidate": 0.0, "reference": 0.65}, "risk_off_rule": {"candidate": "and", "reference": "or"}, "sell_exit_percentile": {"candidate": 0.22, "reference": 0.18}, "signal_family": {"candidate": "path2_breakout", "reference": "path2_theme"}, "weight_cap": {"candidate": 0.28, "reference": 0.25}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- `hkconnect_path2_theme_entry10_20261006`（new_parameter）假设：相对正式robust entry09只将买入分位9%扩大至10%；预期提升中窗CAGR，检查回撤、成本、2026和多窗稳定性，任一护栏失守即reject。 实际验证：部分支持，仍需成本/近窗复核。

- 因Path2覆盖阻断642/832，将本轮竞争预算收缩至2个新参数+18个确认（A股10/HK10，其中4已有近期scorecard）；20补缺IDs、参照与事件复核另计。新参数与既有探索形态分开计数，补缺/历史复核不计有效新增；判定和身份变化以本轮scorecard为准。

- explore universe保留定义和历史；active/watch按本轮判定管理，reject/归档记录详见本轮scorecard；保留定义与历史，不扩大active池。

- 正式身份变化：[]；其余window winner/robust/tracked身份未变。

### 下一轮 focus 与第一条命令

- hkconnect_path2 focus `high_return_monthly`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_entry10_20261006,hkconnect_path2_breakout_cashoff_monthly,hkconnect_path2_theme_entry09_20261005`。

### Focus 候选池

- hkconnect_path2 `high_return_monthly`：`hkconnect_path2_theme_entry10_20261006`、`hkconnect_path2_breakout_cashoff_monthly`。
- hkconnect_path2 `biweekly_breakout`：`hkconnect_path2_theme_entry10_20261006`、`hkconnect_path2_breakout_cashoff_monthly`。
- hkconnect_path2 `elasticity_cost_control`：`hkconnect_path2_theme_entry10_20261006`、`hkconnect_path2_breakout_cashoff_monthly`。

## 2026-10-05 迭代：12个单参数挑战与18个历史确认

### 上一轮候选与结果摘要

- hkconnect_path2 上轮：`hkconnect_path2_breakout_cost_guard_biweekly` reject；`hkconnect_path2_theme_cap22_20261004` keep_watch。上一轮细项见 research_iteration_scorecard_20261004.json。

- `hkconnect_path2_breakout_balanced_biweekly`：`reject`；2020/2023 CAGR差 -16.26/-20.61pp，MaxDD差 -40.04/-24.30pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path2_theme_entry09_20261005`：`promote`；2020/2023 CAGR差 +0.37/+1.02pp，MaxDD差 +0.41/+1.26pp。五窗CAGR/Sharpe一致改善，中窗稳定性通过，换手增量不足1倍且总换手低于15倍；具备相邻验证晋级资格。

### 本轮候选 ID 与命令

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_cashoff_weekly_overlay,hkconnect_path1_biweekly_hybrid,hkconnect_path2_breakout_balanced_biweekly,hkconnect_path2_theme_cap25_20261003,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair,hkconnect_path3_equal_elastic_weekly,hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance`。

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_caution72_20261005,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_entry09_20261005,hkconnect_path2_theme_cap25_20261003,hkconnect_path3_theme_caution86_20261005,hkconnect_path3_equal_elastic_weekly,hkconnect_path4_liquidity_entry12_20261005,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_frozen_caution10_20261005,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_caution76_20261005,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_defensive_caution56_20261005,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- `hkconnect_path2_breakout_balanced_biweekly`（parameter_confirmation）假设：相对正式robust改为hkconnect_path2_breakout_balanced_biweekly；按high_return_monthly检验中窗收益/回撤/换手，五窗检查近窗代价。 实际验证：未支持跨窗口改善。

- `hkconnect_path2_theme_entry09_20261005`（new_parameter）假设：相对当前robust只改买入分位8→9%，检验入口广度而非继续cap扩参。 实际验证：部分支持，仍需成本/近窗复核。

- 因667个coverage缺口将新增预算收缩为12个strategy/base IDs；另18个历史确认、20个补缺IDs和事件复核均不计有效新增。reject停止同形扩参；新HK reject移出active保留历史；HK Path2 entry09通过相邻验证，正式接替robust及2026观察窗口；其它新形态未晋级。

- explore universe保留定义和历史；active/watch按本轮判定管理，18个reject IDs退出刷新，未新增archive判定。

- 正式身份变化：[{'path': 'path2', 'slot': 'robust_candidate', 'old_id': 'hkconnect_path2_theme_cap25_20261003', 'new_id': 'hkconnect_path2_theme_entry09_20261005', 'adjacent_validation': [{'passed': True, 'candidate_id': 'hkconnect_path2_theme_entry09_20261005', 'target_window': 'since_2017_01', 'validation_window': 'since_2020_01', 'threshold': 0.75, 'absolute_floor': 0.0, 'incumbent_id': 'hkconnect_path2_theme_cap25_20261003', 'candidate_cagr': 0.15182262, 'incumbent_cagr': 0.14814163, 'required_cagr': 0.11110622249999999, 'reason': 'threshold_check'}, {'passed': True, 'candidate_id': 'hkconnect_path2_theme_entry09_20261005', 'target_window': 'since_2020_01', 'validation_window': 'since_2023_01', 'threshold': 0.7, 'absolute_floor': 0.0, 'incumbent_id': 'hkconnect_path2_theme_cap25_20261003', 'candidate_cagr': 0.19113339, 'incumbent_cagr': 0.18089333, 'required_cagr': 0.12662533099999998, 'reason': 'threshold_check'}, {'passed': True, 'candidate_id': 'hkconnect_path2_theme_entry09_20261005', 'target_window': 'since_2023_01', 'validation_window': 'since_2025_01', 'threshold': 0.6, 'absolute_floor': 0.0, 'incumbent_id': 'hkconnect_path2_theme_cap25_20261003', 'candidate_cagr': 0.36412469, 'incumbent_cagr': 0.33768767, 'required_cagr': 0.202612602, 'reason': 'threshold_check'}, {'passed': True, 'candidate_id': 'hkconnect_path2_theme_entry09_20261005', 'target_window': 'since_2025_01', 'validation_window': 'since_2023_01', 'threshold': 0.7, 'absolute_floor': 0.0, 'incumbent_id': 'hkconnect_path2_theme_cap25_20261003', 'candidate_cagr': 0.19113339, 'incumbent_cagr': 0.18089333, 'required_cagr': 0.12662533099999998, 'reason': 'threshold_check'}]}, {'path': 'path2', 'slot': 'since_2026_01', 'old_id': 'hkconnect_path2_theme_cap25_20261003', 'new_id': 'hkconnect_path2_theme_entry09_20261005', 'adjacent_validation': [{'passed': True, 'candidate_id': 'hkconnect_path2_theme_entry09_20261005', 'target_window': 'since_2026_01', 'validation_window': None, 'reason': 'no_adjacent_window'}]}]；其余window winner/robust/tracked身份未变。

### 下一轮 focus 与第一条命令

- hkconnect_path2 focus `high_return_monthly`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_breakout_cashoff_biweekly,hkconnect_path2_breakout_cashoff_monthly,hkconnect_path2_theme_entry09_20261005`。

### Focus 候选池

- hkconnect_path2 `high_return_monthly`：`hkconnect_path2_breakout_cashoff_biweekly`、`hkconnect_path2_breakout_cashoff_monthly`。
- hkconnect_path2 `biweekly_breakout`：`hkconnect_path2_breakout_cashoff_biweekly`、`hkconnect_path2_breakout_cashoff_monthly`。
- hkconnect_path2 `elasticity_cost_control`：`hkconnect_path2_breakout_cashoff_biweekly`、`hkconnect_path2_breakout_cashoff_monthly`。

## 2026-10-04 迭代：12个单参数挑战与16个历史确认

### 上一轮候选与结果摘要

- hkconnect_path2 上轮：`hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard` archive；`hkconnect_path2_theme_cap25_20261003` keep_watch。上一轮细项见 research_iteration_scorecard_20261003.json。

- `hkconnect_path2_breakout_cost_guard_biweekly`：`reject`；2020/2023 CAGR差 -17.65/-22.28pp，MaxDD差 -36.03/-17.25pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path2_theme_cap22_20261004`：`keep_watch`；2020/2023 CAGR差 +0.12/+0.00pp，MaxDD差 +0.00/+0.00pp。稳定性阈值通过，但净改善、成本或近窗仍需确认。

### 本轮候选 ID 与命令

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_cashoff_weekly_overlay,hkconnect_path1_biweekly_hybrid,hkconnect_path2_breakout_cost_guard_biweekly,hkconnect_path2_theme_cap25_20261003,hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9,hkconnect_path3_equal_elastic_weekly,hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_pullback_continuation_monthly_quality_retest_v12_definition_guard,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_hold18_20261004,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_cap22_20261004,hkconnect_path2_theme_cap25_20261003,hkconnect_path3_theme_risk45_20261004,hkconnect_path3_equal_elastic_weekly,hkconnect_path4_liquidity_hold22_20261004,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_frozen_exit80_20261004,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_hold28_20261004,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_defensive_cap08_20261004,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- `hkconnect_path2_breakout_cost_guard_biweekly`（parameter_confirmation）假设：相对当前robust改用候选定义的hkconnect_path2_breakout_cost_guard_biweekly；按high_return_monthly检验2020/2023收益、回撤与换手改善，五窗核实短窗代价。 实际验证：未支持跨窗口改善。

- `hkconnect_path2_theme_cap22_20261004`（new_parameter）假设：当前robust单票上限25→22%；检验集中度下降能否带来实质风险改善。 实际验证：未支持跨窗口改善。

- 新增预算收缩为12个strategy/base IDs；另16个历史确认、20个补缺IDs和事件复核均不计有效新增。reject停止同形扩参；新HK reject移出active保留历史；无正式晋级。

- 本轮reject退出active停止刷新（保留历史定义与快照）：`hkconnect_path2_breakout_cost_guard_biweekly`；这是reject处置，没有新增archive判定。

### 下一轮 focus 与第一条命令

- hkconnect_path2 focus `high_return_monthly`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_breakout_balanced_biweekly,hkconnect_path2_breakout_cashoff_biweekly,hkconnect_path2_theme_cap25_20261003`。

### Focus 候选池

- hkconnect_path2 `high_return_monthly`：`hkconnect_path2_breakout_balanced_biweekly`、`hkconnect_path2_breakout_cashoff_biweekly`。
- hkconnect_path2 `biweekly_breakout`：`hkconnect_path2_breakout_balanced_biweekly`、`hkconnect_path2_breakout_cashoff_biweekly`。
- hkconnect_path2 `elasticity_cost_control`：`hkconnect_path2_breakout_balanced_biweekly`、`hkconnect_path2_breakout_cashoff_biweekly`。

## 2026-10-03 迭代：12个新参数与12个历史复核五窗竞争与精确补缺

### 上一轮候选与结果摘要

- hkconnect_path2 上次实跑 `hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard` 判 `keep_watch`；逐窗指标见 `research_iteration_scorecard_20260929.json`。

- 本轮 `hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard` 对当前 robust `hkconnect_path2_theme_fast_monthly`：2020/2023 CAGR差 +4.80/+5.55pp，MaxDD差 +10.49/+10.49pp；`archive`。中窗改善尚未解决2026负收益，保留观察。 已连续至少3次keep_watch且2026仍负，停止刷新，加入HK_ARCHIVED_STRATEGY_IDS。

- 本轮 `hkconnect_path2_theme_cap25_20261003` 对当前 robust `hkconnect_path2_theme_fast_monthly`：2020/2023 CAGR差 +0.02/+0.00pp，MaxDD差 +0.00/+0.00pp；`keep_watch`。尚需跨窗口收益/风险及成本复核，不仅凭单窗或微幅改善晋级。

### 本轮候选 ID 与命令

- 已执行五窗参数确认（包含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_quality_momentum_weekly_overlay_v57_return_repair,hkconnect_path1_biweekly_hybrid,hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard,hkconnect_path2_theme_fast_monthly,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,hkconnect_path3_theme_fast_weekly,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_pullback_continuation_monthly_v39_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7 --allow-hk-akshare-fallback`。

- 已执行五窗参数确认（包含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_hold16_20261003,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_cap25_20261003,hkconnect_path2_theme_fast_monthly,hkconnect_path3_theme_risk52_20261003,hkconnect_path3_theme_fast_weekly,hkconnect_path4_liquidity_risk32_20261003,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_frozen_exit78_20261003,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_hold24_20261003,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_defensive_hold32_20261003,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7 --allow-hk-akshare-fallback`。

- `hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard` 实验假设：高收益月频quality/liquidity guard，检验相对theme_fast降低换手和成本且保住中窗收益。 实际验证：支持部分改善，尚不具晋级资格。从active移至archive，保留历史快照。

- `hkconnect_path2_theme_cap25_20261003` 实验假设：只将当前robust单票cap0.28→0.25；检验集中度下降能否改善MaxDD且保持中窗收益。 实际验证：不支持跨窗净改善。现有候选留在观察池，未扩大active集合。

- 本轮只确认现有explore候选，新增12个参数变体；先移出弱候选、结果拒绝后移出新增变体，历史快照保留。HK归档3个旧候选，A股另归档1个逾30交易日未刷新的弱候选。判定全集见 `results/research/a_share/research_iteration_scorecard_20261003.json`。

- archive：v32连续至少3次keep_watch、2026仍-8.90%，加入HK_ARCHIVED_STRATEGY_IDS，停止刷新。

### 下一轮 focus 与第一条命令

- hkconnect_path2 elasticity_cost_control 第一条策略确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_breakout_cost_guard_biweekly,hkconnect_path2_breakout_cost_guard_biweekly_cashguard_exit35_risk50,hkconnect_path2_theme_fast_monthly`。假设：按本focus检验同路径当前robust中窗收益/风险与换手改善；执行前复核是否已归档。

### Focus 候选池

- hkconnect_path2 `high_return_monthly`：`hkconnect_path2_breakout_cashoff_monthly`、`hkconnect_path2_breakout_concentrated_monthly`。
- hkconnect_path2 `biweekly_breakout`：`hkconnect_path2_breakout_balanced_biweekly`、`hkconnect_path2_breakout_cashoff_biweekly`。
- hkconnect_path2 `elasticity_cost_control`：`hkconnect_path2_breakout_cost_guard_biweekly`、`hkconnect_path2_breakout_cost_guard_biweekly_cashguard_exit35_risk50`。


- 本轮cap25仅2020 CAGR+0.0165pp，其余窗口近乎相同，keep_watch；artifact机械2026/robust换位按二次scorecard冻结，正式身份仍theme_fast_monthly。

## 2026-10-02 迭代：2026-09-30 同端点竞争与覆盖

### 上一轮候选与结果摘要

- 上轮 `HK Path2` 候选结果与正式身份见上一节；本轮 Path2 精确20-ID补缺及 A/HK 最低实跑占预算，本路径只巡检、未新增回测，winner/robust/tracked 暂无本路径改动，无 evict/archive。

### 本轮候选 ID 与命令

- 本轮未实跑：保留 `HK Path2` focus 候选及下轮精确增量命令；不把巡检计为策略竞争。

### 下一轮 focus 与第一条命令

- 继续按 guard recommended_focus 与下列候选池取样；五窗同端点比较 CAGR、Sharpe、MaxDD、换手和成本。未实跑原因已记于本轮候选段。
- path2_hkconnect 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`、`hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard`。
- `biweekly_breakout`：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_quality_recovery`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v56_theme_recovery`；本轮 exit35/risk50 停止同形扩参。
- `elasticity_cost_control`：`hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`、`hkconnect_path2_theme_fast_monthly`。

## 2026-10-01 迭代：2026-09-30 同端点竞争与覆盖

### 上一轮候选与结果摘要

- 上轮 v31 对 theme_fast_monthly 中窗 CAGR 有改善，但 2026 为负，keep_watch；身份未变。
- 本轮完成巡检与下一候选设计；Path2 首批20-ID四窗 blocking 补缺占主要预算，本路径未新增/确认实跑，window winner/robust/tracked 身份未因本路径改变；无 evict/archive。

### 本轮候选 ID 与命令

- 本轮未实跑原因：Path2 blocking 首批20-ID四窗补缺占主要预算；保留以下具体候选，不把巡检计为竞争。

### 下一轮 focus 与第一条命令

- 按 guard recommended_focus 选取下列候选，同端点五窗口比较 CAGR、Sharpe、MaxDD、换手与成本。
- path2_hkconnect 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`、`hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard`。
- `biweekly_breakout`：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_quality_recovery`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v56_theme_recovery`；本轮 exit35/risk50 停止同形扩参。
- `elasticity_cost_control`：`hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`、`hkconnect_path2_theme_fast_monthly`。

## 2026-09-29 迭代：同端点补缺与跨市场确认

### 上一轮候选与结果摘要

- hkconnect_path2：2026-09-27 `hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard` 对 `hkconnect_path2_theme_fast_monthly` 判 `keep_watch`；2020/2023 CAGR 差 +4.92pp/+5.78pp，MaxDD 差 +10.14pp/+10.14pp。
- 本轮 `hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard` 判 `keep_watch`；2020/2023 CAGR 差 +4.71%/+5.61%，2026 CAGR -7.92%；依据见本轮 scorecard。

### 本轮候选 ID 与命令

- hkconnect_path2 五窗口同端点确认：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-28 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。假设：质量流动性降低换手并改善中窗。
- 待确认候选 `hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`；未实跑原因见上；完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-28 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 与第一条命令

- 下一轮第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-28 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。
  候选 `hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`；预期检验轮换 focus 对中窗收益、回撤与换手的改善。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`、`hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard`。
- `biweekly_breakout`：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_quality_recovery`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v56_theme_recovery`；本轮 exit35/risk50 停止同形扩参。
- `elasticity_cost_control`：`hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`、`hkconnect_path2_theme_fast_monthly`。


## 2026-09-28 迭代：Path2 补缺与五窗口候选确认

### 上一轮候选与结果摘要

- hkconnect_path2：上一轮 `hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard` 对 `hkconnect_path2_theme_fast_monthly` 判 `keep_watch`；2020/2023 CAGR 差 +4.92pp/+5.78pp，MaxDD 差 +10.14pp/+10.14pp。
- 本轮未实跑：Path2 730 个 blocking 缺口的首批20 ID 批次占用本轮大部分计算预算；沿上一轮 focus 池保留具体候选，不以旧窗口结果晋级。

### 本轮候选 ID 与命令

- hkconnect_path2 待跑候选 `hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`；本轮未实跑原因见上一节，下一节保留完整增量命令。

### 下一轮 focus 与第一条命令

- hkconnect_path2 `elasticity_cost_control` 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`、`hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard`。
- `biweekly_breakout`：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_quality_recovery`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v56_theme_recovery`；本轮 exit35/risk50 停止同形扩参。
- `elasticity_cost_control`：`hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`、`hkconnect_path2_theme_fast_monthly`。


## 2026-09-27 迭代：12 条路径覆盖及增量竞争

### 上一轮候选与结果摘要

- 上一轮结果见 `results/research/a_share/research_iteration_scorecard_20260926.json`；本轮五窗口竞争卡见 `results/research/a_share/research_iteration_scorecard_20260927.json`。
- `hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard` 对当前 robust `hkconnect_path2_theme_fast_monthly`：`keep_watch`；2020/2023 CAGR 差 +4.92/+5.78pp，MaxDD 差 +10.14/+10.14pp，2026 CAGR -7.69%。中窗未触发阈值，但2026窗口CAGR为负；继续观察。

### 本轮候选 ID 与命令

- 本轮五窗口确认候选 `hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard` 与当前 robust `hkconnect_path2_theme_fast_monthly`；命令类型 `backtest_hkconnect.py --only-strategy-ids`，完整批次：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_quality_momentum_equal_buffered_v46_risk_overlay_cost_guard,hkconnect_path1_biweekly_lowvol,hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard,hkconnect_path2_theme_fast_monthly,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。实验假设：月频高收益质量流动性防守，预期改善2020/2023收益且控制2026回撤。

### 下一轮 focus 与第一条命令

- 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`、`hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard`。
- `biweekly_breakout`：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_quality_recovery`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v56_theme_recovery`；本轮 exit35/risk50 停止同形扩参。
- `elasticity_cost_control`：`hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`、`hkconnect_path2_theme_fast_monthly`。

## 2026-09-26 迭代：A股2026-09-24／沪港通2026-09-25端点的策略竞争与覆盖

### 上一轮候选与结果摘要

- 上一轮结果参见 `results/research/a_share/research_iteration_scorecard_20260925.json`；本轮按同窗口参照复核。
- 本轮完整 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260926.json`；无 evict/archive，reject 变体停止同形扩参。
- 沪港通 2026-09-25 端点通过增量缓存状态修复完成 662/662 只准备；候选与当前 robust 均在同端点五窗口实跑。
- `hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard` 对 `hkconnect_path2_theme_fast_monthly`：`keep_watch`；since_2020_01 CAGR差+5.33pp、MaxDD差+8.37pp、Sharpe差+0.47；since_2023_01 CAGR差+6.23pp、MaxDD差+8.37pp、Sharpe差+0.49；2026 CAGR -9.16%。中窗未触发硬护栏，但2026收益为负，继续观察。

### 本轮候选 ID 与命令

- 本轮 HK Path1-7 候选及参照的五窗口批次：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_quality_momentum_weekly_overlay_v57_return_repair,hkconnect_path1_biweekly_lowvol,hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,hkconnect_path3_theme_fast_weekly,hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_v39_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。

### 下一轮 focus 与第一条命令

- `elasticity_cost_control`：第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`、`hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard`。
- `biweekly_breakout`：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_quality_recovery`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v56_theme_recovery`；本轮 exit35/risk50 停止同形扩参。
- `elasticity_cost_control`：`hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`、`hkconnect_path2_theme_fast_monthly`。

## 2026-09-25 迭代：2026-09-24 端点的策略竞争与覆盖

### 上一轮候选与结果摘要

- 上一轮双周 breakout exit35/risk50 失稳，reject。
- `hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard` 对 `hkconnect_path2_theme_fast_monthly`：`keep_watch`；2020/2023 CAGR 差 +5.41/+7.93 个百分点，MaxDD 差 +8.01/+8.01 个百分点，Sharpe 差 +0.48/+0.53，2026 CAGR -7.97%。2020/2023收益、回撤和换手均改善，但2025弱于参照且2026转负，只能观察近窗恢复。
- 本轮各新增/确认候选的完整五窗口 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260925.json`；无 evict/archive，未以单一短窗 CAGR 晋级。

### 本轮候选 ID 与命令

- 本轮执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-24 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 与第一条命令

- `elasticity_cost_control`：第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-24 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`、`hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard`。
- `biweekly_breakout`：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_quality_recovery`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v56_theme_recovery`；本轮 exit35/risk50 停止同形扩参。
- `elasticity_cost_control`：`hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`、`hkconnect_path2_theme_fast_monthly`。


## 2026-09-24 迭代：2026-09-23 端点的覆盖与候选竞争

### 上一轮候选与结果摘要

- 双周 breakout exit35/risk50 均严重破坏中窗收益和回撤，reject。
- 本轮以 Path2 的 20-ID 四窗口 blocking 补缺优先，本路径未作新增/确认实跑；上一轮 winner/robust 身份暂不据此变动，无 evict/archive。

### 本轮候选 ID 与命令

- 本轮候选设计（未实跑）及下一轮可直接执行的完整命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-23 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。未跑原因：Path2 blocking scope 首批 20 个 base IDs × 四窗口已占本轮主要计算预算；不能将历史结果当作本轮 scorecard。

### 下一轮 focus 与第一条命令

- `biweekly_breakout`：下一轮先测试已注册 v55/v56 对 theme-fast 的双周质量/主题恢复；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-23 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_quality_recovery,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v56_theme_recovery,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`、`hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard`。
- `biweekly_breakout`：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_quality_recovery`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v56_theme_recovery`；本轮 exit35/risk50 停止同形扩参。
- `elasticity_cost_control`：`hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`、`hkconnect_path2_theme_fast_monthly`。


## 2026-09-21 迭代：五窗口增量竞争与覆盖复核

### 上一轮候选与结果摘要

- 上轮 v30 中窗改善但 2026 仍为负，keep_watch；本轮按 guard 的 biweekly_breakout 焦点测试 exit35/risk50，均破坏中窗稳定性，正式身份不变、无 evict/archive。
- `hkconnect_path2_breakout_cost_guard_biweekly_exit35` 对 `hkconnect_path2_theme_fast_monthly`：**reject**。since_2020_01: CAGR -3.06%（Δ-18.38pp）、MaxDD Δ-36.58pp、Sharpe Δ-0.68、换手 Δ+9.25x；since_2023_01: CAGR -3.45%（Δ-21.63pp）、MaxDD Δ-17.61pp、Sharpe Δ-0.78、换手 Δ+10.39x；since_2026_01: CAGR -18.40%（Δ-32.11pp）、MaxDD Δ+4.20pp、Sharpe Δ-1.34、换手 Δ+12.80x。双周突破退出35%预期修复近窗弹性；2020/2023收益、回撤和换手均显著恶化。
- `hkconnect_path2_breakout_cost_guard_biweekly_risk50` 对 `hkconnect_path2_theme_fast_monthly`：**reject**。since_2020_01: CAGR -2.50%（Δ-17.82pp）、MaxDD Δ-35.63pp、Sharpe Δ-0.66、换手 Δ+9.90x；since_2023_01: CAGR -3.65%（Δ-21.83pp）、MaxDD Δ-18.05pp、Sharpe Δ-0.78、换手 Δ+10.85x；since_2026_01: CAGR -18.40%（Δ-32.11pp）、MaxDD Δ+4.20pp、Sharpe Δ-1.34、换手 Δ+12.80x。双周突破风险仓位50%预期改善回撤；2020/2023收益与回撤同时大幅失稳。


### 本轮候选 ID 与命令

- 五窗口同成本增量批次，本路径等价复现命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_breakout_cost_guard_biweekly_exit35,hkconnect_path2_theme_fast_monthly,hkconnect_path2_breakout_cost_guard_biweekly_risk50`。逐窗 CAGR、Sharpe、MaxDD、换手、交易成本及参照差值见 `results/research/a_share/research_iteration_scorecard_20260921.json`；仅以上候选计入策略实验，参照确认和产物同步不计新增。

### 下一轮 focus 与第一条命令

- `biweekly_breakout`；第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。若新交易端点可用，先更新 `--end-date`，继续同窗口比较。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`、`hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard`。
- `biweekly_breakout`：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_quality_recovery`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v56_theme_recovery`；本轮 exit35/risk50 停止同形扩参。
- `elasticity_cost_control`：`hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`、`hkconnect_path2_theme_fast_monthly`。

## 2026-09-20 迭代：v30 中窗领先但年内负收益

### 上一轮候选与结果摘要

- 上轮 v27 中窗改善但 2026 -12.20%，keep_watch。本轮 v30 相对 theme-fast 的 2020/2023 CAGR +5.61/+8.31pp、MaxDD +9.04pp、年换手 -4.30/-4.50x；2025 -9.25pp、2026 CAGR -8.60%，判 keep_watch，不晋级，winner/robust/tracked 未按此实验改变。五窗表见 `results/research/a_share/research_iteration_scorecard_20260920.md`；无 evict/archive。

### 本轮候选 ID 与命令

- `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。假设 v30 年内守门能修复 v27 近窗亏损并守住中窗；前半未获支持。

### 下一轮 focus 与第一条命令

- guard `biweekly_breakout`；首命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_breakout_cost_guard_biweekly_exit35,hkconnect_path2_breakout_cost_guard_biweekly_risk50,hkconnect_path2_theme_fast_monthly`，比较双周退出/风险与当前 robust，不以短窗单点晋级。

### Focus 候选池

- `biweekly_breakout`：breakout-cost-guard-exit35、breakout-cost-guard-risk50；`high_return_monthly`：v27、v30；`elasticity_cost_control`：v30、theme-fast。

## 2026-09-19 迭代：v27 中窗继续有效、近窗继续失守（端点 2026-09-18）

### 上一轮候选与结果摘要

- v27 相对 theme-fast-monthly 的 2020/2023 CAGR 提高 `7.11/10.01pp`，回撤与年换手同步改善；但 2025 下降 `12.03pp`、2026 CAGR `-12.20%`，判 `keep_watch`。theme-fast incumbent 确认 `promote`，正式身份不变。

### 本轮候选 ID 与命令

- `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 与第一条命令

- 轮换到 `biweekly_breakout`；下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`，若要新增双周形态必须先注册。

### Focus 候选池

- `biweekly_breakout`：待注册近窗修复候选、theme-fast 基线；`high_return_monthly`：v27、v30；`elasticity_cost_control`：v27、theme-fast。

## 2026-09-18 迭代：v27 中窗有效、近窗失守（端点 2026-09-17）

### 上一轮候选与结果摘要

- v27 相对 theme-fast-monthly 的 2020/2023 CAGR 提高 `7.06/9.92pp`，回撤与换手改善；但 2025 下降 `12.32pp`、2026 CAGR `-12.24%`，判 `keep_watch`，正式身份不变。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-17 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 与第一条命令

- 按 guard 轮换到 `biweekly_breakout`；现有两条仅作基线，先注册能修复 2025/2026 的双周候选再回测。
- 注册前第一条确认命令同上，端点随下一交易日推进。

### Focus 候选池

- `biweekly_breakout`：待注册近窗修复形态；基线为 v27-cost-guard、theme-fast-monthly。

## 2026-09-17 手动追加：v27 中窗与成本改善，但2026转负（端点 2026-09-16）

### 上一轮候选与结果摘要

- `high_return_monthly_quality_liquidity_v27_cost_guard` 相对 theme-fast-monthly 的 2020/2023 CAGR 提高 `7.08/9.95pp`，MaxDD 与年换手同步改善；但 2025 CAGR 下降 `12.31pp`、2026 CAGR `-11.95%`，判 `keep_watch`。正式身份不变，无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 与第一条命令

- `high_return_monthly` 下一步先在新交易端点复核已注册 v27 与 theme-fast-monthly；近窗修复形态须先注册。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：v27-cost-guard、theme-fast-monthly；`quality_liquidity`：v27、theme-fast-monthly。
- `cost_guard`：v27、theme-fast-monthly；`short_window_repair`：v27、theme-fast-monthly。两条均已注册。

## 2026-09-17 迭代：v30 中窗显著改善，2025/2026 仍失守（端点 2026-09-16）

### 上一轮候选与结果摘要

- 上轮 v28 为 `keep_watch`。本轮 v30-ytd-recovery-guard 相对 theme-fast 的 2020/2023 CAGR 提高 `5.53/8.18pp`，Sharpe、MaxDD 和换手同步改善；但 2025 CAGR 下降 `9.68pp`、2026 CAGR 为 `-8.61%`，判 `keep_watch`。正式身份不变，无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`；scorecard：`results/research/a_share/research_iteration_scorecard_20260917.json`。

### 下一轮 focus 与第一条命令

- guard focus 为 `high_return_monthly`；下一轮确认 v27-cost-guard 与 theme-fast 的长中窗/近窗权衡，目标是保持中窗优势且 2026 非负。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：v27-cost-guard、v30-ytd-recovery-guard；`monthly_quality_liquidity`：v27、v28-ytd-repair。
- `short_window_repair`：v30、v54-return-recovery；v25-breakout 已触发停止线，不再扩参。

## 2026-09-16 迭代：v28 中窗修复但 2026 转深负（端点 2026-09-15）

### 上一轮候选与结果摘要

- 上轮 v25-breakout-repair 已 `reject`。本轮 v28-ytd-repair 相对 theme-fast 的 2020/2023 CAGR 提高 `6.61/9.19pp`，Sharpe 提高 `0.458/0.475`，回撤和换手同时改善；但 2026 CAGR 为 `-9.14%`、落后 `24.86pp`，判 `keep_watch`。正式身份不变。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-15 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_theme_fast_monthly`；记分卡：`results/research/a_share/research_iteration_scorecard_20260916.json`。

### 下一轮 focus 与第一条命令

- guard focus 为 `high_return_monthly`；下一步使用 v30 ytd-recovery-guard 与 theme-fast 正面对照，目标是保留中窗改善并使 2026 非负。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-15 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：v30-ytd-recovery-guard、v28-ytd-repair、theme-fast；`monthly_quality_liquidity`：v27-cost-guard、v28。
- `biweekly_breakout`：v25 已触发停止线，不再扩参；`short_window_repair`：v30、v54/v55。

## 2026-09-15 迭代：v25 突破修复触发近窗与换手停止线（端点 2026-09-14）

### 上一轮候选与结果摘要

- 上轮 v27 留观。本轮 v25-breakout-repair 相对 theme-fast 的 2023/2025/2026 CAGR 下降 `3.67/23.91/34.47pp`，年均换手高约 `6.4–8.9x`，判 `reject`；v25 同形不再扩参，正式 winner/robust/tracked 不变。
- 港股静态池按证券代码切换前的 2026-09-11 名单固定，行情端点为 2026-09-14；该口径例外见本轮 scorecard。

### 本轮候选 ID 与命令

- 候选 `hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair`；参照 `hkconnect_path2_theme_fast_monthly`。
- 命令：`.venv/bin/python /tmp/aiinvestor_hk_backtest_20260915.py --end-date 2026-09-14 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 与第一条命令

- 最终 guard focus 为 `high_return_monthly`；停止本轮触发停止线的 v25 双周突破分支，转回月频质量流动性近窗修复。
- 第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-14 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：v28-ytd-repair、theme-fast-monthly；`monthly_quality_liquidity`：v27-cost-guard、v28-ytd-repair。
- `biweekly_breakout`：v25 已触发停止线，不再扩参；`short_window_repair`：v54-return-recovery、v55-quality-recovery。

## 2026-09-14 迭代：v27 中窗大幅改善，近两窗仍失守（端点 2026-09-11）

### 上一轮候选与结果摘要

- 上轮 buffered breakout 跨窗失守。本轮 `hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard` 相对 theme-fast 的 2020/2023 CAGR 提高 `7.91/9.99pp`，且换手大幅下降；但 2025/2026 CAGR 分别落后 `12.82/10.61pp`，短窗未修复，判 `keep_watch`。
- window winner/robust/tracked 身份未变，无 evict/archive。

### 本轮候选 ID 与命令

- 候选 `hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；scorecard：`results/research/a_share/research_iteration_scorecard_20260914.json`。

### 下一轮 focus 与第一条命令

- focus 转回 `biweekly_breakout`，让 buffered breakout 与 theme-fast 直接对照；若 breakout 再次在中窗或换手失败，下轮直接 archive 该分支。
- 第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：v25-breakout-repair、v21-breakout-repair；`monthly_quality_liquidity`：v27-cost-guard、v28-ytd-repair。
- `short_window_repair`：v30-ytd-recovery-guard、v28-ytd-repair。

## 2026-09-13 迭代：buffered breakout 跨窗失守（端点 2026-09-11）

### 上一轮候选与结果摘要

- 上轮 breakout-biweekly `reject`。本轮 buffered-biweekly 相对 theme-fast robust 的 2020/2023 CAGR下降 `15.45/22.93pp`、MaxDD恶化 `34.89/21.57pp`、Sharpe下降 `0.537/0.754`，且换手约 `18-23x`，判 `reject`。正式 winner/robust/tracked 不变，无 evict/archive；停止同形 breakout 扩参。

### 本轮候选 ID 与命令

- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_breakout_buffered_biweekly`；scorecard：`results/research/a_share/research_iteration_scorecard_20260913.json`。

### 下一轮 focus 提示

- guard focus `biweekly_breakout`。下一轮只把 buffered breakout 与正式 theme-fast 同跑作停止线确认；若继续触发中窗护栏则 archive 同形。
- 第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_breakout_buffered_biweekly,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：breakout-buffered、theme-fast；`elasticity_cost_control`：v27-cost-guard、theme-fast。
- `high_return_monthly`：v27-cost-guard、breakout-concentrated-monthly。

## 2026-09-12 迭代：基础双周突破全面破坏中窗（端点 2026-09-11）

### 上一轮/本轮结果摘要

- 上轮 breadth18 中窗改善但年内负。本轮 `hkconnect_path2_breakout_biweekly` 相对 theme-fast 在2020/2023 CAGR下降 `15.49/22.98pp`，MaxDD恶化 `34.50/21.58pp`，换手增加约 `11x`，判 `reject`。未改变 winner/robust/tracked，无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_breakout_biweekly`。

### 下一轮 focus 与第一条命令

- guard focus `biweekly_breakout`。停止基础 breakout，转测 buffered 版本并与 theme-fast 正面对照，要求显著压回MaxDD/turnover。
- 第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_breakout_buffered_biweekly,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：breakout-buffered-biweekly、theme-fast-monthly；`high_return_monthly`：breadth18、theme-fast-monthly。
- `elasticity_cost_control`：v46-lowturn、v47-lowturn。

## 2026-09-11 迭代：breadth18 中长窗领先但年内仍负（端点 2026-09-10）

### 上一轮/本轮结果摘要

- breadth18 相对正式 theme-fast 的 2020/2023 CAGR 高 `6.75/7.56pp`、换手低约 `4.4x`，支持中周期假设；但 2026 CAGR `-9.05%`，只能 `keep_watch`。未改变 window winner、robust 或 tracked，无 evict/archive。

### 本轮候选 ID 与命令

- 候选 `hkconnect_path2_high_return_monthly_quality_breadth18_v20260907`；命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-10 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_breadth18_v20260907`。

### 下一轮 focus 与第一条命令

- guard focus `biweekly_breakout`。下一轮以基础 breakout-biweekly 对 buffered 形态，验证是否能保住 breadth18 中窗优势并修复 2026。
- 第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-10 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_breakout_biweekly,hkconnect_path2_breakout_buffered_biweekly`。

### Focus 候选池

- `biweekly_breakout`：breakout-biweekly、breakout-buffered-biweekly。
- `high_return_monthly`：breadth18、theme-fast-monthly。
- `elasticity_cost_control`：v46-lowturn、v47-lowturn。

## 2026-09-10 迭代：breadth18 中窗占优、年内仍负（端点 2026-09-09）

### 上一轮/本轮结果摘要

- breadth18 相对正式 theme-fast，2020/2023 CAGR 高 `6.93/7.90pp`，但 2026 CAGR `-9.60%`，继续 `keep_watch`；`hkconnect_path2_theme_fast_monthly` 五窗 `promote`（incumbent 确认）。正式身份不变，无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-09 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_breadth18_v20260907,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 与第一条命令

- guard focus：`high_return_monthly`。继续 breadth18/theme-fast 同跑；只有 2026 非负且中窗优势不丢才晋级。
- 第一条命令沿用本轮双候选五窗命令。

### Focus 候选池

- `high_return_monthly` / `biweekly_breakout`：breadth18；theme-fast-monthly。
- `elasticity_cost_control`：quality-liquidity-v27-cost-guard；theme-fast-monthly。

## 2026-09-09 迭代：breadth18 中窗优势延续、年内仍负（端点 2026-09-08）

### 上一轮/本轮结果摘要

- `hkconnect_path2_high_return_monthly_quality_breadth18_v20260907` 继续 `keep_watch`：相对 theme-fast，2020/2023 CAGR `+6.88/+7.81pp`，但 2026 CAGR `-10.18%`。正式身份不变，无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-08 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_breadth18_v20260907,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 与第一条命令

- guard focus：`high_return_monthly`。继续同跑 breadth18 与 theme-fast；只有 2026 非负且中窗优势不丢才晋级。
- 第一条命令沿用本轮双候选五窗命令。

### Focus 候选池

- `high_return_monthly` / `biweekly_breakout`：`hkconnect_path2_high_return_monthly_quality_breadth18_v20260907`；`hkconnect_path2_theme_fast_monthly`。
- `elasticity_cost_control`：`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；`hkconnect_path2_theme_fast_monthly`。

## 2026-09-08 迭代：breadth18 中窗改善但年内仍负（端点 2026-09-07）

### 上一轮候选与结果摘要

- 上轮 breadth18 相对 v27 改善中窗但 2026 仍负，判 `keep_watch`；theme-fast 继续为正式 robust。

### 本轮候选 ID 与命令

- `hkconnect_path2_high_return_monthly_quality_breadth18_v20260907`：`keep_watch`。相对 theme-fast 的 2020/2023 CAGR 提高 `6.80/7.65pp`、MaxDD 均改善 `3.37pp`，但 2026 CAGR `-9.81%`；中窗改善真实，短窗修复假设仍未支持。
- 实跑命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-07 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_breadth18_v20260907`。正式 winner/robust/tracked 不变，无 evict/archive。

### 下一轮 focus 提示

- guard focus：`high_return_monthly`。下一轮继续与 theme-fast 正面对照，只有 2026 恢复非负且不丢中窗优势才考虑晋级；本轮未扩跑是 coverage blocker 降档。
- 第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-07 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_breadth18_v20260907,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly` / `biweekly_breakout`：`hkconnect_path2_high_return_monthly_quality_breadth18_v20260907`；`hkconnect_path2_theme_fast_monthly`。
- `elasticity_cost_control`：`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；`hkconnect_path2_theme_fast_monthly`。

## 2026-09-07 迭代：新参数竞争与弱候选退出（端点2026-09-04）

### 上一轮候选与结果摘要

- `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly`：`reject`。2020/2023稳定性护栏命中since_2020_01:cagr,since_2023_01:cagr；2020 CAGR/MaxDD差分=-0.0405/-0.0056，2023=-0.0777/-0.0056，2026 CAGR=-0.2011，不支持晋级。
- `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v43_high_return_monthly`：`reject`。2020/2023稳定性护栏命中since_2020_01:cagr,since_2023_01:cagr；2020 CAGR/MaxDD差分=-0.0371/0.0008，2023=-0.0664/0.0008，2026 CAGR=-0.1916，不支持晋级。

### 本轮候选 ID 与命令

- 候选 `hkconnect_path2_high_return_monthly_quality_breadth18_v20260907`：`keep_watch`。假设：相对v27扩大质量流动性入选与持仓宽度，检验降低单票依赖能否修复2026且保住中窗收益。2020 CAGR/MaxDD差分 5.43/1.99pp，2023差分 6.36/1.99pp；2026 CAGR -10.03%，年均换手 3.83x。未触发中窗护栏；中窗改善或风险边界可观察，但短窗、绝对收益或成本未同时改善。
  - 五窗口同指标详情：`results/research/a_share/research_iteration_scorecard_20260907.json`；window winner/robust变化：False，tracked身份变化：False。
- 五窗实跑批次保存在 `research_iteration_manifest_20260907.json`；本路径等价增量重现命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_breadth18_v20260907`。覆盖 since_2017_01 / since_2020_01 / since_2023_01 / since_2025_01 / since_2026_01。
- evict/archive：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly`。当前端点非winner/robust集合内minCAGR最弱，退出active避免候选池净扩张；保留定义与历史结果证据：`{"min_cagr": -0.20105818, "worst_maxdd": -0.24799754, "windows": ["since_2017_01", "since_2020_01", "since_2023_01", "since_2025_01", "since_2026_01"]}`。

### 下一轮 focus 提示

- guard focus：`high_return_monthly`。下一轮第一条可执行命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_breadth18_v20260907,hkconnect_path2_theme_fast_monthly`。
- 本轮此路径已经实跑；没有把同步、coverage或candidate-pass算作新增实验。其余候选未跑原因：Path2阻塞场景将证券新参数预算降至14个，优先满足12条path的竞争动作；下一轮端点推进或上述观察条件满足后继续。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_high_return_monthly_quality_breadth18_v20260907`；`hkconnect_path2_theme_fast_monthly`。
- `biweekly_breakout`：`hkconnect_path2_high_return_monthly_quality_breadth18_v20260907`；`hkconnect_path2_theme_fast_monthly`。
- `elasticity_cost_control`：`hkconnect_path2_high_return_monthly_quality_breadth18_v20260907`；`hkconnect_path2_theme_fast_monthly`。


## 2026-09-06 迭代：v44/v43降换手但中短窗收益全面失守（端点 2026-09-04）

### 上一轮候选与结果摘要

- 上轮v27赢得2020/2023单窗但2026为负，只 `keep_watch`；theme-fast保持正式 robust，本轮按轮换 `high_return_monthly` 验证v44/v43。

### 本轮候选 ID 与命令

- 五窗实跑 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly`、`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v43_high_return_monthly`；命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v43_high_return_monthly`。
- v44相对theme-fast的2020/2023 CAGR下降 `4.05/7.77pp`，v43下降 `3.71/6.64pp`，均命中护栏；虽换手降低约 `2.7-3.1x`，2026 CAGR仍为 `-20.11%/-19.16%`，均 `reject`。winner/robust/tracked不变，无 evict/archive。

### 下一轮 focus 提示

- `high_return_monthly` 停止v44/v43同形，回到v27与theme-fast做短窗恢复边界确认；第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：v27-quality-liquidity、theme-fast；`elasticity_cost_control`：v40-elasticity-cost-control、v27；`turnover_capacity`：v27、quality-v2；`short_window_recovery`：theme-fast、v27。

## 2026-09-05 迭代：v27 赢中窗但高收益短窗假设失败（端点 2026-09-04）

### 上一轮候选与结果摘要

- 上轮 quality-v2 仅改善中窗、2026转负，保留 `keep_watch`；theme-fast 继续承担短窗 robust，本轮确认 high-return-monthly v27。

### 本轮候选 ID 与命令

- 五窗实跑 `hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`。
- 相对 theme-fast，2020/2023 CAGR提高 `7.22/10.13pp`、Sharpe提高 `0.503/0.498`，换手降低约 `4.27/4.41x`；但2025 CAGR低 `14.14pp`，2026从 `23.64%`转为 `-6.67%`。v27虽继续占据2020/2023 window winner，仍判 `keep_watch`，robust/tracked ID不变，无 evict/archive。

### 下一轮 focus 提示

- rotation 仍为 `high_return_monthly`，转验 v44/v43 是否能保留中窗优势并修复2026。第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v43_high_return_monthly`。

### Focus 候选池

- `high_return_monthly`：v44、v43；`elasticity_cost_control`：v40-elasticity-cost-control、v44；`turnover_capacity`：v27-quality-liquidity、v40；`short_window_recovery`：theme-fast、v44。

## 2026-09-04 迭代：quality-v2 中窗显著改善但年内仍转负（端点 2026-09-03）

### 上一轮候选与结果摘要

- 上轮 quality-v1 虽改善2020/2023，却因2026反向而 `reject`；theme-fast 保持短窗 robust。

### 本轮候选 ID 与命令

- 五窗实跑 `hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`；命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-03 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`。
- 相对 theme-fast，2020/2023 CAGR提高 `4.98/6.06pp`、Sharpe提高 `0.431/0.428`，回撤与换手均改善；但2025低 `16.85pp`、2026从 `19.85%`转为 `-12.95%`，只 `keep_watch`。正式 winner/robust/tracked 不变，无 evict/archive。

### 下一轮 focus 提示

- rotation 已到 `high_return_monthly`，要求新形态先守住2026非负；第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-03 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：quality-v2-cost、theme-fast；`high_return_monthly`：quality-liquidity-v27、theme-fast；`turnover_capacity`：quality-v2、quality-v27；`short_window_recovery`：theme-fast、quality-v2。

## 2026-09-03 迭代：quality-v1 中窗改善但年内反向（端点 2026-09-02）

### 上一轮候选与结果摘要

- 上轮 equal-elastic-v45 同时破坏2020/2023稳定性与2026收益，判 `reject`；theme-fast 保持短窗 robust。

### 本轮候选 ID 与命令

- 五窗实跑 `hkconnect_path2_quality_liquidity_momentum_monthly_v1`；命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1`。
- 相对 theme-fast，2020/2023 CAGR 提高 `4.81/6.98pp`、Sharpe提高 `0.406/0.432`、换手下降 `4.36/4.51x`；但2025低 `16.85pp`、2026从 `22.89%`转为 `-12.35%`，短窗子线假设失败，判 `reject`。正式 winner/robust/tracked 未变，无 evict/archive。

### 下一轮 focus 提示

- `high_return_monthly` 只保留能让2026非负的质量成本形态；第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：quality-v2-cost、theme-fast；`high_return_monthly`：theme-fast、quality-v2；`turnover_capacity`：theme-monthly-cost、quality-v2；`short_window_recovery`：theme-fast、quality-v2。


## 2026-09-02 迭代：equal-elastic v45 成本下降但全中窗护栏失守（端点 2026-09-01）

### 上一轮候选与结果摘要

- 上轮 quality-liquidity-v2 保留中窗与成本改善，但2026继续为负，只 `keep_watch`；正式 winner/robust/tracked 未变。

### 本轮候选 ID 与命令

- plan 简写 `...equal_elastic_monthly_v45` 未注册，本轮使用真实注册 ID；命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-01 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control`。
- 相对 theme-fast，2020/2023 CAGR下降 `12.97/19.19pp`、Sharpe下降 `0.497/0.726`、MaxDD恶化 `14.74/7.66pp`，2026 CAGR `-22.51%`；多重护栏命中，`reject`。正式 winner/robust/tracked 未变，无 evict/archive。

### 下一轮 focus 提示

- `elasticity_cost_control` 连续停滞17轮，停止 equal-elastic v45 同形，改验 quality-v1/v2 与 theme-fast；第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-01 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：quality-v1、quality-v2-cost；`high_return_monthly`：theme-fast、quality-v1；`turnover_capacity`：theme-monthly-cost、quality-v2；`short_window_recovery`：theme-fast、quality-v1。

## 2026-09-01 迭代：v2 保留中窗成本优势但年内继续失效（端点 2026-08-31）

### 上一轮候选与结果摘要

- `hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard` 相对 theme-fast 的2020/2023 CAGR提高 `4.76/5.66pp`、Sharpe提高 `0.431/0.409`、turnover下降约 `4.35/4.47x`，但2025 CAGR低 `18.02pp`、2026为 `-11.46%`，判 `keep_watch`。正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`。

### 下一轮 focus 提示

- `elasticity_cost_control` 转验 equal-elastic-v45 的短窗恢复；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_v45,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：equal-elastic-v45、quality-liquidity-v2；`high_return_monthly`：theme-fast、equal-elastic-v45；`turnover_capacity`：theme-monthly-cost、quality-v2；`short_window_recovery`：equal-elastic-v45、theme-fast。

## 2026-08-31 迭代：质量流动动量继续改善中窗但年内转负（端点 2026-08-28）

### 上一轮候选与结果摘要

- `hkconnect_path2_quality_liquidity_momentum_monthly_v1` 相对 theme-fast 的 2020/2023 CAGR提高 `4.84/7.04pp`、Sharpe提高 `0.390/0.402`，turnover降低约 `4.30/4.38x`；但2025 CAGR下降 `16.94pp`、2026 CAGR为 `-12.91%`，判 `keep_watch`。
- 假设“降低成本后可保住中窗改善并让年内恢复”只支持中窗与成本，不支持短窗；正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- 确认 ID：`hkconnect_path2_quality_liquidity_momentum_monthly_v1`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1`。

### 下一轮 focus 提示

- `elasticity_cost_control`：把 v1/v2 与 theme-fast 同窗确认，要求保留中窗成本优势并让2026至少转为非负；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：quality-liquidity-v1、v2-cost；`high_return_monthly`：theme-fast、quality-v1；`turnover_capacity`：theme-monthly-cost、v2-cost；`short_window_recovery`：theme-fast、equal-elastic-v45。

## 2026-08-30 迭代：质量流动动量的中窗改善与年内失效（端点 2026-08-28）

### 上一轮候选与结果摘要

- `hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard` 相对 theme-fast 的 2020/2023 CAGR 提高 `4.83/5.79pp`、Sharpe 提高 `0.413/0.395`，turnover 降约 `4.37/4.49x`；但 2026 CAGR 为 `-12.98%`，相对参考下降 `35.90pp`，仅 `keep_watch`。
- 假设“质量流动动量能以更低成本改善中窗并维持年内收益”只支持中窗与成本，短窗失败；正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- 确认 ID：`hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`。

### 下一轮 focus 提示

- `elasticity_cost_control`：把 v2 与 v1、theme-fast 同窗复核，观察降低防守滞后能否把 2026 拉回非负，同时保持中窗成本优势。第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：`hkconnect_path2_quality_liquidity_momentum_monthly_v1`、`hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`。
- `short_window_recovery`：`hkconnect_path2_theme_fast_monthly`、`hkconnect_path2_equal_elastic_monthly_v45`。
- `turnover_capacity`：`hkconnect_path2_theme_monthly_cost_control`、`hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`。

## 2026-08-29 迭代：elasticity cost-control 的年内失效（端点 2026-08-28）

### 上一轮候选与结果摘要

- `equal-elastic-v45` 的2020/2023 CAGR分别低于 theme-fast `12.96/19.20pp`，回撤与Sharpe同步恶化，且2026为 `-22.14%`，`reject`；`theme-monthly-cost` 中窗未命中硬护栏，但2026为 `-21.31%`、换手约 `7.13x`，二次判定仍 `reject`。
- theme-fast 五窗确认 `promote` incumbent，2026 CAGR `22.92%`。假设“elasticity cost-control 可保留短窗正收益并降低成本”不获支持；正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control`、`hkconnect_path2_theme_monthly_cost_control`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control,hkconnect_path2_theme_monthly_cost_control,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `elasticity_cost_control` 停止 v45/theme-cost 同形，回到质量流动性 v1/v2，要求保住中窗改善并让2026转正；下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：quality-liquidity-v2、theme-monthly-cost；`high_return_monthly`：quality-liquidity-v1、v2-cost；`biweekly_breakout`：v31-lowturn、v34-cost；`ytd_guard`：v28-ytd、v30-ytd-recovery。

## 2026-08-28 迭代：质量流动性月频中窗改善但年内反转（端点 2026-08-27）

### 上一轮候选与结果摘要

- `quality_liquidity_v1/v2` 相对 theme-fast 的2020 CAGR提高 `4.82/4.81pp`、2023提高 `7.01/5.75pp`，回撤与换手也改善，但2026 CAGR均约 `-12.6%`，判 `keep_watch`，不能以中窗强势直接晋级。
- theme-fast同窗确认 `promote` incumbent，2026 CAGR `23.82%`。假设“质量流动性月频可修复长期而不牺牲年内弹性”只支持前半段；正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_quality_liquidity_momentum_monthly_v1`、`hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `biweekly_breakout` 连续停滞后转向 `elasticity_cost_control`，要求保留正2026并把换手压低；下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control,hkconnect_path2_theme_monthly_cost_control,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：v31-lowturn、v34-cost；`high_return_monthly`：quality-liquidity-v1、v2-cost；`elasticity_cost_control`：equal-elastic-v45、theme-monthly-cost；`ytd_guard`：v28-ytd、v30-ytd-recovery。

## 2026-08-27 迭代：biweekly breakout 成本修复失败（端点 2026-08-26）

### 上一轮候选与结果摘要

- `v31_breakout_lowturn` 与 `v34_breakout_cost` 相对 theme-fast 的 2023 CAGR下降 `7.13/10.98pp`、Sharpe下降 `0.359/0.458`，且 2026 CAGR为 `-11.65/-13.02%`、换手约 `14-15x`，均 `reject`。
- theme-fast 五窗确认 `promote` incumbent，2026 CAGR `23.03%`；假设“biweekly breakout 可降低成本且修复年内收益”不获支持。正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_biweekly_cost_guard_v31_breakout_lowturn_repair`、`hkconnect_path2_theme_biweekly_cost_guard_v34_breakout_cost_repair`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v31_breakout_lowturn_repair,hkconnect_path2_theme_biweekly_cost_guard_v34_breakout_cost_repair,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `biweekly_breakout` 连续失败，转验质量流动性月频 v1/v2 与 theme-fast 的年内/中窗边界；下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：v31-lowturn、v34-cost；`high_return_monthly`：quality-liquidity-v1、v2-cost；`elasticity_cost_control`：equal-elastic-v45、theme-monthly-cost；`ytd_guard`：v28-ytd、v30-ytd-recovery。

## 2026-08-26 迭代：biweekly breakout 高换手与年内失效否定（端点 2026-08-25）

### 上一轮候选与结果摘要

- `v21/v25` 相对 `theme_fast_monthly` 的2020 CAGR提高 `6.54/6.74pp`，但2020 MaxDD恶化 `9.12/6.53pp`，换手提高约 `6-7x`，2026 CAGR为 `-7.44/-4.54%`；两者均触发稳定性护栏并 `reject`。假设“biweekly breakout 可在成本守门下兼顾中窗与年内收益”不获支持。
- `theme_fast_monthly` 五窗确认 `promote` incumbent，2026 CAGR `25.36%`；artifact 保持 v25 为 since_2017_01 window winner，本轮未发生 winner/robust/tracked ID 变化，且该窗口排序不改变 scorecard 的 `reject`。无 evict/archive。完整卡见 `results/research/a_share/research_iteration_scorecard_20260826.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair`、`hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair,hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- rotation=`biweekly_breakout`，停止 v21/v25 同形，转验低换手 v31 与成本修复 v34，要求2020 MaxDD不恶化5pp且2026转正；下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v31_breakout_lowturn_repair,hkconnect_path2_theme_biweekly_cost_guard_v34_breakout_cost_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：v31-lowturn、v34-cost-repair；`high_return_monthly`：quality-liquidity-v1、v2-cost；`elasticity_cost_control`：v34-cost-repair、theme-monthly-cost-control；`cost_stress`：v27、theme-fast。

## 2026-08-25 迭代：v31/v32 中窗前沿与年内失效确认（端点 2026-08-24）

### 上一轮候选与结果摘要

- `v31/v32` 相对 robust `theme_fast_monthly` 的2020 CAGR提高 `3.42/2.53pp`、2023提高 `3.86/2.57pp`，回撤与换手同步改善；但2026 CAGR为 `-13.80/-11.66%`，因此均 `keep_watch`。中窗质量假设获支持，年内恢复假设再次不获支持。
- `theme_fast_monthly` 五窗确认 `promote` incumbent，2026 CAGR `24.94%`；正式 robust/tracked 未改变，无 evict/archive。Path2 已连续停滞11轮，下一轮停止 v31/v32 同形。完整卡见 `results/research/a_share/research_iteration_scorecard_20260825.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`、`hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- rotation=`high_return_monthly`，转验质量流动性 v1/v2 与 theme-fast 锚，要求2026转正且保住2020/2023优势；下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：quality-liquidity-v1、v2-cost；`elasticity_cost_control`：quality-liquidity-v2、theme-monthly-cost-control；`biweekly_breakout`：v21、v25；`cost_stress`：v27、theme-fast。

## 2026-08-24 迭代：高收益月频年内修复再次未通过（端点 2026-08-21）

### 上一轮候选与结果摘要

- `v28/v30` 相对 robust `theme_fast_monthly` 的 2020 CAGR提高 `5.35/4.69pp`、2023提高 `8.09/6.58pp`，回撤与换手同步改善；但 2025 CAGR下降约 `16pp`、2026 CAGR为 `-8.17/-8.64%`，均 `keep_watch`。中窗质量假设获支持，年内恢复假设不获支持。
- `theme_fast_monthly` 五窗确认 `promote` incumbent；正式 robust/tracked 未改变，无 evict/archive。Path2 已连续停滞10轮，必须换验 v31/v32，停止重复 v28/v30。完整卡见 `results/research/a_share/research_iteration_scorecard_20260824.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair`、`hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- rotation=`high_return_monthly`，下一轮改验 v31/v32 的恢复守门，要求2026转正且保住2020/2023优势；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：v31、v32；`elasticity_cost_control`：quality-liquidity-v2、theme-monthly-cost-control；`biweekly_breakout`：v21、v25；`cost_stress`：v27、theme-fast。

## 2026-08-23 迭代：质量流动性中窗与年内冲突复核（端点 2026-08-21）

### 上一轮候选与结果摘要

- `quality_liquidity_v2/v27` 相对 robust `theme_fast_monthly` 的 2020 CAGR提高 `4.94/7.24pp`、2023提高 `6.00/10.22pp`，回撤和换手也更优；但 2026 CAGR分别低 `37.40/33.22pp` 且转负，均 `keep_watch`。
- `theme_fast_monthly` 五窗确认 `promote` incumbent；v27 继续是 2020/2023 window winner，但未升为 robust，正式 tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `high_return_monthly` 只继续年内修复，要求 2026 转正且保住 2020/2023 优势；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：v27、v30；`elasticity_cost_control`：quality-liquidity-v2、theme-monthly-cost-control；`biweekly_breakout`：v21、v25；`cost_stress`：v27、theme-fast。

## 2026-08-22 迭代：v28/v30 年内恢复边界确认（端点 2026-08-21）

### 上一轮候选与结果摘要

- `v28/v30` 相对 robust `theme_fast_monthly` 将 2020 CAGR改善 `5.35/4.69pp`、2023改善 `8.09/6.58pp`，同时显著降低换手与回撤；但 2026 CAGR为 `-8.17/-8.64%`，且 2025 CAGR低约 `16pp`，均判 `keep_watch`。中窗质量假设获支持，年内恢复假设不获支持。
- theme-fast 五窗确认 `promote` incumbent，2026 CAGR `26.73%`；正式 robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair`、`hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `high_return_monthly` 已连续出现“中窗强、2026 负”，下一轮回到月频质量流动性与主题快线之间的成本边界；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：v27、v30；`elasticity_cost_control`：quality-liquidity-v2、theme-monthly-cost-control；`biweekly_breakout`：v21、v25（仅历史边界）；`cost_stress`：v27、theme-fast。

## 2026-08-21 迭代：质量流动性中窗优势与短窗失效（端点 2026-08-20）

### 上一轮候选与结果摘要

- `quality_liquidity_v1` / `high_return_v27` 相对 theme-fast 的 2020 CAGR改善 `4.96/7.22pp`、2023改善 `7.28/10.18pp`，且风险/换手更低；但 2026 CAGR为 `-12.55/-8.74%`，只能 `keep_watch`。`theme_fast_monthly` 五窗确认 `promote` incumbent，2026 CAGR `23.97%`。
- 假设“质量流动性月频可保持中窗优势并修复 2026”仅获中窗支持，短窗未通过；正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_quality_liquidity_momentum_monthly_v1`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-20 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `high_return_monthly` 继续检查 v28/v30 的年内恢复边界；只有 2026 转正且中窗优势不丢失才保留 active watch。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：v28-ytd、v30-ytd；`elasticity_cost_control`：v45、theme-monthly-cost-control（仅历史边界）；`biweekly_breakout`：v21、v25（仅历史边界）；`cost_stress`：quality-liquidity-v27、theme-fast。

## 2026-08-20 迭代：elasticity cost-control 失败确认（端点 2026-08-19）

### 上一轮候选与结果摘要

- `equal_elastic...v45` 在中窗触发多项护栏且 2026 CAGR `-29.56%`，`theme_monthly_cost_control` 虽未破坏中窗硬阈值但 2026 CAGR `-22.40%`，两者均 `reject`；`theme_fast_monthly` 五窗确认 `promote` incumbent，2026 CAGR `23.88%`。实验假设“降低弹性与成本可保留主题收益并修复风险”不成立。正式 window winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control`、`hkconnect_path2_theme_monthly_cost_control`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control,hkconnect_path2_theme_monthly_cost_control,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- 停止 v45/theme-cost 同形扩参，回到质量流动性月频线观察能否保持中窗优势并令 2026 转正；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：v45、theme-monthly-cost-control；`high_return_monthly`：theme-fast、quality-liquidity-v1；`biweekly_breakout`：v21、v25（历史对照）；`cost_stress`：v45、theme-monthly-cost-control。

## 2026-08-19 迭代：biweekly breakout 成本边界淘汰（端点 2026-08-18）

### 上一轮候选与结果摘要

- `theme_biweekly_cost_guard_v21/v25` 相对 theme-fast 的 2020 CAGR提高 `6.30/6.50pp`，但 v21 的 2023 Sharpe下降 `0.346`，v25下降 `0.302`，且两者 2020 MaxDD恶化 `8.82/6.23pp`、2026 CAGR为 `-10.35/-7.41%`、turnover `18.89/17.59x`，均 `reject`。假设“biweekly breakout 能以成本控制修复短窗”不成立；theme-fast 同窗确认 `promote` incumbent。正式 window winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair`、`hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair,hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair,hkconnect_path2_theme_fast_monthly`。本轮已修复 plan 中错误的 `theme_time_biweekly` selector。

### 下一轮 focus 提示

- guard 已轮换到 `elasticity_cost_control`，停止 v21/v25 同形扩参；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control,hkconnect_path2_theme_monthly_cost_control,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：equal-elastic-v45、theme-monthly-cost-control；`high_return_monthly`：theme-fast、quality-liquidity-v1；`biweekly_breakout`：v21、v25（停止同形，仅历史对照）；`cost_stress`：v45、theme-monthly-cost-control。

## 2026-08-18 迭代：质量流动性中窗/短窗再确认（端点 2026-08-18）

### 上一轮候选与结果摘要

- `quality_liquidity_momentum_monthly_v1` / `high_return...v27_cost_guard` 相对 `theme_fast_monthly` 将 2020 CAGR改善 `4.76/7.00pp`、2023 CAGR改善 `6.84/9.75pp`，且 turnover少约 `4.2-5.0x`；但 2025 CAGR下降 `18.03/15.90pp`，2026 CAGR为 `-13.90%/-10.05%`，分别落后锚 `39.37/35.51pp`，均 `keep_watch`。假设“成本控制可保住中窗并修复短窗”仅获中窗支持；`theme_fast_monthly` 同窗 `promote` incumbent。正式 winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_quality_liquidity_momentum_monthly_v1`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-08-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `elasticity_cost_control` 暂停月频质量流动性同形扩参，转查 biweekly breakout 历史锚能否修复 2026；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_time_biweekly_cost_guard_v21_breakout_repair,hkconnect_path2_theme_time_biweekly_cost_guard_v25_breakout_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：quality-liquidity-v1、v27-cost-guard；`high_return_monthly`：theme-fast、quality-liquidity-v1；`biweekly_breakout`：v21-breakout、v25-breakout；`cost_stress`：v21、v25。

## 2026-08-16 迭代：elasticity cost-control 中窗/短窗分化（端点 2026-08-14）

### 上一轮候选与结果摘要

- `quality_liquidity_v27_cost_guard` / `quality_liquidity_momentum_v2` 相对 robust `theme_fast_monthly` 将 2020/2023 CAGR改善 `6.87/9.51pp` 与 `4.52/5.20pp`，回撤更浅、turnover少约 `4.2-4.5x`；但 2025 CAGR下降 `16.64/20.08pp`，2026 CAGR为 `-11.80%/-16.31%`，均 `keep_watch`。`theme_fast_monthly` 五窗 minCAGR `13.59%`，同窗 `promote` incumbent；正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`、`hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-14 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `elasticity_cost_control` 不继续 v2 同形降风险，改用 v1 与 v27 对照，硬观察条件仍是 2026 转正；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：quality-liquidity-v1、v27-cost-guard；`high_return_monthly`：theme-fast、quality-liquidity-v1；`biweekly_breakout`：v21/v25 历史锚、新信号待注册；`cost_stress`：v21、v25。

## 2026-08-15 迭代：质量流动性月频替代信号确认（端点 2026-08-14）

### 上一轮候选与结果摘要

- `quality_liquidity_momentum_monthly_v1` / `v2_cost_guard` 相对 robust `theme_fast_monthly` 将 2020/2023 CAGR 改善 `4.60/6.60pp` 与 `4.52/5.20pp`，回撤更浅、turnover 降至约 `4x`；但 2025 CAGR下降 `18.75/20.08pp`，2026 CAGR为 `-15.60%/-16.31%`，均 `keep_watch`。假设“新月频质量流动信号可修复中窗并控制成本”部分成立，短窗仍未确认。
- `theme_fast_monthly` 五窗 minCAGR `13.59%`，同窗确认 `promote` incumbent；正式 window winner/robust/tracked 未改变，无 evict/archive。scorecard：`results/research/a_share/research_iteration_scorecard_20260815.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_quality_liquidity_momentum_monthly_v1`、`hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-14 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- rotation 已转 `elasticity_cost_control`；下一轮用正式中窗赢家 v27 对照 v2 与 theme-fast，要求 2026 至少转正；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：quality-liquidity-v2、v27-cost-guard；`high_return_monthly`：theme-fast、quality-liquidity-v1；`biweekly_breakout`：v21/v25 历史锚、新信号待注册；`cost_stress`：v21、v25。

## 2026-08-14 迭代：双周成本基线终止确认（端点 2026-08-13）

### 上一轮候选与结果摘要

- v21/v25 虽在 2020 CAGR 相对 theme-fast 改善 `5.64/5.90pp`，但 2020 MaxDD 恶化 `9.07/6.46pp`，2023 CAGR/Sharpe 同时触发护栏，2026 CAGR 为 `-13.86%/-10.49%`，均 `reject`。假设“双周成本线能作为中短窗竞争基线”不成立，停止同形参数梯度。
- theme-fast 2020/2023/2026 CAGR 为 `17.03%/21.36%/29.83%`，同窗 `promote` incumbent；正式 winner/robust/tracked 未改变，无 evict/archive。scorecard：`results/research/a_share/research_iteration_scorecard_20260814.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair`、`hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-13 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair,hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `biweekly_breakout` 旧参数线已终止；下一轮只接受新信号定义，未注册前先确认新月频质量流动信号。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：v21/v25（历史锚）、新信号待注册；`elasticity_cost_control`：quality-liquidity-v2、v25；`high_return_monthly`：theme-fast、quality-liquidity-v1；`cost_stress`：v21、v25。

## 2026-08-13 二次迭代：双周失败后的替代信号确认（端点 2026-08-12）

### 上一轮候选与结果摘要

- 新信号替代 `quality_liquidity_momentum_monthly_v1/v2` 相对 theme-fast 在 2020/2023 CAGR 提高 `4.53/6.47pp` 与 `4.44/5.05pp`，turnover 降约 `4.3-4.5x`，验证中窗质量/流动性假设；但 2025 CAGR 下降约 `19-21pp`、2026 CAGR 为 `-15.88%/-16.65%`，均 `keep_watch`，不能 promote。
- theme-fast 以 2020/2023/2026 CAGR `16.81%/20.93%/26.74%` 同窗确认 `promote` incumbent。正式 winner/robust/tracked 未改变，无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260813_iter2.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_quality_liquidity_momentum_monthly_v1`、`hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `biweekly_breakout` 仍停止旧参数梯度；下一轮先确认 `theme_biweekly_cost_guard_v21/v25` 是否能作为差异化成本基线，再决定是否注册新信号定义。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair,hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：v21-breakout、v25-breakout；`elasticity_cost_control`：quality-liquidity-v2、v25；`high_return_monthly`：theme-fast、quality-liquidity-v1；`cost_stress`：v21、v25。

## 2026-08-13 迭代：月频质量收益修复（端点 2026-08-12）

### 上一轮候选与结果摘要

- 停止已连续失败的双周 breakout 同形线，改跑月频 `v31/v46`。v31 相对 theme-fast 在 2020/2023 CAGR 提高 `3.02pp/3.10pp`、Sharpe 提高 `0.348/0.312`，turnover 降约 `4.5x`；v46 主要改善 MaxDD `8.23pp` 并降 turnover。但两者 2026 CAGR 为 `-18.21%/-10.97%`，均只 `keep_watch`，不能因中窗改善 promote。
- `theme_fast_monthly` 以 2020/2023/2026 CAGR `16.81%/20.93%/26.74%` 同窗确认 `promote` incumbent。正式 winner/robust/tracked 未变，无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260813.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`、`hkconnect_path2_high_return_monthly_quality_liquidity_v46_ytd_guard`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v46_ytd_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `biweekly_breakout` 只接受新信号定义；未注册新定义前，下一轮第一条命令先确认月频 `quality_liquidity_momentum` 能否保住 2026：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：v29、v31（历史锚，仅用于新信号对照）；`elasticity_cost_control`：quality-liquidity-v2、v46；`high_return_monthly`：theme-fast、quality-liquidity-v31；`cost_stress`：v46、quality-liquidity-v2。

## 2026-08-12 四次迭代：双周突破参数终端确认（端点 2026-08-11）

### 上一轮候选与结果摘要

- 两批实跑 v32/v34/v29/v31 与 theme-fast 锚。v29 是双周组最好者，2020/2023/2026 CAGR 为 `18.44%/13.53%/-19.85%`、turnover `11.93/12.51/16.29x`；其余候选 2026 为 `-21.80%~-22.49%`，均未修复短窗且成本高，全部 `reject`。
- `hkconnect_path2_theme_fast_monthly` 以 2020/2023/2026 CAGR `16.97%/21.25%/29.02%` 同窗确认 `promote` incumbent。winner/robust/tracked 不变；双周 breakout 连续多轮无改善，停止同形扩参，无新增 archive 物理删除。scorecard：`results/research/a_share/research_iteration_scorecard_20260812_iter4.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_biweekly_cost_guard_v32_breakout_repair`、`...v34_breakout_cost_repair`、`...v29_breakout_turnover_cap`、`...v31_breakout_lowturn_repair`、`hkconnect_path2_theme_fast_monthly`。
- 命令类型：五窗口增量 `--only-strategy-ids`；第二批命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v29_breakout_turnover_cap,hkconnect_path2_theme_biweekly_cost_guard_v31_breakout_lowturn_repair,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `biweekly_breakout` 同形线已终止；下一轮若再启用，只接受新信号定义。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v47_return_drawdown_balance,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：v29、v31（仅历史锚）；`elasticity_cost_control`：quality-liquidity-v2、v31；`high_return_monthly`：theme-fast、high-return-v47；`cost_stress`：v29、v31。

## 2026-08-12 三次迭代：双周突破低换手确认（端点 2026-08-11）

### 上一轮候选与结果摘要

- v47/v52 的 2020/2023/2026 CAGR 分别为 `7.80%/4.39%/-17.11%`、`6.73%/3.86%/-21.35%`，中窗 MaxDD 最深 `-39.13%/-36.31%`，低换手没有修复收益或风险，均 `reject`。
- `hkconnect_path2_theme_fast_monthly` 为 `16.97%/21.25%/29.02%`，同窗确认 `promote` incumbent。winner/robust/tracked 未变，无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260812_iter3.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v47_lowturn_confirmation`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v47_lowturn_confirmation,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `biweekly_breakout` 停止 v47/v52 同形扩参，改验证较早 breakout cost 参数能否在相邻短窗保住正收益；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v32_breakout_repair,hkconnect_path2_theme_biweekly_cost_guard_v34_breakout_cost_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：v32-breakout、v34-cost-repair；`elasticity_cost_control`：quality-liquidity-v2、v34；`high_return_monthly`：theme-fast-monthly、quality-momentum-v1；`cost_stress`：v32、v34。

## 2026-08-12 二次迭代记录（端点 2026-08-11）

### 上一轮候选与结果摘要

- biweekly breakout v46/v48 的 2020/2023/2026 CAGR 为 `7.77%/4.71%/-20.10%`、`7.41%/3.68%/-22.61%`；两条在中窗 CAGR、Sharpe、MaxDD 均触发护栏，`reject`。
- `hkconnect_path2_theme_fast_monthly` 以 `16.97%/21.25%/29.02%` 同窗确认 `promote` incumbent。正式 winner/robust/tracked 未变，无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260812_iter2.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v46_lowturn_confirmation`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v48_lowdraw_terminal`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v46_lowturn_confirmation,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v48_lowdraw_terminal,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `biweekly_breakout` 停止 v46/v48，改试 v47/v52 的低换手相邻线，仍要求中窗三项护栏全部通过。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v47_lowturn_confirmation,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout` / `elasticity_cost_control`：v47-lowturn、v52-lowturn-repair；`high_return_monthly`：theme-fast-monthly、quality-momentum-monthly-v1；`cost_stress`：v44-lowturn、v47-lowturn。

## 2026-08-12 迭代记录（端点 2026-08-11）

### 上一轮候选与结果摘要

- biweekly-breakout v21/v25 的 2020 CAGR `22.21%/22.51%`，但 2023 CAGR 相对 theme-fast 分别下降 `4.62pp/3.89pp`，2020 MaxDD 也恶化约 `9.1pp/6.5pp`，且 2026 为负，均 `reject`；双周 breakout 的弹性未转化为稳定收益。
- `hkconnect_path2_theme_fast_monthly` 以 2020/2023/2026 CAGR `16.97%/21.25%/29.02%` 同窗确认 `promote` incumbent。正式 ID 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair`、`hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair,hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `biweekly_breakout` 停止 v21/v25 同形扩参，转向 v46 低换手与 v48 低回撤终端参数，继续保留 theme-fast 锚。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v46_lowturn_confirmation,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v48_lowdraw_terminal,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：high-return-v27、high-return-v28；`biweekly_breakout`：v46-lowturn、v48-lowdraw；`elasticity_cost_control`：quality-liquidity-v2、v46；`theme_fast_confirmation`：theme-fast-monthly、v48。

## 2026-08-11 二次迭代记录（约 07:38 CST）

### 上一轮候选与结果摘要

- theme-monthly-cost-control 的 2020/2023 CAGR 为 `21.53%/20.17%`，未破坏中窗但 2026 为 `-18.31%`，`keep_watch`；quality-liquidity-v2 的 2020/2023 CAGR `21.56%/26.59%`、回撤与换手均优于 theme-fast，但 2026 为 `-14.23%`，只能 `keep_watch`，不能因中窗改善直接晋级。
- `hkconnect_path2_theme_fast_monthly` 以 2020/2023/2026 CAGR `17.41%/22.10%/35.40%` 同窗确认 `promote` incumbent；正式 ID 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_monthly_cost_control`、`hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_cost_control,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### 下一轮 focus 提示

- `high_return_monthly` 保留 quality-v2 的中窗信号，下一轮复核 v27/v28 的高收益月频相邻成本线并保留 theme-fast 锚。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：high-return-v27、high-return-v28；`biweekly_breakout`：v51（待注册确认）、v52；`elasticity_cost_control`：quality-liquidity-v2、theme-monthly-cost-control；`theme_fast_confirmation`：theme-fast-monthly、high-return-v27。

## 2026-08-11 迭代记录

### 上一轮候选与结果摘要

- v52 lowturn-repair 与 equal-elastic-v45 的 2020/2023/2026 CAGR 为 `7.66%/5.54%/-13.24%`、`3.89%/1.70%/-21.51%`，收益、回撤和 Sharpe 多项触发护栏，均 `reject`。`hkconnect_path2_theme_fast_monthly` 为 `17.41%/22.10%/35.40%`，确认 `promote` incumbent；正式 ID 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair`、`hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair,hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control,hkconnect_path2_theme_fast_monthly`。原计划 v51 未被当前 variant set 生成，以 v45 完成同 focus 替代。

### 下一轮 focus 提示

- `high_return_monthly` 停止 v52/v45 扩参，重新比较两条已存在的月频成本/质量线；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_cost_control,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：theme-monthly-cost-control、quality-liquidity-v2；`biweekly_breakout`：v51（待注册确认）、v52；`elasticity_cost_control`：equal-elastic-v45、theme-monthly-cost-control；`theme_fast_confirmation`：theme-fast-monthly、quality-liquidity-v2。

## 2026-08-10 二次迭代记录（约 07:27 CST）

### 上一轮候选与结果摘要

- biweekly breakout v21/v25 的 2020/2023/2026 CAGR 为 `21.67%/15.71%/-15.91%`、`22.01%/16.50%/-12.53%`；均因中窗回撤/收益护栏触发而 `reject`。
- `hkconnect_path2_theme_fast_monthly` 为 `17.89%/23.03%/33.62%`、平均 turnover `7.82x`，确认 `promote` incumbent；winner / robust / tracked ID 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair`、`hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述3个ID>`。

### 下一轮 focus 提示

- `high_return_monthly` 停止 v21/v25 突破扩参，改验 v51/v52 elasticity-cost-control，目标是降低回撤并使 2026 转正。第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v51_elasticity_cost_control,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：theme-fast、quality-liquidity-v2；`biweekly_breakout`：v51、v52；`elasticity_cost_control`：v51、equal-elastic-v45；`theme_fast_confirmation`：theme-fast-monthly、theme-fast-biweekly。

## 2026-08-10 迭代记录

### 上一轮候选与结果摘要

- theme-monthly cost-control 与 quality-liquidity v2 的 2020/2023/2026 CAGR 为 `21.91%/20.86%/-19.81%`、`21.14%/25.81%/-16.28%`；中窗有局部价值但 2026 为负，均 `keep_watch`，不能晋级。
- `hkconnect_path2_theme_fast_monthly` 为 `17.89%/23.03%/33.62%`、平均 turnover `7.82x`，确认 `promote` incumbent；winner / robust / tracked ID 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_monthly_cost_control`、`hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述3个ID>`。

### 下一轮 focus 提示

- `high_return_monthly` 保留本轮两条观察线，但新增预算改给 biweekly breakout repair，目标是修复 2026 且不丢失 2023 收益；第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair,hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：theme-monthly-cost-control、quality-liquidity-v2；`biweekly_breakout`：v21-breakout-repair、v25-breakout-repair。
- `elasticity_cost_control`：quality-liquidity-v2、theme-monthly-cost-control；`theme_fast_confirmation`：theme-fast-monthly、v21-breakout-repair。

## 2026-08-09 二次迭代记录（约 08:00 CST）

### 上一轮候选与结果摘要

- 五窗口确认 high-return v40、equal-elastic cost-guard v45 与 theme-fast incumbent。假设是成本/弹性控制能降低风险；v40/v45 的 2020/2023/2026 CAGR 为 `16.93%/17.64%/-19.30%`、`3.43%/0.87%/-23.41%`，均触发护栏，`reject`。
- theme-fast 为 `17.89%/23.03%/33.62%`、平均 turnover `7.82x`，确认 `promote` incumbent；winner / robust / tracked ID 未变，无 evict。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v40_elasticity_cost_control`、`hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述3个ID>`。

### 下一轮 focus 提示

- `high_return_monthly` 停止负 2026 的 v40/v45，改验 theme-monthly cost-control 与质量流动成本变体。第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_cost_control,hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_theme_monthly_cost_control`、`...quality_liquidity_momentum_monthly_v2_cost_guard`；`biweekly_breakout`：`...theme_biweekly_cost_guard_v21_breakout_repair`、`...v25_breakout_repair`。
- `elasticity_cost_control`：`hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control`、`hkconnect_path2_theme_monthly_cost_control`；`theme_fast_confirmation`：`hkconnect_path2_theme_fast_monthly`、`hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair`。

## 2026-08-09 迭代记录

### 上一轮候选与结果摘要

- 五窗口确认 `...high_return...v44`、替代补跑 `...v45_2023_repair` 与 `hkconnect_path2_theme_monthly_fast`；CAGR（2020/2023/2026）为 `13.00%/13.54%/-19.97%`、`13.26%/13.59%/-19.37%`、`17.89%/23.03%/33.62%`。
- v44/v45 均 `reject`；theme-fast 以稳定短中窗表现通过确认，`promote`（确认资格，不改变 window winner / robust / tracked）。原计划 v42 因不在 active registry 未实跑，已以 v45 补足配额。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly`、`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v45_2023_repair`、`hkconnect_path2_theme_fast_monthly`。
- 命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述3个ID>`。

### 下一轮 focus 提示

- `high_return_monthly`：不再沿 v44/v45 负 2026 形态扩参，转为 elasticity/cost control；第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v40_elasticity_cost_control,hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v40_elasticity_cost_control`、`hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control`。
- `theme_fast_confirmation`：`hkconnect_path2_theme_monthly_fast`、`hkconnect_path2_theme_monthly_fast_cost_guard`。

## 2026-08-08 二次迭代记录（约 07:30 CST）

### 上一轮候选与结果摘要

- 本轮确认 high-return-monthly cost-control v41/v43。假设是保住中窗收益并修复 2026；实际 2020/2023/2026 CAGR 为 `16.32%/17.88%/-15.07%`、`13.27%/14.57%/-19.66%`，中窗与短窗均退化，判 `reject`。
- theme-fast-monthly 为 `17.89%/23.03%/33.62%`，确认 `promote` incumbent；winner/robust/tracked 无变化，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v43_high_return_monthly,hkconnect_path2_theme_fast_monthly
```

### 下一轮 focus 提示

- 最终 guard focus 仍为 `high_return_monthly`；停止 v41/v43 同形线，改验 v42/v44 两个相邻月频参数，同时以 theme-fast 作统一对照；第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v42_high_return_monthly,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `high_return_monthly`：v42、v44；`biweekly_breakout`：v52-lowturn、v53-drawdown；`elasticity_cost_control`：v51、equal-elastic-monthly-cost-guard；`drawdown_guard`：v48、v53。

## 2026-08-08 迭代记录（约 01:30 CST）

### 上一轮候选与结果摘要

- `high_return_monthly` 确认 v27/v28。假设是较低换手的月频质量流动性组合可保中窗高收益；实际 2020/2023 CAGR 为 `23.64%/30.43%`、`21.79%/28.32%`，但 2026 为 `-10.89%/-13.03%`，均只 `keep_watch`。
- theme-fast-monthly 对照为 `17.89%/23.03%/33.62%`、平均 turnover `7.82x`，确认 `promote` incumbent；winner/robust/tracked 无变化，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_theme_fast_monthly
```

### 下一轮 focus 提示

- 继续 `high_return_monthly`，改验 v41/v43 cost-control；目标是在保留 2020/2023 收益的同时让 2026 转正并降低换手。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v43_high_return_monthly,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `high_return_monthly`：v41、v43；`biweekly_breakout`：v43-lowdraw、v44-lowturn。
- `elasticity_cost_control`：equal-elastic-monthly-cost-guard、theme-monthly-cost-control；`drawdown_guard`：v51、v53。

## 2026-08-07 二次迭代记录（约 07:24 CST）

### 上一轮候选与结果摘要

- 原计划 v54/v55 已在 `HK_ARCHIVED_STRATEGY_IDS`，当前生成器跳过，未把归档 selector 计入实验数；本轮改跑 active v48/v52。两条的 2020/2023/2026 CAGR 为 `7.35%/3.56%/-20.06%`、`6.77%/3.92%/-18.10%`，CAGR/MaxDD/Sharpe 多项护栏触发，均 `reject`。
- `hkconnect_path2_theme_fast_monthly` 为 `17.90%/23.05%/33.83%`，确认 `promote` incumbent，不是挑战者替换；正式 winner/robust/tracked 未改变，无新增 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v48_lowdraw_terminal,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair,hkconnect_path2_theme_fast_monthly
```

### 下一轮 focus 提示

- 最终 guard 仍指向 `biweekly_breakout`；停止 v48/v52 同形，下一轮改验 active v43/v44，并保留 theme-fast。目标是修复 2026、显著降低换手且不触发 2020/2023 护栏；第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v43_lowdraw_retest,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v44_lowturn_confirmation,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `high_return_monthly`：v27、v28；`biweekly_breakout`：v43、v44（v54/v55 已归档）。
- `elasticity_cost_control`：equal-elastic-monthly-cost-guard、theme-monthly-cost-control；`drawdown_guard`：v51、v53。

## 2026-08-07 迭代记录

### 上一轮候选与结果摘要

- 按 `high_return_monthly` 确认 quality-liquidity v32/v46。两者 2020/2023 CAGR 为 `18.97%/22.79%`、`17.73%/21.24%`，未触发硬护栏但 2026 为 `-16.57%/-11.99%`，均 `keep_watch`，不能凭中窗收益晋级。
- `hkconnect_path2_theme_fast_monthly` 为 `17.90%/23.05%/33.83%`，五窗均正，确认 `promote` incumbent，不是挑战者替换；正式 robust/tracked 暂未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v46_ytd_guard,hkconnect_path2_theme_fast_monthly
```

### 下一轮 focus 提示

- v32/v46 仅保留短窗修复观察；最终 guard 仍为 `high_return_monthly`，下一轮改验 v27/v28，并保留 theme-fast robust。要求 2026 转正且 turnover 明显低于主题线；第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `high_return_monthly`：v27、v28；`elasticity_cost_control`：equal-elastic-cost-guard、theme-monthly-cost-control。
- `biweekly_breakout`：v54-return-recovery、v55-quality-recovery；`drawdown_guard`：v51、v53。

## 2026-08-06 迭代记录

### 上一轮候选与结果摘要

- 按 elasticity-cost 确认 v33/v46，并与 theme-fast robust 同窗比较。v33/v46 的 2020/2023/2026 CAGR 为 `5.30%/1.78%/-30.46%`、`1.90%/-1.21%/-29.35%`，中窗 CAGR/Sharpe/MaxDD 多项触发护栏，均 `reject`。
- `hkconnect_path2_theme_fast_monthly` 为 `17.94%/23.15%/34.59%`，五窗均正，确认 `promote`（incumbent 确认，不是挑战者替换）；正式 window winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v33_elasticity_cost_repair,hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal,hkconnect_path2_theme_fast_monthly
```

### 下一轮 focus 提示

- 最终 guard 仍指向 `elasticity_cost_control`；v33/v46 同形停止，下一轮改验基础 equal-elastic cost-guard 与 theme monthly cost-control，并保留 theme-fast robust。目标是降低换手，同时不触发 2020/2023 稳定性护栏且 2026 非负；第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard,hkconnect_path2_theme_monthly_cost_control,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `elasticity_cost_control`：equal-elastic-monthly-cost-guard、theme-monthly-cost-control；`biweekly_breakout`：v54-return-recovery、v55-quality-recovery。
- `high_return_monthly`：quality-liquidity-v32、v46-ytd；`drawdown_guard`：v51、v53。

## 2026-08-05 二次迭代记录（约 07:29 CST）

### 上一轮候选与结果摘要

- 按 `biweekly_breakout` 确认 v48/v52，并与 `hkconnect_path2_theme_fast_monthly` 同窗比较。两条挑战者 2020/2023/2026 CAGR 为 `7.13%/3.16%/-22.04%`、`6.50%/3.43%/-20.55%`，中窗分别下降约 `10.68/19.73pp`、`11.31/19.46pp`，均 `reject`。
- theme-fast 为 `17.81%/22.89%/32.72%`，五窗均正，确认 `promote` 并维持 incumbent robust；不是挑战者替换。正式 window winner/robust/tracked ID 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v48_lowdraw_terminal,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair,hkconnect_path2_theme_fast_monthly
```

### 下一轮 focus 提示

- v48/v52 已证伪，现有 `biweekly_breakout` active 边界耗尽；下一轮转向 elasticity-cost v33/v46，检验成本约束能否在不破坏中窗时降低换手。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v33_elasticity_cost_repair,hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `high_return_monthly`：quality-liquidity-v32、v46-ytd；`biweekly_breakout`：v48、v52（本轮 reject，停止同形）。
- `elasticity_cost_control`：monthly-v33、monthly-v46；`drawdown_guard`：v51、v53（历史对照）。

## 2026-08-05 迭代记录（约 01:28 CST）

### 上一轮候选与结果摘要

- 按 `high_return_monthly` 确认 v41 与替代 active v44；原计划 v37 已不在当前 active 生成集合，脚本跳过并留痕。v41/v44 的 2020/2023/2026 CAGR 为 `16.30%/17.84%/-15.71%`、`13.44%/14.36%/-18.31%`，均破坏中窗或短窗，判 `reject`。
- theme-fast 为 `17.81%/22.89%/32.72%`，五窗均正，确认 `promote` 并维持 incumbent robust；不是挑战者替换。winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly,hkconnect_path2_theme_fast_monthly
```

### 下一轮 focus 提示

- 最终 guard 仍为 `high_return_monthly`。停止 v41/v44 同形，改验 active quality-liquidity v32/v46，要求 2023 不触发护栏且 2026 非负。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v46_ytd_guard,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `high_return_monthly`：quality-liquidity-v32、v46；`biweekly_breakout`：v48、v52。
- `elasticity_cost_control`：monthly-v33、monthly-v46；`drawdown_guard`：v51、v53（历史/归档对照）。

## 2026-08-04 二次迭代记录（约 07:29 CST）

### 上一轮候选与结果摘要

- 按上一 focus `high_return_monthly` 五窗口确认 v41/v43，并与 theme-fast robust 同窗比较。v41/v43 的 2020/2023/2026 CAGR 分别为 `16.22%/17.71%/-16.55%`、`13.38%/14.77%/-21.62%`；v41 触发 2023 CAGR 护栏，v43 中长窗与短窗均弱，均 `reject`。
- theme-fast 为 `17.92%/23.11%/34.41%`，五窗均正，确认 `promote` 资格并维持 incumbent robust；没有 window winner/robust/tracked 替换，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v43_high_return_monthly,hkconnect_path2_theme_fast_monthly
```

五窗口 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260804_iter2.json`。

### 下一轮 focus 提示

- 最终 rotation 转为 `biweekly_breakout`。已归档 v54/v55 不再作为可执行候选，下一轮改验未归档 active v48-lowdraw 与 v52-lowturn，对照 theme-fast，要求 2023 不触发护栏且 2026 非负；第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v48_lowdraw_terminal,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `biweekly_breakout`：v48-lowdraw-terminal、v52-lowturn-repair；`high_return_monthly`：v41、v43。
- `elasticity_cost_control`：monthly-v33、monthly-v46；`drawdown_guard`：v51、v53（仅历史/归档对照，不进入 active 命令）。

## 2026-08-04 迭代记录（约 01:30 CST）

### 上一轮候选与结果摘要

- `elasticity_cost_control` 确认 v33、v17 与 theme-fast。v33/v17 的 2020/2023/2026 CAGR 分别为 `4.99%/1.21%/-33.39%`、`6.47%/-0.34%/-35.00%`，中窗和短窗均明显退化，判 `reject`；成本约束修复跨窗收益的假设未获支持。
- `hkconnect_path2_theme_fast_monthly` 为 `17.92%/23.11%/34.41%`，确认 `promote` 并维持 robust。无 robust/tracked 改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v33_elasticity_cost_repair,hkconnect_path2_equal_elastic_monthly_cost_guard_v17_repair,hkconnect_path2_theme_fast_monthly
```

完整五窗口 scorecard：`results/research/a_share/research_iteration_scorecard_20260804.json`。

### 下一轮 focus 提示

- 最终 guard 转到 `high_return_monthly`；停止 monthly cost-guard 同形，改验 high-return v37/v41，并继续以 theme-fast 为稳健对照；第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v37_high_return_monthly,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `elasticity_cost_control`：monthly-v33、monthly-v46；`biweekly_breakout`：v54-return-recovery、v55-quality-recovery。
- `high_return_monthly`：v37、v41；`drawdown_guard`：v51、v53。

## 2026-08-03 二次迭代记录（07:18 CST）

### 上一轮候选与结果摘要

- `elasticity_cost_control` 五窗口确认 v45/v46。两条 2020/2023/2026 CAGR 为 `2.57%/-0.70%/-31.70%`、`1.34%/-2.23%/-34.46%`，CAGR、Sharpe、MaxDD 多项破坏稳定性，均 `reject`。
- theme-fast monthly 五窗均正，2020/2023/2026 CAGR 为 `17.96%/23.23%/35.11%`，确认 `promote` 并维持 robust；这是 incumbent 确认，不是替换。无 winner/robust/tracked 变化与 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control,hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal,hkconnect_path2_theme_fast_monthly
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260803_iter2.json`。

### 下一轮 focus 提示

- v45/v46 同形已证伪；下一轮继续 `elasticity_cost_control`，改验 v33-repair 与 v17-repair，只有中窗稳定且 2026 转正才保留。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v33_elasticity_cost_repair,hkconnect_path2_equal_elastic_monthly_cost_guard_v17_repair,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `elasticity_cost_control`：v33-elasticity-repair、v17-repair；`biweekly_breakout`：v54-return-recovery、v55-quality-recovery。
- `high_return_monthly`：v44-high-return、v45-2023-repair；`drawdown_repair`：v54-drawdown、v55-lowturn。

## 2026-08-03 迭代记录（01:18 CST）

### 上一轮候选与结果摘要

- `biweekly_breakout` 五窗口确认 v48-lowdraw、v52-lowturn。两条 2020/2023/2026 CAGR 为 `7.08%/3.05%/-22.97%`、`6.46%/3.36%/-21.32%`，相对 theme-fast robust 的中窗下降超过 10pp，均 `reject`。
- theme-fast monthly 的 2020/2023/2026 CAGR 为 `17.96%/23.23%/35.11%`，五窗为正，确认 `promote` 资格并维持 robust；正式 winner/robust/tracked 未改变，无 evict。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v48_lowdraw_terminal,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair,hkconnect_path2_theme_fast_monthly
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260803.json`。

### 下一轮 focus 提示

- 最终 guard 保持 `biweekly_breakout`。v48/v52 已淘汰，下一轮改验注册池中的 v54-return-recovery 与 v55-quality-recovery，并继续以 theme-fast monthly 为 robust 对照；要求 2026 转正且 2020/2023 不触发护栏。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v54_return_recovery,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_quality_recovery,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `biweekly_breakout`：v54-return-recovery、v55-quality-recovery；`high_return_monthly`：v44-high-return、v45-2023-repair。
- `elasticity_cost_control`：equal-elastic-v45、v46-terminal；`drawdown_repair`：v54-drawdown、v55-lowturn。

## 2026-08-02 二次迭代记录（08:42 CST）

### 上一轮候选与结果摘要

- 在首轮 elasticity 证伪后，新增确认 high-return v44/v45；2020/2023/2026 CAGR 为 `13.56%/14.60%/-17.24%`、`13.80%/14.62%/-16.73%`，两条均破坏中窗且短窗为负，`reject`。
- theme-fast-monthly 为 `17.96%/23.23%/35.11%`，确认 `promote` 并维持 robust。高收益月频成本修复假设未获支持；无 winner/robust/tracked 变化与 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v45_2023_repair,hkconnect_path2_theme_fast_monthly
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260802_iter2.json`。

### 下一轮 focus 提示

- high-return 与 elasticity 均未修复，转 `biweekly_breakout` 的 v48/v52，要求 2026 转正并收敛 MaxDD。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v48_lowdraw_terminal,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `high_return_monthly`：v44-high-return、v45-2023-repair；`elasticity_cost_control`：equal-elastic-v45、v46-terminal。
- `biweekly_breakout`：v48-lowdraw、v52-lowturn；`drawdown_guard`：v43-lowdraw-retest、v48-lowdraw-terminal；`theme_fast_reconfirm`：monthly、biweekly。

## 2026-08-02 迭代记录（08:12 CST）

### 上一轮候选与结果摘要

- `elasticity_cost_control` 确认 equal-elastic v45/v46-terminal，并与 theme-fast-monthly robust 同窗比较。v45 的 2020/2023/2026 CAGR 为 `2.57%/-0.70%/-31.70%`，v46 为 `1.34%/-2.23%/-34.46%`，两条各命中六项中窗护栏，均 `reject`。
- theme-fast-monthly 五窗均正，2020/2023/2026 CAGR 为 `17.96%/23.23%/35.11%`，确认 `promote` 并维持 robust；这是 incumbent 确认，不是挑战者替换。window winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control,hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal,hkconnect_path2_theme_fast_monthly
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260802.json`。

### 下一轮 focus 提示

- elasticity 支线终止，下一轮回到 `high_return_monthly`，确认 v44/v45 与 theme-fast robust，要求 2026 为正且 2020/2023 不触发护栏。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v45_2023_repair,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `high_return_monthly`：v44-high-return、v45-2023-repair；`elasticity_cost_control`：equal-elastic-v45、v46-terminal。
- `biweekly_breakout`：v48-lowdraw、v52-lowturn；`drawdown_guard`：v43-lowdraw-retest、v48-lowdraw-terminal。
- `theme_fast_reconfirm`：theme-fast-monthly、theme-fast-biweekly。

## 2026-08-01 二次迭代记录（07:26 CST）

### 上一轮候选与结果摘要

- 原计划 v54/v55 已在 `HK_ARCHIVED_STRATEGY_IDS`，current generator 跳过，未把跳过冒充结果；改用 active v48/v52 完成五窗口双周突破确认。v48/v52 的 2020/2023/2026 CAGR 为 `7.08%/3.05%/-22.97%`、`6.46%/3.36%/-21.32%`，中窗 CAGR/Sharpe/MaxDD 多项触发护栏，均 `reject`。
- theme-fast-monthly 五窗均正，2020/2023/2026 CAGR `17.96%/23.23%/35.11%`，确认 `promote` 并维持 robust。实验假设“低回撤或低换手双周突破可保留月频收益质量”未获支持；window winner/robust/tracked 未改变，无新增 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v48_lowdraw_terminal,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair,hkconnect_path2_theme_fast_monthly
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260801_iter2.json`。

### 下一轮 focus 提示

- focus=`elasticity_cost_control / rotate`：双周 v48/v52 已证伪，转回 equal-elastic 月频 v45/v46 成本边界，并继续以 theme-fast robust 对照。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control,hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `elasticity_cost_control`：equal-elastic-v45、equal-elastic-v46-terminal。
- `biweekly_breakout`：v48-lowdraw、v52-lowturn；`high_return_monthly`：v44-high-return、v45-2023-repair。
- `drawdown_guard`：v43-lowdraw-retest、v48-lowdraw-terminal；`theme_fast_reconfirm`：theme-fast-monthly、theme-fast-biweekly。

## 2026-08-01 迭代记录（01:20 CST）

### 上一轮候选与结果摘要

- `high_return_monthly` 确认 v44、v45 与 current robust theme-fast-monthly。v44/v45 的 2020/2023/2026 CAGR 分别为 `13.56%/14.60%/-17.24%`、`13.80%/14.62%/-16.73%`，两条都触发 2020/2023 CAGR 护栏，`reject`。
- theme-fast-monthly 五窗均为正，2020/2023/2026 CAGR `17.96%/23.23%/35.11%`，确认 `promote` 资格并维持 robust。实验假设“更强成本控制能修复 2026 且保住中窗”未获支持；window winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v45_2023_repair,hkconnect_path2_theme_fast_monthly
```

### 下一轮 focus 提示

- focus=`biweekly_breakout / rotate`：月频 v44/v45 已证伪，转向新注册的双周 v54/v55 收益/质量恢复形态，并继续以 theme-fast robust 对照。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v54_return_recovery,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_quality_recovery,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `biweekly_breakout`：v54-return-recovery、v55-quality-recovery。
- `high_return_monthly`：v44-high-return、v45-2023-repair；`elasticity_cost_control`：v51-cost-control、v52-lowturn-repair。
- `drawdown_guard`：v53-drawdown-guard、v48-lowdraw-terminal。

## 2026-07-31 迭代记录（07:55 CST）

### 上一轮候选与结果摘要

- `high_return_monthly` 确认 v32、theme-monthly-cost-control-v2、equal-elastic-monthly。v32 的 2020/2023 CAGR 为 `19.43%/23.68%`，未触发中窗硬护栏但 2026 为 `-13.99%`，`keep_watch`；后两条分别因 2026 `-28.94%/-29.92%` 及中窗 CAGR/Sharpe 退化而 `reject`。
- tracked-active 同步后的 current robust 为 `hkconnect_path2_theme_fast_monthly`，minCAGR `13.80%`；本轮候选未替换 window winner/robust/tracked。实验假设“高回报月频增加质量/流动性过滤能保留弹性”仅部分支持；无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard,hkconnect_path2_theme_monthly_cost_control_v2,hkconnect_path2_equal_elastic_monthly
```

### 下一轮 focus 提示

- focus=`high_return_monthly`：改验 v44 reconfirm 与 theme-fast robust，检验更强成本控制能否修复 2026 负收益。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `high_return_monthly`：v44-high-return-monthly、v45-2023-repair。
- `cost_control`：theme-monthly-cost-control-v2、v44-cost-control。
- `elasticity`：equal-elastic-monthly、theme-fast-monthly。
- `quality_liquidity`：v32-quality-liquidity、v31-ytd-recovery。

## 2026-07-30 二次迭代记录（07:24 CST）

### 上一轮候选与结果摘要

- 按 `high_return_monthly` 确认 v30/v31 YTD-recovery 与 theme-monthly-cost-control，并与修复后的 robust `equal_elastic_monthly` 同窗比较。三条 2020 CAGR 分别低 `9.82pp/10.60pp/8.95pp`，2026 为 `-12.39%/-15.50%/-18.64%`，全部触发稳定性或绝对收益约束并 `reject`。
- 正式 window winner、robust candidate 与 tracked payload 未改变，无 evict/archive；未因短窗或低换手局部改善晋级。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-29 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_theme_monthly_cost_control
```

Scorecard：`results/research/a_share/research_iteration_scorecard_20260730_iter2.json`。

### 下一轮 focus 提示

- 最终 guard 为 `high_return_monthly / continue`。v30/v31 已证伪，下一轮只确认已注册 v32 与 current robust；若 2026 仍负则停止该同形。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-29 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard,hkconnect_path2_equal_elastic_monthly
```

### Focus 候选池

- `high_return_monthly`：v32 high-return guard、v31 YTD-recovery；`monthly_cost_control`：theme-monthly-cost-control-v2、theme-monthly-cost-control。
- `elasticity_cost_control`：theme-monthly-cost-control-lowturn、cost-control-v2；`short_window_elasticity`：theme-fast-monthly、equal-elastic-monthly。

## 2026-07-30 迭代记录

### 上一轮候选与结果摘要

- high-return monthly v27/v28 的 2020/2023 CAGR 为 `23.78%/30.74%` 与 `21.95%/28.69%`，2026 为 `-11.08%/-12.98%`；theme-fast monthly 的 2020/2023/2026 为 `17.87%/23.03%/34.16%`，但 2023 turnover `6.98x`、MaxDD `-20.01%`。三条相对修复后的 current robust `theme_monthly_cost_control` 都触发中窗护栏，判定 `reject`。
- artifact robust/window winner/tracked 因 `02525.HK` 复权连续性修复与 `tracked_active` 重建而纠偏，不是本轮候选晋级；无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-29 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_theme_fast_monthly
```

修复后另执行 `--family-scope tracked_active` 五窗口刷新；Scorecard：`results/research/a_share/research_iteration_scorecard_20260730.json`。

### 下一轮 focus 提示

- 最终 guard 仍给出 `high_return_monthly`。v27/v28 已证伪，下一轮转注册的 v30/v31 YTD-recovery guard，与 current robust 同窗比较；只接受中窗不触发护栏且 2026 非负。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_theme_monthly_cost_control
```

### Focus 候选池

- `high_return_monthly`：`...v30_ytd_recovery_guard`、`...v31_ytd_recovery_guard`。
- `monthly_cost_control`：`...theme_monthly_cost_control_v2`、`...theme_monthly_cost_control`。
- `elasticity_cost_control`：`...theme_monthly_cost_control_lowturn`、`...theme_monthly_cost_control_v2`。
- `short_window_elasticity`：`...theme_fast_monthly`、`...theme_monthly_cost_control`。

## 2026-07-29 二次迭代记录（07:23 CST）

### 上一轮候选与结果摘要

- `...v27_cost_guard`、`...v28_ytd_repair` 中窗收益有改善，但 `since_2026_01` 分别约 `-12.09%/-13.73%`，均判定 `keep_watch`。
- `hkconnect_path2_theme_fast_monthly` 五窗口确认，判定 `promote`；window winner、robust candidate 与 tracked payload 未变化。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_theme_fast_monthly
```

### 下一轮 focus 提示

- focus：`biweekly_breakout`。仅确认已注册 v25 的跨窗边界，不重启普通 breakout 同形扩参；以 theme-fast 为对照。
- 第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair,hkconnect_path2_theme_fast_monthly
```

### Focus 候选池

- `biweekly_breakout`：v25 breakout-repair、v29 turnover-cap。
- `high_return_monthly`：v27 cost-guard、v28 YTD-repair。
- `elasticity_cost_control`：theme-monthly-cost-control、theme-fast-monthly。
- `return_recovery`：theme-fast-monthly、v50 return-restore。

## 2026-07-29 迭代记录

### 上一轮候选与结果摘要

- 按 `elasticity_cost_control` 五窗口确认 `hkconnect_path2_theme_monthly_cost_control`、v24 2023/2026-balance，并与正式 robust `hkconnect_path2_theme_fast_monthly` 同窗比较。cost-control 的 2026 CAGR 为 `-21.41%`，只 `keep_watch`；v24 的 2023 CAGR 相对 robust 下降 `4.14pp`、2026 为 `-14.73%`，触发稳定性护栏并 `reject`。
- theme-fast 的 2026 CAGR 为 `21.98%`，五窗口确认 `promote`；window winner、robust candidate 与 tracked payload 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

- 候选：`hkconnect_path2_theme_monthly_cost_control`、`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v24_2023_2026_balance`、正式 robust `hkconnect_path2_theme_fast_monthly`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_cost_control,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v24_2023_2026_balance,hkconnect_path2_theme_fast_monthly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260729.json`。

### 下一轮 focus 提示

- 当前 focus 为 `high_return_monthly`。下一轮回到 v27/v28 与正式 robust，要求修复 YTD 且不牺牲 2020/2023；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：v27 cost-guard、v28 YTD-repair；`elasticity_cost_control`：theme-monthly-cost-control、theme-fast；`biweekly_breakout`：v25 breakout-repair、v29 turnover-cap；`return_recovery`：theme-fast、v50 return-restore。

## 2026-07-28 二次迭代记录（07:23 CST）

### 上一轮候选与结果摘要

- 按 `biweekly_breakout` 五窗口确认 v21/v29，并与正式 robust `hkconnect_path2_theme_fast_monthly` 同窗比较。v21 的 2020 CAGR `24.30%`，但 2023/2026 为 `16.85%/-16.38%`、2023 turnover `14.12x`；v29 的 2020/2023/2026 为 `18.85%/12.47%/-22.36%`、turnover `12.50x`。两条均破坏中短窗与成本约束，判定 `reject`。
- theme-fast 五窗口确认 `promote`，2023/2026 CAGR `23.71%/37.48%`；window winner/robust/tracked 未变化，无 evict/archive。

### 本轮候选 ID 与命令

- 候选：`hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair`、`...v29_breakout_turnover_cap`、正式 robust `hkconnect_path2_theme_fast_monthly`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair,hkconnect_path2_theme_biweekly_cost_guard_v29_breakout_turnover_cap,hkconnect_path2_theme_fast_monthly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260728_iter2.json`。

### 下一轮 focus 提示

- 最终 guard focus 为 `elasticity_cost_control`。v21/v29 已证伪，下一轮回到月频 cost-control 与正式 robust 检查收益/换手边界；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_cost_control,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：v25 breakout-repair、v29 turnover-cap；`high_return_monthly`：v27、v28；`elasticity_cost_control`：theme-monthly-cost-control、theme-fast；`return_recovery`：theme-fast、v50 return-restore。

## 2026-07-28 迭代记录

### 上一轮候选与结果摘要

- 按 `high_return_monthly` 五窗口确认 v27/v28，并与正式 robust `hkconnect_path2_theme_fast_monthly` 比较。v27/v28 的 2020/2023 CAGR 分别提高 `4.69pp/7.53pp` 与 `5.65pp/5.75pp`，换手约 `2.84x-2.90x`，但 2026 CAGR 为 `-11.97%/-13.85%`，均只 `keep_watch`，不得因中窗强就晋级。
- theme-fast 五窗口确认 `promote`；window winner/robust/tracked 未变化，无 evict。

### 本轮候选 ID 与命令

- 候选：`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`、`...v28_ytd_repair`、`hkconnect_path2_theme_fast_monthly`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_theme_fast_monthly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260728.json`。

### 下一轮 focus 提示

- 最终 focus 转为 `biweekly_breakout`。下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：v21 breakout-repair、v29；`high_return_monthly`：v27、v28；`elasticity_cost_control`：theme-monthly-cost-control、theme-fast；`return_recovery`：theme-fast、v50 return-restore。

## 2026-07-27 二次迭代记录（07:25 CST）

### 上一轮候选与结果摘要

- 按 `elasticity_cost_control` 五窗口确认 v46 terminal，并与正式 robust `hkconnect_path2_theme_fast_monthly` 同窗比较。v46 的 2020/2023 CAGR 为 `3.24%/-1.14%`，相对 robust 下降 `15.65pp/24.85pp`，2026 CAGR `-30.83%`，触发 CAGR/MaxDD/Sharpe 护栏并 `reject`；“terminal 成本控制修复 v45”的假设不成立。theme-fast 五窗口确认 `promote`，winner/robust/tracked 未改变，无 evict。

### 本轮候选 ID 与命令

- 候选：`hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal`、`hkconnect_path2_theme_fast_monthly`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal,hkconnect_path2_theme_fast_monthly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260727_iter2.json`。

### 下一轮 focus 提示

- 当前 rotation focus 已指向 `high_return_monthly`。停止 equal-elastic v45/v46 同形，下一轮确认 v27/v28 是否能修复 2026；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：v27 cost-guard、v28 YTD-repair；`elasticity_cost_control`：theme-monthly-cost-control、theme-fast-monthly；`biweekly_breakout`：v21、v29；`return_recovery`：theme-fast-monthly、v50 return-restore。

## 2026-07-27 迭代记录

### 上一轮候选与结果摘要

- 按 `elasticity_cost_control` 五窗口确认 `theme_monthly_cost_control`、equal-elastic v45，并与正式 robust `theme_fast_monthly` 同窗比较。cost-control 的 2020/2023 CAGR 为 `27.04%/24.29%`，但 2026 CAGR `-10.48%`、2023 turnover `5.73x`，仅 `keep_watch`；v45 的 2020/2023 CAGR `4.26%/0.21%`、2026 `-28.20%`，触发稳定性护栏并 `reject`。实验假设“降低成本后维持 YTD 弹性”未获完整支持；theme-fast 五窗确认 `promote`，winner/robust/tracked 未改变，无 evict。

### 本轮候选 ID 与命令

- 候选：`hkconnect_path2_theme_monthly_cost_control`、`hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control`、`hkconnect_path2_theme_fast_monthly`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_cost_control,hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control,hkconnect_path2_theme_fast_monthly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260727.json`。

### 下一轮 focus 提示

- 最终 focus 仍为 `elasticity_cost_control`。停止 v45 同形，下一轮确认 v46 terminal 与 theme-fast 的稳定性边界；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：v46 terminal、theme-monthly-cost-control；`high_return_monthly`：theme-fast-monthly、theme-monthly-cost-control；`biweekly_breakout`：v54 drawdown-guard-v2、v55 retest-lowturn；`return_recovery`：theme-fast-monthly、v50 return-restore。

## 2026-07-26 二次迭代记录（07:19 CST）

### 上一轮候选与结果摘要

- 按 `biweekly_breakout` 五窗口确认 v21，并发现 plan 中 v54 已进入 `HK_ARCHIVED_STRATEGY_IDS`、当前变体集合不再生成；因此用当前有效 v29 turnover-cap 补足同路径预算。v21/v29 的 2023 CAGR 分别比 robust 低约 `6.88pp/11.18pp`，2026 CAGR `-16.38%/-22.36%`，并触发回撤/Sharpe 护栏，均 `reject`；正式 robust `theme_fast_monthly` 五窗口全正，确认 `promote`。window winner/robust/tracked 未改变，无新增 evict。

### 本轮候选 ID 与命令

- 原命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v54_return_recovery,hkconnect_path2_theme_fast_monthly`；v54 因已归档被当前生成集合跳过。
- 替代实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v29_breakout_turnover_cap`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260726_iter2.json`。

### 下一轮 focus 提示

- 最终 guard 仍为 `biweekly_breakout`。v21/v29 双周修复均失败，下一轮确认当前 2017-window winner v25 是否能通过其它窗口二次判断，并与正式 robust 比较。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：v21、v29（本轮均 reject）；`high_return_monthly`：v27、v28；`elasticity_cost_control`：theme-monthly-cost-control、theme-fast-monthly。

## 2026-07-26 迭代记录

### 上一轮候选与结果摘要

- 按 `high_return_monthly` 五窗口确认 v27 cost-guard、v28 YTD-repair 与正式 robust `hkconnect_path2_theme_fast_monthly`。v27/v28 的 2020/2023 CAGR 均高于 robust、回撤与换手也更优，但 2026 CAGR 分别为 `-11.97%/-13.85%`，均判定 `keep_watch`；theme-fast 五窗全正，确认 `promote`。robust/tracked 未改变，无 evict；窗口排序不等同正式晋级。

### 本轮候选 ID 与命令

- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_theme_fast_monthly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260726.json`。

### 下一轮 focus 提示

- 最终 guard 已轮换到 `biweekly_breakout`。v27/v28 只有在 2026 转正后才可申请晋级；下一轮先比较 v21 breakout-repair、v54 return-recovery 与 incumbent。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v54_return_recovery,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `high_return_monthly`：v27 cost-guard、v28 YTD-repair；`biweekly_breakout`：v21 breakout-repair、v54 return-recovery。
- `elasticity_cost_control`：theme-monthly-cost-control、theme-fast-monthly。

## 2026-07-25 二次迭代记录（07:25 CST）

### 上一轮候选与结果摘要

- 按 `elasticity_cost_control` 五窗口确认 equal-elastic-defensive、theme-monthly-cost-control 与 robust `theme-fast-monthly`。defensive 的 2020/2023 MaxDD 分别恶化约 `20.4pp/22.5pp`，判 `reject`；cost-control 的 2020/2023 CAGR 改善但 2026 CAGR `-10.48%`，判 `keep_watch`；theme-fast 五窗全正并确认 `promote`。
- cost-control 成为 2020-window artifact winner，但负 2026 使其不能 promote；robust/tracked 未改变，无 evict。

### 本轮候选 ID 与命令

- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_defensive,hkconnect_path2_theme_monthly_cost_control,hkconnect_path2_theme_fast_monthly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260725_iter2.json`。

### 下一轮 focus 提示

- 最终 guard 已轮换到 `high_return_monthly`；下一轮确认 v27/v28 的 2026 风险修复，不再扩展 defensive 高回撤形态。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `elasticity_cost_control`：equal-elastic-monthly-cost-guard、theme-fast-monthly；`biweekly_breakout`：v21 breakout-repair、v54 return-recovery。
- `high_return_monthly`：v27 cost-guard、v28 YTD-repair；`return_recovery`：v28、theme-fast-monthly。

## 2026-07-25 迭代记录

### 上一轮候选与结果摘要

- 五窗口确认 monthly quality-liquidity v27、biweekly breakout v25 与 incumbent theme-fast-monthly。v27 的 2020/2023 CAGR 比 incumbent高 `4.69pp/7.53pp`，但 2026 CAGR `-11.97%`，判 `keep_watch`；v25 的 2023 CAGR 低 `7.37pp`、2026 `-13.97%` 且换手 `16.76x`，判 `reject`；theme-fast 五窗 incumbent 确认 `promote`。
- winner/robust/tracked 未改变，无 evict。

### 本轮候选 ID 与命令

- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-23 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair,hkconnect_path2_theme_fast_monthly`。

- stale 修复：对上述全部候选把同一 `--only-strategy-ids` 命令的 `--end-date` 改为 `2026-07-24` 后完成五窗增量复跑；最终 scorecard 与 strategy JSON 均采用该终点。

### 下一轮 focus 提示

- 最终 guard 为 `elasticity_cost_control`：先比较防守弹性月频线与 incumbent 的成本/2026 风险；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_defensive,hkconnect_path2_theme_fast_monthly`。

### Focus 候选池

- `biweekly_breakout`：v21、v25；`high_return_monthly`：v27 cost-guard、v28 YTD-repair。
- `elasticity_cost_control`：equal-elastic-monthly-defensive、theme-fast-monthly。
- `risk_overlay_cost`：v27 cost-guard、theme-fast-monthly；`return_recovery`：v28 YTD-repair、theme-fast-monthly。

## 2026-07-24 二次迭代记录（07:25 CST）

### 上一轮候选与结果摘要

- 上一轮 `theme_fast_monthly` 确认 incumbent robust；本轮按 `high_return_monthly/biweekly_breakout` 五窗口确认 v27/v23/v25，并与 `theme_fast_monthly` 同窗比较。
- v27 的 2020/2023 CAGR 为 `23.37%/30.83%`，但 2026 CAGR `-13.84%`，判 `keep_watch`；v23 的 2023 CAGR 下降超过 `3pp`，v25 的回撤、Sharpe 与约 `13x-17x` 换手均不可接受，两条 `reject`。artifact 将 v25/v27 分别写入 2017/2023 window winner，但 robust 仍为 `theme_fast_monthly`；窗口排序不改变二次判定，v25 仍 `reject`、v27 仍 `keep_watch`，无 evict。

### 本轮候选 ID 与命令

- 候选：`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`、`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v23_2023_restore`、`hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-23 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v23_2023_restore,hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair`。

### 下一轮 focus 提示

- 最终 guard 轮换到 `biweekly_breakout`；v25 仅作高换手失败边界，下一轮优先确认 v54 的收益恢复。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v54_return_recovery`。

### Focus 候选池

- `high_return_monthly`：v27 quality-liquidity、`theme_fast_monthly`。
- `biweekly_breakout`：v25 breakout-repair、v54 return-recovery。
- `elasticity_cost_control`：`equal_elastic_monthly_cost_guard`、`theme_monthly_cost_control`。

## 2026-07-24 收尾记录

### 上一轮候选与结果摘要

- 五窗口确认 `theme_fast_monthly`、`theme_monthly_cost_control` 与 v24。theme-fast 五窗全正，2020/2023/2026 CAGR `19.09%/24.11%/40.59%`，判 `promote`（确认 robust）；cost-control 与 v24 虽长中窗较强，但 2026 CAGR `-9.42%/-2.84%`，均只 `keep_watch`。
- 没有以单一短窗收益改写正式 stable winner，也没有 active evict。

### 本轮候选 ID 与命令

- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-23 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_fast_monthly,hkconnect_path2_theme_monthly_cost_control,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v24_2023_2026_balance`。

### 下一轮 focus 提示

- 最终 focus 为 `high_return_monthly`；优先在低于 theme-fast 换手的月频线修复 2026，不能牺牲 2020/2023。首条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v24_2023_2026_balance`。

### Focus 候选池

- `high_return_monthly`：v27 quality-liquidity cost-guard、v24 2023/2026-balance。
- `monthly_cost_control`：`theme_monthly_cost_control`、v24 2023/2026-balance。

## 2026-07-23 收尾记录

### 上一轮候选与结果摘要

- 五窗口确认高收益月频 v41 与低回撤双周 v43/v44。三条 2026 CAGR `-10.17%/-18.70%/-18.13%`，均明显落后 robust `theme_fast_monthly` 的 `47.01%`；v43/v44 中窗也触发护栏，三条全部 `reject`。

### 本轮候选 ID 与命令

- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-22 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v43_lowdraw_retest,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v44_lowturn_confirmation`。

### 下一轮 focus 提示

- 停止 v41/v43/v44 同形确认，回到强月频基准做成本与集中度解释；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-22 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_fast_monthly,hkconnect_path2_theme_monthly_cost_control`。

### Focus 候选池

- `high_return_monthly`：theme-fast-monthly、theme-monthly-cost-control；`biweekly_breakout`：v43、v44 历史边界；`elasticity_cost_control`：equal-elastic-cost-guard、theme-monthly-cost-control。winner/robust/tracked 未变。

## 2026-07-22 收尾记录

- 上一轮候选与结果摘要：上一轮月频 v41 只留短窗观察；本轮按 `biweekly_breakout` 确认 v50/v51/v53，并与 `hkconnect_path2_theme_monthly_cost_control` 同端点比较。
- 本轮候选 ID 与命令：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v50_lowdraw_breakout_retest`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v51_elasticity_cost_control`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v53_drawdown_guard`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v50_lowdraw_breakout_retest,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v51_elasticity_cost_control,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v53_drawdown_guard`。
- Scorecard 与判定：三条 2020/2023 CAGR 相对 robust 低约 `22.2pp-29.5pp`，MaxDD 恶化 `12.8pp-16.6pp`，Sharpe 下降 `0.66-1.02`，2026 全负；全部判 `archive` 并移出 active。window winner/robust/tracked 未变。
- 下一轮 focus 提示：停止 v50-v56 同形 breakout，转向旧低回撤边界 v43/v44。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v43_lowdraw_retest,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v44_lowturn_confirmation`。
- Focus 候选池：`biweekly_breakout` -> v43、v44；`high_return_monthly` -> v41、`hkconnect_path2_theme_monthly_cost_control`；`elasticity_cost_control` -> `hkconnect_path2_equal_elastic_monthly_cost_guard`、`hkconnect_path2_theme_monthly_cost_control`。三条本轮候选只保留历史快照。

## 2026-07-21 收尾记录

- 上一轮候选与结果摘要：上一轮三条 biweekly breakout 全部淘汰；本轮按 `high_return_monthly` 确认 v37/v41/v42 三条月频成本控制候选，并与 `hkconnect_path2_theme_monthly_cost_control` 同窗比较。
- 本轮候选 ID 与命令：执行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-20 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v37_high_return_monthly,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v42_high_return_monthly`。
- Scorecard 与判定：v41 的 2020/2023/2026 CAGR 为 `23.49%/25.66%/32.13%`，短窗弹性最强，但相对 robust 的 2020/2023 仍命中硬护栏，按 Path2 短窗子线判 `keep_watch`；v37/v42 虽 2026 为正，但跨窗且风险收益被 v41 支配，均 `reject`。window winner/robust/tracked 不变。
- 下一轮 focus 提示：最终 guard 继续 `high_return_monthly`；先确认 v41，观察条件是 2020/2023 差距收窄至 3pp 内且成本不升。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-20 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly`。
- Focus 候选池：`biweekly_breakout` -> `v54_return_recovery`、`v55_quality_recovery`；`high_return_monthly` -> `v41_high_return_monthly`、`hkconnect_path2_theme_monthly_cost_control`；`elasticity_cost_control` -> `hkconnect_path2_equal_elastic_monthly_cost_guard`、`hkconnect_path2_theme_monthly_cost_control`。
- evict/归档：v37/v42 加入 `HK_ARCHIVED_STRATEGY_IDS`，v41 留 active/watch；历史五窗口结果保留。

## 2026-07-20 收尾记录

- 上一轮候选与结果摘要：上一轮 high-return monthly 仍未挑战 robust；本轮按 `biweekly_breakout` 新增 v54/v55/v56 三条质量/主题恢复变体，与 `hkconnect_path2_theme_monthly_cost_control` 同端点比较。
- 本轮候选 ID 与命令：执行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v54_return_recovery,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_quality_recovery,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v56_theme_recovery`。
- Scorecard 与判定：三者 2020 CAGR 相对 robust 低 `9.32pp-18.02pp`，2023 低 `9.33pp-31.31pp`，v54 turnover 均值约 `10.99x`、v56 约 `14.07x`，2026 CAGR 全负。三者均 `reject`，已移出 active；winner/robust/tracked 不变。
- 下一轮 focus 提示：停止 breakout 同形修补，切换到月频成本/容量邻域。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_cost_control_v57_capacity_balance`；未注册原因：本轮先完成三条 reject 的 active 清理。
- Focus 候选池：`biweekly_breakout` -> `v57_lowturn_retest`、`v58_drawdown_guard`；`high_return_monthly` -> `v50_return_restore_ytd_guard`、`v57_quality_reconfirm`；`elasticity_cost_control` -> `v57_capacity_balance`、`v58_lowdraw_cost_guard`。
- evict/归档：v54-v56 三条加入 `HK_ARCHIVED_STRATEGY_IDS`，结果 snapshot 保留。

## 2026-07-19 收尾记录

- 上一轮候选与结果摘要：上一轮 high-return monthly v46 收益仍不足；本轮按 `high_return_monthly` 五窗口实跑 `v47_return_drawdown_balance`、`v48_concentration_repair`、`v49_cost_guard`，与 robust `hkconnect_path2_theme_monthly_cost_control` 同窗比较。
- 本轮候选 ID 与命令：`hkconnect_path2_high_return_monthly_quality_liquidity_v47_return_drawdown_balance`、`...v48_concentration_repair`、`...v49_cost_guard`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述 3 个完整 IDs>`。
- Scorecard 与判定：三者 2020 CAGR 为 `18.02%/19.70%/18.21%`、2023 为 `21.02%/22.90%/20.61%`，相对 robust 均低超过 `10pp`；2026 CAGR 分别 `-34.26%/-32.64%/-20.34%`。即便 v49 回撤/成本较温和，也不能抵消收益破坏，三者均 `reject`；winner/robust/tracked 无变化。
- 下一轮 focus 提示：最终 guard 已轮换到 `biweekly_breakout`。第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v54_drawdown_guard_v2`；若尚未注册，先加入 HK Path2 variants；若 2020/2023 仍显著弱于 robust，则停止该 breakout 同形扩参并转 `elasticity_cost_control`。
- Focus 候选池：`high_return_monthly` -> `v45_2023_repair`、`v50_return_restore_ytd_guard`；`elasticity_cost_control` -> `hkconnect_path2_equal_elastic_monthly_cost_guard_v54_elasticity_cost_control_repair`、`v55_lowdraw_repair`；`biweekly_breakout` -> `v54_drawdown_guard_v2`、`v55_retest_confirmation_lowturn`。
- evict/归档：v47-v49 已从 HK Path2 active 列表移除；结果 snapshot 保留用于失败边界。

## 2026-07-09 收尾记录

- 上一轮候选与结果摘要：上一轮 high-return monthly 邻域仍未挑战 `monthly_cost_control` robust；本轮按 `biweekly_breakout` 复核 `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v53_drawdown_guard`，仍不并入 A股 Path2 或 HK 扩展线结论。
- 本轮候选 ID 与命令：实跑 `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v53_drawdown_guard`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_quality_momentum_equal_buffered_v53_biweekly_buffer_ytd_repair,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v53_drawdown_guard,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- Scorecard 与判定：v53 五窗口 CAGR `12.31% / 11.06% / 9.08% / 40.28% / 3.43%`、MaxDD 最差 `-36.04%`、turnover 最高 `7.43x`；相对 robust `hkconnect_path2_theme_monthly_cost_control`，2020/2023 CAGR 分别低约 `21pp / 25pp` 且回撤更深，判定 `reject`。window winner、robust candidate、tracked payload 未改变。
- 下一轮 focus 提示：最终 guard 轮换到 `elasticity_cost_control`，下一轮不要继续先扩 `biweekly_breakout`；第一条命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v54_elasticity_cost_control_repair`；若未注册，先加入 HK Path2 variants。若 v54 仍低 robust 超过阈值，则停止 equal_elastic 同形扩参。
- Focus 候选池：`biweekly_breakout` -> `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v54_drawdown_guard_v2`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_retest_confirmation_lowturn`；`high_return_monthly` -> `hkconnect_path2_high_return_monthly_quality_liquidity_v47_return_restore`、`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v45_2023_repair`；`elasticity_cost_control` -> `hkconnect_path2_equal_elastic_monthly_cost_guard_v54_elasticity_cost_control_repair`、`hkconnect_path2_equal_elastic_monthly_cost_guard_v55_lowdraw_repair`。
- evict/归档：本轮无 HK Path2 evict；v53 标记 `reject`，不继续作为 drawdown guard 成功样本。

## 2026-07-08 收尾记录

- 上一轮候选与结果摘要：上一轮 high-return monthly v45 未挑战 robust；本轮继续按 `high_return_monthly` 实跑 v46，仍不并入 A股 Path2 或 HK 扩展线结论。
- 本轮候选 ID 与命令：实跑 `hkconnect_path2_high_return_monthly_quality_liquidity_v46_ytd_guard`；命令并入 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v53>,hkconnect_path2_high_return_monthly_quality_liquidity_v46_ytd_guard,<hk_path3_v32>,<hk_path4_v46>,<hk_path5_v36>,<hk_path6_v42>,<hk_path7_v41>`。
- Scorecard 与判定：v46 在 2020/2023 CAGR `19.29% / 21.68%`、Sharpe `1.132 / 1.205`、MaxDD `-13.62% / -13.62%`、turnover `2.57x / 2.62x`，虽回撤和换手较温和，但相对 robust `hkconnect_path2_theme_monthly_cost_control` 的 2020/2023 CAGR 仍低超过 3pp，判定 `reject`；window winner、robust candidate、tracked payload 未改变。
- 下一轮 focus 提示：最终 guard 仍为 `high_return_monthly`。第一条命令只允许一次高收益月频收益恢复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v47_return_restore`；若未注册，先加入 HK Path2 variants；若 2023 CAGR 仍低 robust 超过 3pp，则停止 high-return monthly 同形扩参。
- Focus 候选池：`high_return_monthly` -> `hkconnect_path2_high_return_monthly_quality_liquidity_v47_return_restore`、`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v45_2023_repair`；`elasticity_cost_control` -> `hkconnect_path2_equal_elastic_monthly_cost_guard_v54_elasticity_cost_control_repair`、`hkconnect_path2_equal_elastic_monthly_cost_guard_v55_lowdraw_repair`；`biweekly_breakout` -> `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v54_drawdown_guard_v2`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_retest_confirmation_lowturn`。
- evict/归档：本轮无 HK Path2 evict；v46 标记 `reject`，下一轮若 v47 仍未修复 2020/2023，应归档 high-return monthly 最近失败样本。

## 2026-07-08 迭代状态

- 上一轮候选/结果摘要：上一轮 v53 biweekly breakout 因中长窗 CAGR 与回撤退化判定 `reject`；本轮按 high-return monthly 邻域确认 v45，仍独立于 A股 Path2 与 HK Path4-7。
- 本轮候选 ID 与命令：新增 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v45_2023_repair`；命令并入 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v45_2023_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v45_quality_momentum_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v41_large_liquid_core_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v40_ytd_guard`。
- Scorecard 与判定：v45 五窗口 CAGR `16.81% / 19.84% / 20.53% / 35.29% / 17.83%`，Sharpe `0.863 / 0.910 / 0.947 / 1.479 / 0.659`，MaxDD 最差 `-23.14%`，turnover `4.19x / 3.97x / 4.51x / 5.12x / 4.54x`。相对 robust `hkconnect_path2_theme_monthly_cost_control`，2020/2023 CAGR 分别低 `12.25pp / 13.09pp`，2023 Sharpe 低 `0.36`，命中稳定性破坏阈值；判定 `reject`，robust/tracked 未改变。
- evict/归档：本轮无 HK Path2 evict；v45 作为 high-return monthly 的 2023 修复失败样本保留，下一轮不继续同形只降 cap。
- 下一轮 focus：最终 guard 给 `high_return_monthly`。第一条命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v46_ytd_guard`；若未注册，先在 HK Path2 variants 中注册。若切回 `elasticity_cost_control`，改测 `hkconnect_path2_equal_elastic_monthly_cost_guard_v54_elasticity_cost_control_repair`。
- Focus 候选池：`high_return_monthly` -> `hkconnect_path2_high_return_monthly_quality_liquidity_v46_ytd_guard`、`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v45_2023_repair`；`elasticity_cost_control` -> `hkconnect_path2_equal_elastic_monthly_cost_guard_v54_elasticity_cost_control_repair`、`hkconnect_path2_equal_elastic_monthly_cost_guard_v55_lowdraw_repair`；`biweekly_breakout` -> `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v54_drawdown_guard_v2`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_retest_confirmation_lowturn`。

## 2026-07-07 迭代状态

- 上一轮候选/结果摘要：上一轮 high-return monthly v44 相对最强但未替换 robust；本轮按 guard `biweekly_breakout` 注册并五窗口确认 v53 drawdown guard，仍独立于 A股 Path2 与 HK Path4-7。
- 本轮候选 ID 与命令：新增 `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v53_drawdown_guard`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v52>,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v53_drawdown_guard,<hk_path3_v31>,<hk_path4_v44>,<hk_path5_v34>,<hk_path6_v40>,<hk_path7_v39>`；为修复 stale preview，最终用最新 raw cache 无 `--end-date` 复跑。
- Scorecard 与判定：v53 五窗口 CAGR `12.31% / 11.06% / 9.08% / 40.28% / 3.43%`，Sharpe `0.647 / 0.565 / 0.473 / 1.504 / 0.291`，MaxDD 最差 `-36.04%`，turnover 最高 `7.43x`。相对 current robust `hkconnect_path2_theme_monthly_cost_control`，2020/2023 CAGR 分别低 `21.03pp / 24.54pp`，回撤也明显更深，判定 `reject`；window winner、robust candidate、tracked payload 未改变。
- evict/归档：本轮无 HK Path2 evict；v53 作为 biweekly breakout drawdown guard 负样本，下一轮不继续同形微调。
- 下一轮 focus：第一条命令建议回到 high-return monthly，目标是修 2023 且保住 2026 正收益：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v45_2023_repair`；若未注册，先在 HK Path2 variants 中注册。
- Focus 候选池：`biweekly_breakout` -> `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v54_drawdown_guard_v2`、`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v55_retest_confirmation_lowturn`；`high_return_monthly` -> `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v45_2023_repair`、`hkconnect_path2_high_return_monthly_quality_liquidity_v46_ytd_guard`；`elasticity_cost_control` -> `hkconnect_path2_equal_elastic_monthly_cost_guard_v54_elasticity_cost_control_repair`、`hkconnect_path2_equal_elastic_monthly_cost_guard_v55_lowdraw_repair`。

## 2026-07-06 迭代状态

- 上一轮候选/结果摘要：上一轮留下 v44 high-return monthly；本轮已注册并五窗口确认，继续独立于 A股 Path2 与 HK Path4-7 扩展线。
- 本轮候选 ID 与命令：新增 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly`；命令并入 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v51>,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly,<hk_path3_v30>,<hk_path4_v43>,<hk_path5_v33>,<hk_path6_v39>,<hk_path7_v38>`。
- 五窗口结果：CAGR `17.51% / 20.81% / 21.77% / 34.57% / 18.32%`，最大回撤最差 `-24.42%`。结论：v44 是本轮 HK 新增候选中相对最强，2026 保持正收益，但 2023 仍低于 `30%` 验收线，且未替换既有 HK Path2 robust。
- evict/归档：本轮无 HK Path2 evict；v44 作为 high-return monthly 可继续邻域确认，不应退回近期失败的 lowturn breakout 支线。
- 下一轮 focus：最终 guard 给 `biweekly_breakout`。下一候选不要继续 high-return monthly 小修，改回双周突破但加回撤/确认约束：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v53_drawdown_guard`；若未注册，先在 HK Path2 variants 中注册。

## 2026-07-05 迭代状态

- 上一轮候选/结果摘要：上一轮 v52 双周低换手 breakout 仍有中长窗深回撤；本轮按 `high_return_monthly` 注册并五窗口确认 v43 月频高收益成本控制线，继续独立于 A股 Path2 与 HK Path4-7 扩展线。
- 本轮候选 ID 与命令：新增 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v43_high_return_monthly`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v43_high_return_monthly,hkconnect_path6_large_liquid_core_monthly_quality_ytd_v38_large_liquid_core_repair,hkconnect_path7_barbell_monthly_quality_sleeve_v37_barbell_trigger_repair`。
- 五窗口结果：CAGR `15.98% / 19.34% / 22.05% / 39.69% / 27.30%`，最大回撤 `-25.71% / -14.05% / -11.08% / -9.66% / -9.94%`，年均换手最高 `5.31x`。
- 结论：v43 保持 2026 正收益且 2023 风险可控，但 `since_2023_01` 仍低于 Path2 `30%` 验收线，且未超过现有 robust `hkconnect_path2_theme_monthly_cost_control`；未改变 HK Path2 window winner、robust candidate 或 tracked payload。
- evict/归档：本轮无 HK Path2 evict；v43 作为 high-return monthly 修复样本保留，下一轮不应回到 v52 同形 breakout 低换手线。
- 下一轮 focus：若最终 guard 仍给 `high_return_monthly`，下一候选应继续修 2023 收益而不牺牲 2026 正收益，命令建议 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v44_high_return_monthly`；若未注册，先在 HK Path2 variants 中注册。

## 2026-07-04 07:03 CST 状态

- 上一轮候选/结果摘要：上一轮 v50 仍有长窗深回撤；本轮按 HK Path2 rotate `elasticity_cost_control` 先注册低换手突破修复 v52，仍不并入 A股 Path2 或 HK Path4-7 扩展结论。
- 本轮候选 ID 与命令：新增 `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay,hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`。
- 五窗口结果：CAGR `12.40% / 10.73% / 7.59% / 36.79% / -0.06%`，最大回撤 `-35.35% / -35.35% / -27.70% / -14.11% / -9.36%`，年均换手最高 `7.52x`。
- 结论：v52 没有修复 2017/2020/2023 深回撤，2026 也基本持平偏负；HK Path2 window winner、robust candidate、tracked payload 未改变，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。
- evict/归档：本轮无 HK Path2 evict；v52 应作为 biweekly breakout 低换手负样本，下一轮不要继续同形微调。
- 下一轮 focus：最终 guard 仍为 `elasticity_cost_control`。下一轮第一候选应转回月频 equal-elastic 成本控制 `hkconnect_path2_equal_elastic_monthly_cost_guard_v53_elasticity_cost_control_repair`，命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v53_elasticity_cost_control_repair`；若未注册，先在 HK Path2 variants 中注册。

## 2026-07-01 20:58 CST 状态

- 上一轮候选/结果摘要：上一轮只设计 HK Path2 v50；本轮按 `biweekly_breakout` 注册并五窗口确认，继续独立于 A股 Path2 与 HK Path4-7 扩展线。
- 本轮候选 ID 与命令：新增 `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v50_lowdraw_breakout_retest`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v49>,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v50_lowdraw_breakout_retest,<hk_path3_v26>`。
- 五窗口结果：CAGR `11.96% / 11.60% / 8.56% / 38.98% / 3.40%`，最大回撤 `-36.20% / -36.20% / -27.84% / -13.91% / -7.99%`，年均换手最高 `7.89x`。
- 结论：v50 保住 2026 正收益但中长窗收益与回撤仍明显弱于 Path2 robust `hkconnect_path2_theme_monthly_cost_control`，未替换 window winner、robust candidate 或 tracked payload。
- evict/归档：本轮无 HK Path2 evict；v50 若下一轮无改善，应停止在同一 breakout 低回撤参数上微调。
- 下一轮 focus：最终 guard 给出 `elasticity_cost_control`；下一候选回到 equal-elastic 成本控制，而不是继续突破线微调：`hkconnect_path2_equal_elastic_monthly_cost_guard_v51_elasticity_cost_control_repair`，首条命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v51_elasticity_cost_control_repair`；若未注册，先在 HK Path2 variants 中注册。

## 2026-07-01 05:26 CST 状态

- 上一轮候选/结果摘要：上一轮 HK Path2 v48 让 2026 转正但中长窗回撤仍深；本轮 HK 新增预算投给 Path5/6/7 扩展线，Path2 只做 guard 巡检、artifact/live/public 同步与下一轮候选设计，仍独立于 A股 Path2 与 HK 扩展线。
- 本轮候选 ID 与命令：本轮没有新增 HK Path2 `--only-strategy-ids`；执行 `.venv/bin/python scripts/update_hkconnect_artifacts.py`、`.venv/bin/python scripts/export_live_platform_data.py`、`.venv/bin/python scripts/generate_public_snapshot.py`。
- 结论：HK Path2 window winner、robust candidate、tracked payload 未改变；本轮无 HK Path2 evict。最终 guard focus 为 `biweekly_breakout`，但普通 breakout 近期仍受 2017/2020/2023 深回撤约束。
- 下一轮 focus：候选 `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v50_lowdraw_breakout_retest`，首条命令草案为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v50_lowdraw_breakout_retest`；若未注册，先在 HK Path2 variants 中注册，若 2023 仍低于 `30%` 或 2017 MaxDD 仍穿 `-25%`，回到 high-return monthly。

## 2026-06-30 17:26 CST 状态

- 上一轮候选/结果摘要：上一轮 HK Path2 equal-elastic terminal 未修复深回撤；本轮按 `biweekly_breakout` 确认低回撤 breakout terminal，仍不并入 A股 Path2/Path4。
- 本轮候选 ID 与命令：新增并运行 `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v48_lowdraw_terminal`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v48>,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v48_lowdraw_terminal,<hk_path3_v25>,<hk_path4_v38>`。
- 五窗口结果：CAGR `12.00% / 11.53% / 7.71% / 39.08% / 3.16%`，最大回撤 `-37.15% / -37.15% / -29.43% / -14.71% / -8.33%`，年均换手最高 `8.10x`。
- 结论：v48 虽让 2026 转正，但 2017/2020/2023 回撤仍过深且 2023 收益不足；HK Path2 window winner、robust candidate、tracked payload 未改变。本轮无 HK Path2 evict。
- 下一轮 focus：最终 guard 给出 `elasticity_cost_control`。下一轮第一候选建议回到 equal-elastic 成本控制修复 `hkconnect_path2_equal_elastic_monthly_cost_guard_v49_elasticity_cost_control_repair`，命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v49_elasticity_cost_control_repair`；若未注册，先在 HK Path2 variants 中注册。

## 2026-06-30 06:12 CST 状态

- 上一轮候选/结果摘要：上一轮 HK Path2 v47 双周突破仍有深回撤；本轮按 `elasticity_cost_control` 注册并确认 equal-elastic 月频成本终端线，保持独立于 A股 Path2/Path4。
- 本轮候选 ID 与命令：新增并五窗口确认 `hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v30_lowvol_liquid_core,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_biweekly_barbell`。
- 五窗口结果：CAGR `6.56% / 6.40% / 4.38% / 33.02% / -0.58%`，最大回撤 `-38.29% / -38.29% / -29.96% / -12.91% / -12.90%`，Sharpe `0.44 / 0.41 / 0.30 / 1.34 / 0.12`。
- 结论：v46 terminal 未修复 2017/2020/2023 深回撤，2026 也为负；HK Path2 window winner、robust candidate、tracked payload 未改变。本轮无 HK Path2 evict。
- 下一轮 focus：最终 guard 给出 `biweekly_breakout`。下一轮只允许一次低回撤 breakout terminal check：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v48_lowdraw_terminal`；首条命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v48_lowdraw_terminal`；若未注册，先在 HK Path2 variants 中注册，若 2023 仍低于 `30%` 或 2017 回撤仍穿 `-25%`，回到 high-return monthly。

## 2026-06-29 17:30 CST 状态

- 上一轮候选/结果摘要：上一轮 v46 仍有深回撤；本轮沿 HK Path2 独立双周突破线继续降低风险与 cap，未并入 A股 Path2/Path4。
- 本轮候选 ID 与命令：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v47_lowturn_confirmation`；命令同本轮 HK 受限回测 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v46>,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v47_lowturn_confirmation,<hk_path3_v24>,<hk_path4_v37>`。
- 五窗口结果：CAGR `12.81% / 12.65% / 9.51% / 44.96% / 10.59%`，最大回撤 `-38.24% / -38.24% / -29.84% / -15.07% / -7.88%`，年均换手最高 `8.24`。
- 结论：v47 的 2025/2026 短窗为正，但中长窗回撤仍过深，未改变 HK Path2 winner/robust/tracked；本轮没有 HK Path2 evict。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> elasticity_cost_control`。下一轮只允许一次 equal-elastic 终端确认：`hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal`。

## 本轮执行计划（2026-06-29 05:25 CST）

- 上一轮 HK Path2 `v32_high_return_monthly_guard` 改善 2023 但 2026 转负；本轮新增 HK 预算投给 Path4-7 扩展线，HK Path2 只做 guard 巡检、`scripts/update_hkconnect_artifacts.py` 与 public/live 同步，没有新增主线 `--only-strategy-ids` 回测，仍独立于 A股 Path2 与 HK 扩展线。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path2 window winner、robust candidate、tracked/live/public payload 未切换；本轮无 HK Path2 evict。最终 guard coverage 为 HK 全候选 `452/452`，Path2 候选数 `110`。
- 最终 focus 为 `biweekly_breakout`，但普通 breakout 近几轮长期停滞且 2023 未达 `30%` 验收线。下一轮第一条命令建议只做一次低回撤 breakout terminal check：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v44_lowdraw_retest`；若未注册，先在 HK Path2 variants 中注册，若仍低于验收线则回到 high-return monthly。

## 本轮执行计划（2026-06-28 17:40 CST）

- 上一轮 HK Path2 下一步指向 `high_return_monthly`；本轮检查已注册/已落盘的 `hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard`，并执行 `scripts/update_hkconnect_artifacts.py`、live/public 导出同步。HK Path2 仍独立于 A股 Path2，不把 HK Path4-7 扩展候选并入主线结论。
- v32 五窗口 CAGR `18.20% / 21.41% / 27.21% / 31.27% / -10.15%`，最大回撤 `-22.19% / -11.11% / -11.11% / -11.30% / -10.46%`，换手 `2.74x / 2.65x / 2.70x / 3.46x / 4.20x`。结论：2023 改善但仍低于 `30%` 验收线，2026 重新转负，不替换 HK Path2 window winner、robust candidate、tracked/live/public payload。
- 本轮无 HK Path2 evict。未新增主线 `--only-strategy-ids` 回测的原因是 A股 `refresh_active` 尝试展开过宽并消耗预算；本轮只把已有比较结果、artifact 和 public/live 同步落盘。
- 最终 guard focus 为 `elasticity_cost_control`。下一轮第一条命令应从高收益月频转向弹性/成本控制复核：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v33_elasticity_cost_control`；若未注册，先在 HK Path2 variants 中注册。

## 本轮执行计划（2026-06-27 19:24 CST）

- 上一轮 HK Path2 只做同步并把候选指向 `high_return_monthly`；本轮 HK 新增确认预算投给 Path4/5/6 扩展线，HK Path2 完成巡检、`tracked_active` 同步到 `2026-06-26`、artifact/public 同步和下一轮候选设计，没有新增主线 `--only-strategy-ids` 回测。
- 本轮同步命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`、`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/update_hkconnect_artifacts.py`。HK Path2 仍独立于 A股结论，不把 HK Path4-7 扩展候选并入 Path2。
- HK Path2 window winner 维持：2017/2020 `hkconnect_path2_theme_monthly_cost_control`，2023 `hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`，2025/2026 `hkconnect_path2_breakout_concentrated_monthly`；robust 仍为 `hkconnect_path2_theme_monthly_cost_control`，`meanCAGR=33.80%`、`minCAGR=23.24%`。本轮无 HK Path2 evict。
- 最终 guard focus 为 `high_return_monthly`。下一轮第一条命令应回到主题月频高收益修复，验收仍看 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v43_2023_repair`；若未注册，先在 HK Path2 variants 中注册。

## 本轮执行计划（2026-06-25 06:56 CST）

- 上一轮 Path2 只做同步，最终 focus 为 `elasticity_cost_control`；本轮 HK 新增确认预算仍优先投给扩展线，HK Path2 完成巡检、`tracked_active` 同步和下一轮候选设计，没有新增主线 `--only-strategy-ids` 回测。
- 本轮同步命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`、`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/update_hkconnect_artifacts.py`。HK Path2 window winner、robust candidate、tracked/live/public payload 未切换，本轮无 evict。
- 未回测原因：普通 biweekly breakout 和 equal elastic 近期均未达 `since_2023_01 >= 30%`，本轮预算更适合验证 HK Path4/5/6 扩展线；Path2 仍保持独立于 A股结论。
- 最终 guard focus 转为 `high_return_monthly`。下一轮第一条命令应回到主题月频高收益修复，验收仍看 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v43_2023_repair`；若未注册，先在 HK Path2 variants 中注册。

## 本轮执行计划（2026-06-24 19:22 CST）

- 上一轮 v42 high-return monthly 仍未达到 `since_2023_01 >= 30%` 验收线，开局 guard focus 转为 `biweekly_breakout`。本轮 HK 新增确认预算投给 Path4/6/7 扩展线，HK Path2 完成巡检、artifact 同步和下一轮候选设计，没有新增主线 `--only-strategy-ids` 回测。
- 本轮同步命令覆盖 HK tracked/top5/live active：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`；退出码为 `0`。`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表。
- HK Path2 window winner、robust candidate、tracked/live/public payload 未切换，本轮无 evict。未回测原因：普通 biweekly breakout 近期多次高换手且 2023 不足，本轮预算更适合先给 HK 扩展线产出新增比较信息。
- 最终 guard 为 `pass`，下一轮 focus 转为 `elasticity_cost_control`。第一条命令应暂停普通 biweekly breakout，转向 equal elastic/月频成本控制，验收仍看 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v43_elasticity_cost_control`；若未注册，先在 HK Path2 variants 中注册。

## 本轮执行计划（2026-06-24 06:57 CST）

- 上一轮只完成 `elasticity_cost_control` 候选设计，但最终 rotation 转回 `high_return_monthly`；本轮实际五窗口确认高收益月频 v42，仍不并入 A股结论。
- 本轮新增 strategy id：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v42_high_return_monthly`。命令与 HK Path1/3 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_quality_momentum_equal_buffered_v43_biweekly_buffer_repair,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v42_high_return_monthly,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_turnover_reduction`；退出码为 `0`。
- v42 五窗口 CAGR `19.48% / 22.44% / 23.74% / 45.34% / 7.44%`，最大回撤 `-21.11% / -12.08% / -12.08% / -12.19% / -12.28%`。结论：2026 仍为正，但 `since_2023_01` 低于 `30%` 验收线，也未超过现有 Path2 robust；不替换 window winner、robust candidate、tracked/live/public。
- `scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；最终 guard 为 `pass`，HK 总候选 `425/425 complete`，Path2 无 evict。
- 下一轮 focus 为 `high_return_monthly`。第一条命令建议不要切到 equal-elastic，继续在月频高收益上修 2023：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v43_2023_repair`；若未注册，先在 HK Path2 variants 中注册。

## 本轮执行计划（2026-06-23 17:21 CST）

- 上一轮 HK Path2 只完成巡检和 `elasticity_cost_control` 候选设计；本轮 HK 新增预算投给 Path6/7 扩展线，HK Path2 完成巡检、artifact 同步和下一轮候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；最终 guard 为 `pass`，HK 总候选 `422/422 complete`，Path2 候选数 `104`，HK Path2 window winner、robust candidate、tracked/live/public payload 均未切换，本轮无 evict。
- 本轮候选设计继续映射最终 focus `elasticity_cost_control`：下一轮暂停普通 biweekly breakout，转向 equal elastic/月频成本控制，验收仍看 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。候选 ID：`hkconnect_path2_equal_elastic_monthly_cost_guard_v42_elasticity_cost_control`。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v42_elasticity_cost_control`；若未注册，先在 HK Path2 variants 中注册。

## 本轮执行计划（2026-06-23 05:27 CST）

- 上一轮 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly` 是 HK 主线三条里相对最强，但 `since_2023_01` 仍低于 `30%` 验收线；本轮 HK 新增预算转投 Path4/5 扩展线，HK Path2 完成巡检、artifact 同步和下一轮候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；最终 guard 为 `pass`，HK 总候选 `420/420 complete`，Path2 window winner、robust candidate、tracked/live/public payload 均未切换，本轮无 evict。
- 本轮候选设计映射最终 focus `elasticity_cost_control`：下一轮暂停普通 biweekly breakout，转向 equal elastic/月频成本控制，验收仍看 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。候选 ID：`hkconnect_path2_equal_elastic_monthly_cost_guard_v42_elasticity_cost_control`。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v42_elasticity_cost_control`；若未注册，先在 HK Path2 variants 中注册。

## 本轮执行计划（2026-06-22 17:34 CST）

- 上一轮只记录 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly`；本轮按 HK Path2 rotation 实际五窗口确认该高收益月频修复线，仍不并入 A股结论。
- 本轮新增 strategy id：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly`。命令与 HK Path1/3 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_quality_momentum_equal_buffered_v42_biweekly_buffer,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_turnover_reduction`；执行时港股 trade calendar 更新失败并回退本地缓存，退出码为 `0`。
- v41 五窗口 CAGR `20.17% / 23.84% / 24.46% / 46.69% / 9.23%`，最大回撤 `-21.70% / -11.69% / -11.12% / -11.35% / -11.48%`，换手 `4.71x / 4.42x / 4.88x / 5.63x / 5.16x`。结论：本轮 HK 三条里相对最强，2026 保持正收益，但 `since_2023_01` 仍低于 `30%` 验收线，且未超过既有 Path2 robust，不替换 window winner/robust/tracked。
- `scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；最终 guard 为 `pass`，HK Path2 候选数 `104`，本轮无 evict。
- 最终 focus 转为 `biweekly_breakout`。下一轮第一条命令建议只做一次低回撤 breakout terminal check，若仍低于 `since_2023_01 >= 30%` 或长窗回撤穿 `25%`，再回到 high-return monthly：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v42_lowdraw_retest`；若未注册，先在 HK Path2 variants 中注册。

## 本轮执行计划（2026-06-22 05:23 CST）

- 上一轮预留 `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v42_lowdraw_retest`；本轮 HK 新增预算投给 Path4-7 扩展四条，HK Path2 完成巡检、artifact 同步和下一轮候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path2 window winner、robust candidate、tracked/live/public payload 未切换；最终 guard 为 `pass`，HK Path2 候选数 `103`，本轮无 evict。
- 最终 focus 转为 `elasticity_cost_control`。下一轮应暂停普通 biweekly breakout，改回 equal elastic/月频成本控制，验收仍看 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。候选 ID：`hkconnect_path2_equal_elastic_monthly_cost_guard_v41_elasticity_cost_control`。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v41_elasticity_cost_control`；若未注册，先在 HK Path2 variants 中注册。

## 本轮执行计划（2026-06-21 17:29 CST）

- 上一轮候选设计偏 `high_return_monthly`，但本轮 HK 新增预算投给 Path4/5 扩展线；HK Path2 完成巡检、artifact 同步和下一轮候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path2 window winner、robust candidate、tracked/live/public payload 未切换；最终 guard 为 `pass`，HK Path2 候选数 `103`，本轮无 evict。
- 最终 focus 转回 `biweekly_breakout`；映射到下一轮候选池为低回撤、低换手的 breakout terminal check，而不是复跑普通高换手 breakout。候选 ID：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v42_lowdraw_retest`，验收仍看 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v42_lowdraw_retest`；若未注册，先在 HK Path2 variants 中注册；若仍低于验收线，停止 biweekly breakout 支线并回到 high-return monthly。

## 本轮执行计划（2026-06-21 05:27 CST）

- 上一轮预留 equal elastic 成本控制，但本轮 HK 新增预算投给 Path6/7 扩展线；HK Path2 完成巡检、artifact 同步和下一轮候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path2 window winner、robust candidate、tracked/live/public payload 未切换；最终 guard 为 `pass`，HK Path2 候选数 `103`，本轮无 evict。
- 本轮候选设计映射最终 focus `high_return_monthly`：下一轮应暂停普通 biweekly breakout，回到主题月频高收益修复，并继续以 `since_2023_01 >= 30%`、2017 MaxDD 不劣于 `-20%~-25%` 作为验收线。候选 ID：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly`。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly`；若未注册，先在 HK Path2 variants 中注册。

## 本轮执行计划（2026-06-20 17:27 CST）

- 上一轮 v40 月频高收益线让 2026 转正但 `since_2023_01` 仍低于 `30%` 验收线；本轮 HK 新增预算优先投给 Path4/5 扩展线，HK Path2 完成巡检、artifact 同步和下一轮候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path2 window winner、robust candidate、tracked/live/public payload 未切换；最终 guard 为 `pass`，HK Path2 候选数 `103`，本轮无 evict。
- 本轮候选设计映射最终 focus `elasticity_cost_control`：下一轮应暂停普通 biweekly breakout，转向 equal elastic/月频成本控制，验收仍看 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。候选 ID：`hkconnect_path2_equal_elastic_monthly_cost_guard_v41_elasticity_cost_control`。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v41_elasticity_cost_control`；若未注册，先在 HK Path2 variants 中注册。

## 本轮执行计划（2026-06-20 05:28 CST）

- 上一轮候选设计从 biweekly breakout 转回主题月频高收益线；本轮新增并五窗口确认 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v40_elasticity_cost_control`，不并入 A股结论。
- 本轮命令类型为五窗口 `--only-strategy-ids` 增量确认，实际与 HK Path1/3 合并执行，覆盖 `since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`。港股 trade calendar 更新失败后回退本地缓存，退出码为 `0`。
- v40 五窗口 CAGR `19.04% / 22.43% / 23.68% / 47.56% / 11.55%`，最大回撤 `-21.36% / -11.49% / -10.52% / -10.40% / -9.88%`，换手 `4.50x / 4.27x / 4.74x / 5.51x / 4.87x`。结论：2026 转正且 2025 较强，但 `since_2023_01` 仍低于 `30%` 验收线，长窗也未超过既有 monthly robust，不替换 HK Path2 window winner、robust candidate 或 tracked payload。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path2 tracked/live/public 未切换，本轮无 evict。最终 focus 为 `biweekly_breakout`，但 v39 已显示普通 biweekly breakout 高换手且 2023 不足，下一轮只允许一次低回撤 terminal check：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v41_terminal_lowdraw`；若未注册，先注册；若仍低于 `since_2023_01 >= 30%` 或长窗回撤穿 `25%`，停止 biweekly breakout 支线并回到 high-return monthly。

## 本轮执行计划（2026-06-19 17:29 CST）

- 上一轮 HK Path2 v39 biweekly breakout 仍未修复 `since_2023_01`，且换手接近 `10x-14x`；本轮新增预算投给 HK Path4-7 扩展线，HK Path2 只做巡检、artifact 同步和候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path2 window winner、robust candidate、tracked/live/public payload 未切换；最终 guard 为 `pass`，HK Path2 候选数 `102`，无 evict。
- 本轮候选设计映射 guard focus `elasticity_cost_control`：下一轮候选 ID 建议 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v40_elasticity_cost_control`，改动点是停止 biweekly breakout 同形，回到主题月频高收益线并增加成本/弹性约束，验收仍看 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v40_elasticity_cost_control`；若未注册，先注册。

## 本轮执行计划（2026-06-19 05:26 CST）

- 上一轮 HK Path2 只记录 biweekly breakout 成本复核；本轮新增并五窗口确认 `hkconnect_path2_theme_biweekly_breakout_cost_guard_v39_biweekly_repair`，仍不并入 A股结论。
- 本轮命令类型为五窗口 `--only-strategy-ids` 增量确认，实际与 HK Path1/3 合并执行，覆盖 `since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`。港股 trade calendar 更新失败后回退本地缓存，退出码为 `0`。
- v39 五窗口 CAGR `16.15% / 16.58% / 9.75% / 33.44% / -6.81%`，最大回撤 `-25.60% / -25.60% / -25.60% / -14.10% / -7.20%`，换手 `10.24x / 9.91x / 10.77x / 13.76x / 12.68x`。结论：biweekly breakout 仍未修复 `since_2023_01`，且换手显著高于 monthly robust，不替换 HK Path2 window winner、robust candidate 或 tracked payload。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path2 tracked/live/public 未切换，Path2 候选数 `102`，本轮无 evict。最终 focus 为 `high_return_monthly`，下一轮第一条命令建议停止 biweekly breakout 同形，回到主题月频高收益修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v40_high_return_repair`；若未注册，先注册，验收仍看 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。

## 本轮执行计划（2026-06-18 17:16 CST）

- 上一轮 HK Path2 未新增，下一步为 high-return monthly 修复；本轮 HK Path2 仍只做巡检、artifact 同步和候选设计，没有新增 `--only-strategy-ids` 回测，原因是 4 条 HK 新增预算给了 Path4-7 扩展线。
- HK Path2 window winner、robust candidate、tracked/live/public payload 未切换；Path2 候选数仍为 `101`，无 evict。最终 guard focus 转为 `biweekly_breakout`，说明高收益月频线仍停滞，需要回到双周突破但加成本约束。
- 下一轮第一条命令建议：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_breakout_cost_guard_v39_biweekly_repair`；若未注册，先注册，验收仍看 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。

## 本轮执行计划（2026-06-18 05:21 CST）

- 最终 guard 为 `pass`，HK 总候选 `391/391 complete`；本轮 HK Path2 完成巡检、tracked/artifact 同步和下一轮候选设计，没有新增 Path2 `--only-strategy-ids` 回测。HK Path2 继续独立于 A股结论，普通 biweekly breakout 仍按失败支线处理。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path2 window winner、robust candidate、tracked/live/public payload 均未切换；robust 仍为既有 monthly cost-control 线。本轮无 HK Path2 evict。
- 本轮未回测原因：HK 新增预算优先投给 Path4-7 扩展四条 v23/v17；上一轮 v37 high-return monthly 虽把 2026 转正，但 2023 仍低于 `30%` 验收线，本轮不复跑。
- 最终 focus 为 `high_return_monthly`。下一轮第一条命令建议继续主题月频高收益修复并压回撤，而不是重启 biweekly breakout：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v38_high_return_repair`；若未注册，先注册。验收仍看 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。

## 本轮执行计划（2026-06-17 18:02 CST）

- 最终 guard 为 `pass`，HK 总候选 `387/387 complete`；本轮新增并五窗口确认 HK Path2 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v37_high_return_monthly`，不并入 A股结论。
- 本轮命令类型为五窗口 `--only-strategy-ids` 增量确认，实际与 HK Path1/3 合并执行。v37 五窗口 CAGR `19.51% / 23.33% / 24.09% / 47.57% / 10.96%`，最大回撤 `-21.65% / -10.36% / -10.19% / -10.41% / -9.91%`，换手 `4.56x / 4.33x / 4.76x / 5.51x / 4.89x`。
- 结论：v37 明显优于近期 biweekly breakout 支线，且 2026 转正，但 `since_2023_01` 仍低于 `30%` 验收线，长窗也未超过既有 monthly robust；不替换 HK Path2 window winner、robust candidate 或 tracked payload。本轮无 HK Path2 evict。
- 最终 focus 为 `biweekly_breakout`，但该 focus 需要限制为一次低回撤 terminal check，不能重启普通高换手 breakout。下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-16 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v38_terminal_lowdraw`；若未注册，先注册；若仍低于 `since_2023_01 >= 30%` 或长窗回撤穿 `25%`，下一轮后停止 biweekly breakout 支线并回到 high-return monthly。

## 本轮执行计划（2026-06-17 05:20 CST）

- 最终 guard 为 `pass`，HK 总候选 `384/384 complete`；本轮 HK Path2 完成巡检、tracked 同步和下一轮候选设计，没有新增 Path2 `--only-strategy-ids` 回测。普通 breakout 与 terminal breakout 仍按失败支线处理，HK Path2 不并入 A股结论。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path2 window winner、robust candidate、tracked/live/public payload 均未切换；robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。本轮无 HK Path2 evict。
- 本轮未回测原因：HK 新增预算优先投给 Path4-7 扩展四条 v22；Path2 只做 focus 映射和候选命令记录。
- 最终 focus 为 `high_return_monthly`。下一轮第一条命令建议停止 biweekly breakout 支线，回到主题月频高收益修复并控制回撤：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-16 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v37_high_return_monthly`；若未注册，先注册。验收仍看 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。

## 本轮执行计划（2026-06-16 17:36 CST）

- 最终 guard 为 `pass`，HK 总候选 `380/380 complete`；上一轮预留的 terminal breakout `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v36_terminal_check` 本轮已五窗口确认，HK Path2 不并入 A股结论。
- 本轮命令类型为五窗口 `--only-strategy-ids` 增量确认，实际与 HK Path1/3 合并执行。v36 五窗口 CAGR 为 `14.19% / 13.45% / 8.19% / 49.82% / 16.91%`，最大回撤 `-34.14% / -34.14% / -28.70% / -14.75% / -6.45%`，换手 `7.66x / 7.45x / 7.83x / 9.20x / 8.48x`。
- 结论：v36 短窗正收益但长窗回撤穿 `-30%`，`since_2023_01` 仍远低于 `30%` 验收线，terminal breakout 支线不能继续扩；不替换 HK Path2 window winner、robust candidate 或 tracked payload。本轮无 HK Path2 evict。
- 最终 focus 为 `elasticity_cost_control`。下一轮第一条命令建议停止 biweekly breakout 同形，转回 equal elastic 月频成本控制：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-15 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v37_elasticity_cost_control`；若未注册，先注册。验收仍看 `since_2023_01 >= 30%`、2017 MaxDD 不劣于 `-20%~-25%`。

## 本轮执行计划（2026-06-16 05:21 CST）

- 最终 guard 为 `pass`，HK 总候选 `377/377 complete`；本轮 HK Path2 完成巡检、tracked 同步和下一轮候选设计，没有新增回测。普通 breakout、inverse/equal elastic 继续按失败支线处理，HK Path2 不并入 A股结论。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path2 robust 仍为 `hkconnect_path2_theme_monthly_cost_control`，window winner、robust candidate、tracked/live/public payload 均未切换。本轮无 HK Path2 evict。
- 最终 guard 将 focus 推到 `biweekly_breakout`。上一轮 `v35_ytd_repair` 已显示 2023 不足和长窗回撤偏深，下一轮只允许一次更严格 terminal breakout 复核，不重启普通高换手 breakout：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v36_terminal_check`；若未注册，先注册；若仍低于 `since_2023_01 >= 30%` 或长窗回撤继续穿 `30%`，停止 biweekly breakout 支线并转回 high-return monthly 或质量/流动性动量新族。

## 本轮执行计划（2026-06-15 17:18 CST）

- 最终 guard 为 `pass`，HK 总候选 `373/373 complete`；本轮新增并五窗口确认 HK Path2 `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v35_ytd_repair`，只给质量/流动性约束 breakout 一次复核，不并入 A股结论。
- 本轮命令类型为五窗口 `--only-strategy-ids` 增量确认，实际与 HK Path1/3 合并执行。v35 五窗口 CAGR 为 `15.92% / 15.01% / 9.18% / 53.25% / 23.87%`，最大回撤 `-32.28% / -32.28% / -29.20% / -14.05% / -6.43%`，换手 `8.10x / 7.90x / 8.28x / 9.71x / 9.12x`。
- 结论：短窗转正且 2025 较强，但 2017/2020 回撤穿 `30%`、`since_2023_01` 远低于 `30%` 验收线，不替换 HK Path2 window winner、robust candidate 或 tracked payload；`scripts/update_hkconnect_artifacts.py` 后 robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。本轮无 HK Path2 evict。
- 最终 focus 为 `high_return_monthly`。下一轮第一条命令建议停止 biweekly breakout 支线，回到主题月频高收益修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v35_2023_2026_repair`；若未注册，先注册；验收线仍是 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。

## 本轮执行计划（2026-06-15 05:39 CST）

- 最终 guard 为 `pass`，HK 总候选 `370/370 complete`；本轮没有新增 HK Path2 回测，预算投给 HK Path4-7。普通 breakout、inverse/equal elastic 继续按失败支线处理，HK Path2 不并入 A股结论。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path2 robust 仍为 `hkconnect_path2_theme_monthly_cost_control`，window winner、robust candidate、tracked/live/public payload 均未切换。本轮无 HK Path2 evict。
- 最终 focus 为 `biweekly_breakout`，但上一轮 `v34_breakout_cost_repair` 已显示 2023 不足和高换手；下一轮只允许一个非同形的“质量/流动性约束 breakout”复核，不能扩大普通高换手 breakout：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v35_ytd_repair`；若未注册，先注册。验收线仍是 `since_2023_01 >= 30%`、2017 MaxDD 不劣于 `-20%~-25%`，且换手不能高于当前 robust。

## 本轮执行计划（2026-06-14 17:25 CST）

- 开局 guard 为 `pass`，HK Path2 coverage 完整；本轮注册并五窗口确认 `hkconnect_path2_theme_biweekly_cost_guard_v34_breakout_cost_repair`，只给 biweekly breakout 成本支线一次复核，不并入 A股结论。
- 本轮命令类型为五窗口 `--only-strategy-ids` 增量确认，实际与 HK Path1/3 合并执行。v34 五窗口 CAGR 为 `16.27% / 16.57% / 11.87% / 33.61% / -2.73%`，最大回撤 `-24.60% / -24.60% / -24.44% / -14.22% / -7.59%`，换手 `10.85x / 10.50x / 11.16x / 14.30x / 13.10x`。
- 结论：`since_2023_01` 仍远低于 `30%` 验收线，2026 转负且换手过高，不替换 HK Path2 window winner、robust candidate 或 tracked payload；`scripts/update_hkconnect_artifacts.py` 后 robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。本轮无 HK Path2 evict。
- 最终 guard focus 为 `high_return_monthly`。下一轮第一条命令建议停止 biweekly breakout 支线，回到主题月频高收益修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v35_2023_2026_repair`；若未注册，先注册，验收线仍是 `since_2023_01 >= 30%` 且长窗回撤不穿 `30%`。

## 本轮执行计划（2026-06-14 05:29 CST）

- 最终 guard 为 `pass`，HK Path2 coverage 完整；本轮没有新增 HK Path2 回测，预算投给 HK Path1/5/6/7 与 A股 Path2/3/4。Path2 完成巡检并保持普通 breakout、inverse/equal elastic 为失败支线，不并入 A股结论。
- `scripts/update_hkconnect_artifacts.py` 后 robust 仍为 `hkconnect_path2_theme_monthly_cost_control`，window winner、robust candidate、tracked/live/public payload 均未切换。本轮无 HK Path2 evict。
- 本轮候选池设计响应最终 focus `biweekly_breakout`，但只允许一次“主题双周 breakout + 成本守门”的复核，不重启普通高换手 breakout。下一轮第一条命令建议：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v34_breakout_cost_repair`；若未注册，先注册。
- 验收线仍是 `since_2023_01 >= 30%`、2017 MaxDD 不劣于 `-20%~-25%` 且换手不能高于当前 robust。若 v34 仍低于该线，下一轮应切回 `high_return_monthly` 或质量/流动性动量新族，而不是继续 biweekly breakout 同形扩参。

## 本轮执行计划（2026-06-13 17:30 CST）

- 最终 guard 为 `pass`，HK Path2 coverage 完整；本轮按 `elasticity_cost_control` 只给 equal-elastic 月频成本支线一次修复确认，不重启普通高换手 breakout。
- 本轮新增并五窗口确认：`hkconnect_path2_equal_elastic_monthly_cost_guard_v33_elasticity_cost_repair`。命令类型为五窗口 `--only-strategy-ids` 增量确认，实际命令与 HK Path1/3/4 合并执行。
- `v33_elasticity_cost_repair` 五窗口 CAGR 为 `10.55% / 10.07% / 8.46% / 43.65% / 0.75%`，最大回撤为 `-37.82% / -37.82% / -31.74% / -11.68% / -11.60%`，换手为 `4.59x / 4.50x / 5.20x / 6.04x / 6.97x`。结论：2023 远低于 `30%` 验收线，长窗回撤继续穿 `30%`，equal-elastic 支线仍失败，不替换 Path2 window winner、robust candidate 或 tracked payload。
- `scripts/update_hkconnect_artifacts.py` 后 robust 仍为 `hkconnect_path2_theme_monthly_cost_control`，本轮无 HK Path2 evict。最终 focus 为 `high_return_monthly`，下一轮第一条命令建议停止 elastic 支线，回到主题月频高收益修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v34_2023_repair`；若未注册，先注册，验收线仍是 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。

## 本轮执行计划（2026-06-13 05:09 CST）

- 最终 guard 开局为 `pass`，HK Path2 coverage 完整；本轮按上一轮 `biweekly_breakout` 只执行一次主题双周 breakout 成本复核，不重启普通高换手 breakout 或 elastic 失败支线。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_biweekly_cost_guard_v32_breakout_repair`。命令类型为 `--only-strategy-ids` 增量确认，实际命令与 HK Path1/3/5/6/7 合并执行。
- `v32_breakout_repair` 五窗口 CAGR 为 `17.86% / 18.98% / 15.25% / 33.45% / -4.92%`，最大回撤为 `-24.52% / -24.52% / -21.82% / -16.42% / -9.25%`，换手为 `11.58x / 11.22x / 11.87x / 15.20x / 14.53x`。结论：`since_2023_01` 远低于 `30%` 验收线，2026 转负且换手仍高，不替换 Path2 window winner、robust candidate 或 tracked payload。
- `scripts/update_hkconnect_artifacts.py` 后 robust 仍为 `hkconnect_path2_theme_monthly_cost_control`，本轮无 HK Path2 evict。最终 guard 将下一轮 focus 转为 `elasticity_cost_control`，应停止 `biweekly_breakout` 支线并回到低换手弹性成本控制，第一条命令建议：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v33_elasticity_cost_repair`；若未注册，先注册，验收线仍是 `since_2023_01 >= 30%`、2017 MaxDD 不劣于 `-20%~-25%`，且换手不能高于当前 Path2 robust。

## 本轮执行计划（2026-06-12 05:28 CST）

- 最终 guard 为 `pass`，HK Path2 coverage 完整；普通 breakout、inverse/equal elastic 继续按失败支线处理。上一轮 Path2 v31 ytd recovery guard 未改 robust，本轮只给 equal-elastic 月频终端确认一次机会。
- 本轮新增并五窗口确认：`hkconnect_path2_equal_elastic_monthly_cost_guard_v21_terminal_check`。命令类型为五窗口 `--only-strategy-ids` 增量确认，覆盖 `since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`。
- `v21_terminal_check` 五窗口 CAGR 为 `10.63% / 10.31% / 9.18% / 45.42% / 9.53%`，最大回撤为 `-36.75% / -36.75% / -30.40% / -11.92% / -11.92%`，Sharpe 为 `0.60 / 0.55 / 0.50 / 1.68 / 0.39`，换手为 `4.38x / 4.30x / 4.98x / 5.89x / 6.84x`。结论：2023 仍远低于 `30%` 验收线，长窗回撤穿 `30%`，equal-elastic 终端确认失败，不替换 winner/robust/tracked。
- `scripts/update_hkconnect_artifacts.py` 后 robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；本轮无 HK Path2 evict。最终 guard focus 为 `high_return_monthly`。
- 最终 guard focus 轮到 `biweekly_breakout`。下一轮第一条命令只允许一次主题双周 breakout 成本复核，而不是继续 elastic 支线：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v32_breakout_repair`；若未注册，先注册；若仍低于 `since_2023_01 >= 30%` 或长窗回撤继续穿 `30%`，停止 biweekly breakout 支线并转回 high-return monthly。

## 本轮执行计划（2026-06-07 23:50 CST）

- 针对“为什么没有不断迭代”做修正：上一轮 HK Path2 只做巡检而未新增回测，原因是当轮预算投给其它 HK 扩展线与 A股路径，不是 Path2 停止研究。本轮把上一轮 `high_return_monthly` 预留 ID 注册并实际五窗口确认。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v24_2023_2026_balance`。命令类型为五窗口 `--only-strategy-ids` 增量确认，命令与 HK Path1 本轮记录相同：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_cost_guard_exit32_v26_2026_balance,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v24_2023_2026_balance`。
- `v24_2023_2026_balance` 五窗口 CAGR 为 `23.12% / 27.25% / 26.75% / 58.01% / 25.95%`，最大回撤为 `-16.71% / -15.35% / -15.34% / -11.11% / -9.37%`，Sharpe 为 `0.96 / 0.99 / 1.02 / 1.84 / 0.73`，换手为 `5.31x / 5.31x / 5.41x / 6.12x / 6.19x`。结论：2017 回撤更浅且 2026 为正，但 `since_2023_01` 仍低于 `30%` 验收线，不超过 `hkconnect_path2_theme_monthly_cost_control` robust。
- `scripts/update_hkconnect_artifacts.py` 后 Path2 window winner、robust candidate 和 tracked payload 不变，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；本轮无 HK Path2 evict。
- 下一轮 focus：普通 breakout、inverse/equal elastic 继续按失败支线处理；不要继续只做 v25 同形微调，优先注册并测试质量/流动性动量月频新族：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1`。

## 本轮执行计划（2026-06-07 16:06 CST）

- 最终 guard 为 `pass`，HK Path2 当前 `81` 个候选完整。本轮没有执行 HK Path2 回测，预算投给 HK Path3/4/6/7 与 A股 Path1/3/4；普通 breakout、inverse/equal elastic 继续按失败支线处理。
- `scripts/update_hkconnect_artifacts.py` 后 Path2 window winner、robust candidate 和 tracked payload 未切换，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。本轮没有 HK Path2 evict。
- 本轮候选池设计：最终 guard focus 为 `high_return_monthly`，普通 breakout、inverse/equal elastic 继续按失败支线处理。下一步回到主题月频高收益修复，但必须同时检查 2023 验收线和 2026 稳定性，候选 id 预留 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v24_2023_2026_balance`。
- 下一轮第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v24_2023_2026_balance`；若未注册，先注册。验收线仍是 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。

## 本轮执行计划（2026-06-07 04:26 CST）

- 最终 guard 为 `pass`，HK Path2 当前 `81` 个候选完整；本轮按 `high_return_monthly` 确认主题月频 v23，不重启普通高换手 breakout 或 elastic 失败支线。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v23_2023_restore`。命令类型为五窗口 `--only-strategy-ids` 增量确认，实际 HK 命令见 HK Path1 本轮记录。
- `v23_2023_restore` 五窗口 CAGR 为 `22.56% / 27.18% / 26.37% / 56.78% / 25.95%`，最大回撤为 `-18.89% / -15.20% / -15.20% / -11.11% / -9.37%`，Sharpe 为 `0.94 / 0.99 / 1.00 / 1.81 / 0.73`，换手为 `5.28x / 5.29x / 5.39x / 6.11x / 6.19x`。结论：长窗回撤保持可控，2026 转正，但 2023 仍低于 `30%` 验收线，未超过 Path2 robust。
- `scripts/update_hkconnect_artifacts.py` 后 Path2 window winner、robust candidate 和 tracked payload 未切换，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。本轮没有 HK Path2 evict。
- 最终 guard 将下一轮 focus 推到 `biweekly_breakout`，但该 focus 仍只允许一次主题双周成本压力复核。下一轮第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v22_breakout_coststress`；若未注册，先注册；若仍低于 `since_2023_01 >= 30%` 或长窗回撤穿 `30%`，停止 breakout 支线。

## 本轮执行计划（2026-06-06 16:17 CST）

- 最终 guard 为 `pass`，HK Path2 当前 `80` 个候选完整；本轮按 `elasticity_cost_control` 只给 equal-elastic 支线一次 terminal 复核，未重启普通高换手 breakout。
- 本轮新增并五窗口确认：`hkconnect_path2_equal_elastic_monthly_cost_guard_v18_terminal`。实际 HK 合并命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v18_terminal,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover4_exit40_v3,hkconnect_path4_quality_momentum_monthly_cashguard_drawdown_v7,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v8`。
- `v18_terminal` 五窗口 CAGR 为 `11.45% / 11.73% / 9.48% / 46.66% / 7.06%`，最大回撤为 `-37.20% / -37.20% / -34.03% / -10.76% / -9.33%`，Sharpe 为 `0.61 / 0.58 / 0.50 / 1.77 / 0.33`，换手为 `5.12x / 5.01x / 5.63x / 6.44x / 7.26x`。结论：elasticity 支线仍低于 2023 验收线且长窗回撤穿 `30%`，不替换 HK Path2 winner/robust/tracked。
- `scripts/update_hkconnect_artifacts.py` 后 robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。最终 rotation 仍给 `elasticity_cost_control`，但本 plan 将该支线标记为失败终止；下一轮第一条命令应切回高收益月频或质量/流动性动量新族：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v23_2023_restore`；若未注册，先注册，验收线仍是 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。

## 本轮执行计划（2026-06-06 10:28 CST）

- 最终 guard 为 `pass`，HK Path2 当前 `79` 个候选完整；本轮没有执行 HK Path2 回测，预算投给 HK Path4/6/7 与 A股 Path1-4。
- `scripts/update_hkconnect_artifacts.py` 后 Path2 window winner、robust candidate 和 tracked payload 未切换，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。普通 breakout、inverse/equal elastic 继续按失败支线处理，本轮无 HK Path2 evict。
- 最终 rotation focus 为 `biweekly_breakout`，但该 focus 只能映射为一次主题双周成本压力复核，不应重启普通高换手 breakout。下一轮第一条命令为：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v22_breakout_coststress`；若未注册，先注册。若仍低于 `since_2023_01 >= 30%` 或长窗回撤继续穿 `30%`，停止 breakout 支线并转回 high-return monthly 或质量/流动性动量新族。

## 本轮执行计划（2026-06-06 04:23 CST）

- 最终 guard 为 `pass`，HK Path2 当前 `79` 个候选完整。本轮没有执行 HK Path2 回测；预算投给 HK Path4/6/7 与 A股 Path2/3/4。
- `scripts/update_hkconnect_artifacts.py` 后 Path2 window winner、robust candidate 和 tracked payload 未切换，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。上一轮未跑的 high-return monthly v23 仍是更合适的下一步，普通 breakout 与 inverse/equal elastic 继续按失败支线处理。
- 最终 rotation focus 为 `high_return_monthly`。下一轮第一条命令为：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v23_2023_restore`；若未注册，先注册。验收线仍是 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。

## 本轮执行计划（2026-06-05 22:21 CST）

- 最终 guard 为 `pass`，HK Path2 当前 `79` 个候选完整。本轮没有执行 HK Path2 回测；预算投给 HK Path4/5/6 与 A股 Path1-4。
- `scripts/update_hkconnect_artifacts.py` 后 Path2 window winner、robust candidate 和 tracked payload 未切换，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。equal/inverse elastic 与普通 breakout 支线继续按失败支线处理。
- 本轮候选设计保留上一轮未跑的 `hkconnect_path2_theme_biweekly_cost_guard_v22_breakout_coststress`，但最终 guard 后 rotation focus 推进到 `elasticity_cost_control`。该支线已多轮偏弱，下一轮只允许一次 terminal 复核，第一条命令为：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v18_terminal`；若未注册，先注册。若仍低于 `since_2023_01 >= 30%` 或长窗回撤继续穿 `30%`，停止 elasticity 支线。
- 下一轮备选池保留 `hkconnect_path2_theme_biweekly_cost_guard_v22_breakout_coststress` 与 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v23_2023_restore`，但只有在 elasticity terminal 复核完成后再跑。本轮未触发 HK Path2 evict。

## 本轮执行计划（2026-06-05 10:22 CST）

- 最终 guard 为 `pass`，HK Path2 当前 `79` 个候选完整。本轮只注册/设计 `hkconnect_path2_theme_biweekly_cost_guard_v22_breakout_coststress`，没有执行 HK Path2 回测；`scripts/update_hkconnect_artifacts.py` 后 Path2 window winner、robust candidate 和 tracked payload 未切换，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。
- 巡检结论：equal/inverse elastic 与普通 breakout 支线仍按失败支线处理；主题月频高收益修复池的可比性仍好于高换手 breakout。v22 只能作为一次“主题双周成本压力”复核，不能扩大成多参数批量。
- 最终 guard 将下一轮 focus 推到 `high_return_monthly`。已注册的 `hkconnect_path2_theme_biweekly_cost_guard_v22_breakout_coststress` 保留为失败支线复核池，但下一轮第一条命令应优先回到主题月频高收益修复：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v23_2023_restore`。若未注册，先注册；验收线仍是 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-20%~-25%`。

## 本轮执行计划（2026-06-05 04:11 CST）

- 最新 guard 为 `pass`，HK Path2 当前 `79` 个候选完整。本轮没有新增 HK Path2 回测；`scripts/update_hkconnect_artifacts.py` 后 Path2 window winner、robust candidate 和 tracked payload 未切换，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。
- 巡检结论：`hkconnect_path2_equal_elastic_monthly_cost_guard_v17_repair` 长窗回撤和 2023 收益仍不达标，普通 breakout/inverse-elastic 继续按失败支线处理，不扩同形参数。
- 最新 rotation focus 为 `biweekly_breakout`。下一轮若必须响应该 focus，只做一次主题双周成本压力复核：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v22_breakout_coststress`；若未注册，先注册。若该候选仍低于 2023 验收线，应停止 breakout 支线并转向质量/流动性动量新族。

## 本轮执行计划（2026-06-04 16:16 CST）

- 开局 guard 为 `pass`，当前轮复跑确认 `hkconnect_path2_equal_elastic_monthly_cost_guard_v17_repair`，没有新增 HK Path2 id。复跑命令与 HK Path1/3/5 合并执行，命令类型为五窗口 `--only-strategy-ids`。
- `v17_repair` 五窗口 CAGR 为 `12.75% / 11.31% / 8.11% / 46.00% / 10.90%`，最大回撤为 `-37.29% / -37.29% / -34.67% / -10.53% / -9.79%`，换手为 `5.24x / 5.14x / 5.72x / 6.39x / 7.19x`。该 equal-elastic 支线仍低于 2023 验收线，且长窗回撤穿 `30%`，不替换 HK Path2 winner/robust。
- `scripts/update_hkconnect_artifacts.py` 后 robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。最终 guard 将下一轮 focus 轮到 `biweekly_breakout`；本 plan 继续把普通 breakout 视为失败支线，只允许一次主题双周成本压力复核：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v22_breakout_coststress`；若未注册，先注册，若仍弱则转回质量/流动性动量新族。

## 本轮执行计划（2026-06-04 10:16 CST）

- 开局 guard 为 `pass`，上一轮 strict inverse-elastic terminal 已连续失败；本轮只给 `elasticity_cost_control` 一个温和等权月频成本防守复核，不重启高换手 breakout。
- 本轮新增并五窗口确认：`hkconnect_path2_equal_elastic_monthly_cost_guard_v17_repair`。实际命令见 HK Path1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `v17_repair` 五窗口 CAGR 为 `12.75% / 11.31% / 8.11% / 46.00% / 10.90%`，最大回撤为 `-37.29% / -37.29% / -34.67% / -10.53% / -9.79%`。结论：等权 elastic 支线仍低于 2023 验收线且长窗回撤穿 `30%`，不替换 HK Path2 window winner 或 robust。
- `scripts/update_hkconnect_artifacts.py` 后 robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；本轮候选只进入 strategies payload 作为失败对照。下一轮 focus 应从 `elasticity_cost_control` 映射到新质量/流动性动量族，第一条命令建议：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1`；若未注册，先注册而不是继续 v18 elastic。

## 本轮执行计划（2026-06-03 22:20 CST）

- 开局 guard 为 `pass`，本轮按 rotation 的 `biweekly_breakout/elasticity_cost_control` 做一次 strict terminal 复核，而不是重启普通高换手 breakout。复核 id 为 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v16_terminal`，与 HK 合并命令一起五窗口确认。
- `v16_terminal` 五窗口 CAGR 为 `9.48% / 8.32% / 6.10% / 38.78% / 1.91%`，最大回撤为 `-38.86% / -38.86% / -31.81% / -12.82% / -13.17%`，换手为 `4.18x / 4.13x / 4.85x / 5.57x / 6.44x`。
- 结论：inverse-elastic 支线继续低于 2023 验收线且长窗回撤穿 `30%`，只作为终止复核记录；`scripts/update_hkconnect_artifacts.py` 后 HK Path2 window winner、robust candidate 和 tracked payload 未切换，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。
- 下一轮 focus 仍可能显示 `biweekly_breakout`，但本 plan 继续把普通 breakout/inverse-elastic 视为失败支线；第一条命令建议转向新的质量/流动性动量族或主题月频 2023 修复，而不是继续 terminal 微调：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_quality_liquidity_or_theme_monthly_next_id>`。

## 本轮执行计划（2026-06-03 14:34 CST）

- 开局 guard 为 `pass / blocking=0 / warning=0`，HK coverage complete；本轮响应 `biweekly_breakout`，但不重启普通高换手 breakout，而是新增主题双周成本确认候选 `hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair`，测试主题主线在双周频率下是否能兼顾收益、回撤和 2026 观察窗。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `v21_breakout_repair` 五窗口 CAGR 为 `22.62% / 25.00% / 19.27% / 27.64% / -3.26%`，最大回撤为 `-30.42% / -30.42% / -20.55% / -15.27% / -8.91%`，换手为 `14.39x / 13.68x / 13.82x / 17.45x / 17.15x`。
- 结论：该双周主题突破仍没解决 2023 收益塌陷和高换手问题，也未修复 2026；`scripts/update_hkconnect_artifacts.py` 后 HK Path 2 window winner、robust candidate 和 tracked payload 均未切换，robust 仍由 `hkconnect_path2_theme_monthly_cost_control` 占据。
- 最终 guard 给出 `hkconnect_path2 -> elasticity_cost_control`，但 strict inverse-elastic 已多轮 terminal 失败；下一轮只允许一个温和 equal-elastic 成本控制复核，例如 `hkconnect_path2_equal_elastic_monthly_cost_guard_v16_repair`，若仍弱，停止该 focus 并转向新的质量/流动性动量族。

## 本轮执行计划（2026-06-02 16:20 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `v18_2020_guard` 修复回撤但 `since_2023_01` 又低于 `30%`。本轮虽然 rotation 给 `elasticity_cost_control`，该支线已多轮 terminal 失败，plan 继续把它映射为失败支线；新增预算转回 `high_return_monthly`，注册 `v19_2023_restore`，目标恢复 2023 收益且保持 2017 MaxDD 优于 `-20%`。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v19_2023_restore`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `v19_2023_restore` 五窗口 CAGR 为 `22.08% / 27.51% / 29.21% / 57.26% / 65.60%`，最大回撤为 `-17.57% / -15.16% / -13.44% / -9.36% / -6.98%`，换手为 `5.29x / 5.22x / 5.35x / 5.52x / 5.20x`。它保持了浅回撤和 2026 弹性，但 2023 仍低于 `30%`，也未超过 `hkconnect_path2_theme_monthly_cost_control` robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracks 未切换，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；`tracked_winners_hkconnect.json` 与 HK comparison 图已同步。候选池未触发 HK explore cap evict。
- 最新 guard 为 `pass`，下一轮 focus 为 `elasticity_cost_control`。第一条命令建议只允许一次更严格 terminal check，若不跑 terminal 则继续主题月频 v20，验收线仍是 `since_2023_01 >= 30%` 且 2017 MaxDD 优于 `-20%`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_elasticity_terminal_or_theme_v20_id>`。

## 本轮执行计划（2026-06-02 13:49 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 v17 首次让修复池 `since_2023_01` 超过 `30%`，但仍没超过既有 robust。最终 rotation 继续给 `biweekly_breakout`，本 plan 仍将普通 biweekly breakout 视为失败支线，不重启；新增预算继续投向 `high_return_monthly`，注册 v18，用更强 2020/回撤守门确认 v17 的稳定性。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v18_2020_guard`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `v18_2020_guard` 五窗口 CAGR 为 `21.73% / 27.49% / 29.60% / 57.51% / 65.60%`，最大回撤为 `-18.83% / -16.11% / -14.06% / -9.36% / -6.98%`，换手为 `5.35x / 5.25x / 5.33x / 5.52x / 5.20x`。它改善 2026 与回撤，但 `since_2023_01` 又退回 `30%` 以下，仍未超过 `hkconnect_path2_theme_monthly_cost_control` robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracks 未切换，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；`tracked_winners_hkconnect.json` 的 strategies payload 纳入了 v18，HK comparison 图与 public/live snapshot 已刷新。候选池未触发 HK explore cap evict。
- 下一轮 focus 为 `biweekly_breakout`，继续按失败支线处理：若必须响应，只允许做一次严格 terminal check；否则优先从 v17/v18 对照中设计 `high_return_monthly` 的 2023 恢复候选，目标是 `since_2023_01 >= 30%` 且 2017 MaxDD 继续优于 `-20%`。第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_terminal_or_theme_v19_id>`。

## 本轮执行计划（2026-06-02 04:20 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 v16 把 2023 推近 `30%` 但未达标。本轮开局 rotation 曾给 `elasticity_cost_control`，但该支线已连续 terminal 失败，本 plan 继续将其映射为失败支线，不重启普通 inverse elastic；新增预算转回 `high_return_monthly`，注册 v17。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v17_2023_break30`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `v17_2023_break30` 五窗口 CAGR 为 `23.04% / 29.17% / 30.86% / 64.89% / 73.44%`，最大回撤为 `-20.70% / -16.81% / -15.26% / -10.25% / -7.64%`，换手为 `5.76x / 5.60x / 5.62x / 6.09x / 5.74x`。它首次让该修复池的 `since_2023_01` 突破 `30%`，且 2017 MaxDD 优于 `-25%`，但仍未超过 HK Path 2 既有 `theme_monthly` 2023 winner 与 `theme_monthly_cost_control` robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 window winner/robust/tracked 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；HK comparison 图与 public snapshot 已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 中下一轮 focus 为 `high_return_monthly`。第一条命令建议继续沿 v17 做 2017/2020 回撤和换手压力，而不是回到失败的 inverse elastic：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_high_return_monthly_v18_id>`。

## 本轮执行计划（2026-06-01 22:30 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `v15_2023_guard` 继续把 2023 推近但未达 `30%`。本轮虽然 rotation 仍给 `biweekly_breakout`，本 plan 继续把该 focus 映射为失败支线，不重启普通 breakout；新增预算投向主题月频高收益修复池，注册 `v16_2023_lift`。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v16_2023_lift`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `v16_2023_lift` 五窗口 CAGR 为 `21.86% / 26.17% / 28.94% / 68.88% / 69.76%`，最大回撤为 `-18.51% / -15.37% / -15.62% / -11.64% / -8.74%`，换手为 `5.60x / 5.41x / 5.50x / 6.03x / 5.57x`。相对 v15，2023 继续抬升到接近 `30%`，但仍低于 HK Path 2 既有 `theme_monthly_cost_control` robust 和 2023 window winner，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 window winner/robust/tracked 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。public snapshot 纳入 v16 作为可比项，HK comparison 图刷新；候选池未触发 HK explore cap evict。
- 下一轮 focus 仍可能显示 `biweekly_breakout`，继续按失败支线处理：若必须响应，只做一次 terminal check；否则优先继续主题月频 `v17`，目标是 `since_2023_01 >= 30%` 且 2017 MaxDD 保持优于 `-20%`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_terminal_or_theme_v17_id>`。

## 本轮执行计划（2026-06-01 10:27 CST）

- 开局与收尾 guard 均为 `pass` 且 HK coverage complete；上一轮 `v14_signal_guard` 继续满足 2017 回撤门槛但 2023 未达 `30%`。本轮虽然上一轮 rotation 仍给 `biweekly_breakout`，本 plan 已将其映射为失败支线终止/不重启普通 breakout，因此预算继续投向主题月频高收益修复池，注册 `v15_2023_guard`。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v15_2023_guard`。可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v15_2023_guard`。
- `v15_2023_guard` 五窗口 CAGR 为 `21.00% / 25.94% / 28.17% / 63.87% / 69.69%`，最大回撤为 `-18.91% / -14.78% / -14.78% / -11.22% / -8.76%`，换手为 `5.66x / 5.43x / 5.52x / 6.09x / 5.51x`。相对 v14，2023 小幅提升且长窗回撤更浅，但仍低于 `30%` 验收线，也未超过 `theme_monthly_cost_control` robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 window winner/robust/tracked 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；public snapshot 的 HK leaderboard 纳入了本轮 v15 作为可比项，HK comparison 图刷新。候选池未触发 HK explore cap evict。
- 下一轮 focus 为 `elasticity_cost_control`。该 focus 继续映射为失败支线的严格 terminal check，不重启普通 inverse elastic 扩展；若必须响应，只测一次更严 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v14_terminal`，否则直接继续主题月频 `v16` 2023 收益修复：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_elasticity_terminal_or_theme_v16_id>`。

## 本轮执行计划（2026-06-01 04:18 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `v13_terminal` 确认 inverse elastic 支线终止复核失败。本轮虽然 rotation 仍给 `biweekly_breakout`，plan 已把该 focus 映射为失败支线终止/不重启普通 breakout，因此新增预算转回主题月频高收益修复池，注册 `v14_signal_guard`，目标是维持 2017 MaxDD 小于 `25%` 并把 2023 推近 `30%`。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v14_signal_guard`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `v14_signal_guard` 五窗口 CAGR 为 `20.75% / 25.57% / 27.62% / 61.73% / 65.66%`，最大回撤为 `-23.20% / -17.07% / -13.37% / -10.22% / -9.49%`，换手为 `5.53x / 5.28x / 5.43x / 6.08x / 5.55x`。它继续满足 2017 回撤门槛并保持 2025/2026，但 2023 仍低于 `30%`，不替换 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 window winner/robust/tracked 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；HK comparison 图刷新。候选池未触发 HK explore cap evict。
- 下一轮 focus 仍可能报 `biweekly_breakout`；本 plan 继续将其映射为失败支线，不重启普通 breakout。第一条命令若必须响应该 focus，只做一个更严格 terminal check；若跳过失败支线，则直接回到主题月频 `v15` 的 2023 收益修复：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_breakout_terminal_or_theme_v15_id>`。

## 本轮执行计划（2026-05-31 22:26 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `v13_return_guard` 回到主题月频修复池但 2023 仍未达 `30%`。本轮因 rotation 指向 `elasticity_cost_control`，只做一次更严格 inverse elastic 终止复核 `v13_terminal`，验收仍是 `since_2023_01 >= 15%` 且长窗 MaxDD 低于 `30%`。
- 本轮新增并五窗口确认：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v13_terminal`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `v13_terminal` 五窗口 CAGR 为 `10.72% / 10.08% / 9.36% / 49.86% / 15.12%`，最大回撤为 `-37.42% / -37.42% / -31.62% / -11.82% / -11.82%`，换手为 `4.59x / 4.44x / 5.10x / 5.94x / 6.66x`。它低于 `v12_terminal` 的 2023，且长窗回撤继续穿 `30%`，inverse elastic 支线终止复核失败。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 window winner/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；候选池未触发 HK explore cap evict。结论：`elasticity_cost_control` 不再追加普通参数，后续只保留历史对照。
- 下一轮第一条命令应转回主题月频高收益修复池，目标 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-25%`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_theme_monthly_v14_repair_id>`。

## 本轮执行计划（2026-05-31 16:20 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `inverse_elastic_monthly_cost_guard_v12_terminal` 终止复核失败，本轮按 `high_return_monthly` 回到主题月频高收益修复池，新增 `v13_return_guard`，目标是保持 2017 MaxDD 小于 `25%` 并把 2023 向 `30%` 验收线拉近。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v13_return_guard`。可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v13_return_guard`。
- `v13_return_guard` 五窗口 CAGR 为 `20.61% / 25.48% / 27.60% / 61.74% / 65.55%`，最大回撤为 `-23.36% / -16.93% / -13.22% / -10.22% / -9.49%`，换手为 `5.52x / 5.27x / 5.42x / 6.08x / 5.57x`。它相对 v12 明显修复 2026 并保持 2017 回撤门槛，但 2023 仍低于 `30%`，不替换 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 window winner、robust/tracked 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 轮换为 `biweekly_breakout`。本 plan 继续把该 focus 映射为失败支线终止复核，不重启普通 breakout；第一条命令只允许更严格终止检查，若仍失败则预算回到 `v13` 的 2023 收益修复：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_breakout_terminal_or_v14_id>`。

## 本轮执行计划（2026-05-31 10:26 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 plan 说明 inverse elastic 只允许一次终止复核。本轮按 `elasticity_cost_control` 新增 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v12_terminal`，验收线仍是 `since_2023_01 >= 15%` 且长窗 MaxDD 低于 `30%`。
- 本轮新增并五窗口确认：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v12_terminal`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `inverse_elastic_monthly_cost_guard_v12_terminal` 五窗口 CAGR 为 `11.28% / 11.17% / 9.60% / 50.72% / 21.87%`，最大回撤为 `-36.27% / -36.27% / -32.35% / -11.41% / -10.28%`，换手为 `4.76x / 4.62x / 5.25x / 6.16x / 6.72x`。它低于 v11 的 2023 收益且长窗回撤仍穿 `30%`，inverse elastic 支线终止复核失败，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 window winner、robust/tracked 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 轮换为 `high_return_monthly`。第一条命令应把新增预算转回主题月频高收益修复池，目标 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-25%`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_high_return_monthly_next_id>`。

## 本轮执行计划（2026-05-31 04:21 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮建议把新增预算转回主题月频高收益修复池。本轮新增 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v12_drawdown_guard`，目标是保持 2025/2026 正收益并把 2017 MaxDD 控在 `-25%` 内。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v12_drawdown_guard`。实际 HK 增量命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v12_drawdown_guard`。
- `theme_monthly_reconfirm_high_return_cost_control_v12_drawdown_guard` 五窗口 CAGR 为 `21.05% / 26.52% / 26.26% / 61.05% / 54.36%`，最大回撤为 `-23.91% / -15.30% / -13.01% / -10.86% / -10.43%`，换手为 `5.33x / 5.04x / 5.28x / 5.98x / 5.40x`。v12 修复 2017 回撤门槛并保留短窗正收益，但 2023 仍未达到 `30%`，不替换 HK Path 2 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 轮换为 `elasticity_cost_control`。由于 inverse elastic 多轮终止复核失败，下一轮若必须响应 focus，只测一次更严格 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v12_terminal`；若 2023 仍低于 `15%` 或长窗 MaxDD 超过 `30%`，预算转回 `v12` 的 2023 收益修复：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_elasticity_terminal_or_v13_id>`。

## 本轮执行计划（2026-05-30 22:20 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮要求对 `elasticity_cost_control` 做最后终止复核。本轮新增 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v11_terminal`，要求 `since_2023_01 >= 15%` 且长窗 MaxDD 低于 `30%`。
- 本轮新增并五窗口确认：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v11_terminal`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `inverse_elastic_monthly_cost_guard_v11_terminal` 五窗口 CAGR 为 `13.14% / 13.04% / 11.23% / 56.71% / 26.61%`，最大回撤为 `-35.97% / -35.97% / -32.91% / -10.62% / -8.91%`，换手为 `4.94x / 4.80x / 5.39x / 6.14x / 6.77x`。它未达到 2023 和长窗回撤验收线，inverse elastic 支线继续不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 轮换为 `high_return_monthly`。第一条命令建议把新增预算转回主题月频高收益修复池，目标 `since_2023_01 >= 30%` 且 2017 MaxDD 不劣于 `-25%`，例如 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v12_drawdown_guard`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_high_return_monthly_next_id>`。

## 本轮执行计划（2026-05-30 16:22 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 inverse elastic v10 终止复核失败。本轮按 `high_return_monthly` 回到主题月频高收益修复池，新增 v11，目标是让 `since_2023_01` 稳定到 `27%+` 且 worst MaxDD 不劣于 `-25%`。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v11`。实际 HK 合并命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_equal_buffered_soft_cost_guard_exit32_v5,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v11,hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover3_exit42`。
- `theme_monthly_reconfirm_high_return_cost_control_v11` 五窗口 CAGR 为 `20.84% / 26.53% / 28.84% / 63.79% / 62.21%`，最大回撤为 `-25.10% / -18.04% / -12.26% / -10.07% / -9.94%`，换手为 `5.60x / 5.33x / 5.44x / 6.05x / 5.52x`。v11 达到 2023 验收线并保持 2025/2026 正收益，但 2017 MaxDD 略穿 `-25%` 且 2017/2020 仍低于 `theme_monthly_cost_control` robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`；HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 轮换为 `elasticity_cost_control`。由于 inverse elastic v10 已失败，第一条命令只建议做一次更严格的终止复核，例如 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v11_terminal`，要求 `since_2023_01 >= 15%` 且 long-window MaxDD 低于 `30%`；若仍失败，新增预算转回 v11 的回撤修复版：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_elasticity_terminal_or_drawdown_guard_id>`。

## 本轮执行计划（2026-05-30 10:17 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 plan 已提示 inverse elastic v9 终止复核失败，但 final rotation 仍给出 `elasticity_cost_control`。本轮只做一次更低集中度的 inverse elastic v10 复核，不扩普通 breakout。
- 本轮新增并五窗口确认：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v10`。实际 HK 合并命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_cost_guard_exit32_v4,hkconnect_path2_inverse_elastic_monthly_cost_guard_v10,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover3_exit44`。
- `inverse_elastic_monthly_cost_guard_v10` 五窗口 CAGR 为 `13.92% / 13.00% / 10.23% / 53.90% / 31.53%`，最大回撤为 `-37.62% / -37.62% / -33.92% / -10.53% / -8.20%`，换手为 `5.12x / 4.99x / 5.55x / 6.18x / 6.44x`。v10 保留短窗正收益，但 2023 与长窗回撤继续低于验收线，elasticity_cost_control 支线不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。候选池未触发 HK explore cap evict；HK comparison 图已刷新。
- 最终 guard 为 `pass`，下一轮 focus 轮换为 `high_return_monthly`。inverse elastic v10 终止复核失败后，第一条命令建议注册并确认 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v11`，目标是 `since_2023_01 >= 27%` 且 worst MaxDD 不劣于 `-25%`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_theme_monthly_v11_id>`。

## 本轮执行计划（2026-05-30 04:31 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `inverse_elastic_monthly_cost_guard_v9` 终止复核失败，本轮按 plan 转回主题月频修复池，新增 `theme_monthly_reconfirm_high_return_cost_control_v10`，目标是继续抬高 `since_2023_01` 且保留 2025/2026 正收益。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v10`。可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v10`。
- `theme_monthly_reconfirm_high_return_cost_control_v10` 五窗口 CAGR 为 `21.17% / 26.28% / 26.69% / 64.35% / 51.76%`，最大回撤为 `-22.37% / -16.68% / -13.95% / -10.87% / -10.83%`，换手为 `5.42x / 5.16x / 5.32x / 6.03x / 5.34x`。v10 相对 v9 略改善 2017/2020/2023，但仍低于 `theme_monthly_cost_control` robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。候选池未触发 HK explore cap evict；HK comparison 图已刷新。
- 最终 guard 为 `pass`，下一轮 focus 为 `biweekly_breakout`。本 plan 继续把该 focus 映射为“失败支线只允许终止复核，不重启普通 breakout”；若必须响应 focus，第一条命令只测 `hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit26_risk15`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_breakout_terminal_check_id>`；若仍失败，预算转回 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v11`。

## 本轮执行计划（2026-05-29 22:21 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 plan 要求对 `elasticity_cost_control` 做终止复核。本轮新增 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v9`，要求至少把 `since_2023_01` 拉回 `15%` 附近且长窗回撤低于 `30%`。
- 本轮新增并五窗口确认：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v9`。可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_inverse_elastic_monthly_cost_guard_v9`。
- `inverse_elastic_monthly_cost_guard_v9` 五窗口 CAGR 为 `15.62% / 15.50% / 13.06% / 61.92% / 28.32%`，最大回撤为 `-36.24% / -36.24% / -36.30% / -9.74% / -7.33%`，换手为 `5.34x / 5.13x / 5.69x / 6.40x / 6.76x`。v9 保留 2025/2026 正弹性，但 2023 未达标且长窗回撤仍超过 `30%`，弹性成本线继续不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。候选池未触发 HK explore cap evict；HK comparison 图已刷新。
- 最终 guard 为 `pass`，下一轮 focus 仍为 `elasticity_cost_control`。由于 v9 终止复核失败，第一条命令建议转回主题月频修复池，而不是继续 inverse elastic：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v10`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_theme_monthly_v10_id>`。

## 本轮执行计划（2026-05-29 16:33 CST）

- 开局 HK coverage 为 complete；上一轮 `breakout_cost_guard_biweekly_defensive_cashguard_exit28_risk20` 继续确认双周 breakout 失败支线应终止。本轮按 plan 把预算转回 `high_return_monthly`，新增主题月频高收益修复 v9，目标是让 `since_2023_01` 回到 `25%+`，同时保留 2025/2026 正收益。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v9`。可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v9`。
- `theme_monthly_reconfirm_high_return_cost_control_v9` 五窗口 CAGR 为 `21.04% / 26.07% / 26.55% / 64.35% / 51.76%`，最大回撤为 `-22.50% / -16.17% / -13.97% / -10.87% / -10.83%`，换手为 `5.39x / 5.12x / 5.29x / 6.03x / 5.34x`。v9 相对 v8 把 2023 提到 `25%+`，但 2017/2020 仍低于 `theme_monthly_cost_control` robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。候选池未触发 HK explore cap evict；HK comparison 图已刷新。
- 最终 guard 为 `pass`，下一轮 focus 为 `biweekly_breakout`。本 plan 继续把该 focus 映射为“普通 breakout 不再扩展，只允许终止复核或跳过”；若必须响应，第一条命令只测 `hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit26_risk15`，否则优先把预算用于 `theme_monthly_reconfirm_high_return_cost_control_v10`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_breakout_terminal_or_theme_v10_id>`。

## 本轮执行计划（2026-05-29 10:22 CST）

- 开局 guard 为 `pass`；上一轮 `theme_monthly_reconfirm_high_return_cost_control_v8` 仍低于 2023 验收线，本轮按 `biweekly_breakout` 的失败支线终止复核，只测更低 `exit28/risk20` 的强防守双周 breakout，不重启普通 breakout 邻域。HK 缓存到 2026-05-27，`--end-date 2026-05-28` 准备保护失败后改用 `--end-date 2026-05-27`。
- 本轮新增并五窗口确认：`hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit28_risk20`。可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit28_risk20`。
- `exit28_risk20` 五窗口 CAGR 为 `0.34% / -3.51% / -1.35% / 30.40% / -23.16%`，最大回撤为 `-60.30% / -60.30% / -37.07% / -15.20% / -10.21%`，换手为 `13.35x / 13.17x / 15.11x / 20.11x / 19.81x`。结果确认双周 breakout 支线即使强现金防守仍无法修复长窗深回撤和 2026 负收益，应终止该支线扩展。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 轮换为 `elasticity_cost_control`。第一条命令建议回到月频弹性成本线，只测一个更严格的终止复核，例如 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v9`，要求 `since_2023_01 >= 15%` 且 long-window MaxDD 低于 `30%`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_elasticity_cost_control_next_id>`；若仍失败，预算转回主题月频修复池。

## 本轮执行计划（2026-05-29 04:17 CST）

- 开局 guard 为 `pass`；上一轮 `inverse_elastic_monthly_cost_guard_v8` 2023 与长窗回撤继续失败，本轮按 `high_return_monthly` 回到主题月频高收益修复池，新增 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v8`，目标是保留 2025/2026 强收益同时让 2023 接近验收线。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v8`。本路径可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v8`。
- `theme_monthly_reconfirm_high_return_cost_control_v8` 五窗口 CAGR 为 `18.95% / 23.32% / 21.97% / 56.67% / 49.38%`，最大回撤为 `-25.12% / -16.72% / -13.23% / -10.91% / -10.66%`，换手为 `5.29x / 5.06x / 5.29x / 5.67x / 5.08x`。v8 保持 2025/2026 正收益和可控回撤，但 2023 仍低于 `25%` 验收线，2017/2020 也不及 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，HK candidates `163/163 complete`，下一轮 focus 轮换为 `biweekly_breakout`。该 focus 继续映射为“失败支线只允许终止复核”，不重启普通 breakout；若必须响应，第一条命令只测更低风险/更低退出的 `hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit28_risk20`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_breakout_terminal_check_id>`；若继续失败，新增预算转回主题月频修复池 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v9`。

## 本轮执行计划（2026-05-28 22:19 CST）

- 开局 guard 为 `pass`；上一轮 `theme_monthly_reconfirm_high_return_cost_control_v7` 保持短窗强但 2023 未达验收线，本轮按 `elasticity_cost_control` 注册 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v8`，继续设置 2023 稳定性和长窗回撤为主要验收。
- 本轮新增并五窗口确认：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v8`。本路径可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_inverse_elastic_monthly_cost_guard_v8`。
- `inverse_elastic_monthly_cost_guard_v8` 五窗口 CAGR 为 `13.32% / 13.69% / 8.61% / 63.09% / 35.60%`，最大回撤为 `-35.86% / -35.86% / -32.24% / -11.15% / -7.67%`，换手为 `5.10x / 5.00x / 5.60x / 6.08x / 6.64x`。v8 保留 2025/2026 正弹性，但 2023 更弱且长窗回撤超过 `30%`，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，HK candidates `160/160 complete`，下一轮 focus 仍为 `elasticity_cost_control`。第一条命令建议只做一个更严格的弹性成本终止复核，例如 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v9`，要求 `since_2023_01` 至少回到 `15%` 且 long-window MaxDD 低于 `30%`；五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_elasticity_cost_control_next_id>`。若仍失败，后续新增预算转回主题月频修复池。

## 本轮执行计划（2026-05-28 16:18 CST）

- 开局 guard 为 `pass`；上一轮强约束双周 breakout 最后复核失败，本轮按 `high_return_monthly` 回到主题月频高收益修复池，新增 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v7`。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v7`。本路径可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v7`。
- `theme_monthly_reconfirm_high_return_cost_control_v7` 五窗口 CAGR 为 `19.28% / 24.90% / 23.93% / 65.61% / 58.64%`，最大回撤为 `-26.73% / -17.49% / -12.75% / -10.05% / -9.91%`，换手为 `5.57x / 5.34x / 5.51x / 5.87x / 5.25x`。v7 保持 2025/2026 强正收益和可控回撤，但 2023 仍低于 `25%` 验收线，且 2017/2020 不及 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，HK candidates `157/157 complete`，下一轮 focus 仍为 `biweekly_breakout`。该 focus 继续映射为“失败支线只允许终止复核”，不重启普通 breakout；若必须响应，第一条命令只测更低风险/出场的 `hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit28_risk20`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_breakout_terminal_check_id>`；若继续失败，新增预算转回主题月频修复池。

## 本轮执行计划（2026-05-28 10:34 CST）

- 开局 guard 为 `pass`；上一轮 `exit32/risk30` 的强约束双周 breakout 仍失败，本轮按 plan 中“最后复核池”完成更低 `exit30/risk25`，不重启普通双周 breakout 邻域。
- 本轮新增并五窗口确认：`hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit30_risk25`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `breakout_cost_guard_biweekly_defensive_cashguard_exit30_risk25` 五窗口 CAGR 为 `0.70% / -3.26% / -1.34% / 30.39% / -23.16%`，最大回撤为 `-59.85% / -59.85% / -37.36% / -15.20% / -10.21%`，换手为 `13.53x / 13.37x / 15.29x / 20.11x / 19.81x`。结果确认双周 breakout 即使强防守也无法修复长窗深回撤和 2026 负收益，本支线仅保留为失败对照。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 为 `high_return_monthly`。第一条命令建议停止扩普通 breakout，回到主题月频高收益修复池，并设置 `2023>=25% / worstDD>-25%` 验收线，例如 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v7`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_high_return_monthly_next_id>`；若 2023 仍低于门槛，再回到 elastic 月频成本线而不是双周 breakout。

## 本轮执行计划（2026-05-28 04:19 CST）

- 开局 guard 为 `pass`；当前 guard focus 为 `biweekly_breakout`，本轮按 plan 中“失败支线强约束最后复核池”继续确认更低 `exit32/risk30`，不重启普通双周 breakout 参数邻域。
- 本轮新增并五窗口确认：`hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit32_risk30`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `breakout_cost_guard_biweekly_defensive_cashguard_exit32_risk30` 五窗口 CAGR 为 `1.03% / -2.85% / -1.38% / 31.02% / -23.16%`，最大回撤为 `-59.07% / -59.07% / -37.83% / -14.71% / -10.21%`，换手为 `13.71x / 13.55x / 15.41x / 20.02x / 19.81x`。结果确认更强防守仍无法修复长窗深回撤和 2026 负收益，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。候选池未触发 HK explore cap evict。
- 最终 guard 仍给 `biweekly_breakout` focus；本 plan 将该 focus 映射为“只允许强约束失败复核，不做普通 breakout 扩展”。下一轮第一条命令若必须响应 focus，仅测最后一个更低谨慎仓对照 `hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit30_risk25`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_breakout_last_check_id>`；若仍失败，应把后续新增预算转回 `high_return_monthly`。

## 本轮执行计划（2026-05-27 17:17 CST）

- 开局 guard 为 `pass`；上一轮 `theme_monthly_reconfirm_high_return_cost_control_v6` 保持 2025/2026 强正收益但未改善 robust，本轮按 `elasticity_cost_control` 测试 inverse elastic 月频成本 v7，并设置 2023 不低于 `25%` 的验收线。
- 本轮新增并五窗口确认：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v7`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `inverse_elastic_monthly_cost_guard_v7` 五窗口 CAGR 为 `16.89% / 18.24% / 11.05% / 71.73% / 45.36%`，最大回撤为 `-35.21% / -35.21% / -34.90% / -9.95% / -6.43%`，换手为 `5.25x / 5.17x / 5.70x / 6.05x / 6.73x`。v7 继续保留短窗弹性，但 2023 收益显著低于验收线且长窗回撤超过 `30%`，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化，robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 转为 `high_return_monthly`。第一条命令建议回到主题月频高收益修复池，而不是继续扩 elastic，测试 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v7` 或同等 `2023>=25% / worstDD>-25%` 版本，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_high_return_monthly_next_id>`。

## 本轮执行计划（2026-05-27 11:22 CST）

- 开局 guard 为 `pass`；上一轮 `inverse_elastic_monthly_cost_guard_v6` 保留短窗弹性但 2023 和长窗回撤弱，本轮按 `high_return_monthly` 回到主题月频修复池，新增 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v6`，不并入 A股 winner 结论。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v6`。实际 HK 合并命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_lowvol_soft_cost_guard_exit30,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v6,hkconnect_path3_theme_fast_weekly_cost_guard_turnover2_exit64`。
- `theme_monthly_reconfirm_high_return_cost_control_v6` 五窗口 CAGR 为 `19.63% / 25.60% / 24.23% / 62.17% / 68.70%`，最大回撤 `-25.59% / -16.44% / -13.77% / -8.70% / -8.32%`，换手 `5.69x / 5.43x / 5.57x / 6.00x / 5.53x`。v6 保持 2025/2026 强正收益和浅回撤，但 2017/2020/2023 仍低于 `theme_monthly_cost_control` robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：robust 仍为 `hkconnect_path2_theme_monthly_cost_control`，四窗口 meanCAGR `37.46%`、minCAGR `22.42%`、worstMaxDD `-25.34%`、meanTurn `5.86x`；候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 转为 `elasticity_cost_control`。第一条命令建议只测一个带 2023 验收线的弹性成本版，例如 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v7`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_elasticity_cost_control_next_id>`；若 2023 仍低于 `25%` 或长窗回撤超过 `30%`，继续回到主题月频修复池。

## 本轮执行计划（2026-05-27 05:20 CST）

- 开局 guard 为 `pass`；上一轮 `theme_monthly_reconfirm_high_return_cost_control_v5` 强化 2025/2026 但未改善 robust，本轮按 `elasticity_cost_control` 新增 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v6`，继续作为 HK 独立研究线，不并入 A股 winner 结论。实际 HK 合并命令见 HK Path 1 本轮记录。
- 本轮新增并五窗口确认：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v6`。五窗口 CAGR 为 `17.23% / 18.42% / 13.56% / 74.66% / 49.79%`，最大回撤 `-34.06% / -34.06% / -35.09% / -7.96% / -5.35%`，换手 `5.86x / 5.71x / 6.30x / 6.43x / 7.12x`。v6 保留 2025/2026 弹性，但 2023 收益和长窗回撤仍明显弱于 `theme_monthly_cost_control` robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：robust 仍为 `hkconnect_path2_theme_monthly_cost_control`，四窗口 meanCAGR `37.46%`、minCAGR `22.42%`、worstMaxDD `-25.34%`、meanTurn `5.86x`；候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `high_return_monthly`。下一轮第一条命令建议回到主题月频高收益修复池，并设置 2023 不塌的验收线，例如 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v6`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_high_return_monthly_next_id>`；若 2023 仍低于 `25%`，继续回到 robust 邻域而不是扩双周 breakout。

## 本轮执行计划（2026-05-26 23:15 CST）

- 开局 guard 为 `pass`；上一轮要求回到 `high_return_monthly` 修复池，本轮新增 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v5`，不并入 A股 winner 结论。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v5`。五窗口 CAGR 为 `19.90% / 26.34% / 26.30% / 66.54% / 78.22%`，最大回撤 `-26.68% / -18.77% / -13.60% / -10.01% / -7.35%`，换手 `5.90x / 5.68x / 5.69x / 6.13x / 5.82x`。v5 相对 v4 继续强化 2026 与 2025，但 2017/2020 仍低于 `theme_monthly_cost_control` robust，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `hkconnect_path2_theme_monthly_cost_control`，2023 为 `hkconnect_path2_theme_monthly`，2025 为 `hkconnect_path2_breakout_concentrated_monthly`，robust 仍为 `theme_monthly_cost_control`；候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `elasticity_cost_control`。下一轮第一条命令建议从月频弹性成本线验证能否保留 v5 的 2026 强度但提高 2023 稳定性，例如 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v6`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_elasticity_cost_control_next_id>`；若 2023 仍低于 `25%` 或长窗回撤超过 `30%`，继续回到主题月频高收益修复池。

## 本轮执行计划（2026-05-26 05:09 CST）

- 开局 guard 为 `pass`；上一轮 plan 将 `biweekly_breakout` 限定为失败支线的强约束最后复核，本轮只测更低退出和更强谨慎仓的 `exit34/risk35`，不重启普通双周 breakout 阈值邻域。命令类型为 HK 五窗口 `--only-strategy-ids` 增量确认，实际合并命令见 HK Path 1 本轮记录。
- 本轮新增并五窗口确认：`hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit34_risk35`。五窗口 CAGR 为 `1.28% / -2.60% / -1.38% / 31.02% / -23.16%`，最大回撤 `-58.39% / -58.39% / -37.85% / -14.71% / -10.21%`，换手 `13.90x / 13.75x / 15.57x / 20.02x / 19.81x`。
- 该结果确认双周 breakout 即使强现金/防守约束仍无法修复长窗深回撤和 2026 负收益；只保留为失败对照，不再扩普通 breakout 邻域。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `hkconnect_path2_theme_monthly_cost_control`，2023 为 `hkconnect_path2_theme_monthly`，2025 为 `hkconnect_path2_breakout_concentrated_monthly`，robust 仍为 `theme_monthly_cost_control`；候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `high_return_monthly`。下一轮第一条命令建议回到主题月频高收益修复池，并设置 2023 不塌的验收线，例如 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v5` 或同等低回撤版本，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_high_return_monthly_next_id>`。

## 本轮执行计划（2026-05-25 17:20 CST）

- 开局 guard 为 `pass`；上一轮强约束双周 breakout 继续失败，本轮没有重启普通 breakout 阈值邻域，而是按 `high_return_monthly` 回到主题月频修复池，新增 `hkconnect_path2_theme_monthly_high_return_cost_control_v4`。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_high_return_cost_control_v4`。实际命令见 HK Path 1 本轮合并批次，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_monthly_high_return_cost_control_v4` 五窗口 CAGR 为 `19.45% / 25.33% / 24.13% / 62.17% / 68.70%`，最大回撤 `-25.64% / -16.21% / -13.77% / -8.70% / -8.32%`，换手 `5.68x / 5.42x / 5.57x / 6.00x / 5.53x`。它较 v3 改善 2020/2025/2026，且 2026 转为强正收益，但 2017/2020/2023 仍低于 `theme_monthly_cost_control` robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `hkconnect_path2_theme_monthly_cost_control`，2023 为 `hkconnect_path2_theme_monthly`，2025 为 `hkconnect_path2_breakout_concentrated_monthly`，robust 仍为 `theme_monthly_cost_control`；候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `biweekly_breakout`。该 focus 继续映射为失败支线的强约束最后复核池，不做普通阈值邻域；第一条命令若必须响应 focus，建议只测 `hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit34_risk35`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_breakout_last_check_id>`；若仍失败，继续回到主题月频高收益修复池。

## 本轮执行计划（2026-05-25 11:21 CST）

- 开局 guard 为 `pass`；上一轮 plan 已把 `biweekly_breakout` 限定为失败支线最后复核，本轮只新增更强防守/更低谨慎仓的 `hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit36_risk35`，不重启普通 breakout 阈值邻域。
- 本轮新增并五窗口确认：`hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit36_risk35`。实际命令见 HK Path 1 本轮合并批次，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `breakout_cost_guard_biweekly_defensive_cashguard_exit36_risk35` 五窗口 CAGR 为 `0.98% / -2.88% / -1.47% / 31.00% / -23.16%`，最大回撤 `-58.50% / -58.50% / -38.04% / -14.71% / -10.21%`，换手 `13.87x / 13.70x / 15.52x / 20.02x / 19.81x`。更强防守仍不能修复长窗深回撤和 2026 负收益，双周 breakout 支线继续暂停普通探索。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `hkconnect_path2_theme_monthly_cost_control`，2023 为 `hkconnect_path2_theme_monthly`，2025 为 `hkconnect_path2_breakout_concentrated_monthly`，robust 仍为 `theme_monthly_cost_control`；候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `elasticity_cost_control`。下一轮第一条命令建议回到月频弹性成本控制，但设置 2023 收益门槛，例如 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v6` 或回到 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v4`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_elasticity_cost_control_next_id>`。

## 本轮执行计划（2026-05-25 05:15 CST）

- 开局 guard 为 `pass`，上一轮强约束双周 breakout 继续失败；本轮按 `elasticity_cost_control` 回到月频弹性成本控制，新增 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v5`，不重启普通双周 breakout 邻域。
- 本轮新增并五窗口确认：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v5`。实际命令见 HK Path 1 本轮合并批次，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `inverse_elastic_monthly_cost_guard_v5` 五窗口 CAGR 为 `18.75% / 21.36% / 17.38% / 84.64% / 69.49%`，最大回撤 `-34.66% / -34.66% / -36.33% / -8.47% / -5.57%`，换手 `6.24x / 6.05x / 6.55x / 6.69x / 7.32x`。它保留 2025/2026 高弹性，但 2023 CAGR 与长窗回撤仍明显弱于 `theme_monthly_cost_control` robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `hkconnect_path2_theme_monthly_cost_control`，2023 为 `hkconnect_path2_theme_monthly`，2025 为 `hkconnect_path2_breakout_concentrated_monthly`，robust 仍为 `theme_monthly_cost_control`；候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `biweekly_breakout`。该 focus 已映射为失败支线的强约束复核池，不做普通阈值邻域；下一轮第一条命令若必须响应 focus，只测一个更强防守/更低换手的最后复核，例如 `hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit36_risk35`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_breakout_last_check_id>`；若仍失败，继续回到主题月频高收益修复池 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v4`。

## 本轮执行计划（2026-05-25 00:29 CST）

- 开局 guard 为 `pass`，上一轮 focus 为 `biweekly_breakout` 且 plan 已限制为强约束最后复核；本轮只补一条更低退出、更低谨慎仓的双周 breakout 复核，不重启普通阈值邻域。
- 本轮新增并五窗口确认：`hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit38_risk40`。实际命令见 HK Path 1 本轮合并批次，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `breakout_cost_guard_biweekly_defensive_cashguard_exit38_risk40` 五窗口 CAGR 为 `1.09% / -2.79% / -1.75% / 31.00% / -23.16%`，最大回撤 `-58.23% / -58.23% / -38.62% / -14.71% / -10.21%`，换手 `14.06x / 13.90x / 15.68x / 20.02x / 19.81x`。更强防守仍无法修复长窗深回撤和 2026 负收益，双周 breakout 支线继续暂停普通探索。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `hkconnect_path2_theme_monthly_cost_control`，2023 为 `hkconnect_path2_theme_monthly`，2025 为 `hkconnect_path2_breakout_concentrated_monthly`，robust 仍为 `theme_monthly_cost_control`；候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 为 `elasticity_cost_control`。下一轮第一条命令建议回到月频弹性成本控制并设置 2023 不低于 `25%` 的验收线，例如 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v5`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_elasticity_cost_control_next_id>`；若仍低于门槛，继续回到主题月频修复池。

## 本轮执行计划（2026-05-24 17:14 CST）

- 开局 guard 为 `pass`，上一轮 focus 为 `high_return_monthly`；本轮按计划新增 `hkconnect_path2_theme_monthly_high_return_cost_control_v3`，继续在主题月频高收益修复池内确认，不重启普通双周 breakout 邻域。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_high_return_cost_control_v3`。实际命令见 HK Path 1 本轮合并批次，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_monthly_high_return_cost_control_v3` 五窗口 CAGR 为 `18.60% / 23.19% / 21.67% / 54.29% / 41.19%`，最大回撤 `-25.18% / -16.03% / -12.78% / -11.00% / -10.96%`，换手 `5.29x / 5.05x / 5.28x / 5.70x / 5.06x`。它保持 2025/2026 正弹性和较浅回撤，但 2017/2020/2023 收益仍低于 `theme_monthly_cost_control` robust，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `hkconnect_path2_theme_monthly_cost_control`，2023 为 `hkconnect_path2_theme_monthly`，2025 为 `hkconnect_path2_breakout_concentrated_monthly`，robust 仍为 `theme_monthly_cost_control`；候选池未触发 HK explore cap evict。
- 下一轮 focus 转为 `biweekly_breakout`，但该支线近期多次暴露长窗深回撤，仍只允许强约束最后复核。下一轮第一条命令若必须响应 focus，建议只测 `hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit38_risk40` 或同等更强防守版本，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_breakout_last_check_id>`；若仍失败，继续回到主题月频修复池。

## 本轮执行计划（2026-05-24 11:14 CST）

- 开局 guard 为 `pass`，上一轮 focus 为 `elasticity_cost_control`；本轮按计划补 `inverse_elastic_monthly_cost_guard_v4`，不重启普通双周 breakout 阈值邻域。
- 本轮新增并五窗口确认：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v4`。实际命令见 HK Path 1 本轮合并批次，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `inverse_elastic_monthly_cost_guard_v4` 五窗口 CAGR 为 `16.71% / 17.65% / 10.70% / 71.97% / 45.30%`，最大回撤 `-36.33% / -36.33% / -34.18% / -9.95% / -6.44%`，换手 `5.10x / 5.01x / 5.58x / 6.04x / 6.74x`。它与上一轮等权 v4 同形，保留 2025/2026 弹性，但 2023 和长窗回撤不达 robust 标准。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `hkconnect_path2_theme_monthly_cost_control`，2023 为 `hkconnect_path2_theme_monthly`，2025 为 `hkconnect_path2_breakout_concentrated_monthly`，robust 仍为 `theme_monthly_cost_control`；候选池未触发 HK explore cap evict。
- 收尾再次运行 guard 后下一轮 focus 转为 `high_return_monthly`。下一轮第一条命令不要再复制 elastic v4，同一支线转回主题月频高收益修复池，例如 `hkconnect_path2_theme_monthly_high_return_cost_control_v3` 或同等 `2023>=25% / worstDD>-25%` 目标版本，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_high_return_monthly_next_id>`。

## 本轮执行计划（2026-05-24 05:13 CST）

- 开局 guard 为 `pass`，上一轮 `equal_elastic_monthly_cost_guard_v4` 仍是 2025/2026 强、2023 和长窗回撤弱；本轮按上一轮 `high_return_monthly` 新增 `theme_monthly_high_return_cost_control_v2`，不重启普通双周 breakout 阈值邻域。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_high_return_cost_control_v2`。实际 HK 合并命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_exit34_cashguard_light,hkconnect_path2_theme_monthly_high_return_cost_control_v2,hkconnect_path3_theme_fast_weekly_defensive_turnover8_exit52`。
- `theme_monthly_high_return_cost_control_v2` 五窗口 CAGR 为 `18.56% / 23.52% / 22.49% / 59.92% / 57.95%`，最大回撤 `-27.59% / -16.42% / -13.08% / -10.12% / -9.96%`，换手 `5.48x / 5.25x / 5.43x / 5.97x / 5.23x`。它保持 2025/2026 正弹性，但 2017/2020/2023 仍低于 `theme_monthly_cost_control` robust，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `hkconnect_path2_theme_monthly_cost_control`，2023 为 `hkconnect_path2_theme_monthly`，2025 为 `hkconnect_path2_breakout_concentrated_monthly`，robust 仍为 `theme_monthly_cost_control`；候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `elasticity_cost_control`。双周 breakout 继续作为失败/暂停对照，不做普通邻域；下一轮第一条命令建议只补一个弹性月频成本版的低回撤复核，例如 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v4` 或同等 `2023>=25%` 目标版本，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_elasticity_cost_control_next_id>`；若 2023 仍低于 25% 或长窗回撤超过 30%，继续回到主题月频修复池。

## 本轮执行计划（2026-05-23 23:19 CST）

- 开局 guard 为 `pass`，上一轮 `theme_monthly_high_return_lowturn_reconfirm` 保持 2026 正收益但 2017/2020/2023 不足；本轮按 `elasticity_cost_control` 补等权弹性月频成本版 v4，观察能否改善 v3 的 2023 弱和长窗回撤。
- 本轮新增并五窗口确认：`hkconnect_path2_equal_elastic_monthly_cost_guard_v4`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `equal_elastic_monthly_cost_guard_v4` 五窗口 CAGR 为 `16.71% / 17.65% / 10.70% / 71.97% / 45.30%`，最大回撤 `-36.33% / -36.33% / -34.18% / -9.95% / -6.44%`，换手 `5.10x / 5.01x / 5.58x / 6.04x / 6.74x`。v4 保留 2025/2026 弹性，但 2023 和长窗回撤更弱，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `hkconnect_path2_theme_monthly_cost_control`，2023 为 `hkconnect_path2_theme_monthly`，2025 为 `hkconnect_path2_breakout_concentrated_monthly`，robust 仍为 `theme_monthly_cost_control`。候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `high_return_monthly`。下一轮第一条命令建议回到主题月频高收益修复池，而不是继续 elastic v4 邻域，例如 `hkconnect_path2_theme_monthly_high_return_cost_control_v2` 或同等 `2023>=25%` 的成本版，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_high_return_monthly_next_id>`。

## 本轮执行计划（2026-05-23 17:14 CST）

- 开局 guard 为 `pass`，上一轮强约束双周 breakout 最后复核仍失败；本轮按 `high_return_monthly` 回到主题月频高收益修复池，新增 `high_return_lowturn_reconfirm`，重点看 2026 正收益能否不牺牲 2017/2020/2023 太多。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_high_return_lowturn_reconfirm`。实际 HK 合并命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_exit34,hkconnect_path2_theme_monthly_high_return_lowturn_reconfirm,hkconnect_path3_theme_fast_weekly_defensive_turnover10_exit50`。
- `theme_monthly_high_return_lowturn_reconfirm` 五窗口 CAGR 为 `18.75% / 23.47% / 21.80% / 54.29% / 41.19%`，最大回撤 `-25.03% / -16.46% / -12.78% / -11.00% / -10.96%`，换手 `5.30x / 5.06x / 5.29x / 5.70x / 5.06x`。它保持 2026 正收益和可控回撤，但 2017/2020/2023 仍低于 `theme_monthly_cost_control` robust，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 为 `theme_monthly`，2025 为 `breakout_concentrated_monthly`；robust 仍为 `theme_monthly_cost_control`。候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 轮到 `elasticity_cost_control`；双周 breakout 仍保留为失败/暂停对照，不做普通阈值邻域。下一轮第一条命令建议只测一个低回撤弹性月频成本版，例如 `hkconnect_path2_equal_elastic_monthly_cost_guard_v4` 或 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v4`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_elasticity_cost_control_next_id>`；若 2023 仍低于 25% 或长窗回撤超过 30%，继续回到主题月频修复池。

## 本轮执行计划（2026-05-23 11:18 CST）

- 开局 guard 为 `pass`，上一轮 plan 已把 `biweekly_breakout` 映射为“只允许强约束复核”的失败支线；本轮按该约束只补一条更强防守/低卖出阈值的双周 breakout 复核，不重启普通阈值邻域。
- 本轮新增并五窗口确认：`hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit40_risk45`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `breakout_cost_guard_biweekly_defensive_cashguard_exit40_risk45` 五窗口 CAGR 为 `1.28% / -2.65% / -1.94% / 31.21% / -23.16%`，最大回撤 `-57.79% / -57.79% / -38.95% / -14.62% / -10.21%`，换手 `14.26x / 14.11x / 15.87x / 20.07x / 19.81x`。更强防守仍无法修复长窗深回撤和 2026 负收益，双周 breakout 支线继续作为失败/暂停对照。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 为 `theme_monthly`，2025 为 `breakout_concentrated_monthly`；robust 仍为 `theme_monthly_cost_control`，候选池未触发 HK explore cap evict。
- 收尾 guard 下一轮 focus 为 `high_return_monthly`。下一轮第一条命令建议不要再补普通双周 breakout，回到主题/月频高收益但以 2023 不塌为前提，例如 `hkconnect_path2_theme_monthly_high_return_lowturn_reconfirm` 或 `hkconnect_path2_theme_monthly_high_return_cost_control_v2`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_high_return_monthly_next_id>`。

## 本轮执行计划（2026-05-23 05:15 CST）

- 开局 guard 为 `pass`，上一轮 focus 已回到 `high_return_monthly`；本轮按计划测试主题月频的高收益再确认成本约束，不再继续普通双周 breakout 阈值邻域。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_monthly_reconfirm_high_return_cost_control` 五窗口 CAGR 为 `19.46% / 24.96% / 24.32% / 62.44% / 68.14%`，最大回撤 `-26.34% / -17.71% / -13.58% / -9.86% / -8.35%`，换手 `5.68x / 5.40x / 5.56x / 6.13x / 5.52x`。它保持 2025/2026 高弹性且回撤可控，但 2017/2020/2023 收益仍低于 `theme_monthly_cost_control` robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 为 `theme_monthly`，2025 为 `breakout_concentrated_monthly`；robust 仍为 `theme_monthly_cost_control`，`meanCAGR=37.46% / minCAGR=22.42% / worstMaxDD=-25.34% / meanTurn=5.86x`。
- 候选池未触发 HK explore cap evict。最终 guard 又给出 `biweekly_breakout`，但该 focus 已连续出现 `-50%` 级长窗回撤，因此本轮在 plan 中把它映射为“只允许强约束复核”的候选池，而不是普通阈值邻域。下一轮第一条命令若必须响应该 focus，建议只测一个更强防守/低换手的最后复核，如 `hkconnect_path2_breakout_cost_guard_biweekly_defensive_cashguard_exit40_risk45`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_breakout_last_check_id>`；若仍深回撤，则继续回到 `theme_monthly_cost_control` 修复池。

## 本轮执行计划（2026-05-22 23:15 CST）

- 开局 guard 为 `pass`，上一轮计划把连续深回撤的 `biweekly_breakout` 映射为“最后一次强约束复核池”；本轮只执行 `cashguard_exit35_risk50` 单条复核，不重启普通双周阈值邻域。
- 本轮新增并五窗口确认：`hkconnect_path2_breakout_cost_guard_biweekly_cashguard_exit35_risk50`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `breakout_cost_guard_biweekly_cashguard_exit35_risk50` 五窗口 CAGR 为 `3.23% / -0.61% / -0.43% / 36.68% / -16.67%`，最大回撤 `-56.75% / -56.75% / -40.48% / -16.72% / -9.39%`，换手 `14.80x / 14.59x / 16.25x / 20.28x / 20.28x`。现金防守没有修复长窗深回撤，也没有修复 2026 负收益，双周 breakout 支线继续作为失败/暂停对照。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 为 `theme_monthly`，2025 为 `breakout_concentrated_monthly`；robust 仍为 `theme_monthly_cost_control`，`meanCAGR=37.46% / minCAGR=22.42% / worstMaxDD=-25.34% / meanTurn=5.86x`。
- 候选池未触发 HK explore cap evict。收尾 guard 给出下一轮 focus `high_return_monthly`；下一轮第一条命令建议回到主题/月频高收益修复池，例如 `hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control` 或等权/反向弹性低回撤版本，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_high_return_monthly_next_id>`。

## 本轮执行计划（2026-05-22 18:19 CST）

- 开局 guard 为 `pass`，上一轮 `theme_monthly_cost_control_lowturn` 回撤浅但收益低于旧 robust；本轮按计划补更保守的高收益主题月频修复对照 `reconfirm_cost_control`，不重启普通双周 breakout 阈值微调。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_reconfirm_cost_control`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_monthly_reconfirm_cost_control` 五窗口 CAGR 为 `18.91% / 23.68% / 22.97% / 57.61% / 56.68%`，最大回撤 `-24.67% / -15.98% / -12.76% / -9.44% / -9.40%`，换手 `5.22x / 4.94x / 5.20x / 5.70x / 5.27x`。它能保持 2026 为正并控制回撤，但 2017/2020/2023 收益仍低于 `theme_monthly_cost_control` robust，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 为 `theme_monthly`，2025 为 `breakout_concentrated_monthly`；robust 仍为 `theme_monthly_cost_control`，`meanCAGR=37.46% / minCAGR=22.42% / worstMaxDD=-25.34% / meanTurn=5.86x`。
- 收尾 guard 给出下一轮 focus `biweekly_breakout`。该 focus 已连续产出 `-50%` 级长窗回撤，本轮将它映射为“暂停后的单次强约束复核池”，不再做普通阈值邻域；第一条命令若必须响应 focus，建议只实现 `hkconnect_path2_breakout_cost_guard_biweekly_cashguard_exit35_risk50` 这一条，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_biweekly_last_check_id>`。若仍出现长窗深回撤，则继续回到主题月频修复池。

## 本轮执行计划（2026-05-22 11:17 CST）

- 开局 guard 为 `pass`，上一轮已记录 `biweekly_breakout` 连续 `-50%` 级长窗回撤，应暂停普通阈值微调；本轮按 focus -> candidates 池转向主题月频修复，新增低换手成本控制版本。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_cost_control_lowturn`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_monthly_cost_control_lowturn` 五窗口 CAGR 为 `21.29% / 26.06% / 22.34% / 54.03% / 37.50%`，最大回撤 `-16.76% / -12.14% / -11.49% / -11.49% / -11.48%`，换手 `5.02x / 4.85x / 5.15x / 5.56x / 4.91x`。它明显降低回撤并让 2026 为正，但收益仍低于既有 `theme_monthly_cost_control` robust，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 为 `theme_monthly`，2025 为 `breakout_concentrated_monthly`；robust 仍为 `theme_monthly_cost_control`，`meanCAGR=37.46% / minCAGR=22.42% / worstMaxDD=-25.34% / meanTurn=5.86x`。
- 候选池未触发 HK explore cap evict。收尾 guard 的下一轮 focus 为 `high_return_monthly`，但 elastic v3 已反复证明 2023/长窗弱；第一条命令建议只做一个更保守的高收益月频修复对照 `hkconnect_path2_theme_monthly_reconfirm_cost_control`，若仍 2023 低于 25% 或回撤超过 25%，继续把 `lowturn` 作为浅回撤观察而非重启双周 breakout。

## 本轮执行计划（2026-05-22 05:14 CST）

- 开局 guard 为 `pass`，上一轮 `equal_elastic_monthly_cost_guard_v3` 短窗强但 2023 与长窗回撤弱；本轮按预算留下的第一候选补 `inverse_elastic_monthly_cost_guard_v3`，继续只作为 HK Path 2 高收益月频观察。
- 本轮新增并五窗口确认：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v3`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `inverse_elastic_monthly_cost_guard_v3` 五窗口 CAGR 为 `19.40% / 21.10% / 15.10% / 76.40% / 57.70%`，最大回撤 `-33.90% / -33.90% / -35.60% / -8.20% / -5.40%`，换手 `5.61x / 5.47x / 6.05x / 6.31x / 6.83x`；与等权 v3 几乎同形，2025/2026 强但 2023 和长窗回撤不达 robust 标准。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 `theme_monthly`，2025 `breakout_concentrated_monthly`。`biweekly_breakout` 因连续 `-50%` 级长窗回撤继续作为暂停/归档观察，不做普通阈值微调。
- 收尾 guard 给出 `biweekly_breakout`，但该 focus 已无法映射到高质量候选；下一轮 focus -> candidates 池先记录暂停双周 breakout，再转向主题月频修复。第一条命令建议测试 `hkconnect_path2_theme_monthly_cost_control_lowturn` 或 `hkconnect_path2_theme_monthly_cost_control_reconfirm`, 五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_theme_monthly_repair_id>`。

## 本轮执行计划（2026-05-21 23:16 CST）

- 开局 guard 为 `pass`，上一轮 `breakout_cost_guard_biweekly_risk50` 继续出现 `-50%` 级长窗回撤；本轮按 `elasticity_cost_control` 回到月频高弹性成本约束。受本轮总实验预算限制，只跑等权 `cost_guard_v3`，把 inverse 版本留作下一轮未跑候选。
- 本轮新增并五窗口确认：`hkconnect_path2_equal_elastic_monthly_cost_guard_v3`。实际命令见 HK Path 1 本轮合并命令。
- `equal_elastic_monthly_cost_guard_v3` 五窗口 CAGR 为 `19.36% / 21.13% / 15.13% / 76.36% / 57.75%`，最大回撤 `-33.94% / -33.94% / -35.61% / -8.21% / -5.41%`，换手 `5.61x / 5.48x / 6.05x / 6.31x / 6.83x`；短窗继续强，但 2023 和长窗回撤不达 robust 标准，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 `theme_monthly`，2025 `breakout_concentrated_monthly`；biweekly breakout 支线继续记为暂停/归档观察，不再做普通阈值微调。
- 下一轮 focus -> candidates 池：第一条命令建议补本轮预算留下的 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v3`，若其 2023 仍弱，则转向 `theme_monthly_cost_control` 的低换手/更高 2023 收益修复，五窗口 `--only-strategy-ids <hk_path2_inverse_cost_v3_id>`。

## 本轮执行计划（2026-05-21 18:23 CST）

- 开局 guard 为 `pass / blocking=0 / warning=0`，rotation 指向 `biweekly_breakout`；上一轮计划要求判断双周突破是否应归档，本轮补 `risk50` 成本守门版本。
- 本轮新增并五窗口确认：`hkconnect_path2_breakout_cost_guard_biweekly_risk50`。实际命令见 HK Path 1 本轮合并命令。
- `breakout_cost_guard_biweekly_risk50` 五窗口 CAGR 为 `4.90% / 1.35% / -0.94% / 36.68% / -16.67%`，最大回撤 `-54.92% / -54.92% / -40.48% / -16.72% / -9.39%`，换手 `16.92x / 16.89x / 17.79x / 20.28x / 20.28x`；风险阈值没有修复长窗深回撤和 2026 负收益，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 `theme_monthly`，2025 `breakout_concentrated_monthly`；robust 仍为 `theme_monthly_cost_control`。
- 候选池未触发 cap evict，但 `biweekly_breakout` 支线已连续出现 `-50%` 级长窗回撤；下一轮若仍要推进，第一步应把该支线标记为暂停/归档，不再继续加普通阈值邻域。
- 收尾 guard 后 HK Path 2 rotation 切到 `elasticity_cost_control`。下一轮第一条命令建议回到月频高弹性成本约束，先实现 `hkconnect_path2_equal_elastic_monthly_cost_guard_v3` 与 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v3`，五窗口 `--only-strategy-ids <hk_path2_elasticity_cost_v3_ids>`；双周 breakout 支线先按本轮失败记录暂停，不继续风险阈值微调。

## 本轮执行计划（2026-05-21 11:17 CST）

- 开局 guard 为 `pass / blocking=0 / warning=0`；上一轮等权弹性现金防守 v3 短窗强但 2023/长窗回撤弱，本轮按 `biweekly_breakout`/高收益月频衔接，补跑上一轮预算留下的反向弹性现金防守 v3。
- 本轮新增并五窗口确认：`hkconnect_path2_inverse_elastic_monthly_cashguard_v3`。命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_inverse_elastic_monthly_cashguard_v3`。
- 该候选五窗口 CAGR 为 `16.92% / 18.47% / 13.06% / 76.36% / 57.75%`，最大回撤 `-36.39% / -36.39% / -35.57% / -8.21% / -5.41%`，换手 `5.43x / 5.29x / 5.99x / 6.31x / 6.83x`；与等权 v3 几乎同形，2025/2026 强但 2023 和长窗回撤仍不达 robust 标准。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 `theme_monthly`，2025 `breakout_concentrated_monthly`；未触发 HK explore cap evict。
- 下一轮 focus -> candidates 池：不要继续复制 elastic v3；若 rotation 仍给 `biweekly_breakout`，第一条命令建议实现 `hkconnect_path2_breakout_cost_guard_biweekly_risk50`，用五窗口 `--only-strategy-ids <hk_path2_biweekly_risk_id>` 判断双周突破是否应归档。

## 本轮执行计划（2026-05-21 05:14 CST）

- 开局 guard 为 `pass / blocking=0 / warning=0`；上一轮 `inverse_elastic_monthly_cost_guard_v2` 仍是短窗强、2023/长窗回撤弱，本轮按 `high_return_monthly` 先补等权弹性现金防守 v3，并把反向 v3 留作下一轮预算内第一条命令。
- 本轮新增并五窗口确认：`hkconnect_path2_equal_elastic_monthly_cashguard_v3`。实际命令与 HK Path 1/3 合并执行：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_equal_buffered_soft_cashguard_exit45,hkconnect_path2_equal_elastic_monthly_cashguard_v3,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover7_exit45`。
- `equal_elastic_monthly_cashguard_v3` 五窗口 CAGR 为 `16.92% / 18.47% / 13.06% / 76.36% / 57.75%`，最大回撤 `-36.39% / -36.39% / -35.57% / -8.21% / -5.41%`，换手 `5.43x / 5.29x / 5.99x / 6.31x / 6.83x`；2025/2026 弹性仍强，但 2017/2020/2023 收益和回撤均弱于 `theme_monthly_cost_control`，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 `theme_monthly`，2025 `breakout_concentrated_monthly`；robust 仍为 `theme_monthly_cost_control`。
- 收尾 guard 为 `pass`，HK all candidates `79/79 complete`；本轮未触发 HK explore cap evict。最终 rotation 为 `stagnation_runs=20 / high_return_monthly / rotate`。下一轮第一条命令建议实现并五窗口确认 `hkconnect_path2_inverse_elastic_monthly_cashguard_v3`，继续检查高收益月频在 2023 不塌的现金防守形态。

## 本轮执行计划（2026-05-20 23:27 CST）

- 开局 guard 为 `pass / blocking=0 / warning=0`；上一轮 `theme_monthly_cost_control_v2` 收益低于旧 robust，本轮按 `elasticity_cost_control` 先补 `inverse_elastic_monthly_cost_guard_v2`，不裸跑 HK 全量。
- 本轮新增并五窗口确认：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v2`。实际命令见 HK Path 1 本轮合并命令。
- `inverse_elastic_monthly_cost_guard_v2` 五窗口 CAGR 为 `19.95% / 22.22% / 15.40% / 76.32% / 57.75%`，最大回撤 `-34.21% / -34.21% / -36.02% / -8.23% / -5.41%`，换手 `5.71x / 5.57x / 6.10x / 6.31x / 6.83x`；2025/2026 弹性强，但 2023 收益和长窗回撤不达 robust 标准，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 `theme_monthly`，2025 `breakout_concentrated_monthly`；robust 仍为 `theme_monthly_cost_control`，`meanCAGR=37.46% / minCAGR=22.42% / worstMaxDD=-25.34% / meanTurn=5.86`。
- 收尾 guard 为 `pass`，HK all candidates `76/76 complete`；最终 rotation 为 `stagnation_runs=17 / elasticity_cost_control / rotate`。下一轮 focus -> candidates 池继续高弹性成本约束，但要以 2023 不塌为前提，第一条命令建议实现 `hkconnect_path2_equal_elastic_monthly_cashguard_v3` 与 `hkconnect_path2_inverse_elastic_monthly_cashguard_v3`，五窗口 `--only-strategy-ids <hk_path2_elasticity_ids>` 增量确认。

## 本轮执行计划（2026-05-20 18:06 CST）

- 开局 guard 为 `pass / blocking=0 / warning=0`；上一轮 `equal_elastic_monthly_cost_guard_v2` 未晋级，计划提示转向 `theme_monthly_cost_control_v2`。本轮只补这个主题月频成本控制版本，不裸跑 HK 全量。
- 本轮新增并五窗口确认：`hkconnect_path2_theme_monthly_cost_control_v2`。实际命令与 HK Path 1/3 合并执行：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_cashguard,hkconnect_path2_theme_monthly_cost_control_v2,hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9`。
- `theme_monthly_cost_control_v2` 五窗口 CAGR 为 `19.02% / 23.67% / 21.72% / 54.61% / 41.26%`，最大回撤 `-24.12% / -16.98% / -12.58% / -10.72% / -10.78%`，换手 `5.27x / 5.00x / 5.26x / 5.69x / 5.09x`；回撤可控且 2026 为正，但收益低于现有 `theme_monthly_cost_control`，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 `theme_monthly`，2025 `breakout_concentrated_monthly`；robust 仍为 `theme_monthly_cost_control`，`meanCAGR=37.46% / minCAGR=22.42% / worstMaxDD=-25.34% / meanTurn=5.86`。
- Guard 显示 HK all candidates `73/73 complete`，本轮未触发 evict；最终 rotation 为 `stagnation_runs=14 / biweekly_breakout / rotate`。下一轮 focus -> candidates 池必须重新映射到双周突破的失败修复，第一条命令建议实现 `hkconnect_path2_breakout_cost_guard_biweekly_risk50`，五窗口 `--only-strategy-ids <hk_path2_biweekly_breakout_id>` 增量确认；若仍出现 `-50%` 级回撤，应归档该双周 breakout 支线。

## 本轮执行计划（2026-05-20 13:58 CST）

- 上一轮 focus 指向 `high_return_monthly`，本轮从失败的双周突破回到高弹性月频成本控制，只新增一个等权弹性版本，不裸跑 HK 全量。
- 本轮新增并五窗口确认：`hkconnect_path2_equal_elastic_monthly_cost_guard_v2`。实际命令与 HK Path 1/3 合并执行：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_lowvol_cost_guard,hkconnect_path2_equal_elastic_monthly_cost_guard_v2,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover8`。
- `equal_elastic_monthly_cost_guard_v2` 五窗口 CAGR 为 `20.23% / 22.66% / 15.57% / 76.32% / 57.75%`，最大回撤 `-34.42% / -34.42% / -36.24% / -8.23% / -5.41%`，换手 `5.75x / 5.62x / 6.13x / 6.31x / 6.83x`；2025/2026 弹性仍在，但 2023 收益和长窗回撤都不如 `theme_monthly_cost_control`，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 `theme_monthly`，2025 `breakout_concentrated_monthly`；robust 仍为 `theme_monthly_cost_control`，`meanCAGR=37.46% / minCAGR=22.42% / worstMaxDD=-25.34% / meanTurn=5.86`。
- Guard 显示 HK all candidates `70/70 complete`，本轮未触发 evict；最终 rotation 为 `stagnation_runs=11 / high_return_monthly / rotate`。下一轮 focus -> candidates 池要把高收益月频和主题成本控制结合，第一条命令建议实现 `hkconnect_path2_theme_monthly_cost_control_v2` 或 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v2` 后用五窗口 `--only-strategy-ids <hk_path2_monthly_id>` 增量确认。

## 本轮执行计划（2026-05-20 05:20 CST）

- 上一轮提示为双周突破先压回撤/换手；本轮把 `hkconnect_path2_breakout_cost_guard_biweekly` 的卖出阈值放宽到 `exit35`，测试能否改善长窗回撤与 2026 负收益，继续不裸跑全量 HK。
- 本轮新增并五窗口确认：`hkconnect_path2_breakout_cost_guard_biweekly_exit35`。实际命令与 HK Path 1/3 合并执行：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_equal_buffered_cashguard,hkconnect_path2_breakout_cost_guard_biweekly_exit35,hkconnect_path3_theme_fast_weekly_defensive_turnover18`。
- `exit35` 五窗口 CAGR 为 `4.59% / 1.00% / -0.82% / 36.68% / -16.67%`，最大回撤 `-55.11% / -55.11% / -40.48% / -16.72% / -9.39%`，换手 `16.29x-20.28x`；只比上一轮成本防守略微改善，长窗回撤仍不可接受，记为失败对照。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 `theme_monthly`，2025 `breakout_concentrated_monthly`；robust 仍为 `theme_monthly_cost_control`，`meanCAGR=37.46% / minCAGR=22.42% / worstMaxDD=-25.34% / meanTurn=5.86`。
- HK candidate_count 为 `67`，未触发 evict；收尾 guard 的 HK Path 2 rotation 为 `stagnation_runs=8 / elasticity_cost_control / rotate`。下一轮 focus -> candidates 池从失败的双周突破转向高弹性月频的成本/回撤约束。
- 下一轮第一条命令建议先实现 `hkconnect_path2_equal_elastic_monthly_cost_guard_v2` 与 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v2`，再用 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_elasticity_cost_control_ids>` 补跑。

## 本轮执行计划（2026-05-19 23:14 CST）

- 上一轮 `hkconnect_path2_theme_monthly_cost_control` 成为 2017/2020 winner 与 robust；本轮按最终 rotation 的 `biweekly_breakout` 补一个双周突破成本防守对照，不裸跑全量 HK。
- 本轮新增并五窗口确认：`hkconnect_path2_breakout_cost_guard_biweekly`。实际命令与 HK Path 1/3 合并执行：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_equal_buffered_cost_guard,hkconnect_path2_breakout_cost_guard_biweekly,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。
- 新双周突破成本防守五窗口 CAGR 为 `4.10% / 0.38% / -1.05% / 36.56% / -16.67%`，最大回撤仍有 `-55.96% / -55.96% / -40.51% / -16.80% / -9.39%`，换手 `16x-20x`；只保留为失败对照，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked/robust 未变化：2017/2020 仍为 `theme_monthly_cost_control`，2023 `theme_monthly`，2025 `breakout_concentrated_monthly`；robust 仍为 `theme_monthly_cost_control`，`meanCAGR=37.46% / minCAGR=22.42% / worstMaxDD=-25.34% / meanTurn=5.86`。
- HK candidate_count 为 `64/64 complete`，本轮未触发 evict；下一轮 focus -> candidates 池仍按 `biweekly_breakout`，但必须先压回撤/换手。建议先实现 `hkconnect_path2_breakout_cost_guard_biweekly_exit35` 与 `hkconnect_path2_breakout_cost_guard_biweekly_risk50`，第一条命令继续用五窗口 `--only-strategy-ids`。

## 本轮执行计划（2026-05-19 17:26 CST）

- 本轮新增并用 `--only-strategy-ids` 五窗口补跑 3 个成本/回撤控制候选：`hkconnect_path2_equal_elastic_monthly_defensive`、`hkconnect_path2_inverse_elastic_monthly_defensive`、`hkconnect_path2_theme_monthly_cost_control`；没有裸跑全量 HK。
- `theme_monthly_cost_control` 成为 2017/2020 window winner 与 robust：2017 `22.42% CAGR / -25.34% MaxDD / 1.01 Sharpe / 5.87 Turn`，2020 `29.86% / -19.10% / 1.17 / 5.65`，2023 `28.94% / -14.06% / 1.33 / 5.73`，2025 `68.62% / -8.42% / 2.20 / 6.21`，2026 `67.73% / -8.40% / 1.36 / 5.51`。
- `equal_elastic_monthly_defensive` 与 `inverse_elastic_monthly_defensive` 在 2025/2026 均强（`84.64% / 69.49% CAGR`），但 2017/2020/2023 回撤仍到 `-36%~-38%`，只适合作为高弹性成本控制观察。
- HK Path 2 tracked winners 更新为：2017/2020 `hkconnect_path2_theme_monthly_cost_control`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`；robust 切为 `hkconnect_path2_theme_monthly_cost_control`，`meanCAGR=37.46% / minCAGR=22.42% / worstMaxDD=-25.34% / meanTurn=5.86`。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 2 rotation 为 `stagnation_runs=1 / high_return_monthly / continue`；下一轮优先在 `theme_monthly_cost_control` 上做更低换手或 2023 收益修复，而不是继续扩高回撤弹性。

## 本轮执行计划（2026-05-19 11:12 CST）

- 本轮随 `tracked_active` 增量刷新月频、双周、高集中突破、高弹性与主题候选；Path 2 继续不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 当前窗口指标为：2017 `21.84% CAGR / -36.76% MaxDD / 0.95 Sharpe / 6.80 Turn`，2020 `25.82% / -36.76% / 1.01 / 6.64`，2023 `31.22% / -16.07% / 1.41 / 6.02`，2025 `97.73% / -7.23% / 2.35 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 2 rotation 为 `stagnation_runs=34 / elasticity_cost_control / rotate`；下一轮优先控制高弹性路线的回撤、换手和交易成本，不继续只扩双周突破强度。

## 本轮执行计划（2026-05-19 05:29 CST）

- 本轮按 `biweekly_breakout` 轮换方向新增并用 `--only-strategy-ids` 增量补跑 `hkconnect_path2_breakout_buffered_biweekly`、`hkconnect_path2_breakout_defensive_biweekly`、`hkconnect_path2_breakout_balanced_biweekly`，没有裸跑全量 HK。
- 三个新双周突破候选在 2025 窗口仍有 `31.33%~35.76% CAGR`，但 2017/2020/2023 长窗收益很弱且回撤约 `-59%~-61%`，2026 短窗也为负，未达到替换月频锚点的质量。
- 其中 `breakout_buffered_biweekly` 五窗口为：2017 `4.51% CAGR / -59.60% MaxDD / 0.31 Sharpe / 17.88 Turn`，2020 `0.21% / -59.60% / 0.19 / 17.84`，2023 `-1.68% / -42.27% / 0.16 / 18.42`，2025 `35.76% / -18.48% / 1.08 / 20.51`，2026 `-17.40%`。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 2 rotation 仍为 `stagnation_runs=32 / recommended_focus=biweekly_breakout / rotate`；下一轮不要继续只扩突破强度，优先做回撤/换手约束或回到高收益月频压测。

## 本轮执行计划（2026-05-18 23:13 CST）

- 本轮随 `tracked_active` 增量回测单独刷新月频、双周、高集中突破、高弹性与主题候选；Path 2 仍不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 当前窗口指标为：2017 `21.84% CAGR / -36.76% MaxDD / 0.95 Sharpe / 6.80 Turn`，2020 `25.82% / -36.76% / 1.01 / 6.64`，2023 `31.22% / -16.07% / 1.41 / 6.02`，2025 `97.73% / -7.23% / 2.35 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 2 rotation 为 `stagnation_runs=30 / recommended_focus=biweekly_breakout / rotate`；下一轮优先复核双周突破候选在回撤、换手和成本约束下是否优于月频锚点。

## 本轮执行计划（2026-05-18 20:34 CST）

- 本轮随 `tracked_active` 增量回测单独刷新月频、双周、高集中突破、高弹性与主题候选；Path 2 仍不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 当前窗口指标为：2017 `21.84% CAGR / -36.76% MaxDD / 0.947 Sharpe`，2020 `25.82% / -36.76% / 1.005`，2023 `31.22% / -16.07% / 1.413`，2025 `97.73% / -7.23% / 2.348`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 2 rotation 为 `stagnation_runs=28 / recommended_focus=high_return_monthly / rotate`；下一轮优先比较高收益月频候选在回撤、换手和成本约束后的存活性。

## 本轮执行计划（2026-05-18 11:11 CST）

- 本轮随 `tracked_active` 增量回测单独刷新月频、双周、高集中突破、高弹性与主题候选；Path 2 仍不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 2 rotation 为 `stagnation_runs=23 / recommended_focus=biweekly_breakout / rotate`；下一轮优先比较双周突破候选的回撤、换手和成本约束。

## 本轮执行计划（2026-05-18 05:53 CST）

- 本轮随 `tracked_active` 增量回测单独刷新月频、双周、高集中突破、高弹性与主题候选；Path 2 不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 2 rotation 为 `stagnation_runs=20 / recommended_focus=high_return_monthly / rotate`；下一轮优先比较高收益月频候选在回撤、换手和成本约束后的存活性。

## 本轮执行计划（2026-05-17 23:12 CST）

- 本轮随 `tracked_active` 增量回测单独刷新月频、双周、高集中突破、高弹性与主题候选；Path 2 不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`（`21.84% CAGR / -36.76% MaxDD / 0.95 Sharpe / 6.80 Turn`），2020 `hkconnect_path2_inverse_elastic_monthly`（`25.82% / -36.76% / 1.01 / 6.64`）。
- 2023 winner 仍为 `hkconnect_path2_theme_monthly`（`31.22% CAGR / -16.07% MaxDD / 1.41 Sharpe / 6.02 Turn`），2025 winner 仍为 `hkconnect_path2_breakout_concentrated_monthly`（`97.73% / -7.23% / 2.35 / 9.05`）。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 2 rotation 为 `stagnation_runs=18 / recommended_focus=high_return_monthly / rotate`；下一轮优先比较高收益月频候选在回撤、换手和成本约束后的存活性。

## 本轮执行计划（2026-05-17 17:25 CST）

- 本轮随 `tracked_active` 增量回测单独刷新月频、双周、高集中突破、高弹性与主题候选；Path 2 不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`（`21.84% CAGR / -36.76% MaxDD / 0.95 Sharpe / 6.80 Turn`），2020 `hkconnect_path2_inverse_elastic_monthly`（`25.82% / -36.76% / 1.01 / 6.64`）。
- 2023 winner 仍为 `hkconnect_path2_theme_monthly`（`31.22% CAGR / -16.07% MaxDD / 1.41 Sharpe / 6.02 Turn`），2025 winner 仍为 `hkconnect_path2_breakout_concentrated_monthly`（`97.73% / -7.23% / 2.35 / 9.05`）。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 2 rotation 为 `stagnation_runs=15 / recommended_focus=elasticity_cost_control / rotate`；下一轮优先控制高弹性路线的回撤、换手和交易成本。

## 本轮执行计划（2026-05-17 11:15 CST）

- 本轮随 HK 五窗口回测单独评估月频、双周、高集中突破、高弹性与主题候选；Path 2 不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`（`21.84% CAGR / -36.76% MaxDD / 0.95 Sharpe / 6.80 Turn`），2020 `hkconnect_path2_inverse_elastic_monthly`（`25.82% / -36.76% / 1.01 / 6.64`）。
- 2023 winner 仍为 `hkconnect_path2_theme_monthly`（`31.22% CAGR / -16.07% MaxDD / 1.41 Sharpe / 6.02 Turn`），2025 winner 仍为 `hkconnect_path2_breakout_concentrated_monthly`（`97.73% / -7.23% / 2.35 / 9.05`）。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 收尾 rotation 为 `stagnation_runs=12 / recommended_focus=biweekly_breakout / rotate`；下一轮优先复核双周突破候选在回撤、换手和交易成本约束下是否优于月频锚点。

## 本轮执行计划（2026-05-17 05:15 CST）

- 本轮随 HK 五窗口回测单独评估月频、双周、高集中突破、高弹性与主题候选；Path 2 不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`（`21.84% CAGR / -36.76% MaxDD / 0.95 Sharpe / 6.80 Turn`），2020 `hkconnect_path2_inverse_elastic_monthly`（`25.82% / -36.76% / 1.01 / 6.64`）。
- 2023 winner 仍为 `hkconnect_path2_theme_monthly`（`31.22% CAGR / -16.07% MaxDD / 1.41 Sharpe / 6.02 Turn`），2025 winner 仍为 `hkconnect_path2_breakout_concentrated_monthly`（`97.73% / -7.23% / 2.35 / 9.05`）。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 收尾 rotation 为 `stagnation_runs=10 / recommended_focus=high_return_monthly / rotate`；下一轮在高收益月频候选上优先做回撤、换手与交易成本约束，同时保留双周与高频观察。

## 本轮执行计划（2026-05-16 23:12 CST）

- 本轮随 HK 五窗口回测单独评估月频、双周、突破、高集中与高弹性候选；Path 2 不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`（`21.84% CAGR / -36.76% MaxDD / 0.95 Sharpe / 6.80 Turn`），2020 `hkconnect_path2_inverse_elastic_monthly`（`25.82% / -36.76% / 1.01 / 6.64`）。
- 2023 winner 仍为 `hkconnect_path2_theme_monthly`（`31.22% CAGR / -16.07% MaxDD / 1.41 Sharpe / 6.02 Turn`），2025 winner 仍为 `hkconnect_path2_breakout_concentrated_monthly`（`97.73% / -7.23% / 2.35 / 9.05`）。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 收尾 rotation 为 `stagnation_runs=8 / recommended_focus=elasticity_cost_control / rotate`；下一轮优先控制高弹性路线的回撤、换手和交易成本，同时保留双周突破观察。

## 本轮执行计划（2026-05-16 17:14 CST）

- 本轮与 HK Path 1/3 同批完成五窗口离线回测，Path 2 单独评估月频、双周、高集中突破、高弹性与主题候选；港股线不并入 A 股 winner 结论。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`（`21.84% CAGR / -36.76% MaxDD / 0.95 Sharpe / 6.80 Turn`），2020 `hkconnect_path2_inverse_elastic_monthly`（`25.82% / -36.76% / 1.01 / 6.64`）。
- 2023 winner 仍为 `hkconnect_path2_theme_monthly`（`31.22% CAGR / -16.07% MaxDD / 1.41 Sharpe / 6.02 Turn`），2025 winner 仍为 `hkconnect_path2_breakout_concentrated_monthly`（`97.73% / -7.23% / 2.35 / 9.05`）。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 收尾 rotation 为 `stagnation_runs=6 / recommended_focus=elasticity_cost_control / rotate`；下一轮优先控制高弹性路线的回撤、换手和交易成本，但不因月频当前胜出而停止高频路线观察。

## 本轮执行计划（2026-05-16 11:20 CST）

- 本轮随 HK 五窗口离线回测继续单独评估月频、双周、突破、高集中与高弹性候选；Path 2 不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 2025 `breakout_concentrated_monthly` 继续保持短窗弹性（`97.73% CAGR`），但高弹性路线长窗回撤仍约 `-36.76%`、换手约 `6.6x-6.8x`，成本和回撤压力仍需继续记录。
- 收尾 rotation 为 `stagnation_runs=2 / recommended_focus=high_return_monthly / continue`；下一轮保留双周突破观察，同时优先做高收益月频候选的回撤/换手约束。

## 本轮执行计划（2026-05-16 06:56 CST）

- 本轮随 HK 五窗口回测继续单独评估月频、双周、突破、高集中与高弹性候选；Path 2 不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 2025 窗口 `breakout_concentrated_monthly` 仍有 `97.73% CAGR` 的短窗弹性，但长窗 high-elastic winner 回撤约 `-36.76%`、换手约 `6.6x-6.8x`，仍需成本和回撤压力测试。
- 收尾 rotation 为 `stagnation_runs=32 / recommended_focus=biweekly_breakout / rotate`；下一轮优先保留双周突破路线并压回撤/换手，不因为月频当前胜出而停止高频观察。

## 本轮执行计划（2026-05-15 15:16 CST）

- 本轮与 HK Path 1 同批完成五窗口离线回测，并继续单独评估月频、双周、突破、高集中与高弹性候选；港股 Path 2 继续不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 本轮没有新的 HK Path 2 winner 或 robust candidate 漂移；`since_2026_01` 继续只作为观察窗，不进入四窗口 winner 结论。
- 最终 rotation 为 `stagnation_runs=24 / recommended_focus=elasticity_cost_control / rotate`；下一轮优先压高弹性路线的回撤、换手和交易成本，而不是只追月频短窗收益。

## 本轮执行计划（2026-05-15 10:14 CST）

- 本轮港股 Path 2 随五窗口回测完整巡检月频、双周、突破、高集中与高弹性候选；`update_hkconnect_artifacts.py` 已同步 tracked winners 与对比图，HK coverage 最终为 `pass`。
- HK Path 2 tracked winners 未变：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`；最终 rotation 为 `stagnation_runs=22 / biweekly_breakout`，下一轮继续保留双周突破路线而不是只追月频短窗。

## 本轮执行计划（2026-05-14 22:55 CST）

- 本轮港股五窗口回测与 artifact 同步已完成，Path 2 月频/双周高收益探索线继续单独记录，不并入 A 股或 HK Path 1。
- HK Path 2 tracked winners 当前为：2017 `hkconnect_path2_equal_elastic_monthly`（`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turn`），2020 `hkconnect_path2_inverse_elastic_monthly`（`25.82% / -36.76% / 1.0054 / 6.64`），2023 `hkconnect_path2_theme_monthly`（`31.22% / -16.07% / 1.4133 / 6.02`），2025 `hkconnect_path2_breakout_concentrated_monthly`（`97.73% / -7.23% / 2.3476 / 9.05`）。
- 四窗口 robust candidate 为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`；最终 guard 为 `stagnation_runs=18 / high_return_monthly`，下一轮优先控制弹性线成本和回撤。

## 本轮执行计划（2026-05-14 15:10 CST）

- 本轮与港股 Path 1 同批完成五窗口离线回测，并继续单独评估 Path 2 月度、双周、突破、高集中与高弹性候选；港股线不并入 A 股结论。
- 收尾 guard 对 HK coverage 为 `pass`，HK Path 2 rotation 为 `stagnation_runs=13 / recommended_focus=biweekly_breakout`；下一轮新增配额为 HK Path 2 `3` 个候选。
- Path 2 tracked winners 未漂移：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 最新指标为：2017 `21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；2020 `25.82% / -36.76% / 1.0054 / 6.64`；2023 `31.22% / -16.07% / 1.4133 / 6.02`；2025 `97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 下一轮围绕 `biweekly_breakout` 新增或复跑高集中突破的双周缓冲/降仓候选，同时继续保留高收益月频路线，不因当前月频短窗胜出而停止高频路线观察。

## 本轮执行计划（2026-05-14 09:13 CST）

- 本轮与港股 Path 1 同批完成五窗口离线回测，并继续单独评估 Path 2 月度、双周、突破、高集中与高弹性候选；港股线不并入 A 股结论。
- 收尾 guard 对 HK coverage 为 `pass`，HK Path 2 rotation 为 `stagnation_runs=11 / recommended_focus=high_return_monthly`；下一轮新增配额为 HK Path 2 `3` 个候选。
- Path 2 tracked winners 未漂移：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 最新指标为：2017 `21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；2020 `25.82% / -36.76% / 1.0054 / 6.64`；2023 `31.22% / -16.07% / 1.4133 / 6.02`；2025 `97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 下一轮保留高弹性和双周观察，但优先围绕高收益月频候选做回撤、换手和成本约束后的存活性比较，不因月频短窗胜出而停止高频路线观察。

## 本轮执行计划（2026-05-14 03:17 CST）

- 本轮与港股 Path 1 同批完成五窗口离线回测，并继续单独评估 Path 2 月度、双周、突破、高集中与高弹性候选；港股线不并入 A 股结论。
- Path 2 tracked winners 未漂移：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 最新指标为：2017 `21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；2020 `25.82% / -36.76% / 1.0054 / 6.64`；2023 `31.22% / -16.07% / 1.4133 / 6.02`；2025 `97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 收盘 guard 将 HK Path 2 rotation 推进到 `stagnation_runs=9 / recommended_focus=high_return_monthly`；下一步保留高弹性路线，但优先比较高收益月频候选在回撤、换手和成本约束后的存活性，不因月频短窗胜出而停止高频路线观察。

## 本轮执行计划（2026-05-13 21:21 CST）

- 本轮与港股 Path 1 同批跑五窗口离线回测，并单独评估 Path 2 月度、双周、突破、高集中与高弹性候选；港股线继续不并入 A 股结论。
- Path 2 tracked winners 未漂移：2017 `hkconnect_path2_equal_elastic_monthly`，2020 `hkconnect_path2_inverse_elastic_monthly`，2023 `hkconnect_path2_theme_monthly`，2025 `hkconnect_path2_breakout_concentrated_monthly`。
- 最新指标为：2017 `21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；2020 `25.82% / -36.76% / 1.0054 / 6.64`；2023 `31.22% / -16.07% / 1.4133 / 6.02`；2025 `97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- rotation 已提示下一轮港股 Path 2 转向 `elasticity_cost_control`；高弹性路线仍保留，但重点应控制回撤和换手成本。

## 本轮执行计划（2026-05-13 09:13 CST）

- 本轮与港股 Path 1 同批跑五窗口离线回测，并用 `results_hkconnect/strategy_comparison_hkconnect.csv` 单独评估 Path 2 月度、双周、突破、高集中、高弹性候选；港股线继续不并入 A 股 winner 结论。
- Path 2 tracked winners 未漂移：`since_2017_01` 为 `hkconnect_path2_equal_elastic_monthly`，`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；`since_2020_01` 为 `hkconnect_path2_inverse_elastic_monthly`，`25.82% / -36.76% / 1.0054 / 6.64`。
- `since_2023_01` 仍为 `hkconnect_path2_theme_monthly`，`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`；`since_2025_01` 仍为 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 港股 Path 3 周频路线继续单独保留：当前 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`；不因为月频当前胜出就停止高频路线观察。

## 本轮执行计划（2026-05-13 03:32 CST）

- 本轮与港股 Path 1 同批跑五窗口离线回测，并用 `results_hkconnect/strategy_comparison_hkconnect.csv` 单独评估 Path 2 月度、双周、突破、高集中、高弹性候选；港股线继续不并入 A 股 winner 结论。
- Path 2 tracked winners 未漂移：`since_2017_01` 为 `hkconnect_path2_equal_elastic_monthly`，`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；`since_2020_01` 为 `hkconnect_path2_inverse_elastic_monthly`，`25.82% / -36.76% / 1.0054 / 6.64`。
- `since_2023_01` 仍为 `hkconnect_path2_theme_monthly`，`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`；`since_2025_01` 仍为 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 港股 Path 3 周频路线继续单独保留：当前 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`；不因为月频当前胜出就停止高频路线观察。

## 本轮执行计划（2026-05-12 21:20 CST）

- 本轮与港股 Path 1 同批跑五窗口离线回测，并用 `results_hkconnect/strategy_comparison_hkconnect.csv` 单独评估 Path 2 的月度、双周、突破、高集中与高弹性候选；港股线继续不并入 A 股 winner 结论。
- Path 2 tracked winners 未漂移：`since_2017_01` 为 `hkconnect_path2_equal_elastic_monthly`，`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；`since_2020_01` 为 `hkconnect_path2_inverse_elastic_monthly`，`25.82% / -36.76% / 1.0054 / 6.64`。
- `since_2023_01` 仍为 `hkconnect_path2_theme_monthly`，`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`；`since_2025_01` 仍为 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 港股 Path 3 周频路线继续单独保留：当前 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`；不因为月频当前胜出就停止高频路线观察。

## 本轮执行计划（2026-05-12 09:12 CST）

- 本轮与港股 Path 1 同批跑五窗口离线回测，并用 `results_hkconnect/strategy_comparison_hkconnect.csv` 单独评估 Path 2 的月度、双周、突破、高集中与高弹性候选；港股线继续不并入 A 股 winner 结论。
- Path 2 tracked winners 未漂移：`since_2017_01` 为 `hkconnect_path2_equal_elastic_monthly`，`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；`since_2020_01` 为 `hkconnect_path2_inverse_elastic_monthly`，`25.82% / -36.76% / 1.0054 / 6.64`。
- `since_2023_01` 仍为 `hkconnect_path2_theme_monthly`，`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`；`since_2025_01` 仍为 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 港股 Path 3 周频路线继续单独保留：当前 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`；不因为月频当前胜出就停止高频路线观察。

## 本轮执行计划（2026-05-12 03:16 CST）

- 本轮与港股 Path 1 同批跑五窗口离线回测，并用 `results_hkconnect/strategy_comparison_hkconnect.csv` 单独评估 Path 2 的月度、双周、突破、高集中与高弹性候选；港股线继续不并入 A 股 winner 结论。
- Path 2 tracked winners 未漂移：`since_2017_01` 为 `hkconnect_path2_equal_elastic_monthly`，`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；`since_2020_01` 为 `hkconnect_path2_inverse_elastic_monthly`，`25.82% / -36.76% / 1.0054 / 6.64`。
- `since_2023_01` 仍为 `hkconnect_path2_theme_monthly`，`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`；`since_2025_01` 仍为 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 港股 Path 3 周频路线继续单独保留：当前 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`；不因为月频当前胜出就停止高频路线观察。

## 本轮执行计划（2026-05-11 21:22 CST）

- 本轮与港股 Path 1 同批跑五窗口离线回测，并用 `results_hkconnect/strategy_comparison_hkconnect.csv` 单独评估 Path 2 的月度、双周、突破、高集中与高弹性候选；港股线继续不并入 A 股 winner 结论。
- Path 2 tracked winners 未漂移：`since_2017_01` 为 `hkconnect_path2_equal_elastic_monthly`，`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；`since_2020_01` 为 `hkconnect_path2_inverse_elastic_monthly`，`25.82% / -36.76% / 1.0054 / 6.64`。
- `since_2023_01` 仍为 `hkconnect_path2_theme_monthly`，`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`；`since_2025_01` 仍为 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 港股 Path 3 周频路线继续单独保留：当前 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`；不因为月频当前胜出就停止高频路线观察。

## 本轮执行计划（2026-05-11 15:15 CST）

- 本轮与港股 Path 1 同批跑五窗口离线回测，并用 `results_hkconnect/strategy_comparison_hkconnect.csv` 单独评估 Path 2 的月度、双周、突破、高集中与高弹性候选；港股线继续不并入 A 股 winner 结论。
- Path 2 tracked winners 未漂移：`since_2017_01` 为 `hkconnect_path2_equal_elastic_monthly`，`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；`since_2020_01` 为 `hkconnect_path2_inverse_elastic_monthly`，`25.82% / -36.76% / 1.0054 / 6.64`。
- `since_2023_01` 仍为 `hkconnect_path2_theme_monthly`，`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`；`since_2025_01` 仍为 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 港股 Path 3 周频路线继续单独保留，当前 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`；不因为月频当前胜出就停止高频路线观察。

## 本轮执行计划（2026-05-11 09:19 CST）

- 本轮与港股 Path 1 同批跑五窗口离线回测，并用 `results_hkconnect/strategy_comparison_hkconnect.csv` 单独评估 Path 2 的月度、双周、突破、高集中与高弹性候选；港股线继续不并入 A 股 winner 结论。
- Path 2 tracked winners 未漂移：`since_2017_01` 为 `hkconnect_path2_equal_elastic_monthly`，`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；`since_2020_01` 为 `hkconnect_path2_inverse_elastic_monthly`，`25.82% / -36.76% / 1.0054 / 6.64`。
- `since_2023_01` 仍为 `hkconnect_path2_theme_monthly`，`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`；`since_2025_01` 仍为 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`。
- 港股 Path 3 周频路线继续单独保留，当前 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`；不因为月频当前胜出就停止高频路线观察。

## 本轮执行计划（2026-05-11 03:13 CST）

- 本轮与港股 Path 1 同批跑五窗口回测，并用 `results_hkconnect/strategy_comparison_hkconnect.csv` 分离评估 Path 2 的月度/双周主题、突破、高集中、高弹性候选；港股线继续不并入 A 股 winner 结论。
- Path 2 tracked winners 未漂移：`since_2017_01` 为 `hkconnect_path2_equal_elastic_monthly`，`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；`since_2020_01` 为 `hkconnect_path2_inverse_elastic_monthly`，`25.82% / -36.76% / 1.0054 / 6.64`。
- `since_2023_01` 仍为 `hkconnect_path2_theme_monthly`，`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`；`since_2025_01` 仍为 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`；港股 Path 3 周频路线继续单独保留，当前 robust candidate 为 `hkconnect_path3_stable_weekly_equal_buffered`。

## 本轮执行计划（2026-05-10 21:14 CST）

- 本轮与港股 Path 1 同批跑五窗口回测，并用 `results_hkconnect/strategy_comparison_hkconnect.csv` 分离评估 Path 2 的月度/双周主题、突破、高集中、高弹性候选；港股线继续不并入 A 股 winner 结论。
- Path 2 tracked winners 未漂移：`since_2017_01` 为 `hkconnect_path2_equal_elastic_monthly`，`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；`since_2020_01` 为 `hkconnect_path2_inverse_elastic_monthly`，`25.82% / -36.76% / 1.0054 / 6.64`。
- `since_2023_01` 仍为 `hkconnect_path2_theme_monthly`，`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`；`since_2025_01` 仍为 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`；港股 Path 3 周频路线继续单独保留，当前 robust candidate 为 `hkconnect_path3_stable_weekly_equal_buffered`。

## 本轮执行计划（2026-05-10 15:04 CST）

- 本轮与港股 Path 1 同批跑五窗口回测，并用 `results_hkconnect/strategy_comparison_hkconnect.csv` 分离评估 Path 2 的月度/双周主题、突破、高集中、高弹性候选；港股线继续不并入 A 股 winner 结论。
- Path 2 tracked winners 未漂移：`since_2017_01` 为 `hkconnect_path2_equal_elastic_monthly`，`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；`since_2020_01` 为 `hkconnect_path2_inverse_elastic_monthly`，`25.82% / -36.76% / 1.0054 / 6.64`。
- `since_2023_01` 仍为 `hkconnect_path2_theme_monthly`，`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`；`since_2025_01` 仍为 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍为 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`；港股 Path 3 周频路线继续单独保留，不回并 Path 2 winner 结论。

## 本轮执行计划（2026-05-10 09:17 CST）

- 本轮与港股 Path 1 同批运行五窗口回测，并用 `scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与三张图表；港股线继续不并入 A 股 winner 结论。
- Path 2 继续只保留收益上限探索线的月度/双周主题、突破、高集中、高弹性候选；纯周度主题强度继续交给 Path 3 独立跟踪。
- 当前 Path 2 tracked winners 未漂移：`since_2017_01` 为 `hkconnect_path2_equal_elastic_monthly`，`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；`since_2020_01` 为 `hkconnect_path2_inverse_elastic_monthly`，`25.82% / -36.76% / 1.0054 / 6.64`。
- `since_2023_01` 仍为 `hkconnect_path2_theme_monthly`，`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`；`since_2025_01` 仍为 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`；`since_2026_01` 只观察，当前 raw leader 仍是 `hkconnect_path2_breakout_concentrated_monthly`。
- 港股 Path 3 同步观察未漂移：`since_2017_01` winner 为 `hkconnect_path3_stable_weekly_equal_buffered`，`since_2020_01 / since_2023_01` 为 `hkconnect_path3_theme_fast_weekly_buffered`，`since_2025_01` 为 `hkconnect_path3_theme_fast_weekly_defensive`；周频路线继续单独保留，不回并 Path 2。

## 本轮执行计划（2026-05-10 03:16 CST）

- 本轮继续以港股三路径拆分口径运行五窗口离线回测，并用 `scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与三张图表；港股线不并入 A 股 winner 结论。
- Path 2 继续只保留收益上限探索线的月度/双周主题、突破、高集中、高弹性候选；纯周度主题强度继续交给 Path 3 独立跟踪。
- 当前 Path 2 tracked winners：`since_2017_01` 切到 `hkconnect_path2_equal_elastic_monthly`，`21.84% CAGR / -36.76% MaxDD / 0.9475 Sharpe / 6.80 Turnover`；`since_2020_01` 切到 `hkconnect_path2_inverse_elastic_monthly`，`25.82% / -36.76% / 1.0054 / 6.64`。
- `since_2023_01` 仍为 `hkconnect_path2_theme_monthly`，`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`；`since_2025_01` 仍为 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% / -7.23% / 2.3476 / 9.05`。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_monthly`，`meanCAGR=36.97% / minCAGR=18.64% / worstMaxDD=-30.99% / meanTurn=6.22`；`since_2026_01` 只观察，当前 raw leader 仍是 `hkconnect_path2_breakout_concentrated_monthly`（`246.87% CAGR / -1.25% MaxDD / 2.3968 Sharpe / 8.00 Turnover`）。
- 港股 Path 3 同步观察：`since_2017_01` winner 为 `hkconnect_path3_stable_weekly_equal_buffered`，`since_2020_01 / since_2023_01` 为 `hkconnect_path3_theme_fast_weekly_buffered`，`since_2025_01` 为 `hkconnect_path3_theme_fast_weekly_defensive`；周频路线继续单独保留，不回并 Path 2。

## 本轮执行计划（2026-05-09 21:14 CST）

- 本轮继续以港股三路径拆分口径运行五窗口离线回测，并用 `scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与三张图表。
- Path 2 继续只保留收益上限探索线的月度/双周主题、突破、高集中、高弹性候选；纯周度主题强度交给 Path 3 独立跟踪。
- 当前 Path 2 tracked winners：`since_2017_01 / since_2020_01 / since_2023_01` 为 `hkconnect_path2_theme_monthly`，`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`，四窗口 robust candidate 为 `hkconnect_path2_theme_monthly`。
- 关键指标：`theme_monthly` 长窗为 `21.57% CAGR / -18.98% MaxDD / 1.1176 Sharpe / 6.62 Turnover`，`since_2023_01` 为 `31.22% / -16.07% / 1.4133 / 6.02`；短窗 `breakout_concentrated_monthly` 为 `97.73% / -7.23% / 2.3476 / 9.05`。
- `since_2026_01` 只观察，当前 Path 2 raw leader 仍是 `hkconnect_path2_breakout_concentrated_monthly`；本轮新增 weekly 降仓/宽出场变体只归入 Path 3。

## 本轮执行计划（2026-05-09 18:09 CST）

- 本轮继续以港股三路径拆分口径运行五窗口离线回测，并用 `scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与三张图表。
- Path 2 继续只保留收益上限探索线的月度/双周主题、突破、高集中、高弹性候选；纯周度主题强度交给 Path 3 独立跟踪。
- 当前 Path 2 tracked winners：`since_2017_01 / since_2020_01 / since_2023_01` 为 `hkconnect_path2_theme_monthly`，`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`，四窗口 robust candidate 为 `hkconnect_path2_theme_monthly`。
- 关键指标：`theme_monthly` 长窗为 `21.57% CAGR / -18.98% MaxDD / 1.1176 Sharpe / 6.62 Turnover`，`since_2023_01` 为 `31.22% / -16.07% / 1.4133 / 6.02`；短窗 `breakout_concentrated_monthly` 为 `97.73% / -7.23% / 2.3476 / 9.05`。
- `since_2026_01` 只观察，当前 Path 2 raw leader 是 `hkconnect_path2_breakout_concentrated_monthly`；下一轮继续扩月度/双周高收益结构，而不是回并 weekly 候选。

## 本轮执行计划（2026-05-09 三路径拆分）

- 本轮将港股 Path 2 收窄为收益上限探索线：保留月度/双周主题、突破、高集中、高弹性候选；单周换股候选已迁移到独立 Path 3。
- 重新运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`，随后运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`。
- 当前 Path 2 tracked winners：`since_2017_01 / since_2020_01 / since_2023_01` 为 `hkconnect_path2_theme_monthly`，`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`，四窗口 robust candidate 为 `hkconnect_path2_theme_monthly`。
- 关键指标：`theme_monthly` 长窗为 `21.57% CAGR / -18.98% MaxDD / 1.1176 Sharpe / 6.62 Turnover`，`since_2023_01` 为 `31.22% / -16.07% / 1.4133 / 6.02`；短窗 `breakout_concentrated_monthly` 为 `97.73% / -7.23% / 2.3476 / 9.05`。
- 下一轮 Path 2 继续围绕月度/双周高收益结构扩原型；纯周度主题强度交给 Path 3 独立跟踪。

## 本轮执行计划（2026-05-09 13:04 CST）

- 本轮与港股 Path 1 同批运行五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 tracked winners 身份未漂移：`since_2017_01 / since_2020_01 / since_2023_01` 仍是 `hkconnect_path2_theme_fast_weekly`。
- `hkconnect_path2_theme_fast_weekly` 长窗为 `23.47% CAGR / -33.61% MaxDD / 0.9339 Sharpe / 30.48 Turnover`，`since_2023_01` 为 `40.80% CAGR / -19.56% MaxDD / 1.3152 Sharpe / 29.62 Turnover`。
- `since_2025_01` 继续是 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% CAGR / -7.23% MaxDD / 2.3476 Sharpe / 9.05 Turnover`；四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`，`meanCAGR=41.45% / minCAGR=23.47% / worstMaxDD=-33.61% / meanTurn=31.32`。
- 周频、双周、月频候选继续全部保留，不因月频短窗胜出而停止高频路线探索。

## 本轮执行计划（2026-05-09 05:08 CST）

- 本轮与港股 Path 1 同批运行五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 tracked winners 身份未漂移：`since_2017_01 / since_2020_01 / since_2023_01` 仍是 `hkconnect_path2_theme_fast_weekly`。
- `hkconnect_path2_theme_fast_weekly` 长窗为 `23.47% CAGR / -33.61% MaxDD / 0.9339 Sharpe / 30.48 Turnover`，`since_2023_01` 为 `40.80% CAGR / -19.56% MaxDD / 1.3152 Sharpe / 29.62 Turnover`。
- `since_2025_01` 继续是 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% CAGR / -7.23% MaxDD / 2.3476 Sharpe / 9.05 Turnover`；四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`，`meanCAGR=41.45% / minCAGR=23.47% / worstMaxDD=-33.61% / meanTurn=31.32`。
- 周频、双周、月频候选继续全部保留，不因月频短窗胜出而停止高频路线探索。

## 本轮执行计划（2026-05-08 23:12 CST）

- 本轮与港股 Path 1 同批运行五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 tracked winners 身份未发生结构性切换：`since_2017_01 / since_2020_01 / since_2023_01` 仍是 `hkconnect_path2_theme_fast_weekly`。
- 更新到 `sample_end=2026-05-08` 后，`hkconnect_path2_theme_fast_weekly` 长窗为 `23.47% CAGR / -33.61% MaxDD / 0.9339 Sharpe / 30.48 Turnover`，`since_2023_01` 为 `40.80% CAGR / -19.56% MaxDD / 1.3152 Sharpe / 29.62 Turnover`。
- `since_2025_01` 继续是 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% CAGR / -7.23% MaxDD / 2.3476 Sharpe / 9.05 Turnover`；四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`，`meanCAGR=41.45% / minCAGR=23.47% / worstMaxDD=-33.61% / meanTurn=31.32`。
- 周频、双周、月频候选继续全部保留，不因月频短窗胜出而停止高频路线探索。

## 本轮执行计划（2026-05-08 17:24 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 tracked winners 未发生结构性切换：`since_2017_01 / since_2020_01 / since_2023_01` 仍是 `hkconnect_path2_theme_fast_weekly`。
- `hkconnect_path2_theme_fast_weekly` 长窗指标为 `24.99% CAGR / -33.61% MaxDD / 0.9832 Sharpe / 30.45 Turnover`，`since_2023_01` 为 `43.75% CAGR / -19.56% MaxDD / 1.3917 Sharpe / 29.55 Turnover`。
- `since_2025_01` 继续是 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% CAGR / -7.23% MaxDD / 2.3476 Sharpe / 9.05 Turnover`；四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`，`meanCAGR=45.45% / minCAGR=24.99% / worstMaxDD=-33.61% / meanTurn=31.27`。
- 周频、双周、月频候选继续全部保留，不因月频短窗胜出而停止高频路线探索。

## 本轮执行计划（2026-05-08 13:15 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 tracked winners 未发生结构性切换：`since_2017_01 / since_2020_01 / since_2023_01` 仍是 `hkconnect_path2_theme_fast_weekly`。
- `hkconnect_path2_theme_fast_weekly` 长窗指标为 `24.99% CAGR / -33.61% MaxDD / 0.9832 Sharpe / 30.45 Turnover`，`since_2023_01` 为 `43.75% CAGR / -19.56% MaxDD / 1.3917 Sharpe / 29.55 Turnover`。
- `since_2025_01` 继续是 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% CAGR / -7.23% MaxDD / 2.3476 Sharpe / 9.05 Turnover`；四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`，`meanCAGR=45.45% / minCAGR=24.99% / worstMaxDD=-33.61% / meanTurn=31.27`。
- 周频、双周、月频候选继续全部保留，不因月频短窗胜出而停止高频路线探索。

## 本轮执行计划（2026-05-08 07:28 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 tracked winners 未发生结构性切换：`since_2017_01 / since_2020_01 / since_2023_01` 仍是 `hkconnect_path2_theme_fast_weekly`。
- `hkconnect_path2_theme_fast_weekly` 长窗指标为 `24.99% CAGR / -33.61% MaxDD / 0.9832 Sharpe / 30.45 Turnover`，`since_2023_01` 为 `43.75% CAGR / -19.56% MaxDD / 1.3917 Sharpe / 29.55 Turnover`。
- `since_2025_01` 继续是 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% CAGR / -7.23% MaxDD / 2.3476 Sharpe / 9.05 Turnover`；四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`，`meanCAGR=45.45% / minCAGR=24.99% / worstMaxDD=-33.61% / meanTurn=31.27`。
- 周频、双周、月频候选继续全部保留，不因月频短窗胜出而停止高频路线探索。

## 本轮执行计划（2026-05-07 23:12 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 tracked winners 未发生结构性切换：`since_2017_01 / since_2020_01 / since_2023_01` 仍是 `hkconnect_path2_theme_fast_weekly`。
- `hkconnect_path2_theme_fast_weekly` 长窗指标为 `24.99% CAGR / -33.61% MaxDD / 0.9832 Sharpe / 30.45 Turnover`，`since_2023_01` 为 `43.75% CAGR / -19.56% MaxDD / 1.3917 Sharpe / 29.55 Turnover`。
- `since_2025_01` 继续是 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% CAGR / -7.23% MaxDD / 2.3476 Sharpe / 9.05 Turnover`；四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`，`meanCAGR=45.45% / minCAGR=24.99% / worstMaxDD=-33.61% / meanTurn=31.27`。
- 周频、双周、月频候选继续全部保留，不因月频短窗胜出而停止高频路线探索。

## 本轮执行计划（2026-05-07 11:10 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 tracked winners 未发生结构性切换：`since_2017_01 / since_2020_01 / since_2023_01` 仍是 `hkconnect_path2_theme_fast_weekly`。
- `hkconnect_path2_theme_fast_weekly` 长窗指标为 `24.99% CAGR / -33.61% MaxDD / 0.9832 Sharpe / 30.45 Turnover`，`since_2023_01` 为 `43.75% CAGR / -19.56% MaxDD / 1.3917 Sharpe / 29.55 Turnover`。
- `since_2025_01` 继续是 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% CAGR / -7.23% MaxDD / 2.3476 Sharpe / 9.05 Turnover`；四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（`meanCAGR=45.45% / minCAGR=24.99% / worstMaxDD=-33.61% / meanTurn=31.27`）。
- 周频、双周、月频候选继续全部保留，不因月频短窗胜出而停止高频路线探索。

## 本轮执行计划（2026-05-07 05:06 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 tracked winners 未发生结构性切换：`since_2017_01 / since_2020_01 / since_2023_01` 仍是 `hkconnect_path2_theme_fast_weekly`。
- `hkconnect_path2_theme_fast_weekly` 长窗指标为 `24.99% CAGR / -33.61% MaxDD / 0.9832 Sharpe / 30.45 Turnover`，`since_2023_01` 为 `43.75% CAGR / -19.56% MaxDD / 1.3917 Sharpe / 29.55 Turnover`。
- `since_2025_01` 继续是 `hkconnect_path2_breakout_concentrated_monthly`，`97.73% CAGR / -7.23% MaxDD / 2.3476 Sharpe / 9.05 Turnover`；四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（`meanCAGR=45.45% / minCAGR=24.99% / worstMaxDD=-33.61% / meanTurn=31.27`）。
- 周频、双周、月频候选继续全部保留，不因月频短窗胜出而停止高频路线探索。

## 本轮执行计划（2026-05-06 23:15 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 tracked winners 未发生结构性切换：`since_2017_01 / since_2020_01 / since_2023_01` 仍是 `hkconnect_path2_theme_fast_weekly`。
- `hkconnect_path2_theme_fast_weekly` 长窗指标为 `24.99% CAGR / -33.61% MaxDD / 0.9832 Sharpe / 30.45 Turnover`，`since_2023_01` 为 `43.75% CAGR / -19.56% MaxDD / 1.3917 Sharpe / 29.55 Turnover`。
- `since_2025_01` 继续是 `hkconnect_path2_breakout_concentrated_monthly`，指标为 `97.73% CAGR / -7.23% MaxDD / 2.3476 Sharpe / 9.05 Turnover`。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（`meanCAGR=45.45% / minCAGR=24.99% / worstMaxDD=-33.61% / meanTurn=31.27`）；周频、双周、月频候选继续全部保留。

## 本轮执行计划（2026-05-06 11:35 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 tracked winners 未较 06:14 记录漂移：`since_2017_01 / since_2020_01 / since_2023_01` 仍是 `hkconnect_path2_theme_fast_weekly`。
- `hkconnect_path2_theme_fast_weekly` 关键指标保持为长窗 `23.94% CAGR / -33.61% MaxDD / 0.9555 Sharpe / 30.45 Turnover`，`since_2023_01` 为 `41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`。
- `since_2025_01` 继续是 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `42.85% / minCAGR 23.94% / worstMaxDD -33.61% / meanTurn 31.27`）；周频、双周、月频候选继续全部保留。

## 本轮执行计划（2026-05-06 06:14 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 tracked winners 未较 00:04 记录漂移：`since_2017_01 / since_2020_01 / since_2023_01` 仍是 `hkconnect_path2_theme_fast_weekly`。
- `hkconnect_path2_theme_fast_weekly` 关键指标保持为长窗 `23.94% CAGR / -33.61% MaxDD / 0.9555 Sharpe / 30.45 Turnover`，`since_2023_01` 为 `41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`。
- `since_2025_01` 继续是 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `42.85% / minCAGR 23.94% / worstMaxDD -33.61% / meanTurn 31.27`）；周频、双周、月频候选继续全部保留。

## 本轮执行计划（2026-05-06 00:04 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 继续单独评估 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 锚点，不复用 A 股 Path 2 的 `promo_liqmom_top15` 阈值邻域。
- 重点核对 `hkconnect_path2_theme_fast_weekly` 是否继续占据 robust candidate，并确认周频、双周、月频候选全部保留。
- 本轮五窗口离线回测后，tracked payload 仍为 `as_of=2026-04-30`；Path 2 `since_2017_01 / since_2020_01` winner 从 `hkconnect_path2_theme_monthly` 切到 `hkconnect_path2_theme_fast_weekly`（`23.94% CAGR / -33.61% MaxDD / 0.9555 Sharpe / 30.45 Turnover`）。
- `since_2023_01` 继续是 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 继续是 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `42.85% / minCAGR 23.94% / worstMaxDD -33.61% / meanTurn 31.27`）；周频、双周、月频候选继续全部保留。

## 本轮补充计划与记录（2026-05-05 18:16 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 继续单独评估 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 锚点，不复用 A 股 Path 2 的 `promotion_signal_mode` 结论。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；周频、双周、月频候选继续全部保留，不因月频短窗候选领先而停止高频路线探索。

## 本轮补充计划与记录（2026-05-05 12:14 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 继续单独评估 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 锚点，不复用 A 股 Path 2 的 `midcycle_momentum` 原型。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；周频、双周、月频候选继续全部保留。

## 本轮补充计划与记录（2026-05-05 06:14 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 继续单独评估 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 锚点，不复用 A 股 Path 2 的 confirmation filter 结论。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；周频、双周、月频候选继续全部保留，不因短窗月频候选领先而停止高频路线探索。

## 本轮补充计划与记录（2026-05-05 00:03 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 继续单独评估 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 锚点，不复用 A 股 Path 2 的 ramp 微批量结论。
- 重点核对 `hkconnect_path2_theme_fast_weekly` 是否继续占据 robust candidate，以及周频、双周、月频候选是否全部保留在候选集。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；周频、双周、月频候选继续全部保留。

## 本轮补充计划与记录（2026-05-04 18:07 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 继续单独评估 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 锚点，不复用 A 股 Path 2 的高频单票结论。
- 重点核对 `hkconnect_path2_theme_fast_weekly` 是否继续占据 robust candidate，以及周频、双周、月频候选是否全部保留在候选集。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；周频、双周、月频候选继续全部保留。

## 本轮补充计划与记录（2026-05-04 15:25 CST）

- 继续与港股 Path 1 同批运行五窗口离线回测，并执行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表；港股 Path 2 继续独立于 A 股 Path 2。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）。
- 周频、双周、月频候选继续全部保留，不因短窗月频突破候选领先而停止高频路线探索。

## 本轮补充计划（2026-05-04 06:45 CST）

- 本轮继续与港股 Path 1 同批跑五窗口离线回测，再运行 `scripts/update_hkconnect_artifacts.py` 同步 tracked payload 与图表。
- Path 2 继续单独评估 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 当前锚点，不复用 A 股 Path 2 新增的 `core_theme` 结论。
- 重点核对 `hkconnect_path2_theme_fast_weekly` 是否继续占据 robust candidate，以及短窗月频突破候选是否只保持观察窗领先；周频、双周、月频候选继续全部保留。

### 本轮补充记录（2026-05-04 09:40 CST）

- 重新完成港股五窗口离线回测，并运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；港股 Path 2 继续独立于 A 股 Path 2。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；周频、双周、月频候选继续全部保留，不因短窗月频候选领先而停止高频路线探索。

## 本轮执行计划（2026-05-04）

- 本轮继续单独评估港股 Path 2 的 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 当前锚点结构，不复用 A 股 Path 2 结论。
- 默认比较对象继续包括现有月频、双周与单周港股 Path 2 候选，`since_2026_01` 只作为观察窗。
- 跑完后重点核对 `robust_candidate` 是否仍由 `hkconnect_path2_theme_fast_weekly` 占据，以及 `since_2025_01 / since_2026_01` 是否继续由更高集中月频突破候选领先；不因月频当前胜出而停止高频路线探索。

### 本轮快筛记录（2026-05-04 03:57 CST）

- 重新完成港股五窗口回测，并运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；港股 Path 2 继续独立于 A 股 Path 2。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；周频、双周、月频候选继续全部保留，不因当前短窗月频突破候选领先而停止高频路线探索。

## 本轮执行计划（2026-05-03）

- 本轮继续单独评估港股 Path 2 的 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 当前锚点结构，不复用 A 股 Path 2 结论。
- 默认比较对象继续包括现有月频、双周与单周港股 Path 2 候选，`since_2026_01` 只作为观察窗。
- 跑完后重点核对 `robust_candidate` 是否仍由 `hkconnect_path2_theme_fast_weekly` 占据，以及 `since_2025_01 / since_2026_01` 是否继续由更高集中月频突破候选领先；不因月频当前胜出而停止高频路线探索。

### 本轮快筛记录（2026-05-03 00:16 CST；06:11 CST 复核）

- 重新完成港股五窗口回测，并运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；港股 Path 2 继续独立于 A 股 Path 2。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；周频、双周、月频候选继续全部保留，不因短窗月频突破候选领先而停止高频路线探索。

### 本轮补充（2026-05-03 12:05 CST）

- 再次完成港股五窗口回测，并运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；港股 Path 2 继续独立于 A 股 Path 2。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`，`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`，`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；周频、双周、月频候选继续全部保留，不因月频短窗候选领先而停止高频路线探索。

### 本轮补充（2026-05-03 18:13 CST）

- 再次完成港股五窗口回测，并运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；港股 Path 2 继续独立于 A 股 Path 2。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；周频、双周、月频候选继续全部保留，不因当前短窗月频突破候选领先而停止高频路线探索。

## 本轮执行计划（2026-05-02）

- 本轮继续单独评估港股 Path 2 的 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 当前锚点结构，不复用 A 股 Path 2 结论。
- 默认比较对象继续包括现有月频、双周与单周港股 Path 2 候选，`since_2026_01` 只作为观察窗。
- 跑完后重点核对 `robust_candidate` 是否仍由 `hkconnect_path2_theme_fast_weekly` 占据，以及 `since_2025_01 / since_2026_01` 是否继续由更高集中月频突破候选领先；不因月频当前胜出而停止高频路线探索。

### 本轮快筛记录（2026-05-02）

- 重新完成港股五窗口回测，并运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；港股 Path 2 继续独立于 A 股 Path 2。
- tracked payload 的数据截止日仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）。
- `since_2026_01` 继续只作为观察窗；周频、双周、月频候选继续全部保留，本轮不因短窗月频突破候选领先而停止高频路线探索。

### 本轮补充（2026-05-02 06:07 CST）

- 重新完成港股五窗口回测，并运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；港股 Path 2 继续独立于 A 股 Path 2。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`，`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`，`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；周频、双周、月频候选继续全部保留。

### 本轮补充（2026-05-02 12:10 CST）

- 再次完成港股五窗口回测，并运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；港股 Path 2 继续独立于 A 股 Path 2。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；周频、双周、月频候选继续全部保留，不因当前月频或短窗候选领先而停止高频路线探索。

### 本轮补充（2026-05-02 18:08 CST）

- 再次完成港股五窗口回测，并运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；港股 Path 2 继续独立于 A 股 Path 2。
- tracked payload 仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；周频、双周、月频候选继续全部保留，不因当前月频或短窗候选领先而停止高频路线探索。

## 本轮执行计划（2026-05-01）

- 本轮继续单独评估港股 Path 2 的 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 当前锚点结构，不复用 A 股 Path 2 结论。
- 默认比较对象继续包括现有月频、双周与单周港股 Path 2 候选，`since_2026_01` 只作为观察窗。
- 跑完后重点核对 `robust_candidate` 是否仍由 `hkconnect_path2_theme_fast_weekly` 占据，以及 `since_2025_01 / since_2026_01` 是否继续由更高集中月频突破候选领先。

### 本轮快筛记录（2026-05-01）

- 重新完成港股五窗口回测，并运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；港股 Path 2 继续独立于 A 股 Path 2。
- tracked payload 的数据截止日仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`，`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`，`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）。
- `since_2026_01` 继续只作为观察窗；周频、双周、月频候选继续全部保留，本轮不因月频或短窗候选当前领先而停止高频路线探索。

### 本轮补充（2026-05-01 06:11 CST）

- 再次完成港股五窗口回测与 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；港股 Path 2 结论继续独立于 A 股 Path 2。
- tracked payload 的数据截止日仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）。
- `since_2026_01` 继续只作为观察窗；周频、双周、月频候选继续全部保留，本轮不因短窗月频突破候选领先而停止高频路线探索。

### 本轮补充（2026-05-01 12:11 CST）

- 再次完成港股五窗口回测与 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；港股 Path 2 结论继续独立于 A 股 Path 2。
- tracked payload 的数据截止日仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）。
- `since_2026_01` 继续只作为观察窗，raw leader 仍是 `hkconnect_path2_breakout_concentrated_monthly`（`243.84% CAGR / -1.31% MaxDD / 2.3917 Sharpe / 8.00 Turnover`）；周频、双周、月频候选继续全部保留。

### 本轮补充（2026-05-01 18:14 CST）

- 再次完成港股五窗口回测与 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；港股 Path 2 结论继续独立于 A 股 Path 2。
- tracked payload 的数据截止日仍为 `as_of=2026-04-30`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）。
- `since_2026_01` 继续只作为观察窗；周频、双周、月频候选继续全部保留，本轮不因月频或短窗候选当前领先而停止高频路线探索。

## 本轮执行计划（2026-04-30）

- 本轮继续单独评估港股 Path 2 的 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 当前锚点结构，不复用 A 股 Path 2 结论。
- 默认比较对象继续包括现有月频、双周与单周港股 Path 2 候选，`since_2026_01` 只作为观察窗。
- 跑完后重点核对 `robust_candidate` 是否仍由 `hkconnect_path2_theme_fast_weekly` 占据，以及 `since_2025_01 / since_2026_01` 是否继续由更高集中月频突破候选领先。

### 本轮快筛记录（2026-04-30）

- 重新完成港股五窗口回测，并运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；随后同步运行 live/public 导出。
- 当前 tracked payload 的数据截止日仍为 `as_of=2026-04-24`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`，`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`，`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`。
- `robust_candidate` 继续是 `hkconnect_path2_theme_fast_weekly`（`meanCAGR 40.60% / minCAGR 20.48% / worstMaxDD -33.61% / meanTurn 31.53`），保持高换手鲁棒锚点。
- `since_2026_01` 仍只做观察窗；raw leader 继续为 `hkconnect_path2_breakout_concentrated_monthly`（`361.49% CAGR / -1.31% MaxDD / 2.2491 Sharpe / 7.51 Turnover`），不进入 tracked winners。
- 本轮港股 tracked JSON 与港股对比图重写后没有实质 git diff；公开快照的有效同步来自 A 股 `data_as_of=2026-04-30` 更新，港股信号/换股生效日仍由真实周频或月频评估点决定。

### 本轮补充（2026-04-30 06:35 CST）

- 再次完成港股五窗口回测与 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；tracked JSON 与 Path 2 图表重写后仍无实质 git diff。
- Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`，`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`，`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`，四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`。
- `since_2026_01` 继续只作为观察窗，raw leader 仍为 `hkconnect_path2_breakout_concentrated_monthly`；本轮不因月频当前胜出而移除双周/单周候选。

### 本轮补充（2026-04-30 12:12 CST）

- 再次完成港股五窗口回测与 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`，港股 Path 2 结论仍独立于 A 股 Path 2。
- Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`，`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`，`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`；`since_2026_01` 继续只作为观察窗，当前不因短窗高弹性切换而改写 robust 口径。
- 周频、双周、月频候选继续全部保留；本轮只是确认性重跑，没有因为月频或短窗候选当前领先而停止高频路线探索。

### 本轮补充（2026-04-30 18:16 CST）

- 再次完成港股五窗口回测与 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；tracked payload 的数据截止日推进到 `as_of=2026-04-30`，港股 Path 2 结论仍独立于 A 股 Path 2。
- Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`（`22.32% CAGR / -18.86% MaxDD / 1.1522 Sharpe / 6.62 Turnover`），`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`（`41.78% CAGR / -19.56% MaxDD / 1.3529 Sharpe / 29.55 Turnover`），`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`（`97.56% CAGR / -7.23% MaxDD / 2.3471 Sharpe / 9.05 Turnover`）。
- 四窗口 robust candidate 仍是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `41.33% / minCAGR 20.89% / worstMaxDD -33.61% / meanTurn 31.53`）；`since_2026_01` raw leader 仍是 `hkconnect_path2_breakout_concentrated_monthly`（`243.84% CAGR / -1.31% MaxDD / 2.3917 Sharpe / 8.00 Turnover`）。
- 周频、双周、月频候选继续全部保留；本轮是指标同步与公开/实盘产物刷新，不因月频短窗领先而停止高频路线探索。

## 上轮执行计划（2026-04-29）

- 本轮继续单独评估港股 Path 2 的 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 当前锚点结构，不复用 A 股 Path 2 结论。
- 默认比较对象包括现有月频、双周与单周港股 Path 2 候选，`since_2026_01` 只作为观察窗。
- 跑完后重点核对 `robust_candidate` 是否仍由 `hkconnect_path2_theme_fast_weekly` 占据，以及 `since_2025_01 / since_2026_01` 是否继续由更高集中月频突破候选领先。

### 本轮快筛记录（2026-04-29 12:09 CST）

- 重新完成港股五窗口回测，并运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；tracked JSON 与港股对比图同步到当前缓存口径。
- 当前 tracked payload 的数据截止日仍为 `as_of=2026-04-24`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`，`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`，`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`。
- `robust_candidate` 继续是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `40.60% / minCAGR 20.48% / worstMaxDD -33.61% / meanTurn 31.53`），保持高换手鲁棒锚点。
- `since_2026_01` 仍只做观察窗；当前 raw leader 为 `hkconnect_path2_breakout_concentrated_monthly`（`361.49% CAGR / -1.31% MaxDD / 2.2491 Sharpe / 7.51 Turnover`），不进入 tracked winners。

### 本轮快筛记录（2026-04-29 18:50 CST）

- 重新完成港股五窗口回测，并运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；随后同步运行 live/public 导出。
- 当前 tracked payload 的数据截止日仍为 `as_of=2026-04-24`；Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01` 为 `hkconnect_path2_theme_monthly`，`since_2023_01` 为 `hkconnect_path2_theme_fast_weekly`，`since_2025_01` 为 `hkconnect_path2_breakout_concentrated_monthly`。
- `robust_candidate` 继续是 `hkconnect_path2_theme_fast_weekly`（meanCAGR `40.60% / minCAGR 20.48% / worstMaxDD -33.61% / meanTurn 31.53`），保持高换手鲁棒锚点。
- `since_2026_01` 仍只做观察窗；raw leader 继续为 `hkconnect_path2_breakout_concentrated_monthly`（`361.49% CAGR / -1.31% MaxDD / 2.2491 Sharpe / 7.51 Turnover`），不进入 tracked winners。
- 本轮没有新的窗口赢家，但 `results_hkconnect/**` 与公开快照发生有效同步：公开策略详情的 `data_as_of` 更新到 `2026-04-29`，而周频信号生效日仍保持 `2026-04-24`、月频信号生效日保持 `2026-03-31`。

## 上轮执行计划（2026-04-28）

- 本轮继续单独评估港股 Path 2 的 `theme_monthly / theme_fast_weekly / breakout_concentrated_monthly` 当前锚点结构，不复用 A 股 Path 2 结论。
- 默认比较对象包括现有月频、双周与单周港股 Path 2 候选，`since_2026_01` 只作为观察窗。
- 跑完后重点核对 `robust_candidate` 是否仍由 `hkconnect_path2_theme_fast_weekly` 占据，以及 `since_2025_01 / since_2026_01` 是否继续由更高集中月频突破候选领先。

### 本轮快筛记录（2026-04-28 00:08 CST）

- 港股五窗口回测完成，并已运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；本轮未产生新的港股 tracked JSON 或港股图表 git diff。
- 当前 Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01 / since_2023_01` 为 `hkconnect_path2_theme_monthly`，`since_2025_01` 为 `hkconnect_path2_breakout_monthly`。
- `robust_candidate` 继续是 `hkconnect_path2_equal_elastic_monthly`（meanCAGR `36.01% / minCAGR 17.59% / worstMaxDD -38.60%`）；`since_2026_01` 仍只作为观察窗。

### 本轮快筛记录（2026-04-28 12:04 CST）

- 重新完成港股五窗口回测，并已运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；tracked JSON 与港股图表没有新增 git diff。
- 当前 Path 2 tracked winners 继续维持：`since_2017_01 / since_2020_01 / since_2023_01` 为 `hkconnect_path2_theme_monthly`，`since_2025_01` 为 `hkconnect_path2_breakout_monthly`。
- `robust_candidate` 继续是 `hkconnect_path2_equal_elastic_monthly`（meanCAGR `36.01% / minCAGR 17.59% / worstMaxDD -38.60%`）；`since_2026_01` raw leader 仍只作为观察窗，不进入 tracked winners。

### 本轮快筛记录（2026-04-28 18:29 CST）

- 重新完成港股五窗口回测，并已运行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`；本轮出现新的 Path 2 tracked winner 与 robust 改写。
- 当前 Path 2 tracked winners 改为：`since_2017_01 / since_2020_01` 仍由 `hkconnect_path2_theme_monthly` 占据，`since_2023_01` 切到 `hkconnect_path2_theme_fast_weekly`，`since_2025_01` 切到 `hkconnect_path2_breakout_concentrated_monthly`。
- `robust_candidate` 从 `hkconnect_path2_equal_elastic_monthly` 切到 `hkconnect_path2_theme_fast_weekly`（meanCAGR `40.60% / minCAGR 20.48% / worstMaxDD -33.61%`），收益鲁棒性改善但平均换手升至 `31.53`。
- `since_2026_01` 仍只作为观察窗；当前 raw leader 为 `hkconnect_path2_breakout_concentrated_monthly`（`361.49% CAGR / -1.31% MaxDD / 2.2491 Sharpe / 7.51 Turnover`）。

## 定位
- 独立于当前 A 股 Path 2
- 仅限沪港通标的（当前使用 Tushare `stock_hsgt` 最新可得名单作为静态池）
- 目标：优先冲收益上限，尤其观察 2020 / 2023 窗口能否出现高弹性赢家

## 当前独立候选族
1. 高集中突破（monthly / biweekly / weekly）
2. 高成长主线（monthly / biweekly）
3. 动量 / 等权高弹性（monthly / weekly）

## 本轮迭代执行规则

- 沪港通 `Path 2` 作为**独立于 A 股**的研究线，每轮迭代都要单独评估，不复用 A 股 `scripts/path2_candidate_pass.py` 的 winner 结论。
- 默认回测窗口固定为：
  - `since_2017_01`
  - `since_2020_01`
  - `since_2023_01`
  - `since_2025_01`
  - `since_2026_01`（观察窗）
- 默认比较对象固定为当前港股 `Path 2` 月频 / 双周 / 单周候选集合：
  - 高集中突破与极集中突破
  - 高成长主线与快速主线
  - 等权 / 逆市值高弹性
  - 熊市空仓与风险收缩 sidecar
- 下一轮港股 `Path 2` 的晋级优先顺序固定为：
  1. `since_2020_01` 是否显著改善
  2. `since_2023_01` 是否维持高收益上限
  3. `MaxDD / Turnover` 是否仍在可接受范围
- 重点输出每个候选族的最优代表，并明确列出：
  - `Total Return`
  - `CAGR`
  - `MaxDD`
  - `Sharpe`
  - `Turnover`
- 若港股 `Path 2` 任一窗口赢家发生变化，需同步更新：
  - `results_hkconnect/strategy_comparison_hkconnect.csv`
  - 实盘平台导出层中的沪港通策略注册表
  - README/HISTORY（若当前轮允许更新）

## 当前默认推进结论

- 港股 `Path 2` 当前默认仍优先看：
  - `2020` 窗口能否继续抬高
  - `2023` 窗口能否维持爆发力
- 当前默认锚点已切换为：
  - `hkconnect_path2_theme_monthly`（`2017 / 2020` 窗口）
  - `hkconnect_path2_theme_fast_weekly`（`2023` 窗口与当前四窗口 robust candidate）
  - `hkconnect_path2_breakout_concentrated_monthly`（`2025` 窗口与 `2026` 观察窗 raw leader）
- 双周 / 单周候选继续保留，但当前只作为 sidecar challenger，不因为更高频而自动获得更高优先级。
- 若某候选只强化 `2025 / 2026` 而不能改善 `2020`，默认不作为下一轮主攻方向。

## 当前假设
- 港股高弹性标的对双周 / 单周调仓频率可能更敏感
- 单纯提高频率未必足够，必须和更高集中、更偏突破的信号结合
- 港股回撤天然更大，因此 Path 2 不先追求低回撤，而先追求收益上限

## 近期优先看
- 2020 / 2023 窗口的 CAGR 抬升
- 周频 / 双周频是否只放大换手，还是能真正提高收益上限
- 2026 观察窗是否出现“周频过拟合”

## 已知限制
- 当前不是严格的历史动态沪港通池，而是“最新可得名单静态池”
- 当前没有接入港股财务质量因子，更多依赖动量、突破、流动性与波动
- 若当前 Tushare key 无 `stock_hsgt` 权限，可手工提供 `data_cache/hkconnect/basic/stock_hsgt_manual.csv` 作为静态池输入

## 本轮快筛记录（2026-04-21 18:24）

- 运行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`
- 窗口赢家（按 `CAGR`，来源：`results_hkconnect/strategy_comparison_hkconnect.csv`）：
  - `since_2017_01`：`hkconnect_path2_equal_elastic_monthly`（CAGR `54.13%` / MaxDD `-17.08%` / Sharpe `1.1458`）
  - `since_2020_01`：`hkconnect_path2_equal_elastic_monthly`（CAGR `143.23%` / MaxDD `-12.04%` / Sharpe `1.6228`）
  - `since_2023_01`：`hkconnect_path2_theme_monthly`（CAGR `79.17%` / MaxDD `-1.68%` / Sharpe `3.7272`；该窗口目前实际可交易起点已后移至 `2025`）
  - `since_2025_01`：`hkconnect_path2_theme_monthly`（同上；与 `since_2023_01` 当前等价）
  - `since_2026_01`：观察窗调仓点不足，本轮全部跳过

## 本轮补充（2026-04-21 20:18）

- 重跑 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`：窗口赢家结论不变；`since_2026_01` 仍因调仓点不足全部跳过。

## 本轮补充（2026-04-21 22:20）

- 重跑 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`：窗口赢家结论不变；`since_2026_01` 仍因调仓点不足全部跳过（离线模式回退本地缓存）。

## 本轮补充（2026-04-22）

- 重跑 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`：窗口赢家结论继续不变；`since_2026_01` 仍因调仓点不足全部跳过。
- `hkconnect_path2_equal_elastic_monthly` 继续是 `since_2017_01 / since_2020_01` 赢家：其中 `since_2020_01` 达到 `143.23% CAGR / -12.04% MaxDD / 1.6228 Sharpe / 6.85 Turnover`，仍远高于其余候选。
- `hkconnect_path2_theme_monthly` 继续是 `since_2023_01 / since_2025_01` 赢家：`79.17% CAGR / -1.68% MaxDD / 3.7272 Sharpe / 7.65 Turnover`。
- 当前最接近但仍未改写赢家的挑战者是：
  - `since_2020_01`：`hkconnect_path2_breakout_biweekly`（`65.05% CAGR`，但明显落后于 `equal_elastic_monthly`，且 `Turnover 17.75` 过高）
  - `since_2023_01`：`hkconnect_path2_breakout_monthly`（`67.15% CAGR / -7.72% MaxDD`，仍低于 `theme_monthly`）
- 结论不变：单纯提高频率仍不足以改写港股 Path 2 的主线。下一轮应继续以 `equal_elastic_monthly / theme_monthly` 为锚点，只把双周/单周版本保留为 sidecar challengers。
- 本次再次重跑后，`results_hkconnect/strategy_comparison_hkconnect.csv` 与 `results_hkconnect/tracked_winners_hkconnect.json` 继续完全一致：`equal_elastic_monthly` 仍赢 `2017/2020`，`theme_monthly` 仍赢 `2023/2025`；因此本轮不刷新 README / HISTORY / 港股对比图。
- `2026-04-22 06:27 CST` 再次运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`：缓存回退路径工作正常，`equal_elastic_monthly` 与 `theme_monthly` 仍分别稳住 `2017/2020` 与 `2023/2025` 两组窗口，sidecar challenger 顺位也未变化。
- 当日后续再次重跑后，sidecar challenger 顺位仍未漂移：`since_2020_01` 最接近主线的依旧是 `hkconnect_path2_breakout_biweekly`（但 `65.05% CAGR / 17.75 Turnover` 与主线差距仍过大），`since_2023_01` 则仍是 `hkconnect_path2_breakout_monthly`；因此港股 Path 2 继续不新增候选族。
- 当日后续再次完整重跑 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01` 并同步 `.venv/bin/python scripts/update_hkconnect_artifacts.py` 后，当前缓存基线把港股 Path 2 的 tracked winners 改写为：
  - `since_2017_01 / since_2020_01`：`hkconnect_path2_theme_monthly`（两窗当前都从 `2020-12-01` 起算，`23.15% CAGR / -18.86% MaxDD / 1.1825 Sharpe / 6.64 Turnover`）
  - `since_2023_01`：`hkconnect_path2_theme_biweekly`（`49.30% CAGR / -16.47% MaxDD / 1.5442 Sharpe / 14.46 Turnover`）
  - `since_2025_01`：`hkconnect_path2_theme_biweekly`（`137.82% CAGR / -10.15% MaxDD / 2.5598 Sharpe / 15.28 Turnover`）
  - `robust`：`hkconnect_path2_theme_biweekly`（按四窗口口径应为 `meanCAGR 58.05% / minCAGR 22.54%`；此前 `breakout_monthly` 是把 `since_2026_01` 观察窗误算进去后的 artifact）
- 这意味着此前把 `equal_elastic_monthly` 当成 `2017 / 2020` 主锚点的结论已经失效；在当前缓存口径下，它只剩 `17.12% CAGR / -36.76% MaxDD / 0.7822 Sharpe / 6.47 Turnover`，不再具备主线资格。
- `since_2026_01` 仍只作为观察窗，不进入 tracked winners；当前 Path 2 raw leader 是 `hkconnect_path2_breakout_monthly`，达到 `190.38% CAGR / -4.77% MaxDD / 2.2531 Sharpe / 7.47 Turnover`。下一轮港股 Path 2 应围绕 `theme_monthly / theme_biweekly` 两条主线继续扩原型，并把 `breakout_monthly` 保留为观察窗 leader / 月频突破对照，而不是回到 `equal_elastic_monthly` 旧锚点。
- `2026-04-22 14:30 CST` 再次运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01` 后，又执行 `.venv/bin/python scripts/update_hkconnect_artifacts.py`：当前 tracked winners 继续不变，`theme_monthly` 稳住 `2017 / 2020`，`theme_biweekly` 稳住 `2023 / 2025`，而四窗口 `robust_candidate` 被更正为 `theme_biweekly`。
- 这次重跑也再次确认了 sidecar challenger 顺位：`since_2020_01` 最接近主线的是 `hkconnect_path2_theme_biweekly`（`22.54% CAGR / -29.05% MaxDD / 0.9189 Sharpe / 15.03 Turnover`），而 `since_2023_01 / since_2025_01` 最接近主线的是 `hkconnect_path2_breakout_biweekly`（分别为 `43.97% / 137.81% CAGR`），但它们都没有改写当前 tracked winners。
- 因此本轮港股 `Path 2` 需要同步刷新 README / HISTORY / 港股对比图与 tracked winner 数据；下一轮继续围绕 `theme_monthly / theme_biweekly` 两条主线推进，并把 `breakout_monthly` 留作观察窗 leader / 月频突破对照。

## 本轮补充（2026-04-22 23:27 CST）

- 再次运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01` 后，`results_hkconnect/strategy_comparison_hkconnect.csv` 与 `tracked_winners_hkconnect.json` 的 SHA256 仍分别是 `8052682e474fb53eafb079a49a5bc21033d37d513dcd7705b5eb2538ea28784f` 与 `16f00fb889aafdf838b6793cb8edbb4910e9bc700d8f226f3d764e8e46646eec`；说明本轮没有新的港股 Path 2 artifact 漂移。
- 当前 tracked winners 继续维持：
  - `since_2017_01 / since_2020_01`：`hkconnect_path2_theme_monthly`
  - `since_2023_01 / since_2025_01`：`hkconnect_path2_theme_biweekly`
  - `robust`：`hkconnect_path2_theme_biweekly`
- 当前 sidecar challenger 顺位也没有变化：`since_2020_01` 最接近主线的仍是 `hkconnect_path2_theme_biweekly`，`since_2023_01 / since_2025_01` 最接近主线的仍是 `hkconnect_path2_breakout_biweekly`，而 `since_2026_01` raw leader 继续是 `hkconnect_path2_breakout_monthly`。
- 下一轮继续围绕 `theme_monthly / theme_biweekly` 两条主线推进，把 `breakout_monthly` 只保留为观察窗 leader / 月频突破对照；在 `since_2020_01` 没有出现实质抬升前，不重新打开 `equal_elastic_monthly` 或新增候选族。

## 本轮补充（2026-04-23 01:32 CST）

- 再次运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`，随后执行 `.venv/bin/python scripts/update_hkconnect_artifacts.py`：港股 Path 2 tracked winners 与港股对比图都已按最新 comparison CSV 重写，但赢家本身没有变化。
- 当前 `results_hkconnect/strategy_comparison_hkconnect.csv` 与 `tracked_winners_hkconnect.json` 的 SHA256 仍分别是 `8052682e474fb53eafb079a49a5bc21033d37d513dcd7705b5eb2538ea28784f` 与 `16f00fb889aafdf838b6793cb8edbb4910e9bc700d8f226f3d764e8e46646eec`；因此本轮结论仍是“确认稳定”，不是“出现新 winner”。
- 当前 tracked winners 继续维持：
  - `since_2017_01 / since_2020_01`：`hkconnect_path2_theme_monthly`（`23.15% CAGR / -18.86% MaxDD / 1.1825 Sharpe / 6.64 Turn`）
  - `since_2023_01`：`hkconnect_path2_theme_biweekly`（`49.30% CAGR / -16.47% MaxDD / 1.5442 Sharpe / 14.46 Turn`）
  - `since_2025_01`：`hkconnect_path2_theme_biweekly`（`137.82% CAGR / -10.15% MaxDD / 2.5598 Sharpe / 15.28 Turn`）
  - `robust`：`hkconnect_path2_theme_biweekly`（`meanCAGR 58.05% / minCAGR 22.54%`）
- sidecar challenger 顺位依旧不变：`since_2020_01` 最接近主线的仍是 `hkconnect_path2_theme_biweekly`，而 `since_2023_01 / since_2025_01` 最接近主线的仍是 `hkconnect_path2_breakout_biweekly`；`since_2026_01` raw leader 继续是 `hkconnect_path2_breakout_monthly`（`190.38% CAGR / -4.77% MaxDD / 2.2531 Sharpe / 7.47 Turn`）。
- 下一轮继续围绕 `theme_monthly / theme_biweekly` 两条主线推进，保持 `breakout_monthly` 作为观察窗 leader / 月频突破对照；在 `since_2020_01` 没有实质抬升之前，不新增港股 Path 2 候选族。

## 本轮补充（2026-04-23 03:33 CST）

- 本轮再次运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01` 并执行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`：缓存回退路径继续正常，港股 `Path 2` tracked winners 与 sidecar challenger 顺位没有任何漂移。
- 当前 `results_hkconnect/strategy_comparison_hkconnect.csv` 与 `tracked_winners_hkconnect.json` 的 SHA256 仍分别是 `8052682e474fb53eafb079a49a5bc21033d37d513dcd7705b5eb2538ea28784f` 与 `16f00fb889aafdf838b6793cb8edbb4910e9bc700d8f226f3d764e8e46646eec`；因此本轮港股 `Path 2` 仍然只是确认性重跑，没有新的 artifact 漂移。
- 结论继续维持：
  - `since_2017_01 / since_2020_01`：`hkconnect_path2_theme_monthly`
  - `since_2023_01 / since_2025_01`：`hkconnect_path2_theme_biweekly`
  - `robust`：`hkconnect_path2_theme_biweekly`
- `since_2026_01` raw leader 继续是 `hkconnect_path2_breakout_monthly`；下一轮仍以 `theme_monthly / theme_biweekly` 为港股 `Path 2` 主线，把 `breakout_monthly` 只保留为观察窗突破对照，不新增候选族。

## 本轮补充（2026-04-23 05:29 CST）

- 本轮再次运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01` 并执行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`：缓存回退路径继续正常，港股 `Path 2` 的 tracked winners、`robust_candidate` 与 sidecar challenger 顺位继续完全不变。
- 当前 `results_hkconnect/strategy_comparison_hkconnect.csv` 与 `tracked_winners_hkconnect.json` 的 SHA256 仍分别是 `8052682e474fb53eafb079a49a5bc21033d37d513dcd7705b5eb2538ea28784f` 与 `16f00fb889aafdf838b6793cb8edbb4910e9bc700d8f226f3d764e8e46646eec`；因此这轮港股 Path 2 仍只是确认稳定，而不是新的 winner / artifact 改写。
- 结论继续维持：
  - `since_2017_01 / since_2020_01`：`hkconnect_path2_theme_monthly`
  - `since_2023_01 / since_2025_01`：`hkconnect_path2_theme_biweekly`
  - `robust`：`hkconnect_path2_theme_biweekly`
- `since_2026_01` raw leader 继续是 `hkconnect_path2_breakout_monthly`；下一轮仍以 `theme_monthly / theme_biweekly` 为港股 `Path 2` 主线，把 `breakout_monthly` 只保留为观察窗突破对照，不新增候选族。

## 本轮补充（2026-04-23 19:59 CST）

- 本轮再次运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01` 并执行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py`：缓存回退路径继续正常，但这次不再是纯确认重跑。
- 当前 `results_hkconnect/strategy_comparison_hkconnect.csv` 与 `tracked_winners_hkconnect.json` 的 SHA256 已更新为 `64b36ccb6a6e8e2f2f6aa58f90d7bcaceddfff1c4252add7e9d5312c84567283` 与 `e6a839d2c4315bbe0691ad4d52ddc697ebeb846652d5bc5c2662212e5b9f27b5`；当前 tracked winners 改写为：
  - `since_2017_01 / since_2020_01`：`hkconnect_path2_theme_monthly`（`23.65% CAGR / -18.86% MaxDD / 1.1944 Sharpe / 6.64 Turn`）
  - `since_2023_01`：`hkconnect_path2_theme_biweekly`（`49.09% CAGR / -16.47% MaxDD / 1.5382 Sharpe / 14.46 Turn`）
  - `since_2025_01`：`hkconnect_path2_breakout_biweekly`（`138.42% CAGR / -8.87% MaxDD / 2.1944 Sharpe / 18.58 Turn`）
  - `robust`：`hkconnect_path2_theme_biweekly`（`meanCAGR 57.74% / minCAGR 22.44%`）
- 这意味着 `since_2025_01` 的短窗口 tracked winner 已从 `hkconnect_path2_theme_biweekly` 切换到 `hkconnect_path2_breakout_biweekly`。新 winner 只在短窗口上占优：它同时改善了 `CAGR` 与 `MaxDD`，但 `Sharpe` 仍落后于 `theme_biweekly`，且换手更高，因此本轮只把它晋升为 2025-window tracked winner，不改写四窗口 `robust_candidate`。
- `since_2026_01` raw leader 仍是 `hkconnect_path2_breakout_monthly`，当前来到 `213.86% CAGR / -4.77% MaxDD / 2.4182 Sharpe / 7.47 Turn`。下一轮港股 `Path 2` 继续维持三条线并行：
  - `theme_monthly`：中长窗口锚点（`2017 / 2020`）
  - `theme_biweekly`：中窗口/鲁棒锚点（`2023 / robust`）
  - `breakout_biweekly`：新晋 `2025` 短窗口 winner

## 本轮补充（2026-04-24）

- 本轮再次运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`，随后执行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 与 `./.venv/bin/python scripts/export_live_platform_data.py`：港股 Path 2 的 tracked winners、`robust_candidate` 与实盘导出层都已同步到最新 payload，但赢家本身没有变化。
- 当前 `results_hkconnect/strategy_comparison_hkconnect.csv` 与 `tracked_winners_hkconnect.json` 的 SHA256 分别是 `a35621c7dfce801291e6c2482ef4a17a6071deeeb30a238adee9a34200bf98af` 与 `cc3c4429de9f026db201be9cee185fd388982488606045d104a1a59ddb938b72`；这轮变化主要来自完整 payload 重写和小幅指标漂移，不是新的 winner 改写。
- 当前 tracked winners 继续维持：
  - `since_2017_01 / since_2020_01`：`hkconnect_path2_theme_monthly`（`23.41% CAGR / -18.86% MaxDD / 1.1891 Sharpe / 6.64 Turn`）
  - `since_2023_01`：`hkconnect_path2_theme_biweekly`（`48.66% CAGR / -16.47% MaxDD / 1.5256 Sharpe / 14.46 Turn`）
  - `since_2025_01`：`hkconnect_path2_breakout_biweekly`（`137.32% CAGR / -8.87% MaxDD / 2.1812 Sharpe / 18.58 Turn`）
  - `robust`：`hkconnect_path2_theme_biweekly`（`meanCAGR 57.09% / minCAGR 22.22%`）
- `since_2026_01` raw leader 仍是 `hkconnect_path2_breakout_monthly`，当前为 `197.67% CAGR / -4.77% MaxDD / 2.3069 Sharpe / 7.47 Turn`。下一轮港股 `Path 2` 继续维持 `theme_monthly / theme_biweekly / breakout_biweekly` 三条主线，不新增候选族。

## 本轮补充（2026-04-25）

- 本轮再次运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`，随后执行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 与 `./.venv/bin/python scripts/export_live_platform_data.py`：`trade_calendar` 继续走本地缓存回退路径，但港股 `Path 2` 的 tracked winners 与 sidecar 顺位都没有变化。
- 当前 `results_hkconnect/strategy_comparison_hkconnect.csv` 与 `tracked_winners_hkconnect.json` 的 SHA256 分别是 `893542dd28ae208a115a22d48f19bd1448bf2b30606892a825cb955aed7a3575` 与 `422d42394fa8731e51526973081debb58c6b537174485238018de37110589355`；这轮同样是 `sample_end=2026-04-24` 下的小幅指标漂移同步，不是新的 winner 改写。
- 当前 tracked winners 继续维持：
  - `since_2017_01 / since_2020_01`：`hkconnect_path2_theme_monthly`（`23.33% CAGR / -18.86% MaxDD / 1.1874 Sharpe / 6.64 Turn`）
  - `since_2023_01`：`hkconnect_path2_theme_biweekly`（`48.92% CAGR / -16.47% MaxDD / 1.5334 Sharpe / 14.46 Turn`）
  - `since_2025_01`：`hkconnect_path2_breakout_biweekly`（`136.68% CAGR / -8.87% MaxDD / 2.1734 Sharpe / 18.58 Turn`）
  - `robust`：`hkconnect_path2_theme_biweekly`（`meanCAGR 57.66% / minCAGR 22.70%`）
- `since_2026_01` raw leader 仍是 `hkconnect_path2_breakout_monthly`，当前为 `188.57% CAGR / -4.77% MaxDD / 2.2393 Sharpe / 7.47 Turn`。
- 下一轮港股 `Path 2` 继续维持 `theme_monthly / theme_biweekly / breakout_biweekly` 三条主线，不新增候选族；本轮只把 README / HISTORY 与港股 tracked payload 同步到最新数值。

## 本轮补充（2026-04-26）

- 本轮再次运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`，随后执行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 与 `./.venv/bin/python scripts/export_live_platform_data.py`：缓存回退路径继续正常，港股 `Path 2` 的 tracked winners、`robust_candidate` 与 sidecar 顺位都没有变化。
- 当前 `results_hkconnect/strategy_comparison_hkconnect.csv` 与 `tracked_winners_hkconnect.json` 的 SHA256 分别是 `54097028c3eaea664cb74a26890358c0ff5934a75943a3b0c591655fc4c9efbc` 与 `6ee86d107dc61a23e9b0ef45b839507a34bca7f9a86139c0ee3cb365d0dfe2e8`；这轮同样是 `sample_end=2026-04-24` 下的小幅指标漂移同步，不是新的 winner 改写。
- 当前 tracked winners 继续维持：
  - `since_2017_01 / since_2020_01`：`hkconnect_path2_theme_monthly`（`23.89% CAGR / -18.86% MaxDD / 1.2055 Sharpe / 6.62 Turn`）
  - `since_2023_01`：`hkconnect_path2_theme_biweekly`（`48.92% CAGR / -16.47% MaxDD / 1.5334 Sharpe / 14.46 Turn`）
  - `since_2025_01`：`hkconnect_path2_breakout_biweekly`（`136.68% CAGR / -8.87% MaxDD / 2.1734 Sharpe / 18.58 Turn`）
  - `robust`：`hkconnect_path2_theme_biweekly`（`meanCAGR 57.71% / minCAGR 22.79%`）
- `since_2026_01` raw leader 仍是 `hkconnect_path2_breakout_monthly`，当前为 `188.57% CAGR / -4.77% MaxDD / 2.2393 Sharpe / 7.47 Turn`。下一轮继续维持 `theme_monthly / theme_biweekly / breakout_biweekly` 三条主线，不新增港股候选族；本轮只做 tracked payload、README 港股摘要与港股对比图的 sync-only 刷新。

## 本轮补充（2026-04-27）

- 本轮再次运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`，随后执行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 与 `./.venv/bin/python scripts/export_live_platform_data.py`：缓存回退路径继续正常，这次同步的重点是把主分支里误写成 `2026-04-30` 月频锚点的 `Path 2` 结论纠回当前真实缓存口径。
- 当前 `results_hkconnect/strategy_comparison_hkconnect.csv` 与 `tracked_winners_hkconnect.json` 的 SHA256 分别是 `54097028c3eaea664cb74a26890358c0ff5934a75943a3b0c591655fc4c9efbc` 与 `6ee86d107dc61a23e9b0ef45b839507a34bca7f9a86139c0ee3cb365d0dfe2e8`；当前 tracked winners 继续维持：
  - `since_2017_01 / since_2020_01`：`hkconnect_path2_theme_monthly`（`23.89% CAGR / -18.86% MaxDD / 1.2055 Sharpe / 6.62 Turn`）
  - `since_2023_01`：`hkconnect_path2_theme_biweekly`（`48.92% CAGR / -16.47% MaxDD / 1.5334 Sharpe / 14.46 Turn`）
  - `since_2025_01`：`hkconnect_path2_breakout_biweekly`（`136.68% CAGR / -8.87% MaxDD / 2.1734 Sharpe / 18.58 Turn`）
  - `robust`：`hkconnect_path2_theme_biweekly`（`meanCAGR 57.71% / minCAGR 22.79%`）
- 这意味着当前港股 `Path 2` 的默认锚点并没有回到月频全覆盖，而是继续保持 `theme_monthly / theme_biweekly / breakout_biweekly` 的分工结构；`since_2026_01` raw leader 仍是 `hkconnect_path2_breakout_monthly`（`188.57% CAGR / -4.77% MaxDD / 2.2393 Sharpe / 7.47 Turn`）。
- 下一轮港股 `Path 2` 继续维持 `theme_monthly / theme_biweekly / breakout_biweekly` 三条主线，不新增港股候选族，也不把 `biweekly / weekly` 从当前 tracked winner 结构中移除。

## 本轮补充（2026-04-27 09:08 CST）

- 本轮再次运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`，随后执行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 与 `./.venv/bin/python scripts/export_live_platform_data.py`：`trade_calendar` 在线更新依旧失败，但离线缓存已经把港股 Path 2 payload 真正推进到 `sample_end=2026-04-30`。
- 当前 `results_hkconnect/strategy_comparison_hkconnect.csv` 与 `tracked_winners_hkconnect.json` 的 SHA256 已更新为 `83885b39cb11f568d0ce2772e4cbaa9a0c6c1b62c089127e89eb39bbba12ceed` 与 `d5d3bc0cf9a03aeb713d76efd76d2687be6d0d47f65f784dcd12734bf1062d4f`；这意味着上一条“纠回 2026-04-24 月频锚点”的结论已被新的月末缓存扩展覆盖。
- 当前 tracked winners 已改写为：
  - `since_2017_01 / since_2020_01 / since_2023_01`：`hkconnect_path2_theme_monthly`
  - `since_2025_01`：`hkconnect_path2_breakout_monthly`
  - `robust`：`hkconnect_path2_theme_monthly`
- 关键指标同步为：
  - `since_2020_01`：`22.79% CAGR / -18.86% MaxDD / 1.1654 Sharpe / 6.62 Turn`
  - `since_2023_01`：`32.43% CAGR / -16.07% MaxDD / 1.4541 Sharpe / 6.01 Turn`
  - `since_2025_01`：`99.22% CAGR / -7.72% MaxDD / 2.6848 Sharpe / 8.62 Turn`
  - `robust_candidate`：`hkconnect_path2_theme_monthly`（`meanCAGR 38.73% / minCAGR 22.79%`）
- 这说明在样本真正推进到 `2026-04-30` 后，`theme_biweekly / breakout_biweekly` 的 tracked 结构不再成立；下一轮港股 `Path 2` 继续以 `theme_monthly` 作为中长窗口与鲁棒锚点，把 `breakout_monthly` 保留为 `since_2025_01 / since_2026_01` 的短窗口与观察窗 leader，`biweekly / weekly` 版本降回 challenger，不新增候选族。

## 本轮补充（2026-04-27 18:09 CST）

- 本轮在主工作树直接运行 `./.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`，随后执行 `./.venv/bin/python scripts/update_hkconnect_artifacts.py` 与 `./.venv/bin/python scripts/export_live_platform_data.py`。这次回测把港股 Path 2 摘要从 stale `2026-04-30` 文案纠回当前真实 tracked payload：`as_of=2026-04-24`，月频样本止于 `2026-03-31`。
- 当前 Path 2 tracked winners 为：
  - `since_2017_01 / since_2020_01 / since_2023_01`：`hkconnect_path2_theme_monthly`
  - `since_2025_01`：`hkconnect_path2_breakout_monthly`
  - `robust`：`hkconnect_path2_equal_elastic_monthly`
- 关键指标同步为：
  - `since_2020_01`：`21.17% CAGR / -18.86% MaxDD / 1.1011 Sharpe / 6.64 Turn`
  - `since_2023_01`：`29.77% CAGR / -16.07% MaxDD / 1.3587 Sharpe / 6.04 Turn`
  - `since_2025_01`：`94.85% CAGR / -7.72% MaxDD / 2.5222 Sharpe / 8.65 Turn`
  - `robust_candidate`：`hkconnect_path2_equal_elastic_monthly`（`meanCAGR 36.01% / minCAGR 17.59% / worstMaxDD -38.60%`）
- `since_2026_01` 仍只做观察窗：当前 raw leader 是 `hkconnect_path2_breakout_monthly`（`197.40% CAGR / -4.77% MaxDD / 1.6881 Sharpe / 7.10 Turn`）。下一轮继续以 `theme_monthly` 作为中长窗口锚点、`breakout_monthly` 作为短窗口/观察窗锚点，`equal_elastic_monthly` 只作为 robust payload 的当前胜出者保留；不新增港股候选族。
## 本轮执行计划（2026-06-01 16:23 CST）

- 上一轮候选/结果摘要：上一轮 `elasticity_cost_control` focus 下建议若严格 inverse-elastic 仍有响应，则测试 `hkconnect_path2_inverse_elastic_monthly_cost_guard_v14_terminal`；本轮按 rotation 先跑该严格终端确认。
- 本轮候选 ID：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v14_terminal`。增量命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_inverse_elastic_monthly_cost_guard_v14_terminal`。
- 五窗口结果：CAGR 为 `11.20% / 10.43% / 10.48% / 51.42% / 22.87%`，最大回撤为 `-36.59% / -36.59% / -30.76% / -11.97% / -11.96%`，换手为 `4.41x / 4.28x / 4.96x / 5.73x / 6.50x`。
- 结论：v14 只保留短窗弹性，中长窗远弱于 `theme_monthly_cost_control` 与现有 Path 2 tracked winners；`update_hkconnect_artifacts.py` 后 Path 2 window winner 与 robust candidate 均未改变。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> high_return_monthly`，说明 strict inverse-elastic 线暂时降级。下一轮第一候选建议转回主题/月频高收益线：`hkconnect_path2_theme_monthly_cost_control_v16_breakout_overlay`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_cost_control_v16_breakout_overlay`。

## 本轮执行计划（2026-06-02 22:30 CST）

- 上一轮候选/结果摘要：上一轮 strict inverse-elastic v14 中长窗弱，本轮仍做一次更终端的 v15 检查，确认该线是否彻底降级；同时最终 focus 已转向 `high_return_monthly`。
- 本轮候选 ID：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v15_terminal`。增量命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_inverse_elastic_monthly_cost_guard_v15_terminal`。
- 五窗口结果：CAGR 为 `10.01% / 8.90% / 7.47% / 45.75% / 12.86%`，最大回撤为 `-40.62% / -40.62% / -33.02% / -12.23% / -12.60%`，换手为 `4.27x / 4.18x / 4.84x / 5.50x / 6.44x`。
- 结论：v15 比 v14 更弱，中长窗和 2026 均不接近 `theme_monthly_cost_control` 或 `breakout_concentrated_monthly`；`update_hkconnect_artifacts.py` 后 Path 2 window winner 与 robust candidate 均未改变。strict inverse-elastic 暂归档为失败参照，不再连续追加终端小变体。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> high_return_monthly`。下一轮第一候选建议回到主题月频高收益线：`hkconnect_path2_theme_monthly_cost_control_v20_breakout_reconfirm`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_cost_control_v20_breakout_reconfirm`。

## 本轮执行计划（2026-06-03 12:10 CST）

- 上一轮候选/结果摘要：上一轮 strict inverse-elastic v15 已确认降级。本轮把开局 `biweekly_breakout` 映射为失败支线，不重启普通 breakout，改回主题月频高收益修复池，注册 `v20_2023_repair`。
- 本轮候选 ID：`hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v20_2023_repair`。增量命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v20_2023_repair`。
- 五窗口结果：CAGR 为 `21.70% / 27.10% / 28.44% / 57.26% / 65.60%`，最大回撤为 `-18.22% / -15.91% / -14.59% / -9.36% / -6.98%`，换手为 `5.21x / 5.18x / 5.28x / 5.52x / 5.20x`。
- 结论：v20 比 strict inverse-elastic 显著可交易，但 2023 仍未突破 `30%`，且低于 `theme_monthly_cost_control` robust；`update_hkconnect_artifacts.py` 后 Path 2 window winner、robust candidate 和 tracked payload 均未改变。候选池未触发 HK explore cap evict。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> elasticity_cost_control`。下一轮第一候选建议只做一个更温和的 equal-elastic 成本控制复核：`hkconnect_path2_equal_elastic_monthly_cost_guard_v16_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v16_repair`；若仍弱，停止该 focus 并回到主题月频。

## 本轮执行计划（2026-06-03 10:35 CST）

- 上一轮候选/结果摘要：上一轮 v20 主题月频可交易但没有突破 robust，本轮仍按 `elasticity_cost_control` 做一次 strict inverse-elastic 终端复核，确认该线是否需要继续降级。
- 本轮候选 ID：`hkconnect_path2_inverse_elastic_monthly_cost_guard_v16_terminal`。增量命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_inverse_elastic_monthly_cost_guard_v16_terminal`。
- 五窗口结果：CAGR 为 `9.48% / 8.32% / 6.10% / 38.78% / 1.91%`，最大回撤为 `-38.86% / -38.86% / -31.81% / -12.82% / -13.17%`，换手为 `4.18x / 4.13x / 4.85x / 5.57x / 6.44x`。
- 结论：v16 明显弱于 v15 和主题月频修复线，strict inverse-elastic 终端线确认失败；`update_hkconnect_artifacts.py` 后 HK Path 2 window winner、robust candidate 与 tracked payload 均未改变。候选池未触发 HK explore cap evict。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> biweekly_breakout`。下一轮先不要重启普通高换手 breakout，建议测试带成本/确认的主题双周突破：`hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v21_breakout_repair`。

## 本轮执行计划（2026-06-04 04:18 CST）

- 上一轮候选/结果摘要：上一轮 strict inverse-elastic v16 终端线确认失败，下一步原建议主题双周突破。但本轮新增预算优先给 HK Path1 与 Path4/6/7 扩展线；Path 2 本轮完成巡检、保留下一轮候选，不新增回测。
- 巡检结果：最终 guard 显示 HK 全候选 `246/246 complete`，Path 2 stagnation 仍高达 `241`，focus 为 `elasticity_cost_control`。`update_hkconnect_artifacts.py` 后 Path 2 window winner 与 robust candidate 未改变，当前 robust 仍为 `hkconnect_path2_theme_monthly_cost_control`，`since_2025_01` winner 仍由 `hkconnect_path2_breakout_concentrated_monthly` 占据。
- 本轮候选设计但未回测：`hkconnect_path2_equal_elastic_monthly_cost_guard_v17_repair`，目标是最后一次用更温和 equal-elastic 成本控制复核 elasticity focus，而不是继续 strict inverse-elastic 终端线。未回测原因：本轮 HK 新增执行预算已投给 Path1、Path4、Path6、Path7，共 4 个 strategy ids。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> elasticity_cost_control`。下一轮首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v17_repair`；若仍不能接近 `theme_monthly_cost_control`，停止 elasticity 线，回到主题月频/双周高收益候选。

## 本轮执行计划（2026-06-08 06:05 CST）

- 上一轮候选/结果摘要：上一轮 Path 2 的 elasticity 小修未改善，本轮按 HK 配额给 Path 2 一个低换手质量/流动性/月频动量原型，避免继续只扩主题高收益线。
- 本轮候选 ID：`hkconnect_path2_quality_liquidity_momentum_monthly_v1`。增量命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v1`。
- 五窗口结果：CAGR 为 `20.91% / 24.71% / 30.87% / 31.84% / -9.84%`，最大回撤为 `-15.70% / -11.34% / -11.08% / -11.70% / -10.80%`，换手为 `3.04x / 2.93x / 2.87x / 3.67x / 4.19x`。
- 结论：v1 风险调整和换手优于许多高收益线，但 2025/2026 不足，未改写 HK Path 2 window winner、robust candidate 或 tracked payload。最终 guard 给出 `hkconnect_path2 -> biweekly_breakout`，说明下一轮应回到高收益突破修复池。
- 下一轮 focus：下一轮第一候选建议 `hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair`。

## 本轮执行计划（2026-06-08 12:13 CST）

- 上一轮候选/结果摘要：上一轮质量/流动性月频 v1 风险调整较稳但 2025/2026 不足；本轮回到 `biweekly_breakout`，确认主题双周成本守门修复线。
- 本轮候选 ID 与命令：`hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair`。命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v25_breakout_repair`。
- 五窗口结果：CAGR `21.83% / 24.46% / 18.78% / 28.67% / -2.45%`，最大回撤 `-27.88% / -27.88% / -21.57% / -17.39% / -8.65%`，换手 `13.78x / 13.09x / 13.40x / 16.89x / 16.57x`。
- 结论：v25 双周突破没有修复 2023/2026，且换手显著高于现有月频 robust；HK Path 2 window winner、robust candidate 与 tracked payload 均未改变。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> elasticity_cost_control`。第一候选建议 `hkconnect_path2_equal_elastic_monthly_cost_guard_v18_terminal_check`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v18_terminal_check`；若仍弱，再停止 elasticity 线。

## 本轮执行计划（2026-06-08 17:37 CST）

- 上一轮候选/结果摘要：上一轮要求用 `v18_terminal_check` 终止确认 elasticity 线；本轮按计划执行，验证是否仍弱于主题月频 robust。
- 本轮候选 ID 与命令：`hkconnect_path2_equal_elastic_monthly_cost_guard_v18_terminal_check`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v18_terminal_check`。
- 五窗口结果：CAGR `12.55% / 12.58% / 9.82% / 49.26% / 10.65%`，最大回撤 `-37.41% / -37.41% / -33.80% / -10.59% / -8.91%`，换手 `5.01x / 4.93x / 5.52x / 6.30x / 7.28x`。
- 结论：v18_check 中长窗继续弱，elasticity 线终端确认失败；HK Path 2 window winner、robust candidate 与 tracked payload 未改变。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> biweekly_breakout`。下一轮回到主题双周突破但加换手约束：`hkconnect_path2_theme_biweekly_cost_guard_v26_turnover_cap_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v26_turnover_cap_repair`。

## 本轮执行计划（2026-06-08 23:27 CST）

- 上一轮候选/结果摘要：上一轮 elasticity 终端确认失败；本轮改用质量/流动性/动量月频 v2，目标是降低换手并改善 2020/2023 风险调整收益。
- 本轮候选 ID 与命令：`hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard`。
- 五窗口结果：CAGR `20.84% / 25.16% / 30.57% / 33.35% / -5.55%`，最大回撤 `-19.39% / -10.34% / -10.34% / -11.10% / -9.88%`，换手 `2.98x / 2.84x / 2.78x / 3.49x / 4.09x`。
- 结论：v2 风险调整和换手优于很多突破线，但 2026 仍负且未改写 HK Path 2 winner/robust/tracked payload。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> high_return_monthly`。下一轮第一候选建议把 v2 的低回撤结构与高收益月频做组合：`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`，首条命令为 `.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`。

## 本轮执行计划（2026-06-09 04:20 CST）

- 上一轮候选/结果摘要：上一轮 v2 质量/流动性月频风险调整较稳但短窗不足；本轮按 high_return_monthly focus 把高收益月频与质量/流动性信号合并，检查能否保住 2023/2025 且降低回撤。
- 本轮候选 ID 与命令：`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；实际命令见 HK Path 1 本轮合并命令，使用五窗口 `--only-strategy-ids` 覆盖。
- 五窗口结果：CAGR `21.28% / 24.26% / 34.65% / 33.97% / -9.21%`，最大回撤 `-13.63% / -11.58% / -11.58% / -11.69% / -9.89%`，换手 `3.14x / 3.02x / 3.00x / 3.96x / 4.17x`。
- 结论：v27 明显改善回撤和 2023 风险调整，`update_hkconnect_artifacts.py` 与 `tracked_active` 同步后把 HK Path 2 `since_2023_01` window winner 切到本轮 v27；2017/2020 winner、2025/2026 短窗 winner 与 robust candidate 仍未改变。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> high_return_monthly` 且状态为 `continue`。下一轮第一候选建议在 v27 基础上做年内修复：`hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair`。

## 本轮执行计划（2026-06-09 20:05 CST）

- 上一轮候选/结果摘要：上一轮 v27 把 HK Path 2 `since_2023_01` window winner 切到高收益月频质量/流动性线；本轮在 v27 基础上做年内修复 v28，目标是保住 2023 风险调整并改善 2026。
- 本轮候选 ID 与命令：`hkconnect_path2_high_return_monthly_quality_liquidity_v28_ytd_repair`；实际 HK 合并命令见 HK Path 1 本轮记录。
- 五窗口结果：CAGR `20.45% / 23.66% / 32.21% / 33.49% / -8.69%`，最大回撤 `-14.91% / -11.17% / -11.17% / -11.56% / -10.74%`，换手 `3.05x / 2.93x / 2.86x / 3.65x / 4.23x`。
- 结论：v28 仍有较好的 2023 风险调整，但低于 v27 的 2023 winner，且 2026 仍负；HK Path 2 window winner、robust candidate 与 tracked payload 未改变，`high_return_monthly` focus 继续。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> high_return_monthly`。下一轮第一候选建议 `hkconnect_path2_high_return_monthly_quality_liquidity_v29_ytd_recovery_guard`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v29_ytd_recovery_guard`；若 v29 仍不能修复 2026，应转回主题月频 robust 而不是继续小修。

## 本轮执行计划（2026-06-09 22:26 CST）

- 上一轮候选/结果摘要：上一轮 v28 未修复 2026；本轮最终 guard 开局后 rotation 指向 `biweekly_breakout`，因此改用主题双周突破加换手约束，而不是继续 high-return monthly 小修。
- 本轮候选 ID 与命令：`hkconnect_path2_theme_biweekly_cost_guard_v29_breakout_turnover_cap`；实际 HK 合并命令使用五窗口 `--only-strategy-ids <three_hk_new_ids>` 覆盖。
- 五窗口结果：CAGR `19.29% / 20.67% / 16.09% / 31.78% / -8.31%`，最大回撤 `-28.10% / -28.10% / -20.10% / -15.85% / -10.15%`，换手 `12.35x / 11.92x / 12.47x / 15.96x / 15.42x`。
- 结论：v29 双周突破仍未修复 2023/2026，且换手远高于月频 robust；HK Path 2 window winner、robust candidate 与 tracked payload 未改变。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> biweekly_breakout`。下一轮若继续该 focus，只做一次更硬的低换手/更宽持仓确认：`hkconnect_path2_theme_biweekly_cost_guard_v30_breakout_lowturn_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v30_breakout_lowturn_repair`；若仍弱，转回 `theme_monthly_cost_control` robust。

## 本轮执行计划（2026-06-10 04:41 CST）

- 上一轮候选/结果摘要：上一轮主题双周突破换手过高；本轮按 `elasticity_cost_control` 只做一次等权弹性月频成本守门的 terminal check，验证是否还有保留价值。
- 本轮候选 ID 与命令：`hkconnect_path2_equal_elastic_monthly_cost_guard_v19_terminal_check`；实际 HK 合并命令使用五窗口 `--only-strategy-ids` 覆盖。
- 五窗口结果：CAGR `10.37% / 10.09% / 8.42% / 44.92% / 8.23%`，最大回撤 `-38.59% / -38.59% / -33.28% / -11.33% / -9.74%`，换手 `4.79x / 4.71x / 5.36x / 6.26x / 7.07x`。
- 结论：elastic 月频仍有 2025 弹性但长窗回撤过深，未改变 HK Path 2 winner/robust/tracked；该族下一轮不应继续扩。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> elasticity_cost_control`。该 focus 映射为“停止扩弹性、转回月频主题成本线”。第一候选为 `hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`。

## 本轮执行计划（2026-06-10 10:40 CST）

- 上一轮候选/结果摘要：上一轮 elastic terminal check 失败，本轮按计划回到 high-return monthly + 质量/流动性线做 YTD recovery guard。
- 本轮候选 ID 与命令：`hkconnect_path2_high_return_monthly_quality_liquidity_v30_ytd_recovery_guard`；实际 HK 合并命令使用五窗口 `--only-strategy-ids` 覆盖。
- 五窗口结果：CAGR `20.36% / 24.25% / 30.68% / 35.29% / -5.21%`，最大回撤 `-19.47% / -9.94% / -9.94% / -10.17% / -9.69%`，换手 `3.01x / 2.87x / 2.79x / 3.48x / 4.07x`。
- 结论：v30 维持良好的 2020/2023 风险调整，但未超过既有 `v27_cost_guard` 的 2023 winner，也未修复 2026；HK Path 2 window winner、robust candidate 与 tracked payload 未改变。public snapshot 同步时旧 `hkconnect_path2_quality_liquidity_momentum_monthly_v2_cost_guard` detail 被移出公开集合。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> biweekly_breakout`。下一轮第一候选建议只做低换手主题双周突破复核：`hkconnect_path2_theme_biweekly_cost_guard_v31_breakout_lowturn_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v31_breakout_lowturn_repair`；若仍高换手且 2026 为负，回到月频 robust。

## 本轮执行计划（2026-06-10 16:31 CST）

- 上一轮候选/结果摘要：上一轮计划的双周突破 v31 因本轮 guard 轮换为 `elasticity_cost_control` 暂缓；本轮只做一次 equal-elastic 月频 terminal check，确认该族是否仍有保留价值。
- 本轮候选 ID 与命令：`hkconnect_path2_equal_elastic_monthly_cost_guard_v20_terminal_check`；路径首命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v20_terminal_check`。
- 五窗口结果：CAGR `10.41% / 9.92% / 8.38% / 43.65% / 0.75%`，最大回撤 `-37.81% / -37.81% / -31.74% / -11.68% / -11.60%`，换手 `4.58x / 4.50x / 5.19x / 6.04x / 6.97x`。
- 结论：v20 仍只有短窗弹性，2017/2020/2023 回撤过深；HK Path2 window winner、robust candidate 与 tracked payload 未改变。该结果支持停止 equal-elastic 小修。
- 下一轮 focus：最终 guard 仍给出 `hkconnect_path2 -> elasticity_cost_control`，这里映射为“停止扩弹性、回到月频质量/流动性修复”。下一轮第一候选建议 `hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`。

## 本轮执行计划（2026-06-11 05:45 CST）

- 上一轮候选/结果摘要：上一轮 equal-elastic terminal check 失败；本轮回到 high-return monthly + 质量/流动性 YTD recovery guard，目标是保住 2023 风险调整并尝试修复 2026。
- 本轮候选 ID 与命令：`hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`；实际 HK 合并命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <seven_hk_incremental_ids>`。
- 五窗口结果：CAGR `19.15% / 23.28% / 29.49% / 30.95% / -7.55%`，最大回撤 `-21.93% / -10.61% / -10.61% / -10.84% / -9.51%`，换手 `2.87x / 2.75x / 2.74x / 3.41x / 4.00x`。
- 结论：v31 低回撤属性仍在，但 2023 低于既有 v27 winner，2026 仍负；HK Path2 window winner、robust candidate 与 tracked payload 未改变。最终 guard 给出 `hkconnect_path2 -> biweekly_breakout / rotate`。
- 下一轮 focus：下一轮第一候选建议只做一次低换手主题双周突破复核：`hkconnect_path2_theme_biweekly_cost_guard_v31_breakout_lowturn_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_cost_guard_v31_breakout_lowturn_repair`；若仍高换手且 2026 为负，回到月频 robust。

## 本轮执行计划（2026-06-11 16:10 CST）

- 上一轮候选/结果摘要：上一轮留下低换手主题双周突破 `v31_breakout_lowturn_repair`；本轮按 HK Path 2 独立候选执行，不与 A股 Path 2 或 Path 4 共用结论。
- 本轮候选 ID 与命令：`hkconnect_path2_theme_biweekly_cost_guard_v31_breakout_lowturn_repair`；实际命令与 HK Path1/3 合并为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <three_hk_path1_2_3_ids>`。
- 五窗口结果：CAGR `18.04% / 19.31% / 15.39% / 34.23% / -6.09%`，最大回撤 `-24.51% / -24.51% / -21.82% / -16.43% / -9.25%`，换手 `11.66x / 11.31x / 11.95x / 15.36x / 15.03x`。
- 结论：v31 仍是高换手且 2023/2026 不足，未改变 HK Path 2 window winner、robust candidate 或 tracked payload；`update_hkconnect_artifacts.py` 已同步 comparison。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> elasticity_cost_control`。由于 equal-elastic 族前几轮 terminal check 失败，下一轮只允许一次更硬成本终端确认：`hkconnect_path2_equal_elastic_monthly_cost_guard_v21_terminal_check`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v21_terminal_check`；若仍弱，停止扩 elastic 并回到月频 robust。

## 本轮执行计划（2026-06-25 21:16 CST）

- 上一轮候选/结果摘要：本轮 HK Path 2 独立新增双周质量/流动性突破回踩 `v43_lowdraw_retest`，目标是修复 2025 弹性后观察 2026 与回撤，不与 A股 Path 2 或 Path 4 共用结论。
- 本轮候选 ID 与命令：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v43_lowdraw_retest`；实际命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v43_lowdraw_retest,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v31_ytd_repair`。
- 五窗口结果：CAGR `12.85% / 12.37% / 9.48% / 50.41% / 11.38%`，最大回撤 `-34.79% / -34.79% / -26.55% / -13.82% / -7.33%`，换手 `7.33x / 7.12x / 7.48x / 9.09x / 8.53x`。
- 结论：v43 2025 弹性足够，但长中窗回撤过深、2023 不足，未改变 HK Path 2 window winner、robust candidate 或 tracked payload。最终 guard 给出 `hkconnect_path2 -> rotate / biweekly_breakout`。
- 下一轮 focus：下一候选应继续 biweekly breakout 但降低换手和回撤：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v44_lowturn_confirmation`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v44_lowturn_confirmation`。

## 本轮执行计划（2026-06-26 09:46 CST）

- 上一轮候选/结果摘要：上一轮 HK Path 2 v43 有 2025 弹性但长中窗回撤太深；本轮新增 `v44_lowturn_confirmation`，继续保持 HK Path 2 独立研究线，不与 A股 Path 2 或 A股 Path 4 共用结论。
- 本轮候选 ID 与命令：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v44_lowturn_confirmation`；增量命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v44>,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v44_lowturn_confirmation,<hk_path3_v21>`。
- 五窗口结果：CAGR `12.29% / 11.64% / 7.91% / 49.18% / 10.06%`，最大回撤 `-38.49% / -38.49% / -29.20% / -14.90% / -7.84%`，换手 `7.06x / 6.91x / 7.33x / 8.64x / 8.32x`。
- 结论：v44 相对 v43 保留短窗正收益，但 2017/2020/2023 回撤仍过深，未改变 HK Path 2 window winner、robust candidate 或 tracked payload；robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> elasticity_cost_control`。由于 equal-elastic 族历史 terminal check 多次失败，下一轮只允许一次更硬成本终端确认或转回月频 robust；第一候选设计为 `hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control`。

## 本轮执行计划（2026-06-26 20:46 CST）

- 上一轮候选/结果摘要：上一轮留下 equal-elastic terminal check，本轮执行 `v45_elasticity_cost_control`，继续保持 HK Path 2 独立于 A股 Path 2 与 A股 Path 4。
- 本轮候选 ID 与命令：`hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control`；实际命令与 HK Path1/3 合并为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_quality_momentum_weekly_overlay_v45_monthly_weekly_repair,hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v22_cost_stress`。
- 五窗口结果：CAGR `7.95% / 7.62% / 6.50% / 39.76% / 7.81%`，最大回撤 `-38.74% / -38.74% / -31.20% / -12.50% / -12.16%`，换手 `4.00x / 3.98x / 4.69x / 5.41x / 6.14x`。
- 结论：v45 保留 2025/2026 正收益，但长中窗回撤过深，未改变 HK Path 2 window winner、robust candidate 或 tracked payload；robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。equal-elastic 族继续不适合作为下一轮主线。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> biweekly_breakout`。下一轮第一候选建议不要继续 equal-elastic terminal check，改回双周突破但用更硬低换手确认：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v46_lowturn_confirmation`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v46_lowturn_confirmation`。

## 本轮执行计划（2026-06-27 07:44 CST）

- 上一轮候选/结果摘要：上一轮留下 `v46_lowturn_confirmation`，本轮执行双周质量/流动性突破低换手确认；继续保持 HK Path 2 独立于 A股 Path 2 与 A股 Path 4。
- 本轮候选 ID 与命令：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v46_lowturn_confirmation`；实际命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v46_lowturn_confirmation,hkconnect_path4_quality_momentum_monthly_lowdraw_v36_quality_momentum,hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v18_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure`。
- 五窗口结果：CAGR `11.77% / 10.95% / 6.86% / 47.12% / 13.23%`，最大回撤 `-39.55% / -39.55% / -30.06% / -14.60% / -7.99%`，Sharpe `0.6024 / 0.5416 / 0.3873 / 1.6333 / 0.8610`。
- 结论：v46 保留短窗正收益，但长中窗回撤继续过深，未改变 HK Path 2 window winner、robust candidate 或 tracked payload；robust 仍为 `hkconnect_path2_theme_monthly_cost_control`。本轮没有 HK Path2 evict。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> elasticity_cost_control`，但 equal-elastic 族历史 terminal check 多次失败；下一轮只允许一次更硬成本终端确认，若仍弱则停止扩 elastic 并回到月频 robust。候选为 `hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal`。

## 本轮执行计划（2026-07-02 07:00 CST）

- 上一轮候选/结果摘要：上一轮要求停止无效 equal-elastic 小修或只做一次硬成本终端确认；本轮最终 focus 转为 `high_return_monthly`，但新增候选选择了双周质量/流动性突破的 `elasticity_cost_control` 版本，目标是复核高弹短窗能否在低风险/更宽持仓下保留收益。
- 本轮候选 ID 与命令：`hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v51_elasticity_cost_control`；成功命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v51_elasticity_cost_control,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`。
- 五窗口结果：CAGR `12.12% / 10.30% / 7.23% / 36.62% / -0.50%`，最大回撤 `-36.51% / -36.51% / -28.03% / -14.02% / -9.40%`，Sharpe `0.6257 / 0.5262 / 0.3996 / 1.3537 / 0.0433`，换手 `5.92x / 5.84x / 6.33x / 7.75x / 6.94x`。
- 结论：v51 仍是短窗有弹性、长中窗回撤过深，未改变 HK Path2 window winner、robust candidate 或 tracked payload；robust 仍为 `hkconnect_path2_theme_monthly_cost_control`，mean CAGR `40.48%`、min CAGR `24.44%`。本轮没有 HK Path2 evict。
- 下一轮 focus：最终 guard 给出 `hkconnect_path2 -> high_return_monthly`。下一轮第一候选建议暂停双周突破和 equal-elastic terminal check，回到月频高收益质量/流动性修复：`hkconnect_path2_high_return_monthly_quality_liquidity_v52_high_return_ytd_guard`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v52_high_return_ytd_guard`。

## 本轮执行计划（2026-07-03 07:23 CST）

- 上一轮候选/结果摘要：上一轮留下 `hkconnect_path2_high_return_monthly_quality_liquidity_v52_high_return_ytd_guard`；本轮没有执行该新增 id，原因是候选未在当前 HK 可执行集合注册。Path2 仍独立于 A股 Path2/Path4，不共用结论。
- 本轮候选 ID 与命令：本轮无新增 HK Path2 回测；完成 `tracked_active`、HK artifact、live/public 同步。上一轮 `v51_elasticity_cost_control` 仍显示双周突破长中窗回撤过深，不能继续当主线。
- 巡检结论：HK Path2 window winner、robust candidate 与 tracked payload 未改变；robust 仍应优先参考月频高收益/主题成本控制线，而不是继续扩 equal-elastic 或双周突破 terminal check。本轮没有 HK Path2 evict。
- 下一轮 focus：先注册 `hkconnect_path2_high_return_monthly_quality_liquidity_v52_high_return_ytd_guard`，再执行 `.venv/bin/python backtest_hkconnect.py --end-date 2026-07-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v52_high_return_ytd_guard`；若仍未注册，选择已注册 high_return_monthly 相邻候选，而不是回到双周突破。
- Final guard 修正：最终轮换为 `hkconnect_path2 -> biweekly_breakout / rotate / stagnation_runs=3`。下一轮第一条应先注册或选择已注册的低换手双周突破修复，而不是继续 high_return_monthly；建议候选 `hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair`，命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-07-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v52_lowturn_repair`。

## 本轮执行计划（2026-07-07 05:01 CST）

- 上一轮候选/结果摘要：上一轮指向低换手双周突破，但本轮最终 guard 轮换为 `elasticity_cost_control`。本轮 HK Path2 只做巡检和下一轮命令记录，不与 A股 Path2/Path4 共用结论。
- 本轮候选 ID 与命令：本轮未跑新增 HK Path2 strategy id；未跑原因同 HK Path1，新增实验预算已给 A股 7 个 base ids 与 Path5 入口，且 HK coverage 无 blocking。
- 巡检结论：最终 guard 给出 `hkconnect_path2 -> elasticity_cost_control / rotate / stagnation_runs=16`。历史 equal-elastic terminal check 多次显示长中窗回撤过深，但 focus 仍要求再做一次硬成本终端确认；本轮 window winner、robust candidate、tracked payload 未改变。
- 下一轮 focus：只允许一次更硬成本终端确认，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v46_elasticity_cost_control_terminal`；若仍弱，停止扩 equal-elastic，回到月频 robust 或低换手双周突破。
- Final guard 修正：最终 guard 轮换为 `hkconnect_path2 -> high_return_monthly / rotate / stagnation_runs=18`。下一轮第一命令改为月频高收益质量/流动性修复：`.venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard`；若要新增 v52，先注册后替换该已注册相邻候选。

## 2026-12-29 本轮记录 · hkconnect_path2

### 上一轮候选与结果摘要

entry10五窗确认 archive；2020/2023 CAGR落后1.59/1.59pp，2026落后1.33pp；实际NAV误差<1e-15。加入HK_ARCHIVED_STRATEGY_IDS，保留历史与显式诊断，停止entry/base/hybrid扩参。
评分卡：`results/research/iteration_20261229_01/scorecard.json`；逐线记录：`path_inventory.json`。未运行路径不得复用其他路径结果。

### 本轮候选 ID 与命令

冻结诊断候选：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --only-strategy-ids hkconnect_path2_theme_entry10_20261006,hkconnect_path2_theme_entry11_20261007 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-24 --output-dir results/research/iteration_20261229_01/hkconnect
```

### 下一轮 focus 提示

`high_return_monthly`：停止entry10刷新。下一实验先实现entry11与当前Path2五窗winner的入口/退出及风险阶段联接；以年度独有持仓贡献解释而非阈值调参，净NAV误差≤1e-6。信号分位联接未实现，不编造可执行候选ID。 预期只在同截止、同窗口、同成本下产生新解释；若优势仅单股/单阶段或仍触发3pp/5pp/0.3护栏，停止该机制。未实现项先实现并验收，不将回放当新增实验。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_entry11_20261007,hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard
```

### Focus 候选池

以下是已有ID的诊断对照池，不是允许复活reject或相邻扩参；各focus在固定股票/权重/阶段/成本维度取相应审计，新增结构先写假设。
- `high_return_monthly`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`。
- `biweekly_breakout`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`。
- `elasticity_cost_control`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`。

explore universe保留定义与历史；本轮不扩active池。HK entry10归档1条，其它无新evict；Path7旧计划中的未实现质量防御腿需先实现与验收，不能当作已注册命令。

## 2026-12-30 本轮记录 · hkconnect_path2

### 上一轮候选与结果摘要

`hkconnect_path2_theme_entry11_20261007`：**reject**；完整同窗指标/差值在本轮scorecard。 上轮承诺落实及相对上轮变化：入口/退出/信号分位及年度风险阶段联接已兑现，entry11较v27的2020/2023 CAGR仅+0.19/+0.74pp但DD恶化21.75/6.41pp，reject其跨窗稳健假设。下一轮实现同目标集合的敞口/选股分离消融，先做冻结2023和2026信号集合检查；不恢复entry10，不调entry阈值。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --capture-selection --only-strategy-ids hkconnect_path2_theme_entry11_20261007,hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-24 --output-dir results/research/iteration_20261230_01/hk_signal_reproduction
```

### 下一轮 focus 提示

`high_return_monthly`：入口/退出/信号分位及年度风险阶段联接已兑现，entry11较v27的2020/2023 CAGR仅+0.19/+0.74pp但DD恶化21.75/6.41pp，reject其跨窗稳健假设。下一轮实现同目标集合的敞口/选股分离消融，先做冻结2023和2026信号集合检查；不恢复entry10，不调entry阈值。 相同截止/窗口/成本比较；涉及未实现结构先写实现与验收，不把当前恢复命令冒充新实验。支持/否定：中窗CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即不得晋级；若仅个股/单阶段贡献支持，保留观察，重复无改善停止。下一步诊断输入的恢复命令：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --capture-selection --only-strategy-ids hkconnect_path2_theme_entry11_20261007,hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-24 --output-dir results/research/iteration_20261230_01/hk_signal_reproduction
```

### Focus 候选池

本轮不扩active；以下既有候选按focus执行对应信号/风险/成本诊断。规划中的质量防守腿/冻结订单约束尚未实现，不能直接调用不存在ID。
- `high_return_monthly`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；验证任务：入口/退出/信号分位及年度风险阶段联接已兑现，entry11较v27的2020/2023 CAGR仅+0.19/+0.74pp但DD恶化21.75/6.41pp，reject其跨窗稳健假设。下一轮实现同目标集合的敞口/选股分离消融，先做冻结2023和2026信号集合检查；不恢复entry10，不调entry阈值。
- `biweekly_breakout`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；验证任务：入口/退出/信号分位及年度风险阶段联接已兑现，entry11较v27的2020/2023 CAGR仅+0.19/+0.74pp但DD恶化21.75/6.41pp，reject其跨窗稳健假设。下一轮实现同目标集合的敞口/选股分离消融，先做冻结2023和2026信号集合检查；不恢复entry10，不调entry阈值。
- `elasticity_cost_control`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；验证任务：入口/退出/信号分位及年度风险阶段联接已兑现，entry11较v27的2020/2023 CAGR仅+0.19/+0.74pp但DD恶化21.75/6.41pp，reject其跨窗稳健假设。下一轮实现同目标集合的敞口/选股分离消融，先做冻结2023和2026信号集合检查；不恢复entry10，不调entry阈值。

没有新active/evict；reject停止同形扩参并保留历史；HK entry10和A3 hold0仍archive。正式window winner/robust/tracked角色不变。

## 2026-12-31 本轮记录 · hkconnect_path2

### 上一轮候选与结果摘要

**NOT RUN**；本轮保留三线探索与最久未跑Path4/HK1/3，未为本路径分配新增机制订单；A1 cohort/Path2补缺不计探索。 本轮兑现/调整：入口/退出/信号分位及年度风险阶段联接已兑现，entry11较v27的2020/2023 CAGR仅+0.19/+0.74pp但DD恶化21.75/6.41pp，reject其跨窗稳健假设。下一轮实现同目标集合的敞口/选股分离消融，先做冻结2023和2026信号集合检查；不恢复entry10，不调entry阈值。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`。以下为恢复/诊断命令，不计新增实验；复现前改用新唯一output-dir，保留本轮快照。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --capture-selection --only-strategy-ids hkconnect_path2_theme_entry11_20261007,hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-30 --output-dir results/research/iteration_20261230_01/hk_signal_reproduction
```

### 下一轮 focus 提示

`high_return_monthly`：入口/退出/信号分位及年度风险阶段联接已兑现，entry11较v27的2020/2023 CAGR仅+0.19/+0.74pp但DD恶化21.75/6.41pp，reject其跨窗稳健假设。下一轮实现同目标集合的敞口/选股分离消融，先做冻结2023和2026信号集合检查；不恢复entry10，不调entry阈值。 先固定截止/窗口/成本/可见性，再验证；CAGR损失>3pp、DD恶化>5pp或Sharpe下降>0.3不得晋级。未实现机制先实现PIT/同目标集合/资金/NAV验收，不创建虚构可执行ID。无独立OOS/成本/容量证据最多keep_watch；连续三轮无信息增量停止邻值扩参。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `biweekly_breakout`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `elasticity_cost_control`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；固定此二者做该focus的机制诊断，非新增相邻参数授权。

完整证据：`results/research/iteration_20261231_01/scorecard.json`、`path_inventory.json`。无新增active/evict/archive；reject停止同形搜索并保留历史定义。

## 2027-01-01 本轮记录 · hkconnect_path2 · 20270101_01

### 上一轮候选与结果摘要

上轮状态NOT RUN，最后有效实跑2026-12-30。 上轮候选/参照`hkconnect_path2_theme_entry11_20261007` / `hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`，判定`NOT RUN`；关键证据与原待办：入口/退出/信号分位及年度风险阶段联接已兑现，entry11较v27的2020/2023 CAGR仅+0.19/+0.74pp但DD恶化21.75/6.41pp，reject其跨窗稳健假设。下一轮实现同目标集合的敞口/选股分离消融，先做冻结2023和2026信号集合检查；不恢复entry10，不调entry阈值。 本轮 **NOT RUN / NOT RUN**。本轮预算用于国产AI风险校准、A5事件与HK4/6配权结构，未实现该路径新机制；保留下一实现任务，不以同步充数。 原始数据、scorecard及相对上轮调整见本轮报告；历史定义不删除。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`。下列为本轮诊断/补缺或未运行的恢复输入命令，不充作探索。复现前复制本轮脚本及冻结配置至新的唯一运行目录并调整输出路径，不覆盖冻结证据。HK新ID仅在隔离runner内存注册，不能直接传正式backtest入口。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --capture-selection --only-strategy-ids hkconnect_path2_theme_entry11_20261007,hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-31 --output-dir results/research/iteration_20261230_01/hk_signal_reproduction
```

### 下一轮 focus 提示

`biweekly_breakout`：入口/退出/信号分位及年度风险阶段联接已兑现，entry11较v27的2020/2023 CAGR仅+0.19/+0.74pp但DD恶化21.75/6.41pp，reject其跨窗稳健假设。下一轮实现同目标集合的敞口/选股分离消融，先做冻结2023和2026信号集合检查；不恢复entry10，不调entry阈值。 未实现候选先完成实现和验收，candidate_id=null，不编造命令。2020/2023 CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即禁止晋级；新机制的预登记支持条件未达到也不算支持。缺独立OOS/完整费用/容量最多观察，连续3轮无实质改善停止相邻扩参。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `biweekly_breakout`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `elasticity_cost_control`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；以此二者做明确机制诊断/参照，不授权邻值扫参。

证据：`results/research/iteration_20270101_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270101.md`。正式active/evict/archive新增均0；HK5无效干预仅归档本轮研究定义，不改正式弱观察位。

## 2027-01-02 本轮记录 · hkconnect_path2 · 20270102_01

### 上一轮候选与结果摘要

上轮候选/参照`hkconnect_path2_theme_entry11_20261007` / `hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`，状态NOT RUN、判定NOT RUN，证据`results/research/iteration_20270101_01/scorecard.json`。 本轮**NOT RUN / NOT RUN**。本轮优先三线新假设与逾期A3/HK5联接；未分配新机制回测，既有方向维持停止/待实现，不能用同步/旧窗口充配额。 同截止关键指标与差值见本轮scorecard；未跑不覆盖原结论。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`。以下仅补缺或NOT RUN的精确恢复输入，不计新实验；复现前复制runner至新唯一目录并调整输出，保留本轮冻结证据；归档ID仅诊断，不恢复active。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --capture-selection --only-strategy-ids hkconnect_path2_theme_entry11_20261007,hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-31 --output-dir results/research/iteration_20261230_01/hk_signal_reproduction
```

### 下一轮 focus 提示

`biweekly_breakout`：入口/退出/信号分位及年度风险阶段联接已兑现，entry11较v27的2020/2023 CAGR仅+0.19/+0.74pp但DD恶化21.75/6.41pp，reject其跨窗稳健假设。下一轮实现同目标集合的敞口/选股分离消融，先做冻结2023和2026信号集合检查；不恢复entry10，不调entry阈值。 相比上轮：该路径本轮未推进，继续而非假称落实；下一轮按逾期排序。 未实现ID保持null。中窗CAGR下降>3pp、DD恶化>5pp或Sharpe下降>0.3不得promote，独立OOS/费用/容量缺失最多观察。

### Focus 候选池

- `high_return_monthly`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；只用于明确机制诊断，不授权邻值扩参。
- `biweekly_breakout`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；只用于明确机制诊断，不授权邻值扩参。
- `elasticity_cost_control`：`hkconnect_path2_theme_entry11_20261007`、`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`；只用于明确机制诊断，不授权邻值扩参。

证据：`results/research/iteration_20270102_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270102.md`。新增正式active/evict/archive均0；旧归档状态保持，历史快照保留。
