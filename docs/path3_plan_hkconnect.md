# 沪港通 Path 3 周度高频路径

## 2026-10-13T01:29:50.071355+08:00 hkconnect_path3

### 上一轮候选与结果摘要

上轮记录：[{"candidate_id": "hkconnect_path3_mechanism_20261008_manual", "decision": "reject", "evidence": "results/research/a_share/research_iteration_scorecard_20261009.json", "key_delta": {"since_2020_01": {}, "since_2023_01": {}}}]；最近三轮证据见10/09、10/10、10/12 scorecard。当前参照 `hkconnect_path3_theme_risk52_20261003`。 五窗当前CAGR：since_2017_01 13.45%（2026-10-12）, since_2020_01 20.56%（2026-10-12）, since_2023_01 29.59%（2026-10-12）, since_2025_01 41.66%（2026-10-12）, since_2026_01 15.04%（2026-10-12）。

### 本轮候选 ID 与命令

冻结theme_risk52与机制消融，检查换股事件及gross/net成本贡献；不再相邻hold/cap。

未实跑原因：三轮相邻扩参已停止；本轮优先兑现实际贡献验收与池口径修复，尚无预登记新结构理由。未耗尽整日预算，未达缩量目标。

条件回放（本轮未执行，诊断有新依据后才运行）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003
```

### 下一轮 focus 提示

冻结theme_risk52与机制消融，检查换股事件及gross/net成本贡献；不再相邻hold/cap。

第一条可执行命令：

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path3_theme_risk52_20261003'"'"'); print(pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path3_theme_risk52_20261003__since_2023_01/annual_returns.csv'"'"').to_string(index=False))'
```

### Focus 候选池

explore保留历史，active不扩张；reject/archive只作显式冻结诊断，不因rotation复活常规刷新。

- `weekly_turnover_reduction`：`hkconnect_path3_mechanism_20261008_manual`, `hkconnect_path3_theme_risk52_20261003`；仅在该focus有可证伪新证据时探索。
- `weekly_defensive_overlay`：`hkconnect_path3_mechanism_20261008_manual`, `hkconnect_path3_theme_risk52_20261003`；仅在该focus有可证伪新证据时探索。
- `cost_stress`：`hkconnect_path3_mechanism_20261008_manual`, `hkconnect_path3_theme_risk52_20261003`；仅在该focus有可证伪新证据时探索。

证据：`results/research/a_share/research_iteration_scorecard_20261013.json`；未执行回放、历史复核和同步均不冒充新增。


## 2026-10-12T01:22:55.151898+08:00 沪港通 Path3

### 上一轮候选与结果摘要

`hkconnect_path3_mechanism_20261008_manual` reject。10/10未实跑的路径仍引用10/09历史证据，不计本轮实验。

### 本轮候选 ID 与命令

未新增/确认回测：同10/09周末端点未增加；既有相邻机制已停止，本轮先完成两项承诺及阶段诊断，尚无通过预登记的新结构理由。不是coverage耗尽全天。

候选设计：冻结theme_risk52与机制消融，检查换股事件及gross/net成本贡献；不再相邻hold/cap。

冻结配置条件回放（本轮未执行；Path5为已执行事件成熟度复核）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003
```

正式window winner/robust/tracked身份未变；无新active/evict/archive，新HK仅隔离runner进程定义。历史快照保留。

### 下一轮 focus 提示

冻结theme_risk52与机制消融，检查换股事件及gross/net成本贡献；不再相邻hold/cap。

下一轮第一条可执行命令（诊断或精确补缺；固定端点无新假设不重复回测）：

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path3_theme_risk52_20261003'"'"'); print(pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path3_theme_risk52_20261003__since_2023_01/annual_returns.csv'"'"').to_string(index=False))'
```

### Focus 候选池

explore保留历史/诊断定义；active/watchlist不增加。已reject配置仅作冻结归因对照，不能因轮换复活。

- `weekly_turnover_reduction`：`hkconnect_path3_mechanism_20261008_manual`、`hkconnect_path3_theme_risk52_20261003`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `weekly_defensive_overlay`：`hkconnect_path3_mechanism_20261008_manual`、`hkconnect_path3_theme_risk52_20261003`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `cost_stress`：`hkconnect_path3_mechanism_20261008_manual`、`hkconnect_path3_theme_risk52_20261003`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。

证据：`results/research/a_share/research_iteration_scorecard_20261012.json`；历史阶段诊断单列，不计新回测。

## 2026-10-10T01:20:51.572988+08:00 沪港通 Path3

### 上一轮候选与结果摘要

`hkconnect_path3_mechanism_20261008_manual` reject。按真实scorecard判定；旧plan顶部的手动轮reject标签不覆盖10/09资金修复后结论。

### 本轮候选 ID 与命令

未实跑原因：按连续三轮停止规则暂停旧相邻扩参；本轮优先落实Path2传导/配权机制诊断，未发现有依据的新结构，不为配额复跑已否定形态。coverage仍block但没有声称耗尽整日日更窗口。 候选设计：冻结原机制对照与当前正式robust；先看年度/成本收益归因，有可证伪的新阶段或成本依据再确认，停止旧相邻hold/cap参数。

条件确认命令（本轮未执行）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003
```

### 下一轮 focus 提示

guard focus `weekly_turnover_reduction`；冻结原机制对照与当前正式robust；先看年度/成本收益归因，有可证伪的新阶段或成本依据再确认，停止旧相邻hold/cap参数。

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path3_theme_risk52_20261003'"'"'); d=pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path3_theme_risk52_20261003__since_2023_01/annual_returns.csv'"'"'); print(d.to_string(index=False))'
```

晋级禁止使用未齐窗口；固定端点无新假设不重复回测。无新active/evict/archive。

### Focus 候选池

两层口径：explore保留诊断定义，active/watchlist不增加。下列为具体冻结诊断对照；已reject配置仅作机制归因/成本敏感性基线，不能复活为新候选。未实现候选先做实现验收。

- `weekly_turnover_reduction`：`hkconnect_path3_mechanism_20261008_manual`、`hkconnect_path3_theme_risk52_20261003`；先验该focus的信号/状态/成本来源。
- `weekly_defensive_overlay`：`hkconnect_path3_mechanism_20261008_manual`、`hkconnect_path3_theme_risk52_20261003`；先验该focus的信号/状态/成本来源。
- `cost_stress`：`hkconnect_path3_mechanism_20261008_manual`、`hkconnect_path3_theme_risk52_20261003`；先验该focus的信号/状态/成本来源。

## 2026-10-09 资金修复后机制确认 2026-10-09T02:49:05.774972+08:00

### 上一轮候选与结果摘要

- `hkconnect_path3_mechanism_20261008_manual`：reject；此前资金约束阻断，收益差只诊断；本轮同配置资金修复后验证，详情见20261008_manual与本轮scorecard。

### 本轮候选 ID 与命令

- `hkconnect_path3_mechanism_20261008_manual`：corrected_engine_parameter_confirmation；reject；2020/2023 CAGR差 -9.52/-8.05pp；中窗正式参照护栏失守。 当前引擎数值未达到预登记统计条件。
```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_mechanism_20261008_manual,hkconnect_path1_biweekly_hybrid,hkconnect_path2_mechanism_20261008_manual,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7
```

### 下一轮 focus 提示与第一条命令

- hkconnect_path3 focus `weekly_turnover_reduction`：只在新增有效交易日或明确成本/归因假设时执行；相同配置/缓存/截止日不重复凑实验。停止邻近持仓、谨慎仓位或cap扩参。 当前正式身份保持；指标/详情更新；无新增active或evict。
```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003
```

### Focus 候选池

旧扩参池保留为历史；本轮把各focus映射为两个具体冻结配置的机制/成本诊断对照，非继续相邻扩参。轮换时须先完成该focus的诊断验收；有新可证伪依据才设计下一项，不能为了配额复活reject。

- hkconnect_path3 `weekly_turnover_reduction`：`hkconnect_path3_mechanism_20261008_manual`、`hkconnect_path3_theme_risk52_20261003`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path3 `weekly_defensive_overlay`：`hkconnect_path3_mechanism_20261008_manual`、`hkconnect_path3_theme_risk52_20261003`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path3 `cost_stress`：`hkconnect_path3_mechanism_20261008_manual`、`hkconnect_path3_theme_risk52_20261003`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。

证据与收轮反思见本轮报告和scorecard。

## 2026-10-08 手动反思轮：机制诊断与停止无效扩参

### 上一轮候选与结果摘要

- 沪港通 Path3：`hkconnect_path3_theme_hold6_20261008` reject。旧首命令取消/延后，原因是需要区分机制和执行混杂。

### 本轮候选 ID 与命令

- `hkconnect_path3_mechanism_20261008_manual` reject；冻结path2_theme排序、持仓与风控，仅改变权重映射signal→base；验证信号强度配权/市值混合的收益与换手贡献。 父策略假设支持=False；正式角色不变。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_mechanism_20261008_manual,hkconnect_path1_biweekly_hybrid,hkconnect_path2_mechanism_20261008_manual,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7
```


### 下一轮 focus 提示与第一条命令

- 沪港通 Path3：先执行机制/资金/成本归因，停止无依据的相邻扩参；任何新ID先实现并预登记支持/证伪条件。

```sh
.venv/bin/python -c 'import pandas as pd; d=pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path3_mechanism_20261008_manual__since_2023_01/turnover.csv'"'"'); print(d.groupby(d.get('"'"'event_type'"'"',pd.Series('"'"'rebalance'"'"',index=d.index))).two_way_turnover.agg(['"'"'count'"'"','"'"'sum'"'"','"'"'mean'"'"']))'
```

### Focus 候选池

既有focus池保留；本轮追加的是已实现的诊断对照池，不宣称诊断命令是新增回测。

- hkconnect_path3 `weekly_turnover_reduction`：`hkconnect_path3_mechanism_20261008_manual`、`hkconnect_path3_theme_risk52_20261003`；先归因后决定继续/停止，不默认扩大active池。

反思与证据见 `docs/research_iteration_20261008.md` 手动轮与 `results/research/a_share/research_iteration_scorecard_20261008_manual.json`；新增预算12、coverage另计、正式身份冻结。


## 2026-10-08 迭代：12个真实新参数实验

### 上一轮候选与结果摘要

- hkconnect_path3：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard` reject; `hkconnect_path3_theme_caution88_20261007` reject。上轮完整指标见 research_iteration_scorecard_20261007.json。

### 本轮候选 ID 与命令

- `hkconnect_path3_theme_hold6_20261008`，new_parameter，`reject`。假设：相对当前robust只改周频主题持仓5→6只，检验集中风险下降及高换手成本。

- 参数变化：`{"max_holdings": {"candidate": 6, "reference": 5}}`。

- 2020/2023 CAGR差 -5.61/-12.55pp，MaxDD差 -0.35/-4.88pp；2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。 年均换手超过30倍，成本压力未解决。 假设验证支持：False。

- window winner/robust/tracked变化：False；停止同形扩参；新HK reject退出active保留历史定义。

已执行完整五窗增量命令（候选与同端点参照）：

```sh

AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_hold16_20261008,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_hold7_20261008,hkconnect_path2_theme_entry11_20261007,hkconnect_path3_theme_hold6_20261008,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_liquidity_hold14_20261008,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_pullback_hold28_20261008,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_hold30_20261008,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7

```

- Path2 blocking 592/832需优先精确增量修复，故预算按规则回落到12（A股5/HK7），未达常规24–36；补缺20-ID与既有事件复核另计。全部12目标path都有review/设计/首命令，Path5只复核已审计篮子。

- explore保留历史定义；A股active不扩张，HK新增前按五窗最差minCAGR各淘汰1个；本轮reject退出刷新、历史不删。

### 下一轮 focus 与第一条命令

- hkconnect_path3 focus `weekly_turnover_reduction`：检验中窗净收益、回撤及换手；下一轮第一条竞争命令：

```sh

AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover10_exit38,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover1_exit42_v10_ytd_repair,hkconnect_path3_theme_risk52_20261003

```

### Focus 候选池

- hkconnect_path3 `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover10_exit38`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover1_exit42_v10_ytd_repair`。
- hkconnect_path3 `weekly_defensive_overlay`：`hkconnect_path3_breakout_concentrated_weekly`、`hkconnect_path3_inverse_elastic_weekly`。
- hkconnect_path3 `cost_stress`：`hkconnect_path3_breakout_concentrated_weekly`、`hkconnect_path3_inverse_elastic_weekly`。

## 2026-10-07 迭代：12个新参数与15个首次形态确认

### 上一轮候选与结果摘要

- hkconnect_path3 上轮：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff45_turnover8_exit42` reject。上一轮细项见 research_iteration_scorecard_20261006.json。

- `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard`：`reject`；2020/2023 CAGR差 -6.74/-11.83pp，MaxDD差 +18.13/-4.34pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path3_theme_caution88_20261007`：`reject`；2020/2023 CAGR差 -0.20/-0.05pp，MaxDD差 +0.00/+0.00pp。同窗收益/回撤无实质增量，停止此形态扩参。 年均换手超过30倍，成本压力未解决。

### 本轮候选 ID 与命令

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay,hkconnect_path1_biweekly_hybrid,hkconnect_path2_breakout_cashoff_monthly,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_caution74_20261007,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_entry11_20261007,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_theme_caution88_20261007,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_liquidity_entry13_20261007,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_frozen_caution12_20261007,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_caution78_20261007,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_defensive_caution58_20261007,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard`（parameter_confirmation）假设：相对正式robust确认hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard形态；按weekly_turnover_reduction检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"base_weight_mode": {"candidate": "hybrid", "reference": "signal"}, "buy_entry_percentile": {"candidate": 0.18, "reference": 0.07}, "max_holdings": {"candidate": 18, "reference": 5}, "risk_caution_exposure": {"candidate": 0.8, "reference": 0.9}, "risk_off_exposure": {"candidate": 0.55, "reference": 0.52}, "risk_off_rule": {"candidate": "and", "reference": "or"}, "sell_exit_percentile": {"candidate": 0.44, "reference": 0.16}, "signal_family": {"candidate": "path1_moderate", "reference": "path2_theme"}, "weight_cap": {"candidate": 0.09, "reference": 0.32}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 明确参数差异：{"base_weight_mode": {"candidate": "hybrid", "reference": "signal"}, "buy_entry_percentile": {"candidate": 0.18, "reference": 0.07}, "max_holdings": {"candidate": 18, "reference": 5}, "risk_caution_exposure": {"candidate": 0.8, "reference": 0.9}, "risk_off_exposure": {"candidate": 0.55, "reference": 0.52}, "risk_off_rule": {"candidate": "and", "reference": "or"}, "sell_exit_percentile": {"candidate": 0.44, "reference": 0.16}, "signal_family": {"candidate": "path1_moderate", "reference": "path2_theme"}, "weight_cap": {"candidate": 0.09, "reference": 0.32}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- `hkconnect_path3_theme_caution88_20261007`（new_parameter）假设：相对当前robust只改谨慎仓位90→88%，检验高换手周频的风险成本权衡。 明确参数差异：{"risk_caution_exposure": {"candidate": 0.88, "reference": 0.9}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- 因Path2覆盖阻断618/832，将本轮竞争预算收缩至12个新参数+15个首次形态确认+1历史复核（A股14/HK14）；20补缺IDs、参照与事件复核另计。新参数与既有探索形态分开计数，补缺/历史复核不计有效新增；判定和身份变化以本轮scorecard为准。

- explore universe保留定义和历史；active/watch按本轮判定管理，reject/归档记录详见本轮scorecard；保留定义与历史，不扩大active池。

- 正式身份变化：[]；其余window winner/robust/tracked身份未变。

### 下一轮 focus 与第一条命令

- hkconnect_path3 focus `weekly_turnover_reduction`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover10_exit38,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover1_exit42_v10_ytd_repair,hkconnect_path3_theme_risk52_20261003`。

### Focus 候选池

- hkconnect_path3 `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover10_exit38`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover1_exit42_v10_ytd_repair`。
- hkconnect_path3 `weekly_defensive_overlay`：`hkconnect_path3_breakout_concentrated_weekly`、`hkconnect_path3_breakout_risk50_weekly`。
- hkconnect_path3 `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover10_exit38`。

## 2026-10-06 迭代：2个新参数与18个形态确认

### 上一轮候选与结果摘要

- hkconnect_path3 上轮：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair` reject；`hkconnect_path3_theme_caution86_20261005` reject。上一轮细项见 research_iteration_scorecard_20261005.json。

- `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff45_turnover8_exit42`：`reject`；2020/2023 CAGR差 -7.66/-13.18pp，MaxDD差 +17.94/-4.34pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

### 本轮候选 ID 与命令

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_cashoff_weekly_overlay,hkconnect_path1_biweekly_hybrid,hkconnect_path2_breakout_cashoff_biweekly,hkconnect_path2_theme_entry09_20261005,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff45_turnover8_exit42,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v14_sleeve_rebalance,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v15_sleeve_rebalance`。

- `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff45_turnover8_exit42`（parameter_confirmation）假设：相对正式robust确认hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff45_turnover8_exit42形态；按weekly_turnover_reduction检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"base_weight_mode": {"candidate": "hybrid", "reference": "signal"}, "buy_entry_percentile": {"candidate": 0.18, "reference": 0.07}, "max_holdings": {"candidate": 18, "reference": 5}, "risk_caution_exposure": {"candidate": 0.76, "reference": 0.9}, "risk_off_exposure": {"candidate": 0.45, "reference": 0.52}, "risk_off_rule": {"candidate": "and", "reference": "or"}, "sell_exit_percentile": {"candidate": 0.42, "reference": 0.16}, "signal_family": {"candidate": "path1_moderate", "reference": "path2_theme"}, "weight_cap": {"candidate": 0.09, "reference": 0.32}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- 因Path2覆盖阻断642/832，将本轮竞争预算收缩至2个新参数+18个确认（A股10/HK10，其中4已有近期scorecard）；20补缺IDs、参照与事件复核另计。新参数与既有探索形态分开计数，补缺/历史复核不计有效新增；判定和身份变化以本轮scorecard为准。

- explore universe保留定义和历史；active/watch按本轮判定管理，reject/归档记录详见本轮scorecard；保留定义与历史，不扩大active池。

- 正式身份变化：[]；其余window winner/robust/tracked身份未变。

### 下一轮 focus 与第一条命令

- hkconnect_path3 focus `weekly_turnover_reduction`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover10_exit38,hkconnect_path3_theme_risk52_20261003`。

### Focus 候选池

- hkconnect_path3 `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover10_exit38`。
- hkconnect_path3 `weekly_defensive_overlay`：`hkconnect_path3_breakout_concentrated_weekly`、`hkconnect_path3_breakout_risk50_weekly`。
- hkconnect_path3 `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard`。

## 2026-10-05 迭代：12个单参数挑战与18个历史确认

### 上一轮候选与结果摘要

- hkconnect_path3 上轮：`hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9` reject；`hkconnect_path3_theme_risk45_20261004` keep_watch。上一轮细项见 research_iteration_scorecard_20261004.json。

- `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair`：`reject`；2020/2023 CAGR差 -6.63/-6.12pp，MaxDD差 +34.58/+22.26pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path3_theme_caution86_20261005`：`reject`；2020/2023 CAGR差 -0.59/-0.27pp，MaxDD差 -0.58/-0.45pp。同窗收益/回撤无实质增量，停止此形态扩参。 年均换手超过30倍，成本压力未解决。

### 本轮候选 ID 与命令

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_cashoff_weekly_overlay,hkconnect_path1_biweekly_hybrid,hkconnect_path2_breakout_balanced_biweekly,hkconnect_path2_theme_cap25_20261003,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair,hkconnect_path3_equal_elastic_weekly,hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance`。

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_caution72_20261005,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_entry09_20261005,hkconnect_path2_theme_cap25_20261003,hkconnect_path3_theme_caution86_20261005,hkconnect_path3_equal_elastic_weekly,hkconnect_path4_liquidity_entry12_20261005,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_frozen_caution10_20261005,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_caution76_20261005,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_defensive_caution56_20261005,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair`（parameter_confirmation）假设：相对正式robust改为hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair；按weekly_turnover_reduction检验中窗收益/回撤/换手，五窗检查近窗代价。 实际验证：未支持跨窗口改善。

- `hkconnect_path3_theme_caution86_20261005`（new_parameter）假设：相对当前robust只改谨慎仓位92→86%，检验高换手周频的风险成本权衡。 实际验证：未支持跨窗口改善。

- 因667个coverage缺口将新增预算收缩为12个strategy/base IDs；另18个历史确认、20个补缺IDs和事件复核均不计有效新增。reject停止同形扩参；新HK reject移出active保留历史；HK Path2 entry09通过相邻验证，正式接替robust及2026观察窗口；其它新形态未晋级。

- explore universe保留定义和历史；active/watch按本轮判定管理，18个reject IDs退出刷新，未新增archive判定。

- 正式身份变化：[]；其余window winner/robust/tracked身份未变。

### 下一轮 focus 与第一条命令

- hkconnect_path3 focus `weekly_turnover_reduction`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff45_turnover8_exit42,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- hkconnect_path3 `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff45_turnover8_exit42`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard`。
- hkconnect_path3 `weekly_defensive_overlay`：`hkconnect_path3_breakout_concentrated_weekly`、`hkconnect_path3_breakout_risk50_weekly`。
- hkconnect_path3 `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff45_turnover8_exit42`。

## 2026-10-04 迭代：12个单参数挑战与16个历史确认

### 上一轮候选与结果摘要

- hkconnect_path3 上轮：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest` reject；`hkconnect_path3_theme_risk52_20261003` keep_watch。上一轮细项见 research_iteration_scorecard_20261003.json。

- `hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9`：`reject`；2020/2023 CAGR差 -5.99/-6.49pp，MaxDD差 +35.34/+21.59pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path3_theme_risk45_20261004`：`keep_watch`；2020/2023 CAGR差 +0.27/+0.34pp，MaxDD差 +1.33/+0.61pp。稳定性阈值通过，但净改善、成本或近窗仍需确认。 年均换手超过30倍，成本压力未解决。

### 本轮候选 ID 与命令

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_cashoff_weekly_overlay,hkconnect_path1_biweekly_hybrid,hkconnect_path2_breakout_cost_guard_biweekly,hkconnect_path2_theme_cap25_20261003,hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9,hkconnect_path3_equal_elastic_weekly,hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_pullback_continuation_monthly_quality_retest_v12_definition_guard,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_hold18_20261004,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_cap22_20261004,hkconnect_path2_theme_cap25_20261003,hkconnect_path3_theme_risk45_20261004,hkconnect_path3_equal_elastic_weekly,hkconnect_path4_liquidity_hold22_20261004,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_frozen_exit80_20261004,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_hold28_20261004,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_defensive_cap08_20261004,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- `hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9`（parameter_confirmation）假设：相对当前robust改用候选定义的hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9；按weekly_turnover_reduction检验2020/2023收益、回撤与换手改善，五窗核实短窗代价。 实际验证：未支持跨窗口改善。

- `hkconnect_path3_theme_risk45_20261004`（new_parameter）假设：当前equal_elastic_weekly风险仓位70→45%；检验周频降风险能否保持中窗收益。 实际验证：未支持跨窗口改善。

- 新增预算收缩为12个strategy/base IDs；另16个历史确认、20个补缺IDs和事件复核均不计有效新增。reject停止同形扩参；新HK reject移出active保留历史；无正式晋级。

- 本轮reject退出active停止刷新（保留历史定义与快照）：`hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9`；这是reject处置，没有新增archive判定。

### 下一轮 focus 与第一条命令

- hkconnect_path3 focus `weekly_turnover_reduction`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff45_turnover8_exit42,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- hkconnect_path3 `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff45_turnover8_exit42`。
- hkconnect_path3 `weekly_defensive_overlay`：`hkconnect_path3_breakout_concentrated_weekly`、`hkconnect_path3_breakout_risk50_weekly`。
- hkconnect_path3 `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair`。

## 2026-10-03 迭代：12个新参数与12个历史复核五窗竞争与精确补缺

### 上一轮候选与结果摘要

- hkconnect_path3 上次实跑 `hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery` 判 `reject`；逐窗指标见 `research_iteration_scorecard_20260927.json`。

- 本轮 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest` 对当前 robust `hkconnect_path3_theme_fast_weekly`：2020/2023 CAGR差 -12.98/-22.65pp，MaxDD差 +25.55/+6.77pp；`reject`。中窗触发稳定性硬阈值，停止同形扩参。

- 本轮 `hkconnect_path3_theme_risk52_20261003` 对当前 robust `hkconnect_path3_theme_fast_weekly`：2020/2023 CAGR差 +0.07/-0.62pp，MaxDD差 +0.00/+0.00pp；`keep_watch`。尚需跨窗口收益/风险及成本复核，不仅凭单窗或微幅改善晋级。 年均换手超过30倍，成本压力仍高。

### 本轮候选 ID 与命令

- 已执行五窗参数确认（包含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_quality_momentum_weekly_overlay_v57_return_repair,hkconnect_path1_biweekly_hybrid,hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard,hkconnect_path2_theme_fast_monthly,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,hkconnect_path3_theme_fast_weekly,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_pullback_continuation_monthly_v39_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7 --allow-hk-akshare-fallback`。

- 已执行五窗参数确认（包含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_hold16_20261003,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_cap25_20261003,hkconnect_path2_theme_fast_monthly,hkconnect_path3_theme_risk52_20261003,hkconnect_path3_theme_fast_weekly,hkconnect_path4_liquidity_risk32_20261003,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_frozen_exit78_20261003,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_hold24_20261003,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_defensive_hold32_20261003,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7 --allow-hk-akshare-fallback`。

- `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest` 实验假设：周频equal buffered riskoff42/exit58，检验相对theme_fast周频低换手能否保持中窗收益。 实际验证：不支持跨窗净改善。停止同形扩参，保留历史快照。

- `hkconnect_path3_theme_risk52_20261003` 实验假设：只将当前robust风险仓位0.65→0.52；检验周频高回撤改善能否不伤中窗收益。 实际验证：不支持跨窗净改善。现有候选留在观察池，未扩大active集合。

- 本轮只确认现有explore候选，新增12个参数变体；先移出弱候选、结果拒绝后移出新增变体，历史快照保留。HK归档3个旧候选，A股另归档1个逾30交易日未刷新的弱候选。判定全集见 `results/research/a_share/research_iteration_scorecard_20261003.json`。

### 下一轮 focus 与第一条命令

- hkconnect_path3 weekly_turnover_reduction 第一条策略确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair,hkconnect_path3_theme_fast_weekly`。假设：按本focus检验同路径当前robust中窗收益/风险与换手改善；执行前复核是否已归档。

### Focus 候选池

- hkconnect_path3 `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair`。
- hkconnect_path3 `weekly_defensive_overlay`：`hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover10_exit36`、`hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover1_exit42`。
- hkconnect_path3 `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair`。


- risk52在2020/2023 CAGR差+0.07/-0.62pp；换手仍31倍以上，keep_watch。artifact机械2020/robust换位被冻结，正式身份仍theme_fast_weekly。

## 2026-10-02 迭代：2026-09-30 同端点竞争与覆盖

### 上一轮候选与结果摘要

- 上轮 `HK Path3` 候选结果与正式身份见上一节；本轮 Path2 精确20-ID补缺及 A/HK 最低实跑占预算，本路径只巡检、未新增回测，winner/robust/tracked 暂无本路径改动，无 evict/archive。

### 本轮候选 ID 与命令

- 本轮未实跑：保留 `HK Path3` focus 候选及下轮精确增量命令；不把巡检计为策略竞争。

### 下一轮 focus 与第一条命令

- 继续按 guard recommended_focus 与下列候选池取样；五窗同端点比较 CAGR、Sharpe、MaxDD、换手和成本。未实跑原因已记于本轮候选段。
- path3_hkconnect 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_theme_fast_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`。
- `weekly_defensive_overlay`：`hkconnect_path3_theme_fast_weekly_defensive`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`。
- `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`、`hkconnect_path3_weekly_lowvol_exit46_v20260907`。

## 2026-10-01 迭代：2026-09-30 同端点竞争与覆盖

### 上一轮候选与结果摘要

- 上轮仅巡检，窗口 winner/robust 身份未变。
- 本轮完成巡检与下一候选设计；Path2 首批20-ID四窗 blocking 补缺占主要预算，本路径未新增/确认实跑，window winner/robust/tracked 身份未因本路径改变；无 evict/archive。

### 本轮候选 ID 与命令

- 本轮未实跑原因：Path2 blocking 首批20-ID四窗补缺占主要预算；保留以下具体候选，不把巡检计为竞争。

### 下一轮 focus 与第一条命令

- 按 guard recommended_focus 选取下列候选，同端点五窗口比较 CAGR、Sharpe、MaxDD、换手与成本。
- path3_hkconnect 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_theme_fast_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`。
- `weekly_defensive_overlay`：`hkconnect_path3_theme_fast_weekly_defensive`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`。
- `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`、`hkconnect_path3_weekly_lowvol_exit46_v20260907`。

## 2026-09-29 迭代：同端点补缺与跨市场确认

### 上一轮候选与结果摘要

- hkconnect_path3：2026-09-27 `hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery` 对 `hkconnect_path3_theme_fast_weekly` 判 `reject`；2020/2023 CAGR 差 -3.53pp/-3.37pp，MaxDD 差 +19.96pp/-1.47pp。

### 本轮候选 ID 与命令

- hkconnect_path3 本轮未实跑：Path2 blocking 20-ID 四窗口补缺消耗主要预算；候选设计沿上轮 focus 池，下一节给出精确首命令。
- 待确认候选 `hkconnect_path3_theme_fast_weekly_buffered`；未实跑原因见上；完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-28 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_theme_fast_weekly`。

### 下一轮 focus 与第一条命令

- 下一轮第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-28 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_theme_fast_weekly`。
  候选 `hkconnect_path3_theme_fast_weekly_buffered`；预期检验轮换 focus 对中窗收益、回撤与换手的改善。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`。
- `weekly_defensive_overlay`：`hkconnect_path3_theme_fast_weekly_defensive`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`。
- `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`、`hkconnect_path3_weekly_lowvol_exit46_v20260907`。


## 2026-09-28 迭代：Path2 补缺与五窗口候选确认

### 上一轮候选与结果摘要

- hkconnect_path3：上一轮 `hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery` 对 `hkconnect_path3_theme_fast_weekly` 判 `reject`；2020/2023 CAGR 差 -3.53pp/-3.37pp，MaxDD 差 +19.96pp/-1.47pp。
- 本轮未实跑：Path2 730 个 blocking 缺口的首批20 ID 批次占用本轮大部分计算预算；沿上一轮 focus 池保留具体候选，不以旧窗口结果晋级。

### 本轮候选 ID 与命令

- hkconnect_path3 待跑候选 `hkconnect_path3_theme_fast_weekly_buffered`；本轮未实跑原因见上一节，下一节保留完整增量命令。

### 下一轮 focus 与第一条命令

- hkconnect_path3 `weekly_turnover_reduction` 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_theme_fast_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`。
- `weekly_defensive_overlay`：`hkconnect_path3_theme_fast_weekly_defensive`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`。
- `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`、`hkconnect_path3_weekly_lowvol_exit46_v20260907`。


## 2026-09-27 迭代：12 条路径覆盖及增量竞争

### 上一轮候选与结果摘要

- 上一轮结果见 `results/research/a_share/research_iteration_scorecard_20260926.json`；本轮五窗口竞争卡见 `results/research/a_share/research_iteration_scorecard_20260927.json`。
- `hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery` 对当前 robust `hkconnect_path3_theme_fast_weekly`：`reject`；2020/2023 CAGR 差 -3.53/-3.37pp，MaxDD 差 +19.96/-1.47pp，2026 CAGR -6.51%。中窗稳定性阈值触发：since_2020_01:cagr,since_2023_01:cagr

### 本轮候选 ID 与命令

- 本轮五窗口确认候选 `hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery` 与当前 robust `hkconnect_path3_theme_fast_weekly`；命令类型 `backtest_hkconnect.py --only-strategy-ids`，完整批次：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_quality_momentum_equal_buffered_v46_risk_overlay_cost_guard,hkconnect_path1_biweekly_lowvol,hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard,hkconnect_path2_theme_fast_monthly,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。实验假设：周频低波缓冲，预期降低换手和回撤并修复中窗收益。

### 下一轮 focus 与第一条命令

- 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_theme_fast_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`。
- `weekly_defensive_overlay`：`hkconnect_path3_theme_fast_weekly_defensive`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`。
- `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`、`hkconnect_path3_weekly_lowvol_exit46_v20260907`。

## 2026-09-26 迭代：A股2026-09-24／沪港通2026-09-25端点的策略竞争与覆盖

### 上一轮候选与结果摘要

- 上一轮结果参见 `results/research/a_share/research_iteration_scorecard_20260925.json`；本轮按同窗口参照复核。
- 本轮完整 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260926.json`；无 evict/archive，reject 变体停止同形扩参。
- 沪港通 2026-09-25 端点通过增量缓存状态修复完成 662/662 只准备；候选与当前 robust 均在同端点五窗口实跑。
- `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest` 对 `hkconnect_path3_theme_fast_weekly`：`reject`；since_2020_01 CAGR差-12.81pp、MaxDD差+25.55pp、Sharpe差-0.16；since_2023_01 CAGR差-22.40pp、MaxDD差+6.77pp、Sharpe差-0.42；2026 CAGR -4.13%。触发中窗稳定性护栏：since_2020_01:cagr,since_2023_01:cagr,since_2023_01:sharpe_ratio

### 本轮候选 ID 与命令

- 本轮 HK Path1-7 候选及参照的五窗口批次：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_quality_momentum_weekly_overlay_v57_return_repair,hkconnect_path1_biweekly_lowvol,hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,hkconnect_path3_theme_fast_weekly,hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_v39_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。

### 下一轮 focus 与第一条命令

- `weekly_turnover_reduction`：第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`。
- `weekly_defensive_overlay`：`hkconnect_path3_theme_fast_weekly_defensive`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`。
- `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`、`hkconnect_path3_weekly_lowvol_exit46_v20260907`。

## 2026-09-25 迭代：2026-09-24 端点的策略竞争与覆盖

### 上一轮候选与结果摘要

- `tracked_active` 五窗口同端点刷新后，Path3 robust 观察位为 `hkconnect_path3_equal_elastic_weekly`；最差回撤约 56.56%、年换手约 30 倍，`robust_observation`：进入观察位，不是强稳定 winner。此次身份变化来自活跃集合刷新，不计新增策略实验。
- 上一轮 exit46 中窗改善但 2026 为负，keep_watch。
- `hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery` 对 `hkconnect_path3_theme_fast_weekly`：`keep_watch`；2020/2023 CAGR 差 -1.12/-0.93 个百分点，MaxDD 差 +21.82/-1.47 个百分点，Sharpe 差 +0.27/+0.43，2026 CAGR -5.64%。2020回撤与换手明显改善，2023收益略低且2026转负；观察近窗和成本后的净优势。
- `hkconnect_path3_theme_fast_weekly_buffered` 对 `hkconnect_path3_theme_fast_weekly`：`reject`；2020/2023 CAGR 差 -0.50/-0.99 个百分点，MaxDD 差 +0.01/-0.01 个百分点，Sharpe 差 -0.01/-0.02，2026 CAGR +8.76%。同端点重跑后2020/2023 CAGR低于 theme_fast，回撤与换手改善很小，长期最大回撤仍约52%、换手约32倍；不进入强稳定晋级。
- `hkconnect_path3_theme_fast_weekly_defensive` 对 `hkconnect_path3_theme_fast_weekly`：`keep_watch`；2020/2023 CAGR 差 -0.88/-1.03 个百分点，MaxDD 差 +0.01/-0.01 个百分点，Sharpe 差 -0.02/-0.02，2026 CAGR +8.76%。2017回撤与换手仅小幅改善，2020/2023收益均略退化，长期回撤仍超过51%、换手约31倍；只能观察。
- 本轮各新增/确认候选的完整五窗口 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260925.json`；无 evict/archive，未以单一短窗 CAGR 晋级。

### 本轮候选 ID 与命令

- 本轮执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-24 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_theme_fast_weekly_defensive,hkconnect_path3_theme_fast_weekly`。

### 下一轮 focus 与第一条命令

- `weekly_turnover_reduction`：第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-24 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,hkconnect_path3_theme_fast_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`。
- `weekly_defensive_overlay`：`hkconnect_path3_theme_fast_weekly_defensive`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`。
- `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`、`hkconnect_path3_weekly_lowvol_exit46_v20260907`。


## 2026-09-24 迭代：2026-09-23 端点的覆盖与候选竞争

### 上一轮候选与结果摘要

- 周频低波 exit46 中窗改善，但 2026 为负且 2025 落后，keep_watch。
- 本轮以 Path2 的 20-ID 四窗口 blocking 补缺优先，本路径未作新增/确认实跑；上一轮 winner/robust 身份暂不据此变动，无 evict/archive。

### 本轮候选 ID 与命令

- 本轮候选设计（未实跑）及下一轮可直接执行的完整命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-23 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly`。未跑原因：Path2 blocking scope 首批 20 个 base IDs × 四窗口已占本轮主要计算预算；不能将历史结果当作本轮 scorecard。

### 下一轮 focus 与第一条命令

- `weekly_turnover_reduction`：第一条命令同上节 `--only-base-ids/--only-strategy-ids` 精确候选对照；端点保持 2026-09-23 或更新至下一已完成交易日。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`。
- `weekly_defensive_overlay`：`hkconnect_path3_theme_fast_weekly_defensive`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`。
- `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`、`hkconnect_path3_weekly_lowvol_exit46_v20260907`。


## 2026-09-21 迭代：五窗口增量竞争与覆盖复核

### 上一轮候选与结果摘要

- 上轮 exit46 相对 theme-fast 仍有近窗缺口，keep_watch；本轮对现行 robust 同端点确认后，中窗可守住且换手下降，但 2025/2026 缺口未修复，身份不变、无 evict/archive。
- `hkconnect_path3_weekly_lowvol_exit46_v20260907` 对 `hkconnect_path3_equal_elastic_weekly`：**keep_watch**。since_2020_01: CAGR 18.02%（Δ+0.16pp）、MaxDD Δ+37.57pp、Sharpe Δ+0.41、换手 Δ-18.43x；since_2023_01: CAGR 27.73%（Δ+7.37pp）、MaxDD Δ+23.70pp、Sharpe Δ+0.85、换手 Δ-19.19x；since_2026_01: CAGR -6.30%（Δ-20.86pp）、MaxDD Δ+1.31pp、Sharpe Δ-0.86、换手 Δ-26.72x。放宽周频退出预期降低换手且守住中窗；中窗改善但2025落后31.63个百分点、2026亏损，待近窗修复。
- 当前 `defensive` 若被 artifact 推入观察位仍属 `robust_observation`：进入观察位，不是强稳定 winner。

### 本轮候选 ID 与命令

- 五窗口同成本增量批次，本路径等价复现命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_equal_elastic_weekly`。逐窗 CAGR、Sharpe、MaxDD、换手、交易成本及参照差值见 `results/research/a_share/research_iteration_scorecard_20260921.json`；仅以上候选计入策略实验，参照确认和产物同步不计新增。

### 下一轮 focus 与第一条命令

- `weekly_turnover_reduction`；第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly`。若新交易端点可用，先更新 `--end-date`，继续同窗口比较。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`。
- `weekly_defensive_overlay`：`hkconnect_path3_theme_fast_weekly_defensive`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`。
- `cost_stress`：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`、`hkconnect_path3_weekly_lowvol_exit46_v20260907`。

## 2026-09-20 迭代：周频降换手仍待近窗修复

### 上一轮候选与结果摘要

- 上轮 exit46 相对 theme-fast 2020/2023 未越稳定性护栏，但 2025/2026 差距 18.55/14.54pp，keep_watch；defensive 进入观察位，不是强稳定 winner。本轮 coverage 预算优先，Path3 未实跑、身份未变。

### 本轮候选 ID 与命令

- 设计 exit46 对 theme-fast/defensive 的新交易端点确认；本轮未执行，不以 tracked 刷新代替实跑。

### 下一轮 focus 与第一条命令

- `weekly_turnover_reduction`；首命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_theme_fast_weekly,hkconnect_path3_theme_fast_weekly_defensive`。观察 2025 缺口及 2026 是否转正。

### Focus 候选池

- `weekly_turnover_reduction`：exit46、theme-fast；`weekly_defensive_overlay`：defensive、buffered；`cost_stress`：exit46、defensive。

## 2026-09-19 迭代：exit46 降换手但近窗缺口仍大（端点 2026-09-18）

### 上一轮候选与结果摘要

- exit46 相对 theme-fast 的 2020/2023 CAGR 仅低 `1.13/0.95pp`且换手降低约 `23x`，但 2025/2026 CAGR 分别低 `18.55/14.54pp`、2026 为负，判 `keep_watch`。自动 artifact 的 2017/中窗换位经二次门禁冻结；defensive 仍为 `robust_observation`，进入观察位，不是强稳定 winner。

### 本轮候选 ID 与命令

- `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_theme_fast_weekly,hkconnect_path3_theme_fast_weekly_defensive`。

### 下一轮 focus 与第一条命令

- 继续 `weekly_turnover_reduction`，复核 exit46/theme-fast/defensive；第一条命令同上，要求 2026 转正且 2025 差距显著收敛后才允许晋级。

### Focus 候选池

- `weekly_turnover_reduction`：exit46、theme-fast；`weekly_defensive_overlay`：defensive、buffered；`cost_stress`：exit46、defensive。

## 2026-09-18 迭代：exit46 降换手但近窗仍为负（端点 2026-09-17）

### 上一轮候选与结果摘要

- exit46 相对 theme-fast-weekly 的年换手降低约 `23–27x`，2020/2023 未触发硬护栏；但 2025 CAGR 低 `18.98pp`、2026 CAGR `-6.45%`，判 `keep_watch`。机械 artifact 换位已冻结，正式身份不变。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-17 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_theme_fast_weekly,hkconnect_path3_theme_fast_weekly_defensive`。

### 下一轮 focus 与第一条命令

- 继续 `weekly_turnover_reduction`，三方复核 exit46、theme-fast winner 与 defensive；晋级条件仍含 2026 非负。
- 第一条命令同上，端点随下一交易日推进。

### Focus 候选池

- `weekly_turnover_reduction`：exit46、theme-fast、defensive；禁止仅凭 artifact 排名更换身份。

## 2026-09-17 手动追加：theme-fast 中窗晋级，defensive 进入观察位（端点 2026-09-16）

### 上一轮候选与结果摘要

- exit46 相对 buffered 的年换手下降约 `23x`，2020/2023 未命中护栏，但 2025 CAGR 下降 `18.83pp`、2026 CAGR `-6.17%`，判 `keep_watch`；artifact 的2017单窗机械换位已冻结。
- 显式复跑后，`theme_fast_weekly_defensive` 相对 buffered 没有收益增量，但 2017 最差回撤略改善、2020/2023 换手约降 `1.36/0.80x`；artifact 将其推入 robust，判 `robust_observation`。该路径最差回撤仍约 `-51.3%`、年换手约 `31x`，进入观察位，不是强稳定 winner。
- `theme_fast_weekly` 相对 buffered 的 2020/2023 CAGR 提高约 `0.50/0.99pp`，风险与换手近似且无护栏，判 `promote` 并接替这两个窗口；2017增量不足、2026完全平票，均冻结原身份。

### 本轮候选 ID 与命令

- exit46：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_theme_fast_weekly_buffered`。
- robust 观察确认：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive,hkconnect_path3_theme_fast_weekly_buffered`。中窗晋级确认：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly`。

### 下一轮 focus 与第一条命令

- `weekly_turnover_reduction` 以已注册 exit46、theme-fast winner 与 defensive robust-observation 三方确认，要求2026为正且2023不触发护栏。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_theme_fast_weekly,hkconnect_path3_theme_fast_weekly_defensive`。

### Focus 候选池

- `weekly_turnover_reduction`：exit46、defensive；`weekly_defensive_overlay`：defensive、buffered。
- `cost_stress`：exit46、defensive；`weekly_exit_buffer`：exit46、buffered。均已注册，exit46 保留 active/watch。

## 2026-09-17 迭代：v37 降换手但收益失守，buffered 完成 artifact 晋级（端点 2026-09-16）

### 上一轮候选与结果摘要

- 上轮 exit46 为 `keep_watch`。本轮 v37-turnover-balance 将年换手降低约 `22.50-26.99x`，但 2020/2023 CAGR 下降 `4.28/8.63pp`，2026 CAGR `-9.28%`，判 `reject`。
- 同端点 artifact 复核发现既有 `hkconnect_path3_theme_fast_weekly_buffered` 相对 theme-fast 五窗口 CAGR 全部提高，2020/2023/2026 提高 `0.64/0.31/5.44pp`，换手近似且无护栏，判 `promote`；接替 2020/2023/2026 window winner 与 robust。仍保留年换手约 `31-37x`、2017 MaxDD 约 `-52%` 的高风险提示。

### 本轮候选 ID 与命令

- 新确认候选命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v37_turnover_balance,hkconnect_path3_theme_fast_weekly`。
- artifact 确认 ID：`hkconnect_path3_theme_fast_weekly_buffered` 对 `hkconnect_path3_theme_fast_weekly`；完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260917.json`。

### 下一轮 focus 与第一条命令

- 当前 focus 为 `weekly_turnover_reduction`；v37 失败后，下一轮用 exit46 对新 robust buffered，要求 2026 转正且 2023 CAGR 不下降超过 3pp。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_theme_fast_weekly_buffered`。

### Focus 候选池

- `weekly_turnover_reduction`：weekly-lowvol-exit46、theme-fast-weekly-buffered；`weekly_defensive_overlay`：theme-fast-defensive、theme-fast-buffered。
- `cost_stress`：exit46、equal-elastic-weekly；v37/v38 同形均停止扩展。

## 2026-09-16 迭代：exit46 降换手与风险，短窗仍负（端点 2026-09-15）

### 上一轮候选与结果摘要

- 上轮 v38 已 `reject`。本轮 weekly-lowvol-exit46 相对 theme-fast 的 2020/2023 CAGR 仅下降 `2.91/2.13pp`，Sharpe 提高 `0.217/0.404`，换手降低约 `23.69/23.12x`；但 2026 CAGR 仍为 `-6.48%`，判 `keep_watch`。正式身份不变。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-15 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_theme_fast_weekly`；记分卡：`results/research/a_share/research_iteration_scorecard_20260916.json`。

### 下一轮 focus 与第一条命令

- guard focus 为 `weekly_turnover_reduction`；下一步测 v37 turnover-balance，必须把 2026 修复为非负，同时保持 2023 CAGR 护栏。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-15 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v37_turnover_balance,hkconnect_path3_theme_fast_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v37-turnover-balance、weekly-lowvol-exit46；`weekly_defensive_overlay`：theme-fast-defensive、theme-fast-buffered。
- `cost_stress`：exit46、v37；v38 同形已失败，不再扩展。

## 2026-09-15 迭代：v38 低换手仍未修复近窗（端点 2026-09-14）

### 上一轮候选与结果摘要

- 上轮 theme-fast-defensive 留观。本轮 v38 相对 theme-fast 将年换手降低约 `23–28x`、长期 MaxDD 改善 `28.78pp`，但 2025/2026 CAGR 下降 `23.06/19.82pp`，2026仍为 `-3.49%`，判 `reject`。不能用低换手掩盖收益失效，正式身份不变。
- 港股静态池固定在代码切换前的 2026-09-11 名单，行情端点为 2026-09-14。

### 本轮候选 ID 与命令

- 候选 `hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`；参照 `hkconnect_path3_theme_fast_weekly`。
- 命令：`.venv/bin/python /tmp/aiinvestor_hk_backtest_20260915.py --end-date 2026-09-14 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly`。

### 下一轮 focus 与第一条命令

- guard focus 为 `weekly_turnover_reduction`；停止 v38 return-recovery 同形，改测 exit46 与 theme-fast，要求 2026 非负且 2023 CAGR 不下降超过 3pp。
- 第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-14 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_theme_fast_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：weekly-lowvol-exit46、equal-buffered-v37；v38 停止同形。
- `weekly_defensive_overlay`：theme-fast-defensive、theme-fast-buffered；`cost_stress`：exit46、v37。

## 2026-09-14 迭代：theme-fast-defensive 全窗为正但改善幅度不足（端点 2026-09-11）

### 上一轮候选与结果摘要

- 上轮 v38 以低换手但负短窗留观。本轮 `hkconnect_path3_theme_fast_weekly_defensive` 五窗 CAGR 均为正，但相对 theme-fast 的 2020/2023 CAGR 仅小幅变动，换手仍高，未形成可证实的增量，判 `keep_watch`。
- window winner/robust/tracked 身份未变，无 evict/archive。

### 本轮候选 ID 与命令

- 候选 `hkconnect_path3_theme_fast_weekly_defensive`。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive`；scorecard：`results/research/a_share/research_iteration_scorecard_20260914.json`。

### 下一轮 focus 与第一条命令

- focus 仍为 `weekly_turnover_reduction`；将 v38 低换手修复与 theme-fast 同跑，要求 2026 转正且不牺牲 2023 收益。
- 第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v38-return-recovery、weekly-lowvol-exit46；`weekly_defensive_overlay`：theme-fast-defensive、theme-fast-buffered。
- `cost_stress`：v38-return-recovery、stable equal-buffered turnover4-exit42。

## 2026-09-13 迭代：v38 大幅降换手但 2026 仍为负（端点 2026-09-11）

### 上一轮候选与结果摘要

- 上轮 v36 `reject`。本轮 `hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery` 相对 theme-fast robust 的 2020/2023 CAGR低 `2.81/1.94pp`，但 Sharpe提高 `0.217/0.404`、换手下降 `23.54/22.92x`；2026 CAGR仍为 `-4.50%`，判 `keep_watch`。正式 winner/robust/tracked 不变，无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`；scorecard：`results/research/a_share/research_iteration_scorecard_20260913.json`。

### 下一轮 focus 提示

- guard focus `weekly_turnover_reduction`。保留 v38 的风险/换手改善，下一轮与正式 theme-fast 同跑，观察能否把 2026 修复为非负。
- 第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v38-return-recovery、exit46；`weekly_defensive_overlay`：theme-fast-defensive、theme-fast-buffered。
- `cost_stress`：v38-return-recovery、equal-buffered-v36。

## 2026-09-12 迭代：v36 大幅降换手但收益修复失败（端点 2026-09-11）

### 上一轮/本轮结果摘要

- 上轮 buffered `keep_watch`。本轮 `v36_return_recovery` 相对 defensive 把换手降低约21-25x，但2023 CAGR下降 `9.42pp`、2026 CAGR `-14.00%`，判 `reject`；不能用低换手掩盖收益失效。winner/robust/tracked不变，无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery`。

### 下一轮 focus 与第一条命令

- guard focus `weekly_turnover_reduction`。下一轮测试低波 v38 与 defensive，对换手、2023 CAGR和2026正收益设置三重门槛。
- 第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly_defensive`。

### Focus 候选池

- `weekly_turnover_reduction`：v38-return-recovery、theme-fast-defensive；`weekly_defensive_overlay`：theme-fast-defensive、theme-fast-buffered。
- `cost_stress`：equal-elastic-weekly、weekly-lowvol-exit46。

## 2026-09-11 迭代：buffered 收益贴近基准但换手过高（端点 2026-09-10）

### 上一轮/本轮结果摘要

- 上一轮 exit46 `keep_watch`、turnover12 `reject`。本轮 `hkconnect_path3_theme_fast_weekly_buffered` 五窗 CAGR 均为正，2020/2023 仅比 defensive 高 `0.37/0.10pp`，但年均换手 `31-37x`，综合判 `keep_watch`。未改变 winner、robust 或 tracked，无 evict/archive。

### 本轮候选 ID 与命令

- 候选 `hkconnect_path3_theme_fast_weekly_buffered`；命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-10 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_buffered`。

### 下一轮 focus 与第一条命令

- guard focus `weekly_turnover_reduction`。下一轮比较 v36/v38 return-recovery，要求 turnover 显著低于 buffered 且 2026 不转负。
- 第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-10 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`。

### Focus 候选池

- `weekly_turnover_reduction`：v36-return-recovery、v38-return-recovery。
- `weekly_defensive_overlay`：theme-fast-weekly-defensive、theme-fast-weekly-buffered。
- `cost_stress`：equal-elastic-weekly、weekly-lowvol-exit46-v20260907。

## 2026-09-10 迭代：exit46 留观，turnover12 中窗与换手双失守（端点 2026-09-09）

### 上一轮/本轮结果摘要

- exit46 相对正式 defensive，2020/2023 CAGR `-1.72/-0.40pp`，未触发硬护栏但 2026 `-4.88%`、turnover `9.42x`，留 `keep_watch`。turnover12 在 2023 CAGR 低 `8.24pp`、2026 `-17.35%` 且 turnover `32.14x`，判 `reject`；正式身份不变。

### 本轮候选 ID 与命令

- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-09 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48`。

### 下一轮 focus 与第一条命令

- guard focus：`weekly_turnover_reduction`。保留 exit46 风险边界，换回正式 buffered 对照，停止 turnover12 高换手分支。
- 第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-09 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_theme_fast_weekly_buffered`。

### Focus 候选池

- `weekly_turnover_reduction`：exit46-v20260907；stable-weekly-lowvol-buffered-v38-return-recovery。
- `weekly_defensive_overlay` / `cost_stress`：theme-fast-weekly-buffered；正式 defensive。

## 2026-09-09 迭代：exit46 维持风险观察、短窗仍负（端点 2026-09-08）

### 上一轮/本轮结果摘要

- `hkconnect_path3_weekly_lowvol_exit46_v20260907` 继续 `keep_watch`：2020/2023 CAGR 相对正式 robust 为 `-1.70/-0.37pp`，风险较温和，但 2026 CAGR `-4.84%`、turnover `9.46x`。正式身份不变，无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-08 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48`。

### 下一轮 focus 与第一条命令

- guard focus：`weekly_turnover_reduction`。继续 exit46 与 defensive overlay 对照，优先压低换手并要求 2026 恢复非负。
- 第一条命令沿用本轮双候选五窗命令。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_weekly_lowvol_exit46_v20260907`；`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`。
- `weekly_defensive_overlay` / `cost_stress`：`hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48`；`hkconnect_path3_theme_fast_weekly_buffered`。

## 2026-09-08 迭代：exit46 风险改善但短窗未修复（端点 2026-09-07）

### 上一轮候选与结果摘要

- 上轮 exit46 相对旧 v38 大幅改善回撤但 2026 为负，判 `keep_watch`；本轮改与正式 robust `theme_fast_weekly_buffered` 比较。

### 本轮候选 ID 与命令

- `hkconnect_path3_weekly_lowvol_exit46_v20260907`：`keep_watch`。相对正式 robust 的 2020 CAGR `-2.22pp`、MaxDD 改善 `19.95pp`，2023 CAGR仅低 `0.76pp`、Sharpe提高 `0.431`；但 2026 CAGR `-5.11%`、turnover `9.50x`，尚不是跨窗强 winner。
- 实跑命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-07 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907`。正式 winner/robust/tracked 不变，无 evict/archive。

### 下一轮 focus 提示

- guard focus：`weekly_turnover_reduction`。下一轮与正式 robust 同跑，目标是保持回撤优势并把 2026 恢复到非负；本轮未扩跑是 coverage blocker 降档。
- 第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-07 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_theme_fast_weekly_buffered`。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_weekly_lowvol_exit46_v20260907`；`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`。
- `weekly_defensive_overlay` / `cost_stress`：`hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48`；`hkconnect_path3_theme_fast_weekly_buffered`。

## 2026-09-07 迭代：新参数竞争与弱候选退出（端点2026-09-04）

### 上一轮候选与结果摘要

- `hkconnect_path3_theme_fast_weekly_defensive_turnover3_exit58_v16_stable_blend`：`reject`。2020/2023稳定性护栏命中since_2020_01:cagr,since_2023_01:cagr；2020 CAGR/MaxDD差分=-0.0897/0.2530，2023=-0.1296/0.1315，2026 CAGR=-0.0818，不支持晋级。
- `hkconnect_path3_theme_fast_weekly_defensive_turnover4_exit58_v15_stable_blend`：`reject`。2020/2023稳定性护栏命中since_2020_01:cagr,since_2023_01:cagr；2020 CAGR/MaxDD差分=-0.0742/0.2670，2023=-0.1096/0.1432，2026 CAGR=-0.0625，不支持晋级。

### 本轮候选 ID 与命令

- 候选 `hkconnect_path3_weekly_lowvol_exit46_v20260907`：`keep_watch`。假设：相对v38放宽出场阈值36%至46%，检验减少周频换手后是否保住中窗风险与2026收益。2020 CAGR/MaxDD差分 -1.14/33.00pp，2023差分 4.70/19.76pp；2026 CAGR -2.02%，年均换手 9.31x。未触发中窗护栏；中窗改善或风险边界可观察，但短窗、绝对收益或成本未同时改善。
  - 五窗口同指标详情：`results/research/a_share/research_iteration_scorecard_20260907.json`；window winner/robust变化：False，tracked身份变化：False。
- 五窗实跑批次保存在 `research_iteration_manifest_20260907.json`；本路径等价增量重现命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907`。覆盖 since_2017_01 / since_2020_01 / since_2023_01 / since_2025_01 / since_2026_01。
- evict/archive：`hkconnect_path3_breakout_cashoff_weekly`。当前端点非winner/robust集合内minCAGR最弱，退出active避免候选池净扩张；保留定义与历史结果证据：`{"min_cagr": -0.22544473, "worst_maxdd": -0.63462884, "windows": ["since_2017_01", "since_2020_01", "since_2023_01", "since_2025_01", "since_2026_01"]}`。

### 下一轮 focus 提示

- guard focus：`weekly_turnover_reduction`。下一轮第一条可执行命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_weekly_lowvol_exit46_v20260907,hkconnect_path3_equal_elastic_weekly`。
- 本轮此路径已经实跑；没有把同步、coverage或candidate-pass算作新增实验。其余候选未跑原因：Path2阻塞场景将证券新参数预算降至14个，优先满足12条path的竞争动作；下一轮端点推进或上述观察条件满足后继续。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_weekly_lowvol_exit46_v20260907`；`hkconnect_path3_equal_elastic_weekly`。
- `weekly_defensive_overlay`：`hkconnect_path3_weekly_lowvol_exit46_v20260907`；`hkconnect_path3_equal_elastic_weekly`。
- `cost_stress`：`hkconnect_path3_weekly_lowvol_exit46_v20260907`；`hkconnect_path3_equal_elastic_weekly`。


## 2026-09-06 迭代：v16/v15降风险换手但中窗收益仍破坏（端点 2026-09-04）

### 上一轮候选与结果摘要

- 上轮turnover12降低中窗风险但绝对换手仍高、2026为负，只 `keep_watch`；本轮按 `weekly_turnover_reduction` 收紧到v16/v15。

### 本轮候选 ID 与命令

- 五窗实跑 `hkconnect_path3_theme_fast_weekly_defensive_turnover3_exit58_v16_stable_blend`、`hkconnect_path3_theme_fast_weekly_defensive_turnover4_exit58_v15_stable_blend`；命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover3_exit58_v16_stable_blend,hkconnect_path3_theme_fast_weekly_defensive_turnover4_exit58_v15_stable_blend`。
- v16相对equal-elastic的2020/2023 CAGR下降 `8.97/12.96pp`，v15下降 `7.42/10.96pp`，均命中护栏；两者虽将回撤改善 `13-27pp`、换手降低约 `8.7-10.0x`，绝对换手仍约 `17-23x`且2026为负，均 `reject`。winner/robust/tracked不变，无 evict/archive。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 停止v16/v15同形，回到v38风险前沿并要求年内修复；第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v38-return-recovery、turnover12；`weekly_return_recovery`：v38、equal-elastic；`weekly_drawdown_control`：v38、theme-fast-defensive；`cost_stress`：v38、turnover12。

## 2026-09-05 迭代：turnover12 改善中窗风险，短窗与绝对换手仍失控（端点 2026-09-04）

### 上一轮候选与结果摘要

- 上轮 defensive 在2020/2023降低回撤但2026转负，只 `keep_watch`；本轮沿 weekly_turnover_reduction 确认 turnover12/exit48。

### 本轮候选 ID 与命令

- 五窗实跑 `hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48`；命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48`。
- 相对 equal-elastic，2020/2023 CAGR提高 `2.88/1.37pp`、MaxDD改善 `20.91/19.60pp`、换手降低 `3.16/3.72x`；但绝对换手仍高达约 `23.64/24.04x`，2025/2026 CAGR分别低 `29.73/31.64pp`且2026为 `-11.42%`，判 `keep_watch`。它继续占据2020 window winner但不构成跨窗晋级，robust/tracked ID不变，无 evict/archive。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 转验更强限换手的 v16/v15，要求2026非负。第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover3_exit58_v16_stable_blend,hkconnect_path3_theme_fast_weekly_defensive_turnover4_exit58_v15_stable_blend`。

### Focus 候选池

- `weekly_turnover_reduction`：v16-stable-blend、v15-stable-blend；`weekly_return_recovery`：v16、v38-return-recovery；`weekly_drawdown_control`：v15、defensive-wide；`cost_stress`：v16、v13-cost-stress。

## 2026-09-04 迭代：defensive 大幅降回撤但短窗转负（端点 2026-09-03）

### 上一轮候选与结果摘要

- 上轮 v38 保留中窗风险/低换手优势但 2026 仍负，只 `keep_watch`；v39 仍未注册。

### 本轮候选 ID 与命令

- 五窗实跑 `hkconnect_path3_theme_fast_weekly_defensive`；命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-03 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive`。
- 相对 equal-elastic，2020/2023 MaxDD改善 `13.19/19.18pp`，2023 CAGR提高 `2.55pp`；但换手更高，2025 CAGR低 `24.37pp`且2026为 `-9.67%`，只 `keep_watch`。未成为强稳定 winner，window winner/robust/tracked 不变，无 evict/archive。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 先用已注册 turnover12/exit48 与 v38 做正交比较；第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-03 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly`。v39 未跑原因：生成器仍未注册。

### Focus 候选池

- `weekly_turnover_reduction`：defensive-turnover12、v38-return；`weekly_return_recovery`：defensive-turnover12、equal-elastic；`weekly_drawdown_control`：v38、theme-fast-defensive；`cost_stress`：v38、defensive-turnover12。

## 2026-09-03 迭代：v38 中窗风险前沿仍未修复年内收益（端点 2026-09-02）

### 上一轮候选与结果摘要

- 上轮 v38 显著降低回撤/换手但2026仍负，只 `keep_watch`；计划 v39 仍未注册，未空跑。

### 本轮候选 ID 与命令

- 五窗确认 `hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`；命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`。
- 相对 equal-elastic，2020 CAGR低 `1.40pp`，但 Sharpe高 `0.330`、MaxDD改善 `32.93pp`、换手低 `18.84x`；2023 CAGR高 `4.28pp`，但2026为 `-3.83%`，判 `keep_watch`。未成为强稳定 winner，无 evict/archive。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 在 v39 注册前继续已注册正交候选；第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly_defensive,hkconnect_path3_equal_elastic_weekly`。v39 未跑原因：当前生成器未注册。

### Focus 候选池

- `weekly_turnover_reduction`：v38-return、theme-fast-defensive；`weekly_return_recovery`：theme-fast-buffered、equal-elastic；`weekly_drawdown_control`：v38、theme-fast-defensive；`cost_stress`：v38、theme-fast-buffered。


## 2026-09-02 迭代：v38 继续显著降换手但年内恢复失败（端点 2026-09-01）

### 上一轮候选与结果摘要

- 上轮 v38 相对 equal-elastic 已显著改善回撤/换手，但2026仍负；计划 v39 仍未注册，不能空跑。

### 本轮候选 ID 与命令

- 实跑 `hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`；命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-01 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`。未跑 v39 原因：当前生成器未注册。
- v38 相对 equal-elastic 的 2020 CAGR低 `1.72pp`，但 Sharpe提高 `0.330`、MaxDD改善 `32.93pp`、turnover下降 `18.85x`；2023 CAGR提高 `3.66pp`，但2026仍为 `-4.14%`，判 `keep_watch`。正式观察位不是强稳定 winner，无 evict/archive。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 在 v39 注册前先执行已注册的可比命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-01 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly_defensive,hkconnect_path3_equal_elastic_weekly`；v39 注册后再替换首项。

### Focus 候选池

- `weekly_turnover_reduction`：v38-return、theme-fast-defensive；`weekly_return_recovery`：theme-fast-buffered、equal-elastic；`weekly_drawdown_control`：v38、theme-fast-defensive；`cost_stress`：v38、theme-fast-buffered。

## 2026-09-01 迭代：v38 风险成本前沿仍未恢复年内收益（端点 2026-08-31）

### 上一轮候选与结果摘要

- `hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery` 相对 equal-elastic 的2020 CAGR低 `1.62pp`，但Sharpe提高 `0.330`、MaxDD改善 `32.93pp`、turnover下降 `18.86x`；2023 CAGR提高 `3.87pp`，但2026仍为 `-3.06%`，判 `keep_watch`。正式观察位仍不是强稳定 winner，无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 转验 v39-ytd-risk-repair；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v39_ytd_risk_repair,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v39-ytd-repair、v38-return；`weekly_return_recovery`：v39、equal-elastic；`weekly_drawdown_control`：v38、theme-fast-defensive；`cost_stress`：v38、theme-fast-buffered。

## 2026-08-31 迭代：theme-fast buffered 中窗改善但高换手与负年内仍在（端点 2026-08-28）

### 上一轮候选与结果摘要

- 计划对照 `hkconnect_path3_equal_elastic_cashoff_weekly` 当前未在 HK 生成器注册，本轮未空跑，改用已注册的 `hkconnect_path3_theme_fast_weekly_buffered`。该候选相对 equal-elastic 的 2023 CAGR/MaxDD提高 `3.07/19.18pp`，但2026 CAGR `-0.71%`、turnover约 `34.66x`，判 `keep_watch`。
- 假设“buffered 可把换手压回20x以内且保持年内正收益”不获支持；equal-elastic 路径观察位仍因高换手/深历史回撤不是强稳定 winner。正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- 实跑 ID：`hkconnect_path3_theme_fast_weekly_buffered`；未跑 ID：`hkconnect_path3_equal_elastic_cashoff_weekly`，原因是当前生成器未注册。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_buffered`。

### 下一轮 focus 提示

- `weekly_turnover_reduction`：不再调用未注册 cashoff，改用 v38 与 defensive 对照 equal-elastic，要求2026非负且 turnover低于20x。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly_defensive,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v38-return、theme-fast-defensive；`weekly_return_recovery`：theme-fast-buffered、equal-elastic；`weekly_drawdown_control`：v38-return、theme-fast-defensive；`cost_stress`：v38-return、theme-fast-buffered。

## 2026-08-30 迭代：v38 大幅降换手但年内仍负（端点 2026-08-28）

### 上一轮候选与结果摘要

- `hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery` 相对 equal-elastic 的 2020 CAGR `-2.46pp`、2023 `+2.25pp`，MaxDD 改善 `32.93/19.77pp`，turnover 下降约 `18.7/19.7x`；但 2026 CAGR `-3.97%`，判 `keep_watch`。
- 假设“v38 可用显著降换手和回撤修复换取不超过 3pp 的中窗损失”在 2020/2023 成立，但年内恢复未成立；正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- 确认 ID：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`。

### 下一轮 focus 提示

- `weekly_turnover_reduction`：用 cashoff / equal 对照 v38，要求 2026 非负且 2020 CAGR 不再下降超过 3pp。第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_cashoff_weekly,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_equal_elastic_cashoff_weekly`。
- `weekly_return_recovery`：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_equal_elastic_weekly`。
- `weekly_drawdown_control`：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`。

## 2026-08-29 迭代：低换手修复的年内转负与 selector 替补（端点 2026-08-28）

### 上一轮候选与结果摘要

- 计划候选 `v37_turnover_balance` 不在当前 HK 生成器注册集合，被安全跳过；已用注册的 `v38_return_recovery` 替补。v38 把换手压至约 `9.40x`、2023 CAGR提高 `2.25pp`且回撤改善约 `19.77pp`，但2026 CAGR `-3.97%`，判 `keep_watch`。
- `theme_fast_weekly_buffered` 的2023 CAGR提高 `3.07pp`，但2026为 `-0.71%`、换手仍约 `34.66x`，仅 `keep_watch`；equal-elastic 约 `36.79x` 换手且历史回撤深，继续 `robust_observation`：进入观察位，不是强稳定 winner。正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：原计划 `hkconnect_path3_stable_weekly_equal_buffered_v37_turnover_balance`（未注册、未跑）；实际替补 `hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_equal_elastic_weekly`。
- 主批次命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v37_turnover_balance,hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_equal_elastic_weekly`；替补命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 不再调用未注册 v37，改验 v38 与 cashoff 成本前沿，要求2026转正且 turnover低于20x；下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_cashoff_weekly,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v38-return、equal-elastic-cashoff；`cost_stress`：cashoff、v38；`weekly_defensive_overlay`：theme-fast-buffered、cashoff；`weekly_exit_buffer`：v38-return、theme-fast-buffered。

## 2026-08-28 迭代：return recovery 降换手但年内转负（端点 2026-08-27）

### 上一轮候选与结果摘要

- `stable_v38_return_recovery` 把换手压至约 `8-10x`，2023 CAGR/MaxDD相对 equal-elastic 改善 `2.09/19.77pp`，但2026 CAGR `-4.06%`，判 `keep_watch`；`equal_elastic_cashoff` 2026保持 `34.32%`，但换手仍约 `37.55x`，同为 `keep_watch`。
- equal-elastic artifact位继续 `robust_observation`：约 `27-38x` 换手与深历史回撤不可接受，进入观察位，不是强稳定 winner。假设“v38可降到20x以下且维持正短窗”仅支持成本目标；正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_equal_elastic_cashoff_weekly`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_cashoff_weekly,hkconnect_path3_equal_elastic_weekly`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 转验 v37 turnover-balance 与 theme-fast buffered，要求2026转正且 turnover保持20x以内；下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v37_turnover_balance,hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v37-turnover-balance、v38-return；`cost_stress`：equal-elastic-cashoff、v37；`weekly_defensive_overlay`：theme-fast-buffered、cashoff；`weekly_exit_buffer`：v38-return、theme-fast-buffered。

## 2026-08-27 迭代：defensive 与 cashoff 的成本前沿确认（端点 2026-08-26）

### 上一轮候选与结果摘要

- `theme_fast_weekly_defensive` 未触发中窗护栏，2023 CAGR/MaxDD 相对 equal-elastic 改善 `3.19/19.18pp`，但 2026 CAGR仅 `2.39%`、换手约 `35.52x`，`keep_watch`；`equal_elastic_cashoff` 中窗差分小、2026 CAGR `35.99%`，但换手仍约 `37.71x`，同为 `keep_watch`。
- equal-elastic artifact 位继续 `robust_observation`：高换手与深历史回撤仍不可接受，进入观察位，不是强稳定 winner。假设“defensive/cashoff 可把 turnover 压至20x附近”不获支持；正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_theme_fast_weekly_defensive`、`hkconnect_path3_equal_elastic_cashoff_weekly`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive,hkconnect_path3_equal_elastic_cashoff_weekly,hkconnect_path3_equal_elastic_weekly`。

### 下一轮 focus 提示

- `cost_stress` 以 v38-return 与 cashoff 比较收益恢复/换手折中，要求 2026 保持正收益并把 turnover 压回20x以内；下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_cashoff_weekly,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `cost_stress`：v38-return、equal-elastic-cashoff；`weekly_defensive_overlay`：theme-fast-defensive、cashoff；`weekly_exit_buffer`：v38-return、theme-fast-buffered；`elasticity`：equal-elastic、equal-elastic-cashoff。

## 2026-08-26 迭代：wide-cost 与 cashoff 成本前沿确认（端点 2026-08-25）

### 上一轮候选与结果摘要

- `wide_cost_guard` 将2020/2023换手降低约 `18.12/18.59x`、MaxDD显著改善，但2023 CAGR下降 `3.79pp`并触发护栏，2026 CAGR `-8.35%`，判 `reject`。`equal_elastic_cashoff` 的2020/2023 CAGR只下降 `1.55/1.37pp`、换手降低 `3.71/2.08x`，未触发中窗护栏且2026仍正，判 `keep_watch`；但绝对换手仍约 `23-38x`。
- `equal_elastic_weekly` 五窗均为路径内部 robust，但最差 MaxDD `-53.42%`、平均换手约 `30.78x`，继续 `robust_observation`：进入观察位，不是强稳定 winner。假设“cashoff 能形成成本前沿”部分获支持；正式 robust/tracked 未变，无 evict/archive。完整卡见 `results/research/a_share/research_iteration_scorecard_20260826.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`、`hkconnect_path3_equal_elastic_cashoff_weekly`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_cashoff_weekly,hkconnect_path3_equal_elastic_weekly`。

### 下一轮 focus 提示

- rotation=`cost_stress`，以 cashoff 为成本前沿，比较 theme-fast defensive 是否能进一步改善回撤且把 turnover 压至20x附近；下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive,hkconnect_path3_equal_elastic_cashoff_weekly,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `cost_stress`：theme-fast-defensive、equal-elastic-cashoff；`weekly_defensive_overlay`：theme-fast-defensive、cashoff；`weekly_exit_buffer`：v38-return、theme-fast-buffered；`elasticity`：equal-elastic、equal-elastic-cashoff。

## 2026-08-25 迭代：soft-riskoff 低换手防守未守住收益（端点 2026-08-24）

### 上一轮候选与结果摘要

- `soft-riskoff-v26` 五窗口零交易，2020/2023 CAGR分别低于 equal-elastic `20.16/24.40pp`；`soft-riskoff-v29` 虽将换手降至约 `4.56/5.10x`，但2020/2023 CAGR下降 `9.33/12.67pp`，两者均 `reject`。假设“soft-riskoff可把换手压至10x内且保住中窗收益”不获支持。
- `equal_elastic_weekly` 2026 CAGR `28.69%`，但2020/2023 MaxDD为 `-53.42/-38.26%`、换手约 `26.94/27.95x`，维持 `robust_observation`：进入观察位，不是强稳定 winner。正式 robust/tracked 未变，无 evict/archive。完整卡见 `results/research/a_share/research_iteration_scorecard_20260825.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit48_v26_weekly_defensive_overlay`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit48_v26_weekly_defensive_overlay,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay,hkconnect_path3_equal_elastic_weekly`。

### 下一轮 focus 提示

- rotation=`cost_stress`，改验 wide-cost 与 cashoff 成本前沿，不再继续零交易 soft-riskoff；下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_cashoff_weekly,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `cost_stress`：wide-cost、equal-elastic-cashoff；`weekly_defensive_overlay`：theme-fast-defensive、cashoff；`weekly_exit_buffer`：v38-return、theme-fast-buffered；`elasticity`：equal-elastic、equal-elastic-cashoff。

## 2026-08-24 迭代：周频防守与收益/换手折中确认（端点 2026-08-21）

### 上一轮候选与结果摘要

- `v38_return_recovery` 的 2020/2023 CAGR相对 equal-elastic 为 `-2.36/+2.49pp`，turnover下降约 `18.7/19.7x`、回撤显著改善，但 2026 CAGR `-1.92%`，判 `keep_watch`。`theme_fast_buffered` 2023改善但平均换手仍约 `32.4x`、2026仅 `1.01%`；`equal_elastic_cashoff` 将换手降低约 `2-4x`且中窗损失小，二者同为 `keep_watch`。
- 假设“defensive/buffered/cashoff可降低成本且不丢中窗收益”部分获支持，但没有候选同时修复年内收益与高换手；正式 robust/tracked 未改变，无 evict/archive。Path3 已连续停滞5轮，下一轮改验低换手 defensive overlay。完整卡见 `results/research/a_share/research_iteration_scorecard_20260824.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_equal_elastic_cashoff_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_equal_elastic_cashoff_weekly`。

### 下一轮 focus 提示

- rotation=`weekly_defensive_overlay`，下一轮改验 soft-riskoff v26/v29，目标是把 turnover降至10x以内且2026保持正收益；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit48_v26_weekly_defensive_overlay,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_defensive_overlay`：soft-riskoff-v26、soft-riskoff-v29；`weekly_exit_buffer`：v38-return、theme-fast-buffered；`cost_stress`：wide-cost、cashoff；`elasticity`：equal-elastic、equal-elastic-cashoff。

## 2026-08-23 迭代：defensive / wide-cost 周频折中确认（端点 2026-08-21）

### 上一轮候选与结果摘要

- `theme_fast_weekly_defensive` 未命中中窗护栏且 2023 CAGR提高 `3.02pp`、回撤改善 `19.18pp`，但平均换手约 `31.74x`、最差 MaxDD `-49.78%`，判 `keep_watch`；`wide_cost_guard` 的 2023 CAGR下降 `3.47pp`，触发护栏并 `reject`。
- `equal_elastic_cashoff_weekly` 中窗损失小但平均换手 `28.51x`、最差 MaxDD `-52.19%`，`keep_watch`；artifact robust `equal_elastic_weekly` 仍为 `robust_observation`，进入观察位，不是强稳定 winner。无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_theme_fast_weekly_defensive`、`hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`、`hkconnect_path3_equal_elastic_cashoff_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_cashoff_weekly`。

### 下一轮 focus 提示

- `weekly_defensive_overlay` 继续以 cashoff 为成本前沿，比较 return-recovery 与 buffered theme-fast，要求 2026 不转负；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_equal_elastic_cashoff_weekly`。

### Focus 候选池

- `weekly_defensive_overlay`：theme-fast-defensive、equal-elastic-cashoff；`weekly_exit_buffer`：v38-return、theme-fast-buffered；`cost_stress`：wide-cost、cashoff；`elasticity`：equal-elastic、equal-elastic-cashoff。

## 2026-08-22 迭代：cashoff 与 buffered 周频折中确认（端点 2026-08-21）

### 上一轮候选与结果摘要

- `equal_elastic_cashoff` 相对 equal-elastic 在 2020/2023 CAGR仅下降 `1.55/1.36pp`，turnover下降约 `3.70/2.07x`，但最差回撤仍深，判 `keep_watch`。`theme_fast_buffered` 改善 2023 CAGR/回撤，但 2025 CAGR下降 `24.80pp`、2026仅 `1.01%`，判 `keep_watch`。
- `equal_elastic_weekly` 2026 CAGR `35.29%`，但五窗平均 turnover约 `30.32x`、最差 MaxDD `-53.42%`，只能 `robust_observation`：进入观察位，不是强稳定 winner。正式 robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_equal_elastic_cashoff_weekly`、`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_equal_elastic_cashoff_weekly,hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_equal_elastic_weekly`。

### 下一轮 focus 提示

- `weekly_defensive_overlay` 保留 cashoff 作为成本前沿，下一轮比较 defensive 与 wide-cost，要求 2026 不转负且 turnover继续下降；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_cashoff_weekly`。

### Focus 候选池

- `weekly_defensive_overlay`：theme-fast-defensive、equal-elastic-cashoff；`weekly_exit_buffer`：v38-return、theme-fast-buffered；`cost_stress`：wide-cost、cashoff；`elasticity`：equal-elastic、equal-elastic-cashoff。

## 2026-08-21 迭代：周频收益恢复与成本边界确认（端点 2026-08-20）

### 上一轮候选与结果摘要

- `v38_return_recovery` 相对 equal-elastic 的 2020 CAGR仅下降 `2.34pp`、2023改善 `2.55pp`，且中窗回撤改善约 `20-33pp`、turnover显著下降；但 2026 CAGR仍为 `-4.47%`，判 `keep_watch`。`turnover4_exit42` 的 2023 CAGR下降 `4.28pp` 且 2026为 `-1.17%`，`reject`。
- `equal_elastic_weekly` 虽 2026 CAGR `32.37%`，但 turnover `37.50x`、最差 MaxDD仍深，只作 `robust_observation`：进入观察位，不是强稳定 winner。正式 artifact 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-20 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42,hkconnect_path3_equal_elastic_weekly`。

### 下一轮 focus 提示

- `weekly_defensive_overlay` 停止 v21/v29 同形，改用 cashoff 与 buffered theme-fast 检查收益恢复/换手折中；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_equal_elastic_cashoff_weekly,hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_defensive_overlay`：equal-elastic-cashoff、theme-fast-buffered；`weekly_exit_buffer`：v38-return、turnover4-exit42；`cost_stress`：wide-cost、turnover4；`elasticity`：equal-elastic、equal-elastic-cashoff。

## 2026-08-20 迭代：周度防守 overlay 失败确认（端点 2026-08-19）

### 上一轮候选与结果摘要

- `defensive_overlay v21/v29` 相对锚在 2020/2023 CAGR 分别下降约 `10.45/14.07pp` 与 `9.20/12.42pp`，且 2026 为负，均 `reject`。`equal_elastic_weekly` 因 turnover `37.67x`、最差 MaxDD `-53.42%`，只判 `robust_observation`：进入观察位，不是强稳定 winner。实验假设“软 risk-off 可降低回撤并保留周度收益”不成立；正式 winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v21_defensive_overlay`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v21_defensive_overlay,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay,hkconnect_path3_equal_elastic_weekly`。

### 下一轮 focus 提示

- 转向 `weekly_exit_buffer`，以收益恢复优先并把 turnover 压回可执行区间；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_exit_buffer`：v38-return-recovery、turnover4-exit42；`weekly_defensive_overlay`：v21、v29（停止同形）；`cost_stress`：wide-cost、turnover4；`elasticity`：equal-elastic、equal-elastic-cashoff。

## 2026-08-19 迭代：周频低换手与收益边界确认（端点 2026-08-18）

### 上一轮候选与结果摘要

- `wide_cost_guard` / `turnover4_exit42` 相对 equal-elastic 大幅改善 MaxDD并把 2026 turnover降到 `10.75/9.24x`，但 2025 CAGR下降 `42.67/32.45pp`，2026 CAGR为 `-11.37/-3.36%`；前者未触发中窗 CAGR护栏，后者 2023 CAGR下降 `3.79pp`，均仅 `keep_watch`。`equal_elastic_weekly` 因 2026 turnover `37.84x`，只作 `robust_observation`：进入观察位，不是强稳定 winner。正式 artifact 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42,hkconnect_path3_equal_elastic_weekly`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 保留 turnover4 风险前沿，并用 v38-return 检查短窗修复；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v38-return、turnover4-exit42；`weekly_defensive_overlay`：v21-overlay、v29-overlay；`cost_stress`：wide-cost-guard、turnover4；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-18 迭代：周频换手候选排队（端点 2026-08-18）

### 上一轮候选与结果摘要

- 上一轮 `v36_return_recovery` 因 2023 CAGR护栏与 2026 负收益 `reject`，`v38_return_recovery` 虽明显改善 MaxDD/turnover，但 2026 仍为负，仅 `keep_watch`；`equal_elastic_weekly` 为 `promote` incumbent，但 turnover 高。本轮因 23:07 启动、HK 新增预算优先覆盖 Path2/4/5，Path3 未实跑新增 ID；非 coverage blocking。正式 winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

- 本轮未实跑新增 ID；下一批保留 `wide_cost_guard`、`turnover4_exit42` 与 `equal_elastic_weekly` 锚。未跑原因是日更窗口压缩。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42,hkconnect_path3_equal_elastic_weekly`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 要求候选在 turnover 明显下降的同时保持 2020/2023 CAGR护栏，并以 2026 转正作为继续 active watch 的必要条件。

### Focus 候选池

- `weekly_turnover_reduction`：v38-return、turnover4-exit42；`weekly_defensive_overlay`：v21-overlay、v29-overlay；`cost_stress`：wide-cost-guard、turnover4；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-16 迭代：周频 return-recovery 风险收益确认（端点 2026-08-14）

### 上一轮候选与结果摘要

- `v36_return_recovery` 相对 robust `equal_elastic_weekly` 的 2023 CAGR下降 `3.01pp`，2026 CAGR `-14.43%`，触发硬护栏并 `reject`；`v38_return_recovery` 的 2020 CAGR仅下降 `1.68pp`、2023 CAGR改善 `3.75pp`，MaxDD改善约 `20-33pp`、turnover少约 `18-28x`，但 2026 CAGR仍 `-8.60%`，仅 `keep_watch`。`equal_elastic_weekly` 同窗 `promote`，但 2026 turnover `37.02x` 仍是成本风险；正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery`、`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-14 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 停止 v36，保留 v38 风险改善并转查中等换手 cost guard；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v38-return、turnover4-exit42；`weekly_defensive_overlay`：v21-overlay、v29-overlay；`cost_stress`：wide-cost-guard、turnover4；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-15 迭代：周频收益恢复与换手护栏确认（端点 2026-08-14）

### 上一轮候选与结果摘要

- `v38_return_recovery` 相对 robust `equal_elastic_weekly` 的 2020 CAGR仅下降 `1.68pp`、2023 CAGR改善 `3.75pp`，MaxDD改善约 `19.8–32.9pp`、turnover显著降低，但 2026 CAGR `-8.60%`，`keep_watch`。`turnover4_exit42` 的 2023 CAGR下降 `3.13pp`、2026 CAGR `-5.97%`，也仅 `keep_watch`；防守有效但短窗收益未修复。
- `equal_elastic_cashoff_weekly` 在 2025/2026 继续占 window 位，但 2026 turnover `37.02x`、最差回撤仍深，仅 `robust_observation`，进入观察位，不是强稳定 winner；正式 robust 仍为 `equal_elastic_weekly`，tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42`、`hkconnect_path3_equal_elastic_cashoff_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-14 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42,hkconnect_path3_equal_elastic_cashoff_weekly`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 保留 v38 的中窗风险改善，但下一轮必须以 2026 转正为硬观察条件；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v36-return、v38-return；`weekly_defensive_overlay`：v21-overlay、v29-overlay；`cost_stress`：wide-cost-guard、turnover4；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-14 迭代：回报恢复与成本护栏复核（端点 2026-08-13）

### 上一轮候选与结果摘要

- `v36_return_recovery` 相对 `equal_elastic_cashoff_weekly` 在 2020/2023 CAGR 仅下降 `0.40/1.82pp`，MaxDD 改善约 `28.9/20.9pp`、turnover 降至约 `8.9x`，但 2025 CAGR 下降约 `41.7pp`、2026 为 `-13.1%`，判定 `keep_watch`；`wide_cost_guard` 的中窗收益/回撤也未触发护栏，但 2025 CAGR 下降约 `41.6pp`、2026 为 `-12.7%`，同为 `keep_watch`。降低周频换手能显著改善风险但尚未恢复短窗收益，实验假设只得到风险侧支持。
- `equal_elastic_cashoff_weekly` 的 2020 MaxDD 约 `-52.2%`、2026 turnover 约 `37.8x`，继续标记 `robust_observation`：进入观察位，不是强稳定 winner。正式 winner/robust/tracked 未改变，无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260814.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`、`hkconnect_path3_equal_elastic_cashoff_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-13 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_cashoff_weekly`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 不再继续加深纯防守，改在 return-recovery 与中等换手 cost guard 之间确认 2025/2026 收益恢复；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42,hkconnect_path3_equal_elastic_cashoff_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v36-return、v38-return；`weekly_defensive_overlay`：v21-overlay、v29-overlay；`cost_stress`：wide-cost-guard、turnover4；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-13 二次迭代：周频低换手与收益恢复复核（端点 2026-08-12）

### 上一轮候选与结果摘要

- v18 的 2020/2023 CAGR 相对 cashoff 下降 `6.73pp/8.97pp` 且 2026 为 `-3.00%`，即使回撤与 turnover 大幅改善仍 `reject`。v38 在 2020/2023 CAGR 改善 `0.57pp/6.50pp`、回撤改善 `31.70pp/22.16pp`、turnover 降 `15.05x/17.72x`，但 2025/2026 CAGR 下降 `35.11pp/21.54pp`，判定 `keep_watch`。
- cashoff 的 2020 MaxDD `-52.19%`、2026 turnover `38.00x`，仍为 `robust_observation`：进入观察位，不是强稳定 winner。正式 winner/robust/tracked 未改变，无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260813_iter2.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_turnover_reduction`、`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_equal_elastic_cashoff_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_turnover_reduction,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_cashoff_weekly`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 保留 v38 骨架，回查 v36 与 wide-cost-guard，目标是恢复 2026 正收益；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_cashoff_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v36-return、v38-return；`weekly_defensive_overlay`：v21-overlay、v29-overlay；`cost_stress`：wide-cost-guard、v20-turnover；`elasticity_confirmation`：equal-elastic、cashoff。

## 2026-08-13 迭代：周频收益恢复确认（端点 2026-08-12）

### 上一轮候选与结果摘要

- return-recovery v36/v38 的 2020/2023 CAGR 分别为 `17.52%/20.04%`、`17.75%/26.87%`，MaxDD 与 turnover 均显著优于 equal-elastic-cashoff；但 2026 CAGR 仍为 `-14.41%/-8.39%`，均 `keep_watch`，假设只得到中窗支持。
- equal-elastic-cashoff 同窗为 `17.19%/20.37%/13.14%`，但 2020 MaxDD `-52.19%`、2026 turnover `38.00x`，仅 `robust_observation`：进入观察位，不是强稳定 winner。正式 winner/robust/tracked 未改变，无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260813.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery`、`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_equal_elastic_cashoff_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_cashoff_weekly`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 保留 v38 的低回撤/低换手骨架，下一轮以 v18 的温和阈值和 cashoff 锚确认 2026 修复空间；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_turnover_reduction,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_cashoff_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v18-turnover、v38-return-recovery；`weekly_defensive_overlay`：v21-overlay、v29-overlay；`cost_stress`：wide-cost-guard、v20-turnover；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-12 四次迭代：周频防守终端确认（端点 2026-08-11）

### 上一轮候选与结果摘要

- 实跑 v20/v21 与 equal-elastic-cashoff 锚。v20/v21 的 2020/2023 CAGR 约 `9.46%/9.65%`、`9.35%/9.66%`，2026 为 `-3.48%/-5.11%`；MaxDD/turnover 明显更浅，但短窗未转正，均 `keep_watch`。
- equal-elastic-cashoff 为 2020/2023/2026 CAGR `17.16%/20.32%/12.82%`，但五窗最差 MaxDD `-52.19%`、2026 turnover `38.17x`，仅 `robust_observation`：进入观察位，不是强稳定 winner。正式 winner/robust/tracked 未变，无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260812_iter4.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_turnover_reduction`、`...riskoff42_turnover0_exit58_v21_defensive_overlay`、`hkconnect_path3_equal_elastic_cashoff_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v21_defensive_overlay,hkconnect_path3_equal_elastic_cashoff_weekly`。

### 下一轮 focus 提示

- v20/v21 未显著修复收益，下一轮回到 return-recovery 信号而非继续加深防守。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_cashoff_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v20、v21；`weekly_defensive_overlay`：v21、v29；`cost_stress`：wide-cost-guard、v20；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-12 三次迭代：软防守换手中间带（端点 2026-08-11）

### 上一轮候选与结果摘要

- v18/v19 的 2020/2023 CAGR 为 `10.52%/11.51%`、`10.32%/11.57%`，2026 均为 `-2.49%`，MaxDD 已压到约 `-12%`、turnover 降至 `4.5–6.7x`；防守有效但收益尚未越过相邻锚，均 `keep_watch`。
- `hkconnect_path3_equal_elastic_cashoff_weekly` 为 `17.16%/20.32%/12.82%`，同窗确认 `promote` incumbent；但 2020 MaxDD `-52.19%`、2026 turnover `38.17x`，正式 robust 仍需按高风险观察口径解释。winner/robust/tracked 未变，无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260812_iter3.json`。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_turnover_reduction`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_turnover_reduction`、`hkconnect_path3_equal_elastic_cashoff_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_turnover_reduction,hkconnect_path3_equal_elastic_cashoff_weekly`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 沿 v18/v19 向风险阈值 40/42 推进，目标是恢复 2020 CAGR 且保持 2026 MaxDD 约 `-12%`；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v21_defensive_overlay,hkconnect_path3_equal_elastic_cashoff_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v20-turnover、v21-overlay；`weekly_defensive_overlay`：v21-overlay、v29-overlay；`cost_stress`：v24-cost-stress、wide-cost-guard；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-12 二次迭代记录（端点 2026-08-11）

### 上一轮候选与结果摘要

- 原计划 v32/v37 虽仍在生成器定义中，但已列入 `HK_ARCHIVED_STRATEGY_IDS`，CLI 安全跳过且不计实验；替补 active v30/v31 的 2020/2023/2026 CAGR 为 `9.35%/9.66%/-5.11%`、`9.09%/9.87%/-3.81%`，平均 turnover 降至 `4.67x/4.42x`，但中窗 CAGR 相对锚下降 `7.81–10.67pp`，均 `reject`。
- equal-elastic-cashoff 为 `17.16%/20.32%/12.82%`，但五窗平均 turnover `29.00x`、回撤仍深，仅 `robust_observation`：进入观察位，不是强稳定 winner。正式 ID 未变，无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260812_iter2.json`。

### 本轮候选 ID 与命令

- 实际 IDs：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v30_turnover_reduction`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff44_turnover0_exit60_v31_ytd_defensive_repair`、`hkconnect_path3_equal_elastic_cashoff_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v30_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff44_turnover0_exit60_v31_ytd_defensive_repair,hkconnect_path3_equal_elastic_cashoff_weekly`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 停止 v30/v31 极低换手形态，回查 v18/v19 的中间风险带，要求 2020/2023 CAGR 下降不超过 3pp。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_turnover_reduction,hkconnect_path3_equal_elastic_cashoff_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v18-turnover-reduction、v19-turnover-reduction；`weekly_defensive_overlay`：v21-overlay、v29-overlay；`cost_stress`：v24-cost-stress、v27-cost-stress；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-12 迭代记录（端点 2026-08-11）

### 上一轮候选与结果摘要

- return-recovery v36/v38 的五窗平均 turnover 降至 `10.07x/8.90x`，回撤明显改善；v38 的 2023 CAGR 升至 `27.20%`，但两者 2026 CAGR 仍为 `-13.25%/-7.10%`，均 `keep_watch`，不能只凭中窗改善晋级。
- equal-elastic 比 cashoff robust 的中窗收益小幅提高但平均 turnover `30.82x`，`keep_watch`；正式 robust `equal_elastic_cashoff_weekly` 平均 turnover 仍约 `29.00x`、最差 MaxDD 深，仅 `robust_observation`：进入观察位，不是强稳定 winner。正式 ID 未改变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery`、`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_equal_elastic_weekly`、`hkconnect_path3_equal_elastic_cashoff_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly,hkconnect_path3_equal_elastic_cashoff_weekly`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 保留 v38 的中窗信号，改试 v33 turnover-buffer 与 v37 turnover-balance，要求 2026 转正。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v33_turnover_buffer,hkconnect_path3_stable_weekly_equal_buffered_v37_turnover_balance,hkconnect_path3_equal_elastic_cashoff_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v33-turnover-buffer、v37-turnover-balance；`weekly_defensive_overlay`：defensive-turnover18、v29-overlay；`cost_stress`：wide-cost-guard、turnover5；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-11 二次迭代记录（约 07:38 CST）

### 上一轮候选与结果摘要

- wide-cost-guard 与 turnover5 的 2023 CAGR 相对 equal-elastic 分别下降 `4.68pp/4.82pp`，均触发中窗护栏并 `reject`；虽然平均 turnover 降至约 `10.00x/8.22x`，2026 CAGR 仍为 `-11.36%/-3.55%`。
- equal-elastic 为 `21.04%/26.13%/40.18%`，但五窗平均 turnover `30.88x`、最差 MaxDD `-53.42%`，继续 `robust_observation`：进入观察位，不是强稳定 winner。正式 ID 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover5_exit42`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover5_exit42,hkconnect_path3_equal_elastic_weekly`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 当前中间带未能同时保住收益与2026正收益；下一轮改试两条 return-recovery 并保留 equal-elastic 观察锚。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v36-return、v38-lowvol-return；`weekly_defensive_overlay`：defensive-turnover18、v29-overlay；`cost_stress`：wide-cost-guard、turnover5；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-11 迭代记录

### 上一轮候选与结果摘要

- stable turnover4 的 2023 CAGR 下降 `5.83pp`，判定 `reject`；defensive-turnover18 未触发中窗护栏，但 2026 CAGR `-10.03%`、平均 turnover `28.31x`，仅 `keep_watch`。equal-elastic 为 `21.04%/26.13%/40.18%`，但平均 turnover `30.88x`，继续 `robust_observation`：进入观察位，不是强稳定 winner。正式 ID 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42`、`hkconnect_path3_theme_fast_weekly_defensive_turnover18`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42,hkconnect_path3_theme_fast_weekly_defensive_turnover18,hkconnect_path3_equal_elastic_weekly`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 继续寻找 `5–20x` 中间带，优先复核 wide-cost-guard 与 turnover5，要求 2026 转正。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover5_exit42,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：wide-cost-guard、turnover5；`weekly_defensive_overlay`：defensive-turnover18、v29-overlay；`cost_stress`：wide-cost-guard、turnover4；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-10 二次迭代记录（约 07:27 CST）

### 上一轮候选与结果摘要

- theme-fast cost-guard/defensive turnover12 的 2020/2023/2026 CAGR 为 `21.51%/23.04%/-13.64%`、`21.92%/23.75%/-13.64%`；虽未触发代码层中窗护栏，但平均 turnover 仍达 `26.25x/26.37x` 且 2026 为负，均 `keep_watch`。
- equal-elastic 为 `20.46%/25.12%/35.12%`，但平均 turnover `30.30x`、回撤偏深，继续 `robust_observation`：进入观察位，不是强稳定 winner。正式 ID 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48`、`hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述3个ID>`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 改验 turnover4 与 defensive-turnover18 的两侧参数，目标是把平均 turnover 压到 `20x` 以下并保持 2023 CAGR。第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42,hkconnect_path3_theme_fast_weekly_defensive_turnover18,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：turnover4、defensive-turnover18；`weekly_defensive_overlay`：defensive-turnover18、v29-overlay；`cost_stress`：turnover4、wide-cost-guard；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-10 迭代记录

### 上一轮候选与结果摘要

- turnover5/wide-cost-guard 的 2020/2023/2026 CAGR 为 `17.57%/20.03%/-5.48%`、`18.01%/19.80%/-13.09%`，中窗或短窗退化，均 `reject`；在 `5–10x` 换手带恢复 2023 的假设未成立。
- equal-elastic 为 `20.46%/25.12%/35.12%`，但平均 turnover `30.30x`、最差 MaxDD 约 `-54%`，仍为 `robust_observation`：进入观察位，不是强稳定 winner；正式 ID 未变，无 evict/archive。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover5_exit42`、`hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述3个ID>`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 转向 theme-fast 的 12x 换手中间带，目标是保住 2023 CAGR 同时显著低于 equal-elastic 的 30x；第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48,hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：theme-fast-turnover12、theme-fast-defensive-turnover12；`weekly_defensive_overlay`：defensive-turnover12、v29-defensive-overlay。
- `cost_stress`：theme-fast-cost-guard-turnover12、wide-cost-guard；`elasticity_confirmation`：equal-elastic、equal-elastic-cashoff。

## 2026-08-09 二次迭代记录（约 08:00 CST）

### 上一轮候选与结果摘要

- 五窗口确认 stable-weekly v18/v21 与 equal-elastic。假设是把 turnover 拉离 30x 且保住中窗；v18/v21 平均 turnover 降至 `5.37x/4.61x`，但 2020/2023/2026 CAGR 仅 `10.50%/11.35%/-1.01%`、`9.38%/9.76%/-3.41%`，均 `reject`。
- equal-elastic 为 `20.46%/25.12%/35.12%`，但平均 turnover `30.30x`，仍是 `robust_observation`：进入观察位，不是强稳定 winner。winner / robust / tracked ID 未变，无 evict。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_turnover_reduction`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v21_defensive_overlay`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述3个ID>`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 改验 cost-guard turnover5 与 wide-cost-guard，观察能否在 `5–10x` 换手带恢复 2023。第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover5_exit42,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：`...cost_guard_turnover5_exit42`、`...wide_cost_guard`；`weekly_defensive_overlay`：`...v21_defensive_overlay`、`...v29_defensive_overlay`。
- `cost_stress`：`...theme_fast_weekly_cost_guard_turnover12_exit48`、`...stable_weekly_equal_buffered_wide_cost_guard`；`elasticity_confirmation`：`hkconnect_path3_equal_elastic_weekly`、`...equal_elastic_cashoff_weekly`。

## 2026-08-09 迭代记录

### 上一轮候选与结果摘要

- 五窗口确认 `...v30_turnover_reduction`、替代补跑 `...v31_ytd_defensive_repair`、`hkconnect_path3_equal_weight_elastic_weekly`；CAGR（2020/2023/2026）为 `9.38%/9.76%/-3.41%`、`9.26%/10.21%/-1.98%`、`20.46%/25.12%/35.12%`。
- v30/v31 `reject`；equal-elastic 虽收益较强但平均 turnover `30.30x`，artifact 仅保留观察位，判定 `robust_observation`：进入观察位，不是强稳定 winner。原 v32 不在 active registry，已以 v31 补跑。

### 本轮候选 ID 与命令

- IDs：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v30_turnover_reduction`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff44_turnover0_exit60_v31_ytd_defensive_repair`、`hkconnect_path3_equal_elastic_weekly`。
- 命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述3个ID>`。

### 下一轮 focus 提示

- `weekly_turnover_reduction`：以 v18/v21 检查能否在保住 2023 的同时把 turnover 拉离 30x；第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v21_defensive_overlay,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：`...v18_turnover_reduction`、`...v21_defensive_overlay`。
- `elasticity_confirmation`：`hkconnect_path3_equal_weight_elastic_weekly`、`hkconnect_path3_equal_weight_elastic_weekly_cost_guard`。

## 2026-08-08 二次迭代记录（约 07:30 CST）

### 上一轮候选与结果摘要

- 本轮确认 turnover-reduction v18 与 turnover4-exit42。假设是显著降换手后仍保中窗；实际 2020/2023/2026 CAGR 为 `10.50%/11.35%/-1.01%`、`17.98%/19.10%/-6.13%`，均触发中窗稳定性护栏，判 `reject`。
- equal-elastic 为 `20.46%/25.12%/35.12%`，但平均 turnover 约 `30.30x`、最差 MaxDD 约 `-54%`，维持 `robust_observation`：进入观察位，不是强稳定 winner。winner/robust/tracked 无变化，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42,hkconnect_path3_equal_elastic_weekly
```

### 下一轮 focus 提示

- 最终 guard focus 仍为 `weekly_turnover_reduction`；停止 v18/turnover4，下一轮确认 v30 与 v32，目标是 turnover 至少下降 50% 且 2023 CAGR 降幅不超过 3pp；第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v30_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `weekly_turnover_reduction`：v30-reduction、v32-retest；`weekly_defensive_overlay`：v21、v18；`cost_stress`：v27、turn8-exit52；`return_recovery`：v36、v38。

## 2026-08-08 迭代记录（约 01:30 CST）

### 上一轮候选与结果摘要

- `weekly_turnover_reduction` 确认 v36/v38 return-recovery。假设是把 turnover 从约 `30x` 降到个位数而保住中窗；实际 v36 为 `17.00%/19.15%/-13.56%` 且触发护栏，判 `reject`；v38 为 `17.09%/25.70%/-7.96%`、平均 turnover `8.78x`，仅 `keep_watch`。
- equal-elastic 对照为 `20.46%/25.12%/35.12%`，但平均 turnover `30.30x`、最差 MaxDD 约 `-54%`，维持 `robust_observation`：进入观察位，不是强稳定 winner。winner/robust/tracked 无变化，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly
```

### 下一轮 focus 提示

- 继续 `weekly_turnover_reduction`，确认 v18 与 turnover4/exit42；目标是让 2026 转正，且 turnover 相对 equal-elastic 至少下降 50%。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `weekly_turnover_reduction`：v18-soft-riskoff、turnover4-exit42；`weekly_defensive_overlay`：v21、v18。
- `cost_stress`：turn10-exit50、turn8-exit52；`return_recovery`：v36、v38。

## 2026-08-07 二次迭代记录（约 07:24 CST）

### 上一轮候选与结果摘要

- `cost_stress` 确认 turn12/exit48 与 turn16/exit45。两条 2020/2023/2026 CAGR 为 `21.46%/22.86%/-14.25%`、`18.75%/22.83%/-9.93%`，未触发中窗硬护栏，但 2026 为负且五窗平均 turnover 仍为 `26.42x/27.62x`，均 `keep_watch`。
- equal-elastic 为 `19.82%/23.81%/28.27%`，但平均 turnover `30.51x`、最差 MaxDD 约 `-54%`，维持 `robust_observation`：进入观察位，不是强稳定 winner。正式 winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48,hkconnect_path3_theme_fast_weekly_cost_guard_turnover16_exit45,hkconnect_path3_equal_elastic_weekly
```

### 下一轮 focus 提示

- 最终 guard 仍指向 `cost_stress`；turn12/turn16 仅保留观察，下一轮向更低换手的 turn10/turn8 延伸，并保留 equal-elastic；要求 turnover 至少下降 50%、2026 转正且中窗缺口不超过 `3pp`。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover10_exit50,hkconnect_path3_theme_fast_weekly_cost_guard_turnover8_exit52,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `weekly_turnover_reduction`：v36-return-recovery、v38-lowvol-return-recovery；`weekly_defensive_overlay`：v21、v18。
- `cost_stress`：turn10-exit50、turn8-exit52（turn12/turn16 本轮 keep_watch）；`return_recovery`：v36、v38。

## 2026-08-07 迭代记录

### 上一轮候选与结果摘要

- 按 `weekly_defensive_overlay` 确认 theme-fast defensive-turnover12 与 stable-wide cost-guard。前者 2020/2023/2026 CAGR 为 `21.87%/23.56%/-14.25%`，未触发中窗护栏但短窗为负，判 `keep_watch`；后者为 `17.91%/19.54%/-14.07%`，触发稳定性护栏，判 `reject`。
- equal-elastic 为 `19.82%/23.81%/28.27%`，但五窗平均 turnover 约 `30.51x`、最差 MaxDD 约 `-54.05%`，维持 `robust_observation`：进入观察位，不是强稳定 winner。正式 robust/tracked 暂未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_weekly
```

### 下一轮 focus 提示

- stable-wide 停止，theme-fast defensive-turnover12 保留一轮。最终 guard 已轮转为 `cost_stress`，下一轮确认 turn12/exit48 与 turn16/exit45，并保留 equal-elastic；目标是显著降低 turnover、2026 转正且中窗缺口不超过 `3pp`。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48,hkconnect_path3_theme_fast_weekly_cost_guard_turnover16_exit45,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `weekly_defensive_overlay`：v21-defensive-overlay、v18-turnover-reduction；`weekly_turnover_reduction`：v36、v38。
- `cost_stress`：turn12-exit48、turn16-exit45；`return_recovery`：v36、v38。

## 2026-08-06 迭代记录

### 上一轮候选与结果摘要

- 按 defensive-overlay 确认 v26/v29。v26 五窗零交易，v29 的 2020/2023/2026 CAGR 为 `10.73%/11.56%/-0.00%`；两者相对 equal-elastic 的 2020/2023 CAGR 分别下降超过 `20/24pp`、`9/13pp`，均 `reject`。
- `hkconnect_path3_equal_elastic_weekly` 为 `20.29%/24.71%/34.15%`，但最差 MaxDD `-54.05%`、五窗平均 turnover `30.66x`，维持 `robust_observation`：进入观察位，不是强稳定 winner。正式 winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit48_v26_weekly_defensive_overlay,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay,hkconnect_path3_equal_elastic_weekly
```

### 下一轮 focus 提示

- 最终 guard 已轮转到 `weekly_defensive_overlay`；v26/v29 同形停止，下一轮改验 theme-fast defensive-turnover12 与 stable-wide cost-guard，并保留 equal-elastic robust。要求 2020/2023 CAGR 缺口缩到 3pp 内且 turnover 至少下降 50%。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `weekly_defensive_overlay`：theme-fast-defensive-turnover12、stable-wide-cost-guard；`weekly_turnover_reduction`：v36-return-recovery、v38-lowvol-return-recovery。
- `cost_stress`：turn12-exit48、turn16-exit45；`return_recovery`：v36、v38。

## 2026-08-05 二次迭代记录（约 07:29 CST）

### 上一轮候选与结果摘要

- 按 `weekly_turnover_reduction` 确认 v19/v20，并与 equal-elastic 同窗比较。v19/v20 的 2020/2023/2026 CAGR 为 `10.23%/11.49%/-0.65%`、`9.49%/9.70%/-2.44%`；中窗均下降超过 3pp，虽然 turnover 降到 `5.43x/4.82x`，仍全部 `reject`。
- equal-elastic 为 `20.09%/24.33%/31.71%`，但五窗平均 turnover `30.71x`、最差 MaxDD `-54.05%`，只维持 `robust_observation`：进入观察位，不是强稳定 winner。正式 window winner/robust/tracked ID 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_turnover_reduction,hkconnect_path3_equal_elastic_weekly
```

### 下一轮 focus 提示

- v19/v20 证明大幅降换手会损伤中窗；下一轮改验防守 overlay v26/v29，目标是把 2020/2023 CAGR 缺口缩到 3pp 内、同时显著压低回撤和 turnover。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit48_v26_weekly_defensive_overlay,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `weekly_turnover_reduction`：v19、v20；`weekly_defensive_overlay`：v26、v29。
- `cost_stress`：turn12-exit48、turn16-exit45；`return_recovery`：theme-fast-risk18、theme-fast-risk20。

## 2026-08-05 迭代记录（约 01:28 CST）

### 上一轮候选与结果摘要

- 按 `cost_stress` 确认 turnover12/exit48 与 turnover16/exit45；两者 2020/2023/2026 CAGR 为 `21.56%/23.06%/-13.65%`、`19.18%/23.65%/-6.42%`。中窗未触发硬护栏但短窗为负、平均 turnover 仍高，只判 `keep_watch`。
- equal-elastic 为 `20.09%/24.33%/31.71%`，但五窗平均 turnover `30.71x`、最差 MaxDD 约 `-54%`，维持 `robust_observation`：进入观察位，不是强稳定 winner。无 winner/robust/tracked 替换与 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48,hkconnect_path3_theme_fast_weekly_cost_guard_turnover16_exit45,hkconnect_path3_equal_elastic_weekly
```

### 下一轮 focus 提示

- 最终 guard 仍为 `cost_stress / rotate`。中间档只获得局部支持；下一轮改验 v13/v17 两种稳定周频成本边界，要求显著降换手且把 2020/2023 缺口控制在 3pp 内、2026 非负。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover5_exit56_v13_cost_stress,hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v17_cost_guard,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `cost_stress`：v13、v17；`weekly_defensive_overlay`：v26、v29。
- `weekly_turnover_reduction`：v19、v20；`return_recovery`：theme-fast-risk18、theme-fast-risk20。

## 2026-08-04 二次迭代记录（约 07:29 CST）

### 上一轮候选与结果摘要

- 按 `weekly_turnover_reduction` 五窗口确认 v19/v20，并与 equal-elastic robust 同窗比较。v19/v20 的 2020/2023/2026 CAGR 分别为 `10.29%/11.60%/-0.25%`、`9.54%/9.79%/-2.12%`，中窗收益大幅退化且短窗未转正，均 `reject`。
- equal-elastic 为 `19.91%/23.99%/29.50%`，但五窗 turnover 约 `26.56x-38.60x`、最差 MaxDD 约 `-54%`，仅 `robust_observation`：进入观察位，不是强稳定 winner。window winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_turnover_reduction,hkconnect_path3_equal_elastic_weekly
```

五窗口 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260804_iter2.json`。

### 下一轮 focus 提示

- 最终 rotation 转为 `weekly_defensive_overlay`。已归档 v32 不再进入命令，下一轮改验 active v26/v29 两个防守阈值，目标是在明显降换手的同时把 2020/2023 CAGR 缺口控制在 3pp 内且 2026 非负；第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit48_v26_weekly_defensive_overlay,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `weekly_defensive_overlay`：v26、v29；`weekly_turnover_reduction`：v19、v20。
- `cost_stress`：turn12-exit48、turn16-exit45；`return_recovery`：theme-fast-risk18、theme-fast-risk20。

## 2026-08-04 迭代记录（约 01:30 CST）

### 上一轮候选与结果摘要

- `cost_stress` 确认 turn12/exit48、turn16/exit45 与 equal-elastic。两条成本压力候选的 2020/2023 CAGR 为 `21.68%/23.27%`、`19.30%/23.89%`，但 2026 为 `-12.88%/-5.39%`、平均 turnover `26.56x/27.70x`，均 `keep_watch`；假设“成本约束可保住中窗”部分支持，但短窗和换手不支持晋级。
- equal-elastic 的 2020/2023/2026 CAGR `19.91%/23.99%/29.50%`，但平均 turnover `30.77x`、最差 MaxDD `-54.05%`，判 `robust_observation`；进入观察位，不是强稳定 winner。robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48,hkconnect_path3_theme_fast_weekly_cost_guard_turnover16_exit45,hkconnect_path3_equal_elastic_weekly
```

完整五窗口 scorecard：`results/research/a_share/research_iteration_scorecard_20260804.json`。

### 下一轮 focus 提示

- `cost_stress` 未解决高换手；最终 guard 转到 `weekly_turnover_reduction`，下一轮验证 v19/v32 是否能在降低换手时守住中窗；第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `cost_stress`：turn12-exit48、turn16-exit45；`weekly_defensive_overlay`：v26、v29。
- `turnover_reduction`：v19、v32；`return_recovery`：theme-fast-risk18、theme-fast-risk20。

## 2026-08-03 二次迭代记录（07:18 CST）

### 上一轮候选与结果摘要

- `cost_stress` 五窗口确认 turnover10/exit50 与 turnover14/exit45。两条 2020/2023/2026 CAGR 为 `18.18%/20.45%/-16.02%`、`13.74%/13.54%/-11.73%`；中窗下降超过 3pp 且短窗为负，均 `reject`。
- equal-elastic robust 的 2020/2023/2026 CAGR 为 `20.33%/24.90%/34.02%`，但五窗平均 turnover 约 `30.35x`，只作 `robust_observation`：进入观察位，不是强稳定 winner。无 winner/robust/tracked 变化与 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover10_exit50,hkconnect_path3_theme_fast_weekly_cost_guard_turnover14_exit45,hkconnect_path3_equal_elastic_weekly
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260803_iter2.json`。

### 下一轮 focus 提示

- cost-stress 两端均失败，下一轮检查 turnover12/exit48 与 turnover16/exit45 的中间档；要求换手低于 equal-elastic、2020/2023 不触发护栏且 2026 非负。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48,hkconnect_path3_theme_fast_weekly_cost_guard_turnover16_exit45,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `cost_stress`：turnover12/exit48、turnover16/exit45；`weekly_turnover_reduction`：stable-v20、defensive-turnover12。
- `weekly_defensive_overlay`：soft-riskoff-v26、soft-riskoff-v29；`weekly_return_recovery`：lowvol-v38、equal-elastic。

## 2026-08-03 迭代记录（01:18 CST）

### 上一轮候选与结果摘要

- `weekly_defensive_overlay` 五窗口确认 defensive-turnover12 与 stable-wide。defensive 的 2020/2023 CAGR 为 `22.24%/24.34%`、五窗平均 turnover 降至 `26.31x`，但 2026 CAGR `-12.12%`，只 `keep_watch`；stable-wide 的 2023 CAGR 相对 robust 下降 `4.73pp`，触发护栏并 `reject`。
- equal-elastic robust 的 2020/2023/2026 CAGR 为 `20.33%/24.90%/34.02%`，但五窗平均 turnover `30.35x`，继续 `robust_observation`：进入观察位，不是强稳定 winner。winner/robust/tracked 未改变，无 evict。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_weekly
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260803.json`。

### 下一轮 focus 提示

- 最终 guard 保持 `weekly_defensive_overlay`。下一轮改验 v26/v29 两个 soft-riskoff 防守形态，并与 equal-elastic robust 同窗比较；要求 turnover 低于 20x、2026 非负且 2020/2023 不触发护栏。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit48_v26_weekly_defensive_overlay,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `weekly_defensive_overlay`：soft-riskoff-v26、soft-riskoff-v29；`weekly_turnover_reduction`：stable-v20、turnover12/exit48。
- `cost_stress`：turnover10/exit50、turnover14/exit45；`weekly_return_recovery`：lowvol-v38、equal-elastic。

## 2026-08-02 二次迭代记录（08:42 CST）

### 上一轮候选与结果摘要

- 在首轮 turnover10 证伪后，新增确认 turnover12/exit48。turnover10/12 的 2020/2023/2026 CAGR 为 `18.18%/20.45%/-16.02%`、`21.82%/23.63%/-12.12%`；前者 `reject`，后者中窗接近 robust 但短窗为负，`keep_watch`。
- equal-elastic 为 `20.33%/24.90%/34.02%`，但平均 turnover 约 `30.35x`，只作 `robust_observation`：进入观察位，不是强稳定 winner。无 winner/robust/tracked 变化与 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover10_exit50,hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48,hkconnect_path3_equal_elastic_weekly
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260802_iter2.json`。

### 下一轮 focus 提示

- 最终 guard 转到 `weekly_defensive_overlay`，比较 defensive-turnover12、stable-wide 与 robust；要求 turnover 显著低于 30x且 2026 转正。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `weekly_turnover_reduction`：stable-v20、turnover12/exit48；`cost_stress`：turnover10/exit50、turnover14/exit45。
- `weekly_defensive_overlay`：defensive-turnover12、stable-wide；`weekly_return_recovery`：lowvol-v38、equal-elastic。

## 2026-08-02 迭代记录（08:12 CST）

### 上一轮候选与结果摘要

- `cost_stress` 确认 turnover14/exit45 与 turnover10/exit50，并与 equal-elastic robust 同窗比较。两条的 2020/2023/2026 CAGR 分别为 `13.74%/13.54%/-11.73%`、`18.18%/20.45%/-16.02%`，分别命中两项/一项中窗护栏，且五窗平均 turnover 仍为 `27.98x/25.61x`，均 `reject`。
- equal-elastic 为 `20.33%/24.90%/34.02%`，但五窗平均 turnover `30.35x`，容量/成本不可接受，只判 `robust_observation`：进入观察位，不是强稳定 winner。window winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover14_exit45,hkconnect_path3_theme_fast_weekly_cost_guard_turnover10_exit50,hkconnect_path3_equal_elastic_weekly
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260802.json`。

### 下一轮 focus 提示

- 成本支线仍在 25x+，下一轮转 `weekly_turnover_reduction`，用 stable-v20 与 turnover12 对照 robust；要求 turnover 明显低于 20x且 2026 非负。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_turnover_reduction,hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `weekly_turnover_reduction`：stable-v20、turnover12/exit48；`cost_stress`：turnover10/exit50、turnover14/exit45。
- `weekly_defensive_overlay`：defensive-turnover12、stable-wide；`weekly_return_recovery`：lowvol-v38、equal-elastic。

## 2026-08-01 二次迭代记录（07:26 CST）

### 上一轮候选与结果摘要

- `weekly_defensive_overlay` 确认 defensive-turnover12、stable-wide 与 current equal-elastic robust。defensive 的 2020/2023 CAGR `22.24%/24.34%` 接近 robust，且 2023 turnover 降至约 `23.73x`，但 2026 CAGR `-12.12%`，只 `keep_watch`；stable-wide 的 2023 CAGR `20.17%`、相对 robust 下降约 `4.73pp`，触发护栏并 `reject`。
- equal-elastic 的 2020/2023/2026 CAGR 为 `20.33%/24.90%/34.02%`，但 2023 turnover 约 `27.45x`、五窗均值约 `30.35x`，容量/成本不可接受，只判 `robust_observation`：进入观察位，不是强稳定 winner。window winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_weekly
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260801_iter2.json`。

### 下一轮 focus 提示

- focus=`cost_stress / rotate`：defensive 已降低部分换手但短窗转负，下一轮比较 turnover14/exit45 与 turnover10/exit50，要求 turnover 明显低于 20x 且 2026 非负。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover14_exit45,hkconnect_path3_theme_fast_weekly_cost_guard_turnover10_exit50,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `cost_stress`：turnover14/exit45、turnover10/exit50。
- `weekly_defensive_overlay`：defensive-turnover12、stable-wide-cost-guard。
- `weekly_turnover_reduction`：turnover10/exit50、turnover12/exit48；`weekly_return_recovery`：lowvol-v38、equal-elastic。

## 2026-08-01 迭代记录（01:20 CST）

### 上一轮候选与结果摘要

- `weekly_turnover_reduction` 确认 stable-weekly-v20、turnover12/exit48 与 current robust equal-elastic。v20 的 2020/2023/2026 CAGR `9.63%/9.98%/-1.48%`，触发两窗 CAGR 护栏，`reject`；turnover12 为 `21.82%/23.63%/-12.12%`，中窗尚可但短窗为负，`keep_watch`。
- equal-elastic 五窗均为正，2020/2023/2026 CAGR `20.33%/24.90%/34.02%`，但平均 turnover 约 `30.35x`，容量/成本不可接受，只判 `robust_observation`：进入观察位，不是强稳定 winner。window winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_turnover_reduction,hkconnect_path3_equal_elastic_weekly,hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48
```

### 下一轮 focus 提示

- focus=`weekly_defensive_overlay / rotate`：停止继续单向压到 turnover0，改验 defensive-turnover12 与 stable-wide，要求 2026 转正且 turnover 显著低于 30x。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `weekly_defensive_overlay`：defensive-turnover12、stable-wide-cost-guard。
- `weekly_turnover_reduction`：turnover10/exit50、turnover12/exit48；`weekly_return_recovery`：lowvol-v38、equal-elastic。
- `cost_stress`：stable-wide、turnover14/exit45。

## 2026-07-31 迭代记录（07:55 CST）

### 上一轮候选与结果摘要

- `weekly_turnover_reduction` 确认 turnover10/exit50、turnover14/exit45、turnover12/exit48。前两条因中窗 CAGR、Sharpe 或回撤护栏 `reject`；turnover12 的 2020/2023 CAGR 为 `21.88%/23.66%`，未触发硬阈值但 2026 为 `-11.73%`，`keep_watch`。
- tracked-active 同步后的 current robust 为 `hkconnect_path3_equal_elastic_weekly`，minCAGR `15.90%`，但平均 turnover 约 `30.56x`，容量/成本仍是风险项。本轮候选未替换 window winner/robust/tracked；无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover10_exit50,hkconnect_path3_theme_fast_weekly_cost_guard_turnover14_exit45,hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48
```

### 下一轮 focus 提示

- focus=`weekly_turnover_reduction`：用 stable-weekly-v20 对照 equal-elastic robust，目标是显著降 turnover 且中窗 CAGR 不下降 3pp。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_turnover_reduction,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `weekly_turnover_reduction`：stable-weekly-v20、turnover12/exit48。
- `weekly_cost_stress`：turnover10/exit50、turnover14/exit45。
- `weekly_return_recovery`：equal-elastic-weekly、theme-fast-weekly。
- `weekly_risk_downshift`：soft-riskoff40-v20、defensive-turnover12。

## 2026-07-30 二次迭代记录（07:24 CST）

### 上一轮候选与结果摘要

- 按 `weekly_turnover_reduction` 确认 defensive-turnover12/exit48 与 turnover18/exit42，并与修复后的 robust `turnover12/exit48` 同窗比较。两条 2020/2023 CAGR 分别低 `26.74pp/52.35pp` 与 `30.06pp/53.21pp`，2026 均为 `-12.43%`，全部 `reject`。
- 高换手没有换来稳定收益，正式 window winner、robust candidate 与 tracked payload 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-29 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_theme_fast_weekly_cost_guard_turnover18_exit42
```

Scorecard：`results/research/a_share/research_iteration_scorecard_20260730_iter2.json`。

### 下一轮 focus 提示

- 最终 guard 为 `weekly_turnover_reduction / continue`。下一轮用 turnover10/exit50 检查更低换手边界，并继续以 current robust turnover12/exit48 对照。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-29 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover10_exit50,hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48
```

### Focus 候选池

- `weekly_turnover_reduction`：turnover10/exit50、turnover12/exit48；`weekly_defensive_overlay`：defensive-turnover12、stable-wide-cost-guard。
- `return_recovery`：lowvol-buffered-v38、turnover12/exit48；`cost_stress`：stable-wide-cost-guard、turnover14/exit45。

## 2026-07-30 迭代记录

### 上一轮候选与结果摘要

- stable-wide、lowvol-buffered-v38、equal-elastic 的 2020/2023/2026 CAGR 分别为 `18.12%/19.95%/-13.05%`、`17.34%/26.14%/-6.62%`、`20.24%/24.65%/34.06%`。三条都相对修复后的 current robust `theme_fast_weekly_cost_guard_turnover18_exit42` 触发中窗 CAGR 护栏；equal-elastic 另有 2023 MaxDD `-39.09%` 与 turnover `27.35x`，全部 `reject`。
- artifact robust/window winner/tracked 因 `02525.HK` 复权连续性修复与 `tracked_active` 重建而纠偏，不是新参数晋级；无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-29 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly
```

修复后另执行 `--family-scope tracked_active` 五窗口刷新；Scorecard：`results/research/a_share/research_iteration_scorecard_20260730.json`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 需在新 robust 邻域验证，下一轮比较 defensive-turnover12 与 turnover18/exit42；不再用 27x turnover 的 equal-elastic 作为扩参起点。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_theme_fast_weekly_cost_guard_turnover18_exit42
```

### Focus 候选池

- `weekly_turnover_reduction`：`...defensive_turnover12_exit48`、`...cost_guard_turnover18_exit42`。
- `weekly_defensive_overlay`：`...defensive_turnover12_exit48`、`...stable_weekly_equal_buffered_wide_cost_guard`。
- `return_recovery`：`...lowvol_buffered_v38_return_recovery`、`...cost_guard_turnover18_exit42`。
- `cost_stress`：`...stable_weekly_equal_buffered_wide_cost_guard`、`...cost_guard_turnover18_exit42`。

## 2026-07-29 二次迭代记录（07:23 CST）

### 上一轮候选与结果摘要

- `...defensive_turnover12_exit48` 与 `...stable...wide_cost_guard` 中窗/风险局部改善，但 `since_2026_01` 分别约 `-14.90%/-14.07%`，均判定 `keep_watch`。
- `hkconnect_path3_equal_elastic_weekly` 判定 `promote`，但继续记录高换手代价；artifact 同步后 window winner、robust candidate 与 tracked payload 未变化。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_weekly
```

### 下一轮 focus 提示

- focus：`weekly_defensive_overlay`。先复核 defensive12 与 equal-elastic 的风险/换手边界；若 2026 仍负，不继续同形扩参。
- 第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_equal_elastic_weekly
```

### Focus 候选池

- `weekly_defensive_overlay`：defensive-turnover12-exit48、stable-wide-cost-guard。
- `weekly_turnover_control`：stable-wide-cost-guard、equal-elastic-weekly。
- `weekly_return_repair`：equal-elastic-weekly、theme-fast-weekly。
- `weekly_risk_balance`：defensive-turnover12、stable-weekly-equal-buffered。

## 2026-07-29 迭代记录

### 上一轮候选与结果摘要

- 按 `weekly_turnover_reduction` 五窗口确认 stable-wide、v38 return-recovery，并与正式 robust `hkconnect_path3_equal_elastic_weekly` 同窗比较。两条候选把 2023 turnover 压到 `9.13x/8.07x`，但 2026 CAGR 仍为 `-14.07%/-10.04%`，只 `keep_watch`，实验假设“降低换手后同步修复 YTD”未获支持。
- equal-elastic 的 2026 CAGR 为 `26.29%`，确认 `promote`，但 2023 turnover 仍约 `28.07x`；window winner、robust candidate 与 tracked payload 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

- 候选：`hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`、`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、正式 robust `hkconnect_path3_equal_elastic_weekly`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260729.json`。

### 下一轮 focus 提示

- 当前 focus 为 `weekly_turnover_reduction`。下一轮用 defensive-turnover12 与 incumbent 验证更直接的防守覆盖，门槛为 2026 转正且 turnover 明显低于 incumbent；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：stable-wide、defensive-turnover12；`weekly_defensive_overlay`：defensive-turnover12、equal-elastic；`cost_stress`：stable-wide、turnover18/exit42；`return_recovery`：v38 return-recovery、equal-elastic。

## 2026-07-28 二次迭代记录（07:23 CST）

### 上一轮候选与结果摘要

- 按 `cost_stress` 五窗口确认 turnover18/exit42、stable soft-riskoff v24，并与正式 robust `hkconnect_path3_equal_elastic_weekly` 同窗比较。turnover18 的 2020/2023 CAGR `23.77%/26.12%` 未破坏中窗，但 2026 `-17.78%`、2023 turnover `24.96x`，只 `keep_watch`；v24 的 2020/2023 仅 `9.07%/9.40%`，虽 turnover 降至 `3.64x`，仍触发稳定性护栏并 `reject`。
- equal-elastic 五窗口确认 `promote`，2026 CAGR `25.39%`，同时保留 2023 turnover `28.01x` 的成本风险。window winner/robust/tracked 未变化，无 evict/archive。

### 本轮候选 ID 与命令

- 候选：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover18_exit42`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit52_v24_cost_stress`、正式 robust `hkconnect_path3_equal_elastic_weekly`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover18_exit42,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit52_v24_cost_stress,hkconnect_path3_equal_elastic_weekly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260728_iter2.json`。

### 下一轮 focus 提示

- 最终 guard focus 为 `weekly_turnover_reduction`。v24 压换手过度、turnover18 短窗仍负，下一轮回到 stable-wide 中间折中；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `cost_stress`：stable-wide、turnover18/exit42；`weekly_defensive_overlay`：defensive-turnover12、stable-wide；`weekly_turnover_reduction`：lowvol-buffered-v38、stable-wide；`return_recovery`：lowvol-buffered-v38、equal-elastic-weekly。

## 2026-07-28 迭代记录

### 上一轮候选与结果摘要

- 按 `weekly_defensive_overlay` 五窗口确认 defensive-turnover12、stable-wide-cost-guard、theme-fast，并与正式 robust `hkconnect_path3_equal_elastic_weekly` 同窗比较。三条的 2020/2023 CAGR 均未破坏稳定性，stable-wide 的 2023 turnover 降至 `9.11x`，但三条 2026 CAGR 分别为 `-16.95%/-14.99%/-15.05%`，全部 `keep_watch`；短窗修复假设未成立。
- 新候选未改变 window winner/robust/tracked，无 evict；高弹性周频仍须显式记录 `23.94x-30.30x` 高换手代价。

### 本轮候选 ID 与命令

- 候选：`hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48`、`hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`、`hkconnect_path3_theme_fast_weekly`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_theme_fast_weekly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260728.json`。

### 下一轮 focus 提示

- 最终 focus 转为 `cost_stress`。下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover18_exit42,hkconnect_path3_theme_fast_weekly`，要求 2026 转正且 turnover 低于 theme-fast。

### Focus 候选池

- `cost_stress`：turnover18/exit42、stable-wide；`weekly_defensive_overlay`：defensive-turnover18、theme-fast；`weekly_turnover_reduction/return_recovery`：v38、stable-wide。

## 2026-07-27 二次迭代记录（07:25 CST）

### 上一轮候选与结果摘要

- 按 `weekly_turnover_reduction` 五窗口确认 `stable_weekly_equal_buffered_wide_cost_guard`，并与正式 robust `hkconnect_path3_equal_elastic_weekly` 比较。挑战者 2020 CAGR 提高 `1.94pp`、2023 CAGR仅低 `1.60pp`，2023 MaxDD 从 `-31.97%` 改善到 `-19.97%`、turnover 从 `28.01x` 降到 `9.11x`，且为现有 2017-window artifact winner；但 2026 CAGR `-14.99%`，只能 `keep_watch`。equal-elastic 五窗口确认 `promote`，同时保留高换手风险；robust/tracked 未改变，无 evict。

### 本轮候选 ID 与命令

- 候选：`hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`、`hkconnect_path3_equal_elastic_weekly`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_weekly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260727_iter2.json`。

### 下一轮 focus 提示

- 最终 guard focus 为 `weekly_defensive_overlay`。wide-cost-guard 已确认负 2026，下一轮转 defensive-turnover12，要求 YTD 转正且 turnover 继续显著低于 incumbent；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction/return_recovery`：v38、equal-elastic；`cost_stress`：wide-cost-guard、turnover18/exit42；`weekly_defensive_overlay`：defensive-turnover12、v38。

## 2026-07-27 迭代记录

### 上一轮候选与结果摘要

- 五窗口确认 theme-fast turnover18/exit42、stable soft-riskoff v24，并与正式 robust `hkconnect_path3_equal_elastic_weekly` 同窗比较。turnover18 的 2020/2023 CAGR 比 robust 高 `3.58pp/1.24pp`，但 2026 CAGR `-17.78%`、2023 turnover `24.96x`，仅 `keep_watch`；v24 的 2020/2023 CAGR 分别低 `11.11pp/15.48pp`，触发稳定性护栏并 `reject`。实验假设“成本压力可压换手并守住 YTD”未成立；equal-elastic 五窗确认 `promote`，同时保留 2023 turnover `28.01x` 的成本风险。winner/robust/tracked 未改变，无 evict。

### 本轮候选 ID 与命令

- 候选：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover18_exit42`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit52_v24_cost_stress`、`hkconnect_path3_equal_elastic_weekly`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover18_exit42,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit52_v24_cost_stress,hkconnect_path3_equal_elastic_weekly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260727.json`。

### 下一轮 focus 提示

- 最终 focus 轮换为 `weekly_turnover_reduction`。下一轮回到 stable wide-cost-guard 与 incumbent，要求 2026 转正且 turnover 明显低于 equal-elastic；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：stable-wide-cost-guard、lowvol-buffered-v38；`cost_stress`：turnover18/exit42、v24-cost-stress；`weekly_defensive_overlay`：defensive-turnover12、lowvol-buffered-v38；`return_recovery`：lowvol-buffered-v38、equal-elastic-weekly。

## 2026-07-26 二次迭代记录（07:19 CST）

### 上一轮候选与结果摘要

- 按 `cost_stress/weekly_defensive_overlay` 五窗口确认 theme-fast defensive turnover12/exit48，并与正式 robust `hkconnect_path3_equal_elastic_weekly` 比较。挑战者 2020/2023 CAGR 高约 `4.7pp/1.7pp`，换手和中窗风险改善且未触发硬护栏，但 2026 CAGR `-16.95%`，只能 `keep_watch`；equal-elastic 五窗口全正，确认 `promote`，同时保留 turnover 最高约 `37.07x` 的成本风险记录。robust/tracked 未改变，无 evict。

### 本轮候选 ID 与命令

- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_equal_elastic_weekly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260726_iter2.json`。

### 下一轮 focus 提示

- defensive-turnover12 只有在 2026 转正后才可申请晋级；下一轮检查成本压力更直接的 turnover18/exit42。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover18_exit42,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `cost_stress`：turnover18-exit42、soft-riskoff38-v24；`weekly_turnover_reduction`：v38、turnover18-exit42；`weekly_defensive_overlay`：defensive-turnover12、v38。

## 2026-07-26 迭代记录

### 上一轮候选与结果摘要

- 按 `weekly_defensive_overlay` 五窗口确认 stable lowvol v38、equal-buffered v36 与正式 robust `hkconnect_path3_equal_elastic_weekly`。v38/v36 的中窗回撤、Sharpe 与换手显著改善，且未触发中窗硬护栏，但 2026 CAGR 为 `-11.27%/-15.32%`，均判定 `keep_watch`；equal-elastic 五窗全正，确认 `promote`，同时记录其 turnover 最高约 `37.07x` 的成本风险。robust/tracked 未改变，无 evict。

### 本轮候选 ID 与命令

- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_equal_elastic_weekly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260726.json`。

### 下一轮 focus 提示

- v36/v38 只有在 2026 转正后才可替换高换手 incumbent；下一轮用 theme-fast defensive turnover12 测试更直接的防守覆盖。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v38 lowvol-buffered、wide-cost-guard；`weekly_defensive_overlay`：defensive-turnover12、v38 lowvol-buffered。
- `cost_stress`：wide-cost-guard、theme-fast-cost-guard-turnover12。

## 2026-07-25 二次迭代记录（07:25 CST）

### 上一轮候选与结果摘要

- 按 `weekly_turnover_reduction` 五窗口确认 wide-cost-guard、theme-fast-cost-guard 与 robust `equal-elastic-weekly`。前两条未触发中窗硬护栏，但 2026 CAGR 为 `-14.99%/-16.95%`，且换手约 `10.40x/29.37x`，均 `keep_watch`；equal-elastic 五窗确认 `promote`。
- wide-cost-guard 成为 2017-window artifact winner，但负 2026 不构成强稳定晋级；robust/tracked 未改变，无 evict。

### 本轮候选 ID 与命令

- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48,hkconnect_path3_equal_elastic_weekly`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260725_iter2.json`。

### 下一轮 focus 提示

- 下一轮用低波 return-recovery v38 与 incumbent 检查 2026 修复，停止继续提高 theme-fast 换手；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v38 lowvol-buffered、wide-cost-guard；`cost_stress`：wide-cost-guard、theme-fast-cost-guard。
- `weekly_defensive_overlay`：v38、equal-elastic-weekly；`return_recovery`：v38、v36 equal-buffered。

## 2026-07-25 迭代记录

### 上一轮候选与结果摘要

- 五窗口确认 theme-fast cost-guard、stable wide-cost-guard 与 incumbent equal-elastic-weekly。前两条 2020/2023 CAGR 分别为 `24.82%/26.29%`、`22.12%/23.28%`，但 2026 CAGR `-16.95%/-14.99%`，换手分别约 `29.37x/10.40x`，均 `keep_watch`；equal-elastic 五窗 incumbent 确认 `promote`。
- winner/robust/tracked 未改变，无 evict；高换手短窗改善未被写成稳定晋级。

### 本轮候选 ID 与命令

- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-23 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_weekly`。

- stale 修复：对上述全部候选把同一 `--only-strategy-ids` 命令的 `--end-date` 改为 `2026-07-24` 后完成五窗增量复跑；最终 scorecard 与 strategy JSON 均采用该终点。

### 下一轮 focus 提示

- `cost_stress`：只复核 wide-cost-guard 与 incumbent，要求 2026 转正且成本可接受；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `cost_stress`：wide-cost-guard、theme-fast cost-guard；`weekly_turnover_reduction`：wide-cost-guard、v14 turnover-reduction。
- `weekly_defensive_overlay`：theme-fast cost-guard、equal-elastic-weekly；`return_recovery`：v38 lowvol-buffered、v36 equal-buffered。

## 2026-07-24 二次迭代记录（07:25 CST）

### 上一轮候选与结果摘要

- 上一轮 v38/v36/wide-cost-guard 均 `keep_watch`；本轮按 `weekly_defensive_overlay/weekly_turnover_reduction` 五窗口确认 v12/v14 与 theme-fast cost-guard，并与 `hkconnect_path3_equal_elastic_weekly` 同窗比较。
- v12/v14 的 2020/2023 CAGR 退化超过护栏，均 `reject`；theme-fast cost-guard 的 2020/2023 CAGR 为 `24.90%/26.46%`，但 2026 CAGR `-16.27%`、换手约 `24x-29x`，仅 `keep_watch`。正式 winner/robust/tracked 未改写，无 evict。

### 本轮候选 ID 与命令

- 候选：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit44_v12_turnover_reduction`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff30_turnover0_exit48_v14_turnover_reduction`、`hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-23 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit44_v12_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff30_turnover0_exit48_v14_turnover_reduction,hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48`。

### 下一轮 focus 提示

- `weekly_defensive_overlay` 下一轮把 theme-fast cost-guard 与 current robust 同窗复核，要求 2026 转正且换手显著下降；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_defensive_overlay`：theme-fast cost-guard、`equal_elastic_weekly`。
- `weekly_turnover_reduction`：v12 turnover-reduction、v14 turnover-reduction。
- `cost_stress`：wide-cost-guard、theme-fast cost-guard。
- `return_recovery`：v38 lowvol-buffered、v36 equal-buffered。

## 2026-07-24 收尾记录

### 上一轮候选与结果摘要

- 五窗口确认 v38、v36 与 wide-cost-guard。三条 2020/2023 CAGR 约 `21.28%-22.17%/23.00%-28.60%`，但 2026 CAGR `-10.23%/-14.92%/-14.67%`，换手最高约 `10.4x`，全部 `keep_watch`。
- 当前 robust/tracked 未因高换手弱短窗候选而改写；若 artifact 在弱子集中给出相对观察位，也不得视为 promote。

### 本轮候选 ID 与命令

- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-23 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。

### 下一轮 focus 提示

- `weekly_turnover_reduction` 先确认低换手 v12/v14，观察 2026 能否转正；首条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit44_v12_turnover_reduction,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff30_turnover0_exit48_v14_turnover_reduction`。

### Focus 候选池

- `weekly_turnover_reduction`：v12 turnover-reduction、v14 turnover-reduction。
- `return_recovery`：v38 lowvol-buffered、v36 equal-buffered。

## 2026-07-23 收尾记录

### 上一轮候选与结果摘要

- 五窗口确认 v38 lowvol、v36 equal-buffered、wide-cost-guard。三条 2020 CAGR `21.04%-21.94%`，2023 CAGR `22.58%-28.12%`，换手约 `8.1x-9.1x`，但 2026 CAGR 全为负；均判 `keep_watch`，current robust `equal_elastic_weekly` 未变。

### 本轮候选 ID 与命令

- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-22 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。

### 下一轮 focus 提示

- 最终 guard 为 `cost_stress / rotate`（停滞 `17` 轮）；下一轮用 v38 与 current robust 做成本压力下的 2026 risk overlay 复核，不再继续单向压换手。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-22 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_equal_elastic_weekly`。

### Focus 候选池

- `weekly_turnover_reduction`：v38、wide-cost-guard；`weekly_defensive_overlay`：v38、equal-elastic-weekly；`cost_stress`：wide-cost-guard、v38。scorecard：`results/research/a_share/research_iteration_scorecard_20260723.json`。

## 2026-07-22 收尾记录

- 上一轮候选与结果摘要：上一轮三条 cost-stress 全淘汰；本轮按 `weekly_turnover_reduction` 确认 v36/v38/v32，继续保持纯周频并与 `hkconnect_path3_equal_elastic_weekly` 同窗比较。
- 本轮候选 ID 与命令：`hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery`、`hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`。
- Scorecard 与判定：v36/v38 未触发 2020/2023 护栏，平均换手降到约 `9.92x/8.94x`，v38 的 2023 CAGR 还高 robust 约 `3.39pp`；但 2026 CAGR `-20.62%/-16.03%`，均 `keep_watch`。v32 中窗 CAGR 低 `10.9pp/15.7pp`，判 `archive`。HK Path3 winner/robust/tracked 未变。
- 下一轮 focus 提示：优先修复 v38 的 2026 风险，不再继续压换手。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`。
- Focus 候选池：`weekly_turnover_reduction` -> v38、v36；`weekly_defensive_overlay` -> v38、`hkconnect_path3_equal_elastic_weekly`；`cost_stress` -> v38、`hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。v32 已归档，定义与 CSV 历史保留。

## 2026-07-21 收尾记录

- 上一轮候选与结果摘要：上一轮 v36/v38 只留短窗修复观察；本轮按 `cost_stress` 确认三条纯周频成本压力候选，继续与 `hkconnect_path3_equal_elastic_weekly` 同窗比较。
- 本轮候选 ID 与命令：执行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-20 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit42_coststress_2026_repair,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover5_exit42_coststress_ytd_guard,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v22_cost_stress`。
- Scorecard 与判定：前两条 2020/2023 CAGR 尚有 `21.23%/21.86%` 与 `20.70%/19.79%`，但 2026 均约 `-13%`、换手达 `7.0x-9.5x`；v22 换手较低但 2020/2023 只约 `8.9%`。三条均无法通过稳定性与成本二次判断，全部 `reject`；winner/robust/tracked 不变。
- 下一轮 focus 提示：最终 guard 仍为 `cost_stress`；停止这三条同形参数，回到 v38 的低波收益修复。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-20 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`。
- Focus 候选池：`weekly_turnover_reduction` -> `v38_return_recovery`、`v36_return_recovery`；`weekly_defensive_overlay` -> `v38_return_recovery`、`hkconnect_path3_equal_elastic_weekly`；`cost_stress` -> `v38_return_recovery`、`hkconnect_path3_equal_elastic_weekly`。
- evict/归档：本轮三条全部加入 `HK_ARCHIVED_STRATEGY_IDS`，保留策略定义与历史 CSV；无 active 新留项。

## 2026-07-20 收尾记录

- 上一轮候选与结果摘要：上一轮 v33-v35 降换手但收益不足；本轮纯周频新增 v36/v37/v38，目标是在显著低于 robust `30.39x` 的换手下恢复 2020/2023 收益。
- 本轮候选 ID 与命令：执行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_v36_return_recovery,hkconnect_path3_stable_weekly_equal_buffered_v37_turnover_balance,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery`。
- Scorecard 与判定：v36 的 2020/2023 CAGR 相对 robust `+1.32pp/-2.19pp`、平均换手 `9.92x`；v38 为 `+0.93pp/+3.39pp`、回撤/Sharpe 均改善、平均换手 `8.94x`，两者均未触发中期护栏，但 2026 CAGR `-20.62%/-16.03%`，判定 `keep_watch`，不是强稳定 winner。v37 2023 CAGR 低 `3.38pp`，判定 `reject` 并移出 active。
- 下一轮 focus 提示：优先修复 v38 的 2026 风险层，不再继续单纯降换手。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol_buffered_v39_ytd_risk_repair`；未注册原因：需先观察 v38 的短窗修复边界。
- Focus 候选池：`weekly_turnover_reduction` -> `v38_return_recovery`、`v39_ytd_risk_repair`；`weekly_defensive_overlay` -> `v39_defensive_recovery`、`v40_riskon_buffer`；`cost_stress` -> `v39_cost_guard`、`v40_lowturn_guard`。
- evict/归档：v37 加入 `HK_ARCHIVED_STRATEGY_IDS`；v36/v38 留 active/watch，若下一轮 2026 不改善则优先归档 v36。

## 2026-07-19 收尾记录

- 上一轮候选与结果摘要：上一轮 v32 低换手但收益不足；本轮按 `weekly_turnover_reduction` 五窗口实跑纯周频 `v33_turnover_buffer`、`v34_exit_buffer`、`v35_cost_stability`，未混入月频或双周路径。
- 本轮候选 ID 与命令：`hkconnect_path3_stable_weekly_equal_buffered_v33_turnover_buffer`、`...v34_exit_buffer`、`...v35_cost_stability`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述 3 个完整 IDs>`。
- Scorecard 与判定：v34 为三者中收益最高，2020/2023 CAGR `11.91%/11.39%`、turnover `4.48x/4.93x`，虽相对 robust 将换手大幅压低且改善 MaxDD，但 CAGR 分别低 `7.88pp/12.76pp`，2026 CAGR `-10.90%`；v33/v35 同样中长窗不足且 2026 为负。三者均 `reject`，winner/robust/tracked 无变化。
- 下一轮 focus 提示：最终 guard 仍为 `weekly_turnover_reduction`。第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`；目标转为恢复 2020/2023 CAGR，不再继续单向压换手。
- Focus 候选池：`weekly_turnover_reduction` -> `v32_turnover_reduction_retest`、`v36_ytd_return_recovery`；`weekly_defensive_overlay` -> `v33_defensive_recovery`、`v37_riskon_buffer`；`cost_stress` -> `v32_cost_guard`、`v33_lowturn_guard`。
- evict/归档：v33-v35 已从 HK Path3 active 列表移除，五窗口结果保留。

## 2026-07-09 收尾记录

- 上一轮候选与结果摘要：上一轮 v32 设计目标是降低 HK Path3 高换手；本轮按 pure weekly 口径实跑 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`，没有把 HK Path1/2 月频或双周策略并入本路径。
- 本轮候选 ID 与命令：实跑 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_quality_momentum_equal_buffered_v53_biweekly_buffer_ytd_repair,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v53_drawdown_guard,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- Scorecard 与判定：v32 五窗口 CAGR `10.20% / 9.08% / 9.44% / 18.54% / -4.94%`、MaxDD 最差 `-18.70%`、turnover `3.35x / 3.39x / 3.89x / 5.08x / 5.26x`；相对 robust `hkconnect_path3_equal_elastic_weekly` 大幅降低换手，但 2020/2023 CAGR 与 2026 收益不足，判定 `keep_watch`，只作为低换手观察，不替换 winner/robust/tracked。
- 下一轮 focus 提示：最终 guard 轮换到 `weekly_defensive_overlay`，下一轮应做收益恢复而不是继续压到 turnover0。第一条命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover1_exit56_v33_defensive_recovery`；若未注册，先加入 HK Path3 variants，并保持 pure weekly。
- Focus 候选池：`weekly_turnover_reduction` -> `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover1_exit58_v33_ytd_defensive_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff44_turnover0_exit60_v31_ytd_defensive_repair`；`weekly_defensive_overlay` -> `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover1_exit56_v33_defensive_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover1_exit58_v32_ytd_defensive_recovery`；`cost_stress` -> `hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v32_cost_guard`、`hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v33_lowturn_guard`。
- evict/归档：本轮无 HK Path3 evict；v32 仅保留低换手观察，若连续三轮不能恢复 2020/2023 CAGR 应归档。

## 2026-07-08 收尾记录

- 上一轮候选与结果摘要：上一轮 Path3 v31 低换手但收益不足；本轮按 pure weekly 口径实跑 v32 turnover reduction retest，没有把 HK Path1/2 月频或双周策略并入本路径。
- 本轮候选 ID 与命令：实跑 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`；命令并入 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v53>,<hk_path2_v46>,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,<hk_path4_v46>,<hk_path5_v36>,<hk_path6_v42>,<hk_path7_v41>`。
- Scorecard 与判定：v32 在 2020/2023 CAGR `9.08% / 9.44%`、Sharpe `0.669 / 0.722`、MaxDD `-18.57% / -10.50%`、turnover `3.39x / 3.89x`；相对 robust `hkconnect_path3_equal_elastic_weekly` 的收益差距过大，虽换手明显低，仍判定 `reject`，不替换 winner/robust/tracked。
- 下一轮 focus 提示：最终 guard 仍为 `weekly_turnover_reduction`。第一条命令转收益恢复而非继续降触发：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover1_exit58_v33_ytd_defensive_recovery`；若未注册，先加入 HK Path3 variants。
- Focus 候选池：`weekly_turnover_reduction` -> `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover1_exit58_v33_ytd_defensive_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff44_turnover0_exit60_v31_ytd_defensive_repair`；`weekly_defensive_overlay` -> `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover1_exit56_v33_defensive_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover1_exit58_v32_ytd_defensive_recovery`；`cost_stress` -> `hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v32_cost_guard`、`hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v33_lowturn_guard`。
- evict/归档：本轮无 HK Path3 evict；v32 标记 `reject`，后续不继续同形 turnover0 微调。

## 2026-07-08 迭代状态

- 上一轮候选/结果摘要：上一轮 v31 低换手有效但 2020/2023 CAGR 与 2026 收益不达标，判定 `keep_watch`；本轮 HK Path3 只做 pure weekly 巡检、tracked/live/public 同步与下一轮候选设计，没有把 HK Path1/2 月频或双周策略并入本路径。
- 本轮候选 ID 与命令：本轮未新增 HK Path3 `--only-strategy-ids`；未跑原因是 HK 新增确认预算投给 Path2 与 Path4-7。下一轮第一条命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover1_exit58_v32_ytd_defensive_recovery`。
- Scorecard 与判定：本轮 Path3 无新增实跑 scorecard；`scripts/update_hkconnect_artifacts.py` 后 robust 仍为 `hkconnect_path3_equal_elastic_weekly`。判定 `keep_watch`；v32 假设是在 v31 的低换手框架上恢复有效收益，若 2026 仍负或 2020/2023 CAGR 低 robust 超过 3pp，则 `reject`。
- evict/归档：本轮无 HK Path3 evict；v31 继续作为低换手有效交易样本，不能当作 robust 改善。
- 下一轮 focus：最终 guard 给 `weekly_turnover_reduction`。第一条命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`；若未注册，先在 HK Path3 variants 中注册并保持 pure weekly。
- Focus 候选池：`weekly_turnover_reduction` -> `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff44_turnover0_exit60_v31_ytd_defensive_repair`；`weekly_defensive_overlay` -> `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover1_exit58_v32_ytd_defensive_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover1_exit56_v33_defensive_recovery`；`cost_stress` -> `hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v32_cost_guard`、`hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v33_lowturn_guard`。

## 2026-07-07 迭代状态

- 上一轮候选/结果摘要：上一轮 v30 仍为 2026 负收益；本轮按 `weekly_defensive_overlay` 注册并五窗口确认 v31，保持纯 weekly 口径，不把 HK Path1/2 月频或双周候选并入本路径。
- 本轮候选 ID 与命令：新增 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff44_turnover0_exit60_v31_ytd_defensive_repair`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v52>,<hk_path2_v53>,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff44_turnover0_exit60_v31_ytd_defensive_repair,<hk_path4_v44>,<hk_path5_v34>,<hk_path6_v40>,<hk_path7_v39>`；最终用最新 raw cache 无 `--end-date` 复跑。
- Scorecard 与判定：v31 五窗口 CAGR `11.32% / 10.07% / 10.69% / 20.15% / -6.31%`，Sharpe `0.787 / 0.691 / 0.761 / 1.238 / -0.472`，MaxDD 最差 `-20.25%`，turnover `3.50x / 3.56x / 4.12x / 5.44x / 5.42x`。相对 current robust `hkconnect_path3_equal_elastic_weekly`，它大幅降低换手和回撤，但 2020/2023 CAGR 低 `10.99pp / 15.32pp`，2026 仍负；判定 `keep_watch`，不替换 winner/robust/tracked。
- evict/归档：本轮无 HK Path3 evict；v31 作为低换手有效交易样本保留，不能当作 robust 改善。
- 下一轮 focus：第一条命令建议只做一次防守 overlay 的收益恢复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover1_exit58_v32_ytd_defensive_recovery`；若未注册，先在 HK Path3 variants 中注册。
- Focus 候选池：`weekly_defensive_overlay` -> `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover1_exit58_v32_ytd_defensive_recovery`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover1_exit56_v33_defensive_recovery`；`weekly_turnover_reduction` -> `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v30_turnover_reduction`、`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff44_turnover0_exit60_v31_ytd_defensive_repair`；`cost_stress` -> `hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v32_cost_guard`、`hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v33_lowturn_guard`。

## 2026-07-06 迭代状态

- 上一轮候选/结果摘要：上一轮留下 v30 turnover reduction；本轮已注册并五窗口确认，保持纯 weekly 口径，不把 HK Path1/2 月频或双周候选并入本路径。
- 本轮候选 ID 与命令：新增 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v30_turnover_reduction`；命令并入 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v51>,<hk_path2_v44>,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v30_turnover_reduction,<hk_path4_v43>,<hk_path5_v33>,<hk_path6_v39>,<hk_path7_v38>`。
- 五窗口结果：CAGR `11.35% / 10.01% / 10.01% / 20.57% / -6.38%`，最大回撤最差 `-20.43%`。结论：v30 有效交易但 2026 仍为负，中长窗弱于既有 weekly robust；HK Path3 window winner、robust candidate 与 tracked payload 未改变。
- evict/归档：本轮无 HK Path3 evict；v30 作为“有效但 YTD 失败”的低换手样本保留。
- 下一轮 focus：最终 guard 给 `weekly_defensive_overlay`。下一候选应先修 2026，不继续单纯压换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff44_turnover0_exit60_v31_ytd_defensive_repair`；若未注册，先在 HK Path3 variants 中注册。

## 2026-07-05 迭代状态

- 上一轮候选/结果摘要：上一轮 v29 恢复有效交易但 2026 转负；本轮 HK 新增预算投给 Path2/6/7，Path3 保持纯 weekly 口径，只做 guard 巡检、`tracked_active`、artifact/live/public 同步和下一轮候选设计。
- 本轮候选 ID 与命令：本轮没有新增 HK Path3 `--only-strategy-ids`；执行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`，没有把 HK Path1/2 月频或双周候选并入本路径。
- 结论：HK Path3 window winner、robust candidate、tracked payload 未改变；robust 仍为 `hkconnect_path3_equal_elastic_weekly`，但该线高换手问题仍需继续处理。
- evict/归档：本轮无 HK Path3 evict；未回测原因是本轮 HK 新增实验预算优先修复 Path6/7 零交易 robust 与 Path2 高收益月频。
- 下一轮 focus：若最终 guard 继续给 `weekly_turnover_reduction`，第一候选仍是 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v30_turnover_reduction`，命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v30_turnover_reduction`；若未注册，先在 HK Path3 variants 中注册。

## 2026-07-04 07:03 CST 状态

- 上一轮候选/结果摘要：上一轮 v26 零交易，后续需要放宽触发；本轮注册并五窗口确认 v29 防守覆盖，保持纯 weekly 口径，不把 HK Path1/2 月频或双周候选并入本路径。
- 本轮候选 ID 与命令：新增 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`；命令同本轮 HK 受限回测 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_v52>,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay,<hk_path4_v41>,<hk_path5_v31>`。
- 五窗口结果：CAGR `13.35% / 12.35% / 12.26% / 22.51% / -6.51%`，最大回撤 `-21.52% / -17.30% / -12.14% / -10.76% / -9.58%`，年均换手最高 `6.58x`。
- 结论：v29 恢复了有效交易但 2026 转负，中长窗弱于既有 weekly robust；HK Path3 window winner、robust candidate、tracked payload 未改变，robust 仍为 `hkconnect_path3_equal_elastic_weekly`，但其高换手问题仍需下一轮继续处理。
- evict/归档：本轮无 HK Path3 evict；v26 继续作为零交易失败样本，v29 作为有效但 2026 失败样本。
- 下一轮 focus：最终 guard 给出 `weekly_turnover_reduction`。下一轮第一候选建议在 stable weekly 线保留有效交易并压换手：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v30_turnover_reduction`，命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v30_turnover_reduction`；若未注册，先在 HK Path3 variants 中注册。

## 2026-07-01 20:58 CST 状态

- 上一轮候选/结果摘要：上一轮只设计 HK Path3 v26；本轮按 `weekly_defensive_overlay` 注册并五窗口确认，保持纯 weekly 口径，不把 HK Path1/2 月频或双周候选并入本路径。
- 本轮候选 ID 与命令：新增 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit48_v26_weekly_defensive_overlay`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v49>,<hk_path2_v50>,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit48_v26_weekly_defensive_overlay`。
- 五窗口结果：CAGR 全为 `0.00%`，最大回撤全为 `0.00%`，年均换手全为 `0.00x`，Sharpe 缺失。
- 结论：v26 参数没有产生有效交易，不替换 HK Path3 window winner、robust candidate 或 tracked payload；当前 robust 仍为 `hkconnect_path3_equal_elastic_weekly`，但该 robust 换手均值仍高，需要另找有效低换手防守线。
- evict/归档：本轮无 HK Path3 evict；v26 应列为零交易失败样本，避免继续沿相同 riskoff/exit 组合微调。
- 下一轮 focus：最终 guard 给出 `cost_stress`；下一候选应放宽触发避免零交易，同时保留成本压力观察：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`，首条命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`；若未注册，先在 HK Path3 variants 中注册。

## 2026-07-01 05:26 CST 状态

- 上一轮候选/结果摘要：上一轮 HK Path3 v25 仍未保住 2026 正收益；本轮 HK 新增预算投给 Path5/6/7 扩展线，Path3 保持纯 weekly 口径，只做 guard 巡检、artifact/live/public 同步和下一轮候选设计。
- 本轮候选 ID 与命令：本轮没有新增 HK Path3 `--only-strategy-ids`；执行 `.venv/bin/python scripts/update_hkconnect_artifacts.py`、`.venv/bin/python scripts/export_live_platform_data.py`、`.venv/bin/python scripts/generate_public_snapshot.py`，没有把 HK Path1/2 月频或双周候选并入本路径。
- 结论：HK Path3 window winner、robust candidate、tracked payload 未改变；本轮没有 HK Path3 evict。最终 guard focus 为 `weekly_defensive_overlay`。
- 下一轮 focus：候选 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit48_v26_weekly_defensive_overlay`，首条命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit48_v26_weekly_defensive_overlay`；若未注册，先在 HK Path3 variants 中注册。

## 2026-06-30 17:26 CST 状态

- 上一轮候选/结果摘要：上一轮 HK Path3 v24 成本压力周频线 2026 为负；本轮按 `weekly_turnover_reduction` 确认 v25，保持纯 weekly 口径，不把 HK Path1/2 月频或双周候选并入本路径。
- 本轮候选 ID 与命令：新增并运行 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit50_v25_turnover_reduction`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v48>,<hk_path2_v48>,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit50_v25_turnover_reduction,<hk_path4_v38>`。
- 五窗口结果：CAGR `9.61% / 9.14% / 9.59% / 18.22% / -3.04%`，最大回撤最差 `-20.05%`，年均换手最高 `4.69x`。
- 结论：v25 仍未保住 2026 正收益，中长窗弱于既有 weekly robust；HK Path3 window winner、robust candidate、tracked payload 未改变。本轮无 HK Path3 evict。
- 下一轮 focus：最终 guard 给出 `weekly_defensive_overlay`。下一轮第一候选建议注册 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit48_v26_weekly_defensive_overlay`，命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit48_v26_weekly_defensive_overlay`；若未注册，先在 HK Path3 variants 中注册。

## 2026-06-30 06:12 CST 状态

- 上一轮候选/结果摘要：上一轮 HK Path3 v24 成本压力周频线 2026 为负；本轮新增 HK 回测预算投给 HK Path2 与 HK Path5/6/7 扩展线，Path3 只做纯 weekly 巡检、artifact/public/live 同步和下一轮候选设计。
- 本轮候选 ID 与命令：本轮没有新增 HK Path3 `--only-strategy-ids`；执行 `.venv/bin/python scripts/update_hkconnect_artifacts.py`、`.venv/bin/python scripts/export_live_platform_data.py`、`.venv/bin/python scripts/generate_public_snapshot.py`，没有把 HK Path1/2 月频或双周候选并入本路径。
- 结论：HK Path3 window winner、robust candidate、tracked payload 未改变；本轮没有 HK Path3 evict。最终 guard focus 为 `weekly_turnover_reduction`。
- 下一轮 focus：候选 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit50_v25_turnover_reduction`，首条命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit50_v25_turnover_reduction`；若未注册，先注册后再跑，并用 2026 是否转负作为硬门槛。

## 2026-06-29 17:30 CST 状态

- 上一轮候选/结果摘要：上一轮留下 HK Path3 v23 低换手修复；本轮注册并确认 v24 成本压力周频线，保持纯 weekly 口径。
- 本轮候选 ID 与命令：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit52_v24_cost_stress`；命令同本轮 HK 受限回测 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v46>,<hk_path2_v47>,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit52_v24_cost_stress,<hk_path4_v37>`。
- 五窗口结果：CAGR `10.06% / 9.11% / 9.78% / 18.84% / -3.64%`，最大回撤最差 `-19.28%`，2026 观察窗为负。
- 结论：v24 不能替换 HK Path3 winner/robust/tracked；本轮没有 HK Path3 evict。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> weekly_defensive_overlay`。下一轮第一候选建议把 v24 的 riskoff38 与更硬防守 overlay 结合：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v25_weekly_defensive_overlay`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v25_weekly_defensive_overlay`。

## 本轮执行计划（2026-06-29 05:25 CST）

- 上一轮 HK Path3 `v23_lowturn_repair` 仍未保住 2026 正收益；本轮新增 HK 预算投给 Path4-7 扩展线，HK Path3 保持纯周频口径，只做 guard 巡检、`scripts/update_hkconnect_artifacts.py` 与 public/live 同步，没有新增主线 `--only-strategy-ids` 回测，也没有把 HK Path1/2 月频或双周候选并入本路径。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate、tracked/live/public payload 未切换；本轮无 HK Path3 evict。最终 guard coverage 为 HK 全候选 `452/452`，Path3 候选数 `106`。
- 最终 focus 为 `weekly_turnover_reduction`。下一轮第一条命令建议在 stable weekly 低换手形态上继续压交易强度，但用 2026 是否转负作为硬门槛：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit50_v25_turnover_reduction`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-28 17:40 CST）

- 上一轮 HK Path3 下一步指向 `cost_stress`；本轮保持纯周频口径，检查已注册/已落盘的 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit54_v23_lowturn_repair`，并执行 `scripts/update_hkconnect_artifacts.py`、live/public 导出同步。没有把 HK Path1/2 的月频或双周候选并入本路径。
- v23 五窗口 CAGR `10.91% / 9.78% / 10.96% / 21.52% / -3.56%`，最大回撤 `-20.10% / -18.20% / -10.74% / -9.20% / -7.34%`，换手 `3.27x / 3.34x / 3.85x / 5.11x / 5.26x`。结论：低换手修复仍未保住 2026 正收益，中长窗也弱于既有 weekly robust，不替换 HK Path3 window winner、robust candidate、tracked/live/public payload。
- 本轮无 HK Path3 evict。未新增主线 `--only-strategy-ids` 回测的原因是 A股 `refresh_active` 尝试展开过宽并消耗预算；本轮 HK Path3 完成巡检、候选设计和 artifact/public 同步。
- 最终 guard focus 为 `cost_stress`。下一轮第一条命令应在 stable weekly 低换手形态上做成本压力复核：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit52_v24_cost_stress`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-27 19:24 CST）

- 上一轮 HK Path3 只做同步并把下一步指向 `weekly_defensive_overlay`；本轮 HK 新增确认预算投给 Path4/5/6 扩展线，HK Path3 保持纯周频口径，只完成巡检、`tracked_active` 同步到 `2026-06-26`、artifact/public 同步和下一轮候选设计，没有新增主线 `--only-strategy-ids` 回测。
- 本轮同步命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`、`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/update_hkconnect_artifacts.py`。没有把 HK Path1/2 的月频或双周候选并入本路径。
- HK Path3 window winner 维持：2017 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020 `hkconnect_path3_theme_weekly`，2023 `hkconnect_path3_theme_fast_weekly`，2025 `hkconnect_path3_breakout_cashoff_weekly`，2026 `hkconnect_path3_equal_elastic_cashoff_weekly`；robust 仍为 `hkconnect_path3_equal_elastic_weekly`。本轮无 HK Path3 evict，tracked/live/public 只有同步刷新。
- 最终 guard focus 为 `cost_stress`。下一轮第一条命令应在 stable weekly 低换手形态上加成本压力，而不是继续单纯加防守 overlay：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v21_cost_guard`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-25 06:56 CST）

- 上一轮 Path3 只做同步并把下一步指向成本压力；本轮 HK 新增确认预算投给扩展线，HK Path3 保持纯周频口径，只完成巡检、`tracked_active` 同步和下一轮候选设计，没有新增主线 `--only-strategy-ids` 回测。
- 本轮同步命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`、`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/update_hkconnect_artifacts.py`。没有把 HK Path1/2 的月频或双周候选并入本路径。
- HK Path3 window winner、robust candidate、tracked/live/public payload 未切换，本轮无 evict。未回测原因：本轮 HK 扩展线需要产生新增比较信息，同时 Path3 应先从单纯防守 overlay 回到周频换手控制。
- 最终 guard focus 为 `weekly_defensive_overlay`。下一轮第一条命令建议在 stable weekly 低换手形态上补防守 overlay，同时保持 2026 不转负：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v21_defensive_overlay`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-24 19:22 CST）

- 上一轮 v20 低换手 stable weekly 只保住 2026 小幅正收益，中长窗弱于既有 weekly robust；开局 focus 为 `weekly_defensive_overlay`。本轮 HK 新增确认预算投给 Path4/6/7 扩展线，HK Path3 保持纯周频口径，只完成巡检、artifact 同步和下一轮候选设计，没有新增主线 `--only-strategy-ids` 回测。
- 本轮同步命令覆盖 HK tracked/top5/live active：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`；退出码为 `0`。没有把 HK Path1/2 的月频或双周候选并入本路径。
- HK Path3 window winner、robust candidate、tracked/live/public payload 未切换，本轮无 evict。未回测原因：本轮 HK 新增实验预算优先投给扩展线，同时 Path3 需要先从单纯降换手转向防守 overlay，而不是继续复跑 v20。
- 最终 guard 为 `pass`，下一轮 focus 转为 `cost_stress`。第一条命令应在 stable weekly 低换手形态上加成本压力，而不是继续单纯加防守 overlay：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v21_cost_guard`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-24 06:57 CST）

- 上一轮只设计 `v20_turnover_reduction`，本轮保持 HK Path3 纯周频口径，实际五窗口确认该 stable weekly 低换手候选，没有把 HK Path1/2 的月频或双周候选并入本路径。
- 本轮新增 strategy id：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_turnover_reduction`。命令与 HK Path1/2 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_quality_momentum_equal_buffered_v43_biweekly_buffer_repair,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v42_high_return_monthly,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_turnover_reduction`；退出码为 `0`。
- v20 五窗口 CAGR `11.98% / 10.75% / 11.21% / 24.09% / 1.54%`，最大回撤 `-20.55% / -18.98% / -11.33% / -10.17% / -7.10%`。结论：2026 小幅为正，但 2017/2020/2023 收益明显弱于现有 weekly robust，不替换 HK Path3 window winner、robust candidate、tracked/live/public。
- `scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；最终 guard 为 `pass`，HK 总候选 `425/425 complete`，Path3 无 evict。
- 最终 guard 将下一轮 focus 转到 `weekly_defensive_overlay`。第一条命令建议在 v20 低换手形态上补防守 overlay，而不是继续单纯降换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v21_defensive_overlay`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-23 17:21 CST）

- 上一轮 HK Path3 只完成巡检和 `cost_stress` 候选设计；本轮 HK 新增预算投给 Path6/7 扩展线，HK Path3 保持纯周频口径，只做巡检、artifact 同步和下一轮候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；最终 guard 为 `pass`，HK 总候选 `422/422 complete`，Path3 候选数 `102`，HK Path3 window winner、robust candidate、tracked/live/public payload 均未切换，本轮无 evict。
- 本轮候选设计映射最终 focus `weekly_turnover_reduction`：下一轮应在 stable weekly 低换手形态上压交易强度，但不能把 HK Path1/2 的月频或双周候选并入本路径。候选 ID：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_turnover_reduction`。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_turnover_reduction`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-23 05:27 CST）

- 上一轮 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_turnover_reduction` 只保住 2026 小幅正收益，未超过既有 weekly robust；本轮 HK 新增预算转投 Path4/5 扩展线，HK Path3 保持纯周频口径，只做巡检、artifact 同步和下一轮候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；最终 guard 为 `pass`，HK 总候选 `420/420 complete`，Path3 window winner、robust candidate、tracked/live/public payload 均未切换，本轮无 evict。
- 本轮候选设计映射最终 focus `cost_stress`：下一轮应在 stable weekly 低换手形态上做成本压力复核，不能把 HK Path1/2 的月频或双周候选并入本路径。候选 ID：`hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v20_cost_guard`。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v20_cost_guard`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-22 17:34 CST）

- 上一轮只记录 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_turnover_reduction`；本轮保持 HK Path3 纯周频口径，实际五窗口确认该低换手候选，没有把 HK Path1/2 的月频或双周候选并入本路径。
- 本轮新增 strategy id：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_turnover_reduction`。命令与 HK Path1/2 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_quality_momentum_equal_buffered_v42_biweekly_buffer,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v41_high_return_monthly,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_turnover_reduction`；执行时港股 trade calendar 更新失败并回退本地缓存，退出码为 `0`。
- v19 五窗口 CAGR `13.85% / 13.03% / 13.78% / 26.55% / 2.23%`，最大回撤 `-20.42% / -17.77% / -12.40% / -10.64% / -7.83%`，换手 `4.50x / 4.59x / 5.07x / 6.39x / 6.80x`。结论：2026 保持小幅正收益，但中长窗收益弱于既有 weekly robust，换手改善有限，不替换 HK Path3 window winner、robust candidate 或 tracked/live/public payload。
- `scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；最终 guard 为 `pass`，HK Path3 候选数 `102`，本轮无 evict。
- 最终 focus 转为 `weekly_defensive_overlay`。下一轮第一条命令建议在 v19 低换手形态上补防守 overlay，而不是继续单纯降换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v20_defensive_overlay`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-22 05:23 CST）

- 上一轮预留 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_defensive_overlay`；本轮 HK 新增预算投给 Path4-7 扩展四条，HK Path3 保持纯周频口径，只做巡检、artifact 同步和下一轮候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate、tracked/live/public payload 未切换；最终 guard 为 `pass`，HK Path3 候选数 `101`，本轮无 evict。
- 本轮候选设计映射最终 focus `weekly_turnover_reduction`：下一轮仍在 stable weekly 低换手形态上压交易强度，但不能把 HK Path1/2 的月频或双周候选并入本路径。候选 ID：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_turnover_reduction`。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_turnover_reduction`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-21 17:29 CST）

- 上一轮预留 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_defensive_overlay`；本轮 HK 新增预算投给 Path4/5 扩展线，HK Path3 保持纯周频口径，只做巡检、artifact 同步和下一轮候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate、tracked/live/public payload 未切换；最终 guard 为 `pass`，HK Path3 候选数 `101`，本轮无 evict。
- 本轮候选设计继续映射最终 focus `weekly_defensive_overlay`：下一轮应在 stable weekly 低换手形态上加防守覆盖，不能把 HK Path1/2 的月频或双周候选并入本路径。候选 ID：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_defensive_overlay`。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_defensive_overlay`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-21 05:27 CST）

- 上一轮预留 `cost_stress` 线，但本轮 HK 新增预算投给 Path6/7 扩展线；HK Path3 保持纯周频口径，只做巡检、artifact 同步和下一轮候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate、tracked/live/public payload 未切换；最终 guard 为 `pass`，HK Path3 候选数 `101`，本轮无 evict。
- 本轮候选设计映射最终 focus `weekly_defensive_overlay`：下一轮应在 stable weekly 低换手形态上加防守覆盖，不能把 HK Path1/2 的月频或双周候选并入本路径。候选 ID：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_defensive_overlay`。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_defensive_overlay`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-20 17:27 CST）

- 上一轮 v18 低换手线只保住 2026 小幅正收益，但 2020/2023/2025 收益继续弱化；本轮 HK 新增预算优先投给 Path4/5 扩展线，HK Path3 保持纯周频口径，只做巡检、artifact 同步和下一轮候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate、tracked/live/public payload 未切换；最终 guard 为 `pass`，HK Path3 候选数 `101`，本轮无 evict。
- 本轮候选设计映射最终 focus `cost_stress`：下一轮应在 stable weekly 低换手形态上加成本压力，而不是回到 HK Path1/2 的月频或双周候选。候选 ID：`hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v19_cost_guard`。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v19_cost_guard`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-20 05:28 CST）

- 上一轮候选设计为 `weekly_turnover_reduction`；本轮保持纯周频口径，新增并五窗口确认 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_turnover_reduction`，没有把 HK Path1/2 的月频或双周候选并入本路径。
- 本轮命令类型为五窗口 `--only-strategy-ids` 增量确认，实际与 HK Path1/2 合并执行，覆盖 `since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`。港股 trade calendar 更新失败后回退本地缓存，退出码为 `0`。
- v18 五窗口 CAGR `14.06% / 13.31% / 13.70% / 26.55% / 2.23%`，最大回撤 `-19.97% / -16.87% / -12.44% / -10.64% / -7.83%`，换手 `4.49x / 4.56x / 5.06x / 6.39x / 6.80x`。结论：回撤和换手下降，但 2020/2023/2025 收益进一步弱化，只保住 2026 小幅正收益，不替换 HK Path3 window winner、robust candidate 或 tracked payload。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 tracked/live/public 未切换，本轮无 evict。最终 focus 为 `weekly_defensive_overlay`，下一轮第一条命令建议在 v18 低换手形态上加防守覆盖，而不是继续单纯降换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v19_defensive_overlay`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-19 17:29 CST）

- 上一轮 HK Path3 v17 成本压力线中长窗可比但 2026 转负；本轮新增预算投给 HK Path4-7 扩展线，HK Path3 保持纯周频口径，只做巡检、artifact 同步和候选设计，没有新增 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate、tracked/live/public payload 未切换；最终 guard 为 `pass`，HK Path3 候选数 `100`，无 evict。
- 本轮候选设计映射 focus `weekly_turnover_reduction`：下一轮候选 ID 建议 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_turnover_reduction`，改动点是在 v17 成本压力线基础上降低周频换手并保留 exit52，验收看 2026 是否转正且 2020/2023 不低于 v17。
- 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_turnover_reduction`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-19 05:26 CST）

- 上一轮 HK Path3 只记录 cost_stress 候选；本轮保持纯周频口径，新增并五窗口确认 `hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v17_cost_guard`，没有把 HK Path1/2 的月频或双周候选并入本路径。
- 本轮命令类型为五窗口 `--only-strategy-ids` 增量确认，实际与 HK Path1/2 合并执行，覆盖 `since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`。港股 trade calendar 更新失败后回退本地缓存，退出码为 `0`。
- v17 五窗口 CAGR `17.57% / 19.46% / 20.68% / 31.78% / -7.60%`，最大回撤 `-31.02% / -18.79% / -12.36% / -12.69% / -11.21%`，换手 `7.04x / 6.85x / 7.34x / 8.29x / 9.00x`。结论：中长窗比近期 stable weekly 低换手线更可比，但 2017 回撤偏深且 2026 转负，不替换 HK Path3 window winner、robust candidate 或 tracked payload。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 tracked/live/public 未切换，Path3 候选数 `100`，本轮无 evict。最终 focus 为 `weekly_defensive_overlay`，下一轮第一条命令建议在 v17 成本压力形态上加防守覆盖而不是继续追换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit52_v18_defensive_overlay`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-18 17:16 CST）

- 上一轮 HK Path3 未新增，下一步为 weekly defensive overlay；本轮 Path3 继续保持纯周频口径，只做巡检、artifact 同步和候选设计，没有新增 `--only-strategy-ids` 回测。
- HK Path3 window winner、robust candidate、tracked/live/public payload 未切换；Path3 候选数仍为 `99`，无 evict。最终 focus 变为 `cost_stress`，提示下一轮应先验证周频成本压力，而不是继续增加防守 overlay。
- 下一轮第一条命令建议：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_stress_v17_cost_guard`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-18 05:21 CST）

- 最终 guard 为 `pass`，HK 总候选 `391/391 complete`；本轮 HK Path3 保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径，也没有新增 Path3 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate、tracked/live/public payload 均未切换；robust 仍为既有 theme/equal-elastic weekly 线。本轮无 HK Path3 evict。
- 本轮未回测原因：HK 新增预算优先投给 Path4-7 扩展四条 v23/v17；Path3 只做 focus 映射和下一轮候选记录。上一轮 v15 已说明继续单纯降换手会牺牲 2020/2023 收益。
- 最终 focus 为 `weekly_defensive_overlay`。下一轮第一条命令建议在 stable weekly 低换手形态上加防守覆盖，而不是继续单纯降换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit52_v16_defensive_overlay`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-17 18:02 CST）

- 最终 guard 为 `pass`，HK 总候选 `387/387 complete`；本轮新增并五窗口确认 HK Path3 纯周频 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff30_turnover0_exit50_v15_turnover_reduction`，没有把 HK Path1/2 的月频或双周候选并入本路径。
- 本轮命令类型为五窗口 `--only-strategy-ids` 增量确认，实际与 HK Path1/2 合并执行。v15 五窗口 CAGR `14.54% / 13.54% / 13.87% / 31.29% / 2.34%`，最大回撤 `-22.96% / -17.47% / -13.10% / -11.34% / -8.87%`，换手 `4.78x / 4.80x / 5.37x / 6.76x / 7.74x`。
- 结论：v15 相比 v14 进一步降换手和回撤，但 2020/2023 收益继续下滑，2026 只保微正，不替换 HK Path3 window winner、robust candidate 或 tracked payload。本轮无 HK Path3 evict。
- 最终 focus 为 `cost_stress`。下一轮第一条命令建议在 v15 低换手形态上加成本压力并保持 exit50，不继续单纯降换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-16 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover0_exit50_v16_cost_stress`；若未注册，先注册。

## 本轮执行计划（2026-06-17 05:20 CST）

- 最终 guard 为 `pass`，HK 总候选 `384/384 complete`；本轮 HK Path3 保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径，也没有新增 Path3 `--only-strategy-ids` 回测。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate、tracked/live/public payload 均未切换；robust 仍为 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover4_exit58`。本轮无 HK Path3 evict。
- 本轮未回测原因：HK 新增预算优先投给 Path4-7 扩展四条 v22；Path3 只做 focus 映射和下一轮命令记录。
- 最终 focus 为 `weekly_turnover_reduction`。下一轮第一条命令建议在 stable weekly 形态上继续压换手，但保持 2026 不转负：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-16 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff30_turnover0_exit50_v15_turnover_reduction`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-16 17:36 CST）

- 最终 guard 为 `pass`，HK 总候选 `380/380 complete`；上一轮预留的纯周频 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff30_turnover0_exit48_v14_turnover_reduction` 本轮已五窗口确认，没有把 HK Path1/2 的月频或双周候选并入本路径。
- 本轮命令类型为五窗口 `--only-strategy-ids` 增量确认，实际与 HK Path1/2 合并执行。v14 五窗口 CAGR 为 `15.23% / 14.58% / 15.24% / 33.77% / 4.94%`，最大回撤 `-26.43% / -19.40% / -14.15% / -11.67% / -8.92%`，换手 `5.86x / 5.85x / 6.45x / 7.33x / 8.03x`。
- 结论：v14 保持 2026 正收益并稍降换手，但 2020/2023 仍不如 stable weekly 强候选，不替换 HK Path3 window winner、robust candidate 或 tracked payload。本轮无 HK Path3 evict。
- 最终 focus 为 `weekly_defensive_overlay`。下一轮第一条命令建议在 v14 基础上加防守覆盖而不是继续降换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-15 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover1_exit48_v15_defensive_overlay`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-16 05:21 CST）

- 最终 guard 为 `pass`，HK 总候选 `377/377 complete`；本轮 HK Path3 保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。新增预算投给 HK Path4-7，Path3 完成巡检、tracked 同步和下一轮候选设计，没有新增回测。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 robust 仍为 `hkconnect_path3_equal_elastic_weekly`，window winner、robust candidate、tracked/live/public payload 均未切换。本轮无 HK Path3 evict。
- 最终 focus 为 `weekly_turnover_reduction`。下一轮第一条命令建议在 stable weekly 低换手形态上继续压换手，同时不能让 2026 重新转负：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff30_turnover0_exit48_v14_turnover_reduction`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-15 17:18 CST）

- 最终 guard 为 `pass`，HK 总候选 `373/373 complete`；本轮保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。新增并五窗口确认 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff32_turnover0_exit46_v13_defensive_overlay`。
- 本轮命令类型为五窗口 `--only-strategy-ids` 增量确认，实际与 HK Path1/2 合并执行。v13 五窗口 CAGR 为 `16.62% / 16.05% / 16.70% / 36.28% / 2.65%`，最大回撤 `-26.42% / -18.88% / -15.11% / -11.93% / -9.25%`，换手 `6.04x / 6.01x / 6.67x / 7.62x / 8.39x`。
- 结论：v13 保持 2026 正收益和低换手，但 2020/2023 仍低于 stable weekly robust，不替换 HK Path3 window winner、robust candidate 或 tracked payload；`scripts/update_hkconnect_artifacts.py` 后 robust 仍为 `hkconnect_path3_equal_elastic_weekly`。本轮无 HK Path3 evict。
- 最终 focus 为 `cost_stress`。下一轮第一条命令建议在 v13 低换手形态上加成本压力，而不是回到 theme fast weekly 高换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover0_exit44_v14_cost_stress`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-15 05:39 CST）

- 最终 guard 为 `pass`，HK 总候选 `370/370 complete`；本轮没有新增 HK Path3 回测，继续保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 robust 仍为 `hkconnect_path3_equal_elastic_weekly`，window winner、robust candidate、tracked/live/public payload 均未切换。本轮无 HK Path3 evict。
- 最终 focus 为 `weekly_defensive_overlay`。下一轮第一条命令建议在 v12 低换手形态上加更明确的防守覆盖，而不是回到 theme fast weekly 高换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff32_turnover0_exit46_v13_defensive_overlay`；若未注册，先注册后再跑。验收重点是 2020/2023 不低于 stable weekly robust，2026 不重新转负。

## 本轮执行计划（2026-06-14 17:25 CST）

- 开局 guard 为 `pass`，HK Path3 coverage 完整；本轮保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。注册并五窗口确认 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit44_v12_turnover_reduction`。
- 本轮命令类型为五窗口 `--only-strategy-ids` 增量确认，实际与 HK Path1/2 合并执行。v12 五窗口 CAGR 为 `16.71% / 16.30% / 17.74% / 37.15% / 5.80%`，最大回撤 `-26.66% / -19.11% / -14.06% / -10.94% / -8.74%`，换手 `5.97x / 5.96x / 6.60x / 7.60x / 8.58x`。
- 结论：v12 把 2026 修到正收益，但 2020/2023 仍低于 stable weekly robust，不替换 HK Path3 window winner、robust candidate 或 tracked payload；`scripts/update_hkconnect_artifacts.py` 后 robust 仍为 `hkconnect_path3_equal_elastic_weekly`。本轮无 HK Path3 evict。
- 中段 guard focus 为 `cost_stress`。下一轮第一条命令建议在 v12 低换手形态上加入成本压力，而不是回到 theme fast weekly：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover0_exit42_v13_cost_stress`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-14 05:29 CST）

- 最终 guard 为 `pass`，HK Path3 coverage 完整；本轮保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。由于本轮 HK 新增预算投给 Path1/5/6/7，HK Path3 只做巡检和下一轮候选设计，没有新增回测。
- `scripts/update_hkconnect_artifacts.py` 后 Path3 robust 仍为 `hkconnect_path3_equal_elastic_weekly`，window winner、robust candidate、tracked/live/public payload 未切换。本轮无 HK Path3 evict。
- 本轮候选池设计响应最终 focus `weekly_defensive_overlay`：继续在 stable weekly 低换手形态上加防守覆盖，而不是回到 theme fast weekly 高换手。下一轮第一条命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit44_v12_turnover_reduction`；若未注册，先注册后再跑。
- 验收重点是换手继续压低但 `since_2020_01/since_2023_01` 不低于 stable weekly robust 主要对照，且 2026 不能重新转负。

## 本轮执行计划（2026-06-13 17:30 CST）

- 最终 guard 为 `pass`，HK Path3 coverage 完整；本轮保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。上一轮 v10 只是小幅转正，本轮按 `weekly_defensive_overlay` 确认 soft risk-off 34、turnover1、exit44 的防守修复。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover1_exit44_v11_defensive_repair`。命令类型为五窗口 `--only-strategy-ids` 增量确认，实际命令与 HK Path1/2/4 合并执行。
- `v11_defensive_repair` 五窗口 CAGR 为 `17.52% / 17.46% / 18.54% / 35.27% / 1.25%`，最大回撤为 `-27.80% / -19.22% / -13.40% / -10.85% / -8.76%`，换手为 `6.01x / 6.00x / 6.61x / 7.54x / 8.69x`。结论：换手维持较低且 2026 小幅正，但 2020/2023 仍低于 stable weekly robust，不替换 HK Path3 window winner、robust candidate 或 tracked payload。
- `scripts/update_hkconnect_artifacts.py` 后 Path3 robust 仍为 `hkconnect_path3_equal_elastic_weekly`，本轮无 HK Path3 evict。最终 focus 为 `weekly_turnover_reduction`，下一轮第一条命令建议在 v11 上继续压换手但保持 exit44 防守：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover0_exit44_v12_turnover_reduction`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-13 05:09 CST）

- 最终 guard 开局为 `pass`，HK Path3 coverage 完整；本轮保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。上一轮 v9 降换手但 2026 转负，本轮按 `weekly_turnover_reduction` 确认 turnover1/exit42 v10。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover1_exit42_v10_ytd_repair`。命令类型为 `--only-strategy-ids` 增量确认，实际命令与 HK Path1/2/5/6/7 合并执行。
- `v10_ytd_repair` 五窗口 CAGR 为 `16.78% / 16.51% / 17.69% / 36.28% / 1.20%`，最大回撤为 `-28.08% / -18.92% / -13.46% / -10.66% / -8.71%`，换手为 `5.95x / 5.94x / 6.53x / 7.47x / 8.69x`。结论：换手继续下降且 2026 小幅转正，但 2020/2023 仍低于 stable weekly robust，不替换 window winner、robust candidate 或 tracked payload。
- `scripts/update_hkconnect_artifacts.py` 后 Path3 robust 仍为 `hkconnect_path3_equal_elastic_weekly`，本轮无 HK Path3 evict。下一轮 focus 映射为 `weekly_defensive_overlay`，第一条命令建议在 v10 低换手形态上加浅 risk-off/宽出场，而不是回到 theme fast weekly 高换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover1_exit44_v11_defensive_repair`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-12 05:28 CST）

- 最终 guard 为 `pass`，HK Path3 coverage 完整；本轮保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。上一轮 v8 lowturn repair 未改 robust，本轮按 `cost_stress`/`weekly_turnover_reduction` 确认 turnover2/exit40 v9。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit40_v9_cost_stress`。命令类型为五窗口 `--only-strategy-ids` 增量确认，覆盖 `since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`。
- `v9_cost_stress` 五窗口 CAGR 为 `17.30% / 17.17% / 18.13% / 36.33% / -0.90%`，最大回撤为 `-28.92% / -18.97% / -12.94% / -11.14% / -8.89%`，Sharpe 为 `0.93 / 0.90 / 0.99 / 1.59 / 0.04`，换手为 `6.03x / 5.96x / 6.44x / 7.42x / 8.95x`。结论：换手下降但 2026 转负，2020/2023 也低于 stable weekly robust，不替换 window winner、robust candidate 或 tracked payload。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 robust 仍为 `hkconnect_path3_equal_elastic_weekly`；本轮无 HK Path3 evict。最终 guard focus 为 `weekly_turnover_reduction`。
- 下一轮第一条命令建议只做更低换手但放宽出场的 v10，不回到 theme fast weekly 高换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover1_exit42_v10_ytd_repair`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-07 16:06 CST）

- 最终 guard 为 `pass`，HK Path3 当前 `83` 个候选完整；本轮保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。上一轮只设计未跑 `turnover4_exit40_v4`，本轮按 `cost_stress` 五窗口确认。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit40_v4`。命令类型为五窗口 `--only-strategy-ids` 增量确认，覆盖窗口为 `since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`。
- 该候选五窗口 CAGR 为 `17.98% / 19.73% / 20.89% / 36.22% / -0.27%`，最大回撤为 `-29.53% / -19.12% / -13.29% / -13.06% / -9.01%`，Sharpe 为 `0.94 / 0.97 / 1.10 / 1.57 / 0.08`，换手为 `6.85x / 6.73x / 7.28x / 8.28x / 9.28x`。结论：换手接近目标区间，但 2026 转负且中窗仍不及 stable weekly robust，不替换 HK Path3 window winner、robust candidate 或 tracked payload。
- 本轮没有 HK Path3 evict。最终 guard focus 为 `weekly_turnover_reduction`，下一轮第一条命令建议只做更低换手与 2026 修复，不回到 theme fast weekly 高换手：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover3_exit42_v5`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-07 04:26 CST）

- 最终 guard 为 `pass`，HK Path3 当前 `82` 个候选完整；本轮保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。由于本轮 10 个 strategy/base id 预算优先给 A股 7 个与 HK Path1/2/4 三个候选，HK Path3 只做巡检和下一轮候选设计，没有新增回测。
- 巡检结论：`scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate 和 tracked payload 未切换；tracked robust 仍由 theme fast weekly 与 stable weekly 对照支撑，但高换手问题未解决。最终 guard focus 从 `weekly_turnover_reduction` 轮到 `weekly_defensive_overlay`。
- 本轮候选池设计：下一条应在 stable weekly robust 邻域做防守覆盖和成本压力结合，不回到 theme fast weekly 高换手扩展；候选 id 预留为 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit40_v4`。
- 下一轮第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit40_v4`；若未注册，先注册后再跑。验收线是换手接近 `7x-9x`，且 `since_2020_01/since_2023_01` 不低于 stable weekly robust 主要对照。
- 本轮没有 HK Path3 evict，也没有 public/live 的 Path3 winner 变化。

## 本轮执行计划（2026-06-06 16:17 CST）

- 最终 guard 为 `pass`，HK Path3 当前 `82` 个候选完整；本轮保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。上一轮只设计未跑 `soft_riskoff36/turnover4/exit40_v3`，本轮按 `weekly_defensive_overlay` 五窗口确认。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover4_exit40_v3`。实际 HK 合并命令见 HK Path2 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `soft_riskoff36_turnover4_exit40_v3` 五窗口 CAGR 为 `18.51% / 20.68% / 22.70% / 36.93% / 1.06%`，最大回撤为 `-30.95% / -18.79% / -12.96% / -13.30% / -9.03%`，Sharpe 为 `0.96 / 1.01 / 1.17 / 1.58 / 0.15`，换手为 `7.13x / 6.97x / 7.46x / 8.50x / 9.36x`。
- 结论：换手落在 `7x-9x` 目标区间，但 2017/2020/2023 仍不及 stable weekly robust，2026 也只是小幅正收益；不替换 HK Path3 window winner、robust candidate 或 tracked payload。本轮没有 HK Path3 evict。
- 最终 guard 将下一轮 focus 推到 `cost_stress`。下一轮第一条命令建议继续在 stable weekly 防守覆盖上做成本压力复核，而不是回到 theme fast weekly 高换手扩展：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit40_v4`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-06 10:28 CST）

- 最终 guard 为 `pass`，HK Path3 当前 `81` 个候选完整；本轮没有执行 HK Path3 回测，继续保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate 和 tracked payload 未切换；tracked robust 当前仍由 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover1_exit68_hardcap` 与 stable weekly 对照支撑。高换手问题仍是主要约束，本轮无 HK Path3 evict。
- 最终 guard 将下一轮 focus 轮到 `weekly_defensive_overlay`。下一轮第一条命令建议回到 stable weekly robust 邻域加防守覆盖，而不是继续 theme fast weekly 高换手扩展：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover4_exit40_v3`；若未注册，先注册后再跑，目标换手区间为 `7x-9x`。

## 本轮执行计划（2026-06-06 04:23 CST）

- 最终 guard 为 `pass`，HK Path3 当前 `81` 个候选完整。本轮没有执行 HK Path3 回测；继续保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate 和 tracked payload 未切换；tracked robust 当前仍由 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover1_exit68_hardcap` / stable weekly 对照共同支撑，但高换手问题仍未解决。上一轮未跑的 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover4_exit40_v3` 保留为 defensive overlay backup。
- 最终 rotation focus 为 `cost_stress`。下一轮第一条命令建议在 stable weekly robust 邻域做成本压力，而不是继续 theme fast weekly 高换手扩展：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover5_exit40_v4`；若未注册，先注册后再跑，验收线是换手接近 `7x-9x` 且 2020/2023 不低于 stable robust 主要对照。

## 本轮执行计划（2026-06-05 22:21 CST）

- 最终 guard 为 `pass`，HK Path3 当前 `81` 个候选完整。本轮没有执行 HK Path3 回测；继续保持纯周频口径，没有把 HK Path1/2 的月频或双周候选并入本路径。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate 和 tracked payload 未切换；tracked robust 当前为 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover1_exit68_hardcap`，但高换手问题仍未解决。
- 本轮候选设计保留上一轮未跑的 stable weekly 防守覆盖候选 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover4_exit40_v3`。最终 rotation focus 为 `weekly_defensive_overlay`，下一轮第一条命令为：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover4_exit40_v3`；若未注册，先注册后再跑。
- 验收线：换手应接近 `7x-9x`，且 `since_2020_01/since_2023_01` 不低于 stable weekly robust 主要对照。若失败，停止 theme fast weekly 高换手扩展，转向 stable weekly 成本/防守结构。

## 本轮执行计划（2026-06-05 10:22 CST）

- 最终 guard 为 `pass`，HK Path3 当前 `81` 个候选完整；本轮保持纯周频口径，没有把 HK Path1/2 月频、双周候选并入本路径。
- 本轮新增并五窗口确认 1 个 HK Path3 候选：`hkconnect_path3_theme_fast_weekly_defensive_exit60_turnover2_cost_guard_v2`。实际命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_exit60_turnover2_cost_guard_v2,hkconnect_path4_quality_momentum_monthly_ytd_guard_v3,hkconnect_path7_barbell_quality_growth_biweekly_defensive_sleeve_v5`。
- `defensive_exit60_turnover2_cost_guard_v2` 五窗口 CAGR 为 `15.41% / 18.14% / 19.04% / 48.18% / 21.96%`，最大回撤 `-33.70% / -25.75% / -24.18% / -15.53% / -7.60%`，换手 `15.87x / 15.46x / 16.86x / 21.16x / 19.62x`。它保留 2025/2026 弹性，但长中窗收益低于 stable weekly robust，且换手仍过高，不替换 window winner 或 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path3 tracked payload 未切换；robust 仍为 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover1_exit68`。最新 rotation focus 为 `weekly_defensive_overlay`，但本轮说明 theme fast weekly 的 turnover2 仍降不下来。
- 下一轮第一条命令建议停止继续 theme fast weekly 高换手扩展，回到 stable weekly robust 邻域做更低换手/浅 risk-off 对照：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover4_exit40_v3`；若未注册，先注册，验收线是换手接近 `7x-9x` 且 2020/2023 不低于 stable robust 主要对照。

## 本轮执行计划（2026-06-05 04:11 CST）

- 最新 guard 为 `pass`，HK Path3 当前 `80` 个候选完整；本轮保持纯周频口径，没有把 HK Path1/2 月频、双周候选并入本路径。
- 本轮新增并五窗口确认 1 个 HK Path3 候选：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover4_exit42_v2`。实际命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover4_exit42_v2,hkconnect_path4_liquidity_momentum_biweekly_ytd_guard_v2,hkconnect_path6_large_liquid_core_monthly_lowturn_v4`。
- `soft_riskoff38_turnover4_exit42_v2` 五窗口 CAGR 为 `18.73% / 21.00% / 22.90% / 36.93% / 1.06%`，最大回撤为 `-30.94% / -18.81% / -12.96% / -13.30% / -9.03%`，换手为 `7.10x / 6.94x / 7.45x / 8.50x / 9.36x`。它把 2026 拉正但中长窗不及 stable weekly robust，不替换 window winner 或 robust。
- 最终 rotation focus 为 `weekly_turnover_reduction`。下一轮第一条命令建议先确认主题快周频防守覆盖能否把换手压回可接受区间并保留收益：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_exit60_turnover2_cost_guard_v2`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-04 16:16 CST）

- 开局 guard 为 `pass`，当前轮复跑确认 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit42_coststress_2026_repair`，保持 HK Path3 纯周频口径；没有把 HK Path1/2 月频、双周候选并入本路径。
- 复跑后五窗口 CAGR 为 `21.49% / 24.40% / 26.41% / 38.85% / -0.59%`，最大回撤为 `-28.47% / -20.23% / -12.02% / -12.40% / -7.57%`，换手为 `7.43x / 7.12x / 7.69x / 9.30x / 9.99x`。它比更早的 turnover7 线改善中窗，但 2026 仍未转正，不替换 Path3 window winner 或 robust。
- `scripts/update_hkconnect_artifacts.py` 后 robust 仍为 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover1_exit68`。最终 guard 将下一轮 focus 轮到 `weekly_defensive_overlay`，第一条命令建议确认主题快周频的防守覆盖，而不是继续 stable 低换手小修：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_exit60_turnover2_cost_guard_v2`；若未注册，先注册后再跑。

## 本轮执行计划（2026-06-04 10:16 CST）

- 开局 guard 为 `pass`，HK Path3 coverage 完整。本轮没有新增 HK Path3 回测，因为 `hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover3_exit42` 已经在 comparison 中具备五窗口结果；预算优先投给 Path1/2/6/7 新增候选。
- 巡检结果：`turnover3_exit42` 五窗口 CAGR 为 `19.11% / 21.10% / 23.69% / 39.84% / 5.76%`，最大回撤为 `-29.74% / -18.79% / -12.68% / -13.02% / -8.16%`。它改善 2026 正收益但 2017/2020/2023 仍不及 stable weekly robust；`scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate 和 tracked payload 未切换。
- 本轮候选设计：下一步不要继续只压 turnover，改用浅 risk-off + turnover4/5 对照，目标是保留 turnover5 的 2020/2023 收益并让 2026 转正。下一轮第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover4_exit42_v2`；若未注册，先注册后再跑。
- 本轮未触发 HK Path3 explore cap evict，也未把 A股 Path3 的 `_weekly` 结果并入 HK 结论。

## 本轮执行计划（2026-06-03 22:20 CST）

- 开局 guard 为 `pass`，本轮继续响应 `cost_stress/weekly_turnover_reduction`，新增 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover5_exit42_coststress_ytd_guard`。目标是在上一轮 turnover6 的基础上进一步压换手，同时观察 2026 是否能接近持平。
- `turnover5_exit42_coststress_ytd_guard` 五窗口 CAGR 为 `21.22% / 23.76% / 24.36% / 38.44% / -0.19%`，最大回撤为 `-28.94% / -20.10% / -11.68% / -12.04% / -7.42%`，换手为 `7.15x / 6.97x / 7.48x / 8.81x / 9.46x`。
- 结论：相对上一轮 turnover6，turnover5 略降换手并把 2026 拉到接近持平，但 2017/2020/2023 收益低于 stable weekly robust，也低于 turnover6 的中窗表现；`scripts/update_hkconnect_artifacts.py` 后 HK Path3 window winner、robust candidate 和 tracked payload 未切换。
- 下一轮 focus 为 `cost_stress`。第一条命令建议停止只压 turnover，改做 stable weekly 的浅 risk-off/宽出场对照，或转向新信号家族；若继续 turnover 线，必须要求 2020/2023 不低于 turnover6：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_stable_weekly_cost_stress_next_id>`。

## 本轮执行计划（2026-06-03 14:34 CST）

- 开局 guard 为 `pass / blocking=0 / warning=0`，HK coverage complete；本轮按 `cost_stress` 新增 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit42_coststress_2026_repair`，继续在 stable weekly robust 邻域降低换手和单票上限，避免回到 15x+ 的 theme fast weekly。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit42_coststress_2026_repair`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `turnover6_exit42_coststress` 五窗口 CAGR 为 `21.49% / 24.40% / 26.41% / 38.85% / -0.59%`，最大回撤为 `-28.47% / -20.23% / -12.02% / -12.40% / -7.57%`，换手为 `7.43x / 7.12x / 7.69x / 9.30x / 9.99x`。
- 结论：它比上一轮 `turnover7_exit42_2026_balance` 明显改善 2020/2023，并把 2026 从深负拉到接近持平；但 2017、2020、2023 仍未超过 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard` robust，`scripts/update_hkconnect_artifacts.py` 后 window winner、robust candidate 和 tracked payload 均未切换。
- 最终 guard 给出 `hkconnect_path3 -> weekly_turnover_reduction`。下一轮第一候选建议继续沿这条改善方向做更低换手但不牺牲 2026 的版本，例如 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover5_exit42_coststress_ytd_guard`；若 2026 再转负，则停止 stable 低换手小修，转向新信号家族。

## 本轮执行计划（2026-06-02 16:20 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 theme fast weekly 仍高换手且不改善 robust。本轮按 `weekly_turnover_reduction` 回到 stable weekly robust 邻域，新增 `riskoff45/turnover8/exit42`，目标是在 `8x` 左右换手区间观察能否改善 2017/2020，同时避免 15x+ 主题周频扩展。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff45_turnover8_exit42`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `riskoff45_turnover8_exit42` 五窗口 CAGR 为 `20.11% / 21.07% / 25.01% / 34.05% / -11.61%`，最大回撤为 `-26.15% / -23.03% / -11.52% / -11.52% / -10.40%`，换手为 `8.32x / 8.01x / 8.59x / 10.48x / 11.21x`。它比 theme weekly 换手低很多，但 2026 转负且 2017/2020 仍低于 stable robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracks 未切换，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；`tracked_winners_hkconnect.json` 的 strategies payload 纳入本轮候选，HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最新 guard 为 `pass`，下一轮 focus 为 `weekly_turnover_reduction`。第一条命令建议不要回到 theme fast weekly，继续在 stable weekly 上测试硬换手 cap 或更浅 risk-off，但必须先约束 2026 不转负：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_next_id>`。

## 本轮执行计划（2026-06-02 13:49 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 theme weekly hardcap 仍有过高换手且收益不足。最终 rotation 转到 `weekly_defensive_overlay/cost_stress` 邻域，本轮继续在 theme fast weekly 上加防守出场与 turnover2 cost guard，测试是否能比 turnover1 hardcap 保留更多收益并降低高换手代价。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_defensive_exit62_turnover2_cost_guard`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_fast_weekly_defensive_exit62_turnover2_cost_guard` 五窗口 CAGR 为 `15.42% / 18.38% / 18.78% / 46.87% / 13.46%`，最大回撤为 `-33.92% / -25.99% / -25.65% / -16.36% / -9.47%`，换手为 `16.92x / 16.51x / 17.68x / 22.18x / 21.26x`。它没有把 theme weekly 的换手压到可接受区间，且长中窗收益低于 stable weekly robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracks 未切换，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；`tracked_winners_hkconnect.json` 的 strategies payload 纳入了本轮候选，HK comparison 图与 public/live snapshot 已刷新。候选池未触发 HK explore cap evict。
- 下一轮 focus 为 `cost_stress`。第一条命令建议停止 theme fast weekly 的高换手扩展，回到 stable weekly robust 邻域做更严格成本压力或浅 risk-off，对照能否在 `6x-8x` 换手区间内改善 2017/2020：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_stable_cost_stress_next_id>`。

## 本轮执行计划（2026-06-02 04:20 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 stable turnover1 hardcap 收益不足。本轮按开局 `weekly_turnover_reduction` 转向高收益 theme weekly，加 `cost_guard/turnover1/exit68/hardcap`，测试能否保留主题周频弹性同时降低换手。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover1_exit68_hardcap`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_fast_weekly_cost_guard_turnover1_exit68_hardcap` 五窗口 CAGR 为 `16.20% / 17.45% / 19.46% / 46.83% / 15.97%`，最大回撤为 `-34.30% / -26.16% / -22.55% / -15.89% / -8.30%`，换手为 `13.79x / 13.65x / 15.09x / 19.17x / 18.90x`。hardcap 仍没把主题周频换手压到可接受区间，且长中窗收益低于 stable robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 window winner/robust/tracked 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；HK comparison 图、live/public snapshot 已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 中下一轮 focus 为 `weekly_defensive_overlay`。第一条命令建议回到 stable weekly robust 邻域做 defensive overlay/risk-off，而不是继续追 theme weekly 的高换手弹性：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_overlay_next_id>`。

## 本轮执行计划（2026-06-01 22:30 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `cost_guard_turnover2_exit46` 与 turnover2 稳定线同形，收益不足。本轮按 `cost_stress` 在 turnover1 低换手线上加 defensive overlay 和 hardcap，测试是否能比普通 turnover1/2 更好地压换手和回撤，仍只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover1_exit44_hardcap`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `defensive_turnover1_exit44_hardcap` 五窗口 CAGR 为 `18.91% / 19.08% / 21.07% / 40.47% / 2.89%`，最大回撤为 `-28.54% / -19.93% / -13.24% / -11.56% / -9.19%`，换手为 `6.49x / 6.37x / 6.93x / 8.04x / 9.53x`。hardcap 继续压低换手，但 2017/2020/2023 收益仍不及 stable robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 window winner/robust/tracked 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；HK comparison 图、live/public snapshot 已刷新。候选池未触发 HK explore cap evict。
- 下一轮 focus 为 `cost_stress`。第一条命令建议不要再只在 stable turnover1/2 上微调，改对高收益 theme weekly 施加硬换手 cap，或测试 stable wide cost guard 的更浅 risk-off：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_cost_stress_next_id>`。

## 本轮执行计划（2026-06-01 10:27 CST）

- 开局与收尾 guard 均为 `pass` 且 HK coverage complete；上一轮 `defensive_turnover2_exit44` 证明防守 overlay 与 cost_guard turnover2 基本同形。本轮按 `cost_stress` 在稳定周频 turnover2 线上只放宽到 `exit46`，继续只在 HK 纯周度 Path 3 内比较，不回到 15x+ 主题周频。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit46`。可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit46`。
- `turnover2_exit46` 五窗口 CAGR 为 `18.45% / 20.28% / 22.29% / 39.84% / 6.92%`，最大回撤为 `-28.37% / -19.85% / -13.27% / -13.00% / -8.28%`，换手为 `6.93x / 6.81x / 7.25x / 8.17x / 9.18x`。结果与 `turnover2_exit44` 几乎同形，换手仍低于高弹性周频，但 2017/2020/2023 不及 stable robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 window winner/robust/tracked 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；HK comparison 图刷新。候选池未触发 HK explore cap evict。
- 下一轮 focus 为 `weekly_turnover_reduction`。第一条命令建议不要继续只放宽 exit，而是测试 turnover1/2 的硬换手约束或对 high-return weekly 施加换手上限，例如 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover1_exit46_hardcap` 或同等可实现版本：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_next_id>`。

## 本轮执行计划（2026-06-01 04:18 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `turnover1_exit46` 只确认低换手稳定线收益不足。本轮按 `weekly_defensive_overlay/cost_stress` 回到 turnover2 稳定周频线，加 defensive overlay 并保持 `exit44`，只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover2_exit44`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `defensive_turnover2_exit44` 五窗口 CAGR 为 `17.85% / 19.68% / 21.91% / 39.84% / 6.92%`，最大回撤为 `-29.19% / -20.06% / -13.25% / -13.00% / -8.28%`，换手为 `6.97x / 6.83x / 7.30x / 8.17x / 9.18x`。它保持 2026 正收益和低于高弹性周频的换手，但 2017/2020/2023 收益不及 stable robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 window winner/robust/tracked 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；HK comparison 图刷新。候选池未触发 HK explore cap evict。
- 下一轮 focus 为 `cost_stress`。第一条命令建议在 turnover2 稳定周频线上做成本压力/更宽出场对照，而不是回到 15x+ 主题周频，例如 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit46` 或硬换手 cap 版本：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_cost_stress_next_id>`。

## 本轮执行计划（2026-05-31 22:26 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `defensive_turnover1_exit42` 与 turnover1/cost_guard 同形，不改善 robust。本轮按 `weekly_turnover_reduction/cost_stress` 只把 exit 放宽到 `46`，测试低换手稳定周频是否能改善 2017/2020 收益。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover1_exit46`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `turnover1_exit46` 五窗口 CAGR 为 `18.21% / 20.05% / 21.44% / 38.29% / 2.72%`，最大回撤为 `-28.72% / -19.68% / -13.35% / -12.61% / -8.95%`，换手为 `6.61x / 6.54x / 7.08x / 8.06x / 9.33x`。结果与上一轮 turnover1/defensive 近似，换手低于主题周频但收益不足，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 window winner/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；候选池未触发 HK explore cap evict。
- 下一轮 focus 继续围绕 `weekly_turnover_reduction`，但不要再只改 exit；第一条命令建议比较 turnover1/2 的风险降仓与成本压力组合，或对高收益 theme fast weekly 做硬换手 cap：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_turnover_cost_next_id>`。

## 本轮执行计划（2026-05-31 16:20 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `stable_weekly_equal_buffered_cost_guard_turnover1_exit44` 降换手但不改善 robust。本轮按 `weekly_defensive_overlay` 在 turnover1 低换手线上加 defensive overlay 并收紧到 `exit42`，仍只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover1_exit42`。可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover1_exit42`。
- `defensive_turnover1_exit42` 五窗口 CAGR 为 `17.60% / 19.50% / 21.10% / 38.29% / 2.72%`，最大回撤为 `-29.86% / -19.42% / -13.35% / -12.61% / -8.95%`，换手为 `6.68x / 6.59x / 7.12x / 8.06x / 9.33x`。它与上一轮 cost_guard turnover1 同形，2026 小幅正但 2017/2020/2023 不及 stable robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 window winner、robust/tracked 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 轮换为 `cost_stress`。第一条命令建议停止只加 defensive overlay，改在 turnover1/2 稳定周频线上做成本压力或更宽 exit 对照：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_cost_stress_next_id>`。

## 本轮执行计划（2026-05-31 10:26 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 focus 为 `weekly_turnover_reduction`，本轮继续在 stable weekly 线上把 turnover 压到 `1`，保留 cost guard 与 `exit44`，不回到 15x+ 高换手主题周频。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover1_exit44`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `stable_weekly_equal_buffered_cost_guard_turnover1_exit44` 五窗口 CAGR 为 `18.21% / 20.05% / 21.44% / 38.29% / 2.72%`，最大回撤为 `-28.72% / -19.68% / -13.35% / -12.61% / -8.95%`，换手为 `6.61x / 6.54x / 7.08x / 8.06x / 9.33x`。它继续降低换手并保持 2026 小幅正收益，但 2017/2020/2023 均低于 stable robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 window winner、robust/tracked 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 轮换为 `weekly_defensive_overlay`。第一条命令建议在 `turnover1/exit44` 上加 defensive overlay，观察是否能保留低换手并改善 2017 回撤：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_overlay_next_id>`。

## 本轮执行计划（2026-05-31 04:21 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮建议在 `turnover2/exit44` 上加 defensive overlay。本轮新增 `hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover2_exit42`，只在 HK 纯周度 Path 3 内比较，不回到 15x+ 主题周频。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover2_exit42`。实际 HK 增量命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover2_exit42`。
- `stable_weekly_equal_buffered_defensive_turnover2_exit42` 五窗口 CAGR 为 `17.85% / 19.68% / 21.91% / 39.84% / 6.92%`，最大回撤为 `-29.19% / -20.06% / -13.25% / -13.00% / -8.28%`，换手为 `6.97x / 6.83x / 7.30x / 8.17x / 9.18x`。它保持 2026 正收益并降低换手，但 2017/2020/2023 收益和回撤仍不及 stable robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 轮换为 `weekly_turnover_reduction`。第一条命令建议继续在 stable weekly 线上测试更低 turnover 的成本守门，而不是回到高换手主题周频，例如 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover1_exit44`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_next_id>`。

## 本轮执行计划（2026-05-30 22:20 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮建议继续在稳定周频线上降低换手。本轮新增 `turnover2/exit44`，不回到 15x+ 主题周频。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit44`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `stable_weekly_equal_buffered_cost_guard_turnover2_exit44` 五窗口 CAGR 为 `18.45% / 20.28% / 22.29% / 39.84% / 6.92%`，最大回撤为 `-28.37% / -19.85% / -13.27% / -13.00% / -8.28%`，换手为 `6.93x / 6.81x / 7.25x / 8.17x / 9.18x`。换手继续下降且 2026 转正，但 2017/2020/2023 收益弱于 stable robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 轮换为 `weekly_defensive_overlay`。第一条命令建议在 `turnover2/exit44` 上加 defensive overlay，观察能否保留低换手并改善 2017 回撤，例如 `hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover2_exit42`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_overlay_next_id>`。

## 本轮执行计划（2026-05-30 16:22 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `cost_guard_turnover3_exit44` 低换手但未超过 stable robust。本轮按 `weekly_defensive_overlay` 在 `turnover3` 线上加 defensive overlay，并把 exit 收到 `42`，只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover3_exit42`。实际 HK 合并命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_equal_buffered_soft_cost_guard_exit32_v5,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v11,hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover3_exit42`。
- `stable_weekly_equal_buffered_defensive_turnover3_exit42` 五窗口 CAGR 为 `19.11% / 21.10% / 23.69% / 39.84% / 5.76%`，最大回撤为 `-29.74% / -18.79% / -12.68% / -13.02% / -8.16%`，换手为 `7.19x / 7.04x / 7.50x / 8.59x / 9.67x`。它保持 2026 正收益和低于高弹性周频的换手，但 2017 回撤加深、2023 收益不及 stable robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 轮换为 `weekly_turnover_reduction`。第一条命令建议继续在 stable weekly 线上降低换手，而不是回到 15x+ 主题周频，例如 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit44`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_next_id>`。

## 本轮执行计划（2026-05-30 10:17 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `defensive_turnover4_exit40` 把 2026 修到正收益但 2017 回撤偏深。本轮按 `weekly_turnover_reduction` 继续在稳定周频低换手线上压到 `turnover3`，保留 cost_guard 并放宽到 `exit44`，只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover3_exit44`。实际 HK 合并命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_cost_guard_exit32_v4,hkconnect_path2_inverse_elastic_monthly_cost_guard_v10,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover3_exit44`。
- `stable_weekly_equal_buffered_cost_guard_turnover3_exit44` 五窗口 CAGR 为 `19.55% / 21.61% / 24.02% / 39.84% / 5.76%`，最大回撤为 `-29.60% / -19.16% / -12.68% / -13.02% / -8.16%`，换手为 `7.15x / 7.02x / 7.46x / 8.59x / 9.67x`。它继续压低换手并保持 2026 正收益，但 2017/2020/2023 均未超过稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 轮换为 `weekly_defensive_overlay`。第一条命令建议在 turnover3 上测试 defensive overlay，而不是回到高换手主题周频，例如 `hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover3_exit42`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_overlay_next_id>`。

## 本轮执行计划（2026-05-30 04:31 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `cost_guard_turnover4_exit42` 降换手但 2026 仍偏弱。本轮按 `weekly_defensive_overlay` 在稳定周频低换手线上新增 `defensive_turnover4_exit40`，继续只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover4_exit40`。可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover4_exit40`。
- `stable_weekly_equal_buffered_defensive_turnover4_exit40` 五窗口 CAGR 为 `21.23% / 23.77% / 24.97% / 40.79% / 5.00%`，最大回撤为 `-28.59% / -19.64% / -11.76% / -12.05% / -7.52%`，换手为 `7.22x / 7.04x / 7.51x / 8.77x / 9.18x`。它把 2026 进一步修到 `5.00%`，但 2017 回撤和 2023 收益仍未超过稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 为 `cost_stress`。第一条命令建议在 turnover4 低换手稳定线上做成本压力或更宽 exit，而不是回到 15x+ 高换手主题周频，例如 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit44`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_cost_stress_next_id>`。

## 本轮执行计划（2026-05-29 22:21 CST）

- 开局 guard 为 `pass` 且 HK coverage complete；上一轮 `defensive_turnover5_exit40` 把 2026 修到小幅正收益但 2017 回撤偏深。本轮按 `weekly_turnover_reduction` 在稳定周频低换手线上继续压 turnover 到 `4`，保留 cost_guard 与 `exit42`。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42`。可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42`。
- `stable_weekly_equal_buffered_cost_guard_turnover4_exit42` 五窗口 CAGR 为 `21.27% / 23.83% / 24.81% / 40.37% / 3.80%`，最大回撤为 `-28.49% / -19.88% / -12.01% / -12.43% / -7.35%`，换手为 `7.24x / 7.08x / 7.62x / 9.07x / 9.88x`。它进一步降低换手并保持 2026 转正，但 2017/2023 仍未超过稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 继续 `weekly_turnover_reduction`。第一条命令建议在 turnover4 基础上测试 defensive overlay 或更宽 exit，而不是回到 15x+ 高换手主题周频，例如 `hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover4_exit40`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_next_id>`。

## 本轮执行计划（2026-05-29 16:33 CST）

- 开局 HK coverage 为 complete；上一轮 `stable_weekly_equal_buffered_cost_guard_turnover5_exit42` 继续降低换手但 2026 仍负。本轮按 `weekly_defensive_overlay` 在稳定周频低换手线上新增防守版 `turnover5/exit40`，继续只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover5_exit40`。可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover5_exit40`。
- `stable_weekly_equal_buffered_defensive_turnover5_exit40` 五窗口 CAGR 为 `21.34% / 24.09% / 26.07% / 39.80% / 1.09%`，最大回撤为 `-28.43% / -20.03% / -12.09% / -12.37% / -7.86%`，换手为 `7.50x / 7.21x / 7.78x / 9.34x / 9.99x`。它把 2026 修到小幅正收益，换手低于高弹性周频，但 2017 回撤较深，未替换 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`；三张 HK comparison 图已刷新。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 为 `weekly_turnover_reduction`。第一条命令建议继续在稳定周频低换手线上降低换手，而不是回到 15x+ 高换手弹性线，例如 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit42` 或 `defensive_turnover4_exit42`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_next_id>`。

## 本轮执行计划（2026-05-29 10:22 CST）

- 开局 guard 为 `pass`；上一轮 `defensive_turnover6_exit38` 仍未修复 2026，本轮按 `cost_stress` 在稳定周频低换手线上新增 `turnover5/exit42`，只在 HK 纯周度 Path 3 内比较。HK 缓存到 2026-05-27，`--end-date 2026-05-28` 准备保护失败后改用 `--end-date 2026-05-27`。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover5_exit42`。可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover5_exit42`。
- `turnover5_exit42` 五窗口 CAGR 为 `19.96% / 21.94% / 22.12% / 37.34% / -2.77%`，最大回撤为 `-29.56% / -19.73% / -11.73% / -11.15% / -9.89%`，换手为 `7.45x / 7.23x / 7.68x / 9.07x / 10.35x`。它较前一版继续降低换手且 2026 亏损收窄，但 2017/2023 不及稳定周频 robust，不能替换 tracked。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。候选池未触发 HK explore cap evict，三张 HK 图表已刷新。
- 最终 guard 为 `pass`，下一轮 focus 为 `weekly_defensive_overlay`。第一条命令建议在本轮稳定周频低换手线上加防守 overlay，而不是回到高换手弹性线，并把 2026 是否转正作为验收，例如 `hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover5_exit40`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_overlay_next_id>`。

## 本轮执行计划（2026-05-29 04:17 CST）

- 开局 guard 为 `pass`；上一轮稳定周频 `cost_guard_turnover6_exit40` 降换手但 2026 仍负，本轮按 `weekly_defensive_overlay` 在同一稳定低换手线上新增防守版 `turnover6/exit38`，只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover6_exit38`。本路径可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover6_exit38`。
- `stable_weekly_equal_buffered_defensive_turnover6_exit38` 五窗口 CAGR 为 `19.20% / 20.22% / 25.29% / 35.39% / -8.42%`，最大回撤为 `-27.24% / -23.48% / -11.57% / -11.57% / -10.78%`，换手为 `8.09x / 7.83x / 8.34x / 9.99x / 10.63x`。结果与 `turnover8_exit38` 同形，防守 overlay 仍未修复 2026，且长窗不及稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。候选池未触发 HK explore cap evict，三张 HK 图表已刷新。
- 最终 guard 为 `pass`，HK candidates `163/163 complete`，下一轮 focus 为 `cost_stress`。第一条命令建议停止只加 defensive overlay，改做稳定周频成本压力/更宽出场对照，例如 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover5_exit42`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_cost_stress_next_id>`。

## 本轮执行计划（2026-05-28 22:19 CST）

- 开局 guard 为 `pass`；上一轮 plan 要求沿 `weekly_turnover_reduction` 继续压稳定周频低换手，本轮新增 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit40`，只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit40`。本路径可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit40`。
- `stable_weekly_equal_buffered_cost_guard_turnover6_exit40` 五窗口 CAGR 为 `19.92% / 21.21% / 23.73% / 37.02% / -4.13%`，最大回撤为 `-27.46% / -22.55% / -11.70% / -10.84% / -9.69%`，换手为 `7.81x / 7.52x / 8.05x / 9.77x / 10.56x`。该组继续降低稳定周频换手，但 2026 仍为负，且 2023 未超过当前 robust，不替换 HK Path 3 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。候选池未触发 HK explore cap evict，三张 HK 图表已刷新。
- 最终 guard 为 `pass`，HK candidates `160/160 complete`，下一轮 focus 为 `weekly_defensive_overlay`。第一条命令建议在本轮 turnover6 稳定周频线上加防守 overlay，而不是回到 15x+ 高弹性线，例如 `hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover6_exit38`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_overlay_next_id>`。

## 本轮执行计划（2026-05-28 16:18 CST）

- 开局 guard 为 `pass`；上一轮稳定周频低换手 `cost_guard_turnover8_exit40` 长窗较稳但 2026 仍负，本轮按 `weekly_defensive_overlay` 新增 `hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover8_exit38`，只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover8_exit38`。本路径可复现实验命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover8_exit38`。
- `stable_weekly_equal_buffered_defensive_turnover8_exit38` 五窗口 CAGR 为 `19.20% / 20.22% / 25.29% / 35.39% / -8.42%`，最大回撤为 `-27.24% / -23.48% / -11.57% / -11.57% / -10.78%`，换手为 `8.09x / 7.83x / 8.34x / 9.99x / 10.63x`。防守 overlay 仍没修复 2026，且 2017/2020 低于稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。候选池未触发 HK explore cap evict，三张 HK 图表已刷新。
- 最终 guard 为 `pass`，HK candidates `157/157 complete`，下一轮 focus 为 `weekly_turnover_reduction`。第一条命令建议停止在稳定低换手线上只加防守，改测更低 turnover 的稳定周频成本线，例如 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit40`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_next_id>`。

## 本轮执行计划（2026-05-28 10:34 CST）

- 开局 guard 为 `pass`；上一轮 `theme_fast_weekly_cost_guard_turnover1_exit68` 降换手但仍弱于 stable robust，本轮按 `weekly_turnover_reduction` 转向稳定周频低换手分支，验证 `turnover8/exit40` 能否修复 2026。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover8_exit40`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `stable_weekly_equal_buffered_cost_guard_turnover8_exit40` 五窗口 CAGR 为 `19.90% / 20.90% / 25.47% / 33.94% / -9.52%`，最大回撤为 `-25.48% / -22.71% / -11.70% / -11.70% / -11.16%`，换手为 `8.20x / 7.92x / 8.42x / 10.14x / 10.64x`。该组长窗较稳且换手显著低于高弹性周频，但 2026 仍为负，不替换 HK Path 3 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。候选池未触发 HK explore cap evict，三张 HK 图表已刷新。
- 最终 guard 为 `pass`，下一轮 focus 为 `weekly_defensive_overlay`。第一条命令建议在稳定低换手分支上加防守 overlay，而不是回到 15x+ 高弹性线，例如 `hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover8_exit38`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_overlay_next_id>`。

## 本轮执行计划（2026-05-28 04:19 CST）

- 开局 guard 为 `pass`；上一轮 `theme_fast_weekly_cost_guard_turnover1_exit66` 降低换手但仍不改善 robust，本轮按 `cost_stress` 在同一低 turnover 高弹性周频线上放宽到 `exit68`。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover1_exit68`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_fast_weekly_cost_guard_turnover1_exit68` 五窗口 CAGR 为 `15.35% / 16.32% / 15.97% / 50.04% / 22.03%`，最大回撤为 `-35.40% / -26.31% / -24.75% / -14.59% / -8.26%`，换手为 `14.91x / 14.67x / 16.16x / 19.50x / 18.32x`。它较 `exit66` 小幅改善收益与换手，但 2017/2020/2023 收益、回撤和 15x+ 换手仍弱于稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 转为 `weekly_turnover_reduction`。第一条命令建议不要继续只放宽 exit，转向稳定周频低换手分支修复 2026，例如 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover8_exit40`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_next_id>`。

## 本轮执行计划（2026-05-27 17:17 CST）

- 开局 guard 为 `pass`；上一轮 `theme_fast_weekly_cost_guard_turnover2_exit64` 继续降低换手但不改善 robust，本轮按 `weekly_turnover_reduction` 进一步压到 `turnover1/exit66`，仍只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover1_exit66`。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_fast_weekly_cost_guard_turnover1_exit66` 五窗口 CAGR 为 `13.55% / 15.92% / 15.80% / 49.93% / 20.85%`，最大回撤为 `-36.16% / -26.94% / -25.11% / -14.63% / -8.44%`，换手为 `15.61x / 15.31x / 16.70x / 20.25x / 18.86x`。它相对 `turnover2_exit64` 同时降低换手并略改善收益，但长窗回撤和 15x+ 换手仍弱于稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 已轮换为 `cost_stress`。第一条命令建议不要继续只加 defensive overlay，先在本轮低 turnover 高弹性周频上做更宽退出的成本压力对照，例如 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover1_exit68`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_cost_stress_next_id>`。

## 本轮执行计划（2026-05-27 11:22 CST）

- 开局 guard 为 `pass`；上一轮建议沿 `cost_stress` 测 `turnover2_exit64`，本轮新增 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover2_exit64`，继续只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover2_exit64`。实际 HK 合并命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_lowvol_soft_cost_guard_exit30,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v6,hkconnect_path3_theme_fast_weekly_cost_guard_turnover2_exit64`。
- `theme_fast_weekly_cost_guard_turnover2_exit64` 五窗口 CAGR 为 `13.01% / 15.68% / 13.98% / 45.57% / 18.08%`，最大回撤 `-35.66% / -27.13% / -26.56% / -16.53% / -9.00%`，换手 `16.71x / 16.43x / 17.63x / 21.59x / 20.25x`。它继续降低高弹性周频换手并保持 2026 正收益，但 2017/2020/2023 收益与回撤仍弱于稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，四窗口 meanCAGR `24.18%`、minCAGR `21.88%`、worstMaxDD `-24.83%`、meanTurn `9.58x`；图表已刷新，候选池未触发 HK explore cap evict。
- 最终 guard 为 `pass`，下一轮 focus 转为 `weekly_turnover_reduction`。第一条命令建议继续压高弹性周频换手上限并记录收益牺牲，例如 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover1_exit66`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_next_id>`。

## 本轮执行计划（2026-05-27 05:20 CST）

- 开局 guard 为 `pass`；上一轮 `theme_fast_weekly_defensive_turnover3_exit60` 仍有约 `18x-24x` 换手，本轮按 `weekly_turnover_reduction` 新增 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover2_exit62`，继续只在 HK 纯周度 Path 3 内比较。实际 HK 合并命令见 HK Path 1 本轮记录。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover2_exit62`。五窗口 CAGR 为 `12.57% / 14.87% / 12.22% / 40.68% / 15.70%`，最大回撤 `-35.43% / -27.07% / -25.64% / -15.37% / -8.75%`，换手 `17.63x / 17.31x / 18.48x / 22.72x / 21.66x`。它进一步降低高弹性周频换手并保持 2026 正收益，但 2017/2020/2023 收益和回撤仍弱于稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，四窗口 meanCAGR `24.18%`、minCAGR `21.88%`、worstMaxDD `-24.83%`、meanTurn `9.58x`；图表已刷新，候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `cost_stress`。下一轮第一条命令建议继续在高弹性周频低 turnover 线上做成本压力，而不是再单纯加防守 overlay，例如 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover2_exit64`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_cost_stress_next_id>`。

## 本轮执行计划（2026-05-26 23:15 CST）

- 开局 guard 为 `pass`；上一轮建议在低 turnover 高弹性周频上加 defensive overlay，本轮新增 `hkconnect_path3_theme_fast_weekly_defensive_turnover3_exit60`，继续只在 HK 纯周度 Path 3 内比较。实际 HK 合并命令见 HK Path 1 本轮记录，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_defensive_turnover3_exit60`。五窗口 CAGR 为 `13.32% / 16.20% / 13.42% / 34.89% / 14.45%`，最大回撤 `-35.56% / -27.72% / -22.98% / -17.28% / -8.64%`，换手 `18.66x / 18.23x / 19.42x / 23.95x / 22.35x`。它保持 2026 正收益，并把高弹性周频换手压到约 `18x-24x`，但长窗收益/回撤仍弱于稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 与 robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`；图表已刷新，候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `weekly_turnover_reduction`。下一轮第一条命令建议继续压高弹性周频 turnover，而不是再只加 defensive overlay，例如 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover2_exit62`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_next_id>`。

## 本轮执行计划（2026-05-26 05:09 CST）

- 开局 guard 为 `pass`；上一轮稳定周频防守线仍未修复 2026，本轮按 `cost_stress` 回到高弹性周频成本守门，并把 `turnover` 压到 `3`、退出放宽到 `60`，继续只在 HK 纯周度 Path 3 内比较。命令类型为 HK 五窗口 `--only-strategy-ids` 增量确认，实际合并命令见 HK Path 1 本轮记录。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover3_exit60`。五窗口 CAGR 为 `13.56% / 16.73% / 13.25% / 34.89% / 14.45%`，最大回撤 `-35.88% / -27.72% / -22.98% / -17.28% / -8.64%`，换手 `18.72x / 18.28x / 19.48x / 23.95x / 22.35x`。
- 该候选把 2026 保持为正并把高弹性周频换手压低到约 `18x-24x`，但 2017/2020/2023 收益和回撤仍弱于稳定周频 robust，不能替换 tracked payload。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 与 robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`；图表已刷新，候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `weekly_defensive_overlay`。下一轮第一条命令建议在本轮低 turnover 高弹性周频上加防守 overlay，而不是再单纯压 turnover，例如 `hkconnect_path3_theme_fast_weekly_defensive_turnover3_exit60`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_overlay_next_id>`。

## 本轮执行计划（2026-05-25 17:20 CST）

- 开局 guard 为 `pass`；上一轮稳定周频成本线 `cost_guard_turnover10_exit38` 长窗较稳但 2026 仍负，本轮按 `weekly_defensive_overlay` 新增 `hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover10_exit36`，继续只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover10_exit36`。实际命令见 HK Path 1 本轮合并批次，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `stable_weekly_equal_buffered_defensive_turnover10_exit36` 五窗口 CAGR 为 `19.17% / 20.23% / 25.29% / 35.39% / -8.42%`，最大回撤 `-27.27% / -23.48% / -11.57% / -11.57% / -10.78%`，换手 `8.10x / 7.85x / 8.34x / 9.99x / 10.63x`。防守 overlay 没能修复 2026，且 2017/2020 稳定性弱于当前 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 与 robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`；图表已刷新，候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `cost_stress`。下一轮第一条命令建议停止只在低换手稳定线修 2026，回到高弹性周频的低成本边界，例如 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover3_exit60`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_cost_stress_next_id>`，并重点记录 2026 正收益是否足以抵消高换手与长窗回撤代价。

## 本轮执行计划（2026-05-25 11:21 CST）

- 开局 guard 为 `pass`；上一轮高弹性周频 `turnover4 / exit58` 仍有接近 `20x` 的换手且收益弱，本轮按 `cost_stress` 回到稳定周频低换手成本线，新增 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover10_exit38`。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover10_exit38`。实际命令见 HK Path 1 本轮合并批次，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `stable_weekly_equal_buffered_cost_guard_turnover10_exit38` 五窗口 CAGR 为 `19.71% / 20.79% / 25.73% / 35.39% / -8.42%`，最大回撤 `-26.32% / -23.39% / -11.57% / -11.57% / -10.78%`，换手 `8.06x / 7.83x / 8.34x / 9.99x / 10.63x`。它长窗较稳、换手显著低于高弹性周频，但 2026 仍负，不能替换现有 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 与 robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`；图表已刷新，候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `weekly_defensive_overlay`。下一轮第一条命令建议继续围绕稳定周频修复 2026，而不是回到 20x 高换手线，例如 `hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover10_exit36` 或同等低换手防守版本，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_overlay_next_id>`。

## 本轮执行计划（2026-05-25 05:15 CST）

- 开局 guard 为 `pass`，上一轮 `turnover5 / exit56` 换手仍在 `20x+` 且收益/回撤弱于稳定周频 robust；本轮按 `weekly_turnover_reduction` 继续压到 `turnover4 / exit58`，只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover4_exit58`。实际命令见 HK Path 1 本轮合并批次，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_fast_weekly_cost_guard_turnover4_exit58` 五窗口 CAGR 为 `13.91% / 17.05% / 12.49% / 33.69% / 13.50%`，最大回撤 `-36.73% / -26.89% / -23.80% / -16.92% / -9.09%`，换手 `19.84x / 19.44x / 20.61x / 25.18x / 23.78x`。它略降换手但仍接近 `20x`，同时 2023/2025 收益更弱，不改善 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 与 robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`；候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `cost_stress`。下一轮第一条命令建议停止只压 `turnover`，改回稳定周频或加现金防守的成本压力对照，例如 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover10_exit38`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_cost_stress_next_id>`。

## 本轮执行计划（2026-05-25 00:29 CST）

- 开局 guard 为 `pass`，上一轮 focus 为 `cost_stress`；本轮在高弹性周频成本守门线上继续压到 `turnover5 / exit56`，只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover5_exit56`。实际命令见 HK Path 1 本轮合并批次，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_fast_weekly_cost_guard_turnover5_exit56` 五窗口 CAGR 为 `13.30% / 16.43% / 14.08% / 38.62% / 17.02%`，最大回撤 `-37.01% / -26.99% / -23.58% / -17.21% / -8.40%`，换手 `20.24x / 19.78x / 20.97x / 25.60x / 24.35x`。换手较旧高弹性线下降但仍在 `20x+`，长窗收益/回撤不如稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 与 robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`；候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 为 `weekly_turnover_reduction`。下一轮第一条命令建议不要继续只放宽 exit，改测更低 turnover 或回到稳定线修复 2026，例如 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover4_exit58`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_next_id>`。

## 本轮执行计划（2026-05-24 17:14 CST）

- 开局 guard 为 `pass`，上一轮 focus 为 `weekly_defensive_overlay`；本轮在 `turnover6/exit54` 低换手高弹性周频上加入 defensive overlay，继续只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_defensive_turnover6_exit54`。实际命令见 HK Path 1 本轮合并批次，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_fast_weekly_defensive_turnover6_exit54` 五窗口 CAGR 为 `12.79% / 15.96% / 15.07% / 43.43% / 14.81%`，最大回撤 `-37.35% / -26.86% / -24.48% / -17.18% / -9.54%`，换手 `20.88x / 20.37x / 21.37x / 26.22x / 24.99x`。它较早期高弹性周频降了换手，但长窗收益/回撤仍弱于稳定周频 robust，且 20x+ 换手成本压力仍高。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 与 robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`；候选池未触发 HK explore cap evict。
- 下一轮 focus 转为 `cost_stress`。下一轮第一条命令建议继续压高弹性周频的成本边界，例如 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover5_exit56`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_cost_stress_next_id>`。

## 本轮执行计划（2026-05-24 11:14 CST）

- 开局 guard 为 `pass`，上一轮要求继续压高弹性周频换手到 `turnover6/exit54`；本轮新增低换手成本守门版本，继续只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover6_exit54`。实际命令见 HK Path 1 本轮合并批次，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_fast_weekly_cost_guard_turnover6_exit54` 五窗口 CAGR 为 `12.81% / 16.16% / 14.93% / 43.43% / 14.81%`，最大回撤 `-37.79% / -26.86% / -24.48% / -17.18% / -9.54%`，换手 `20.84x / 20.31x / 21.34x / 26.22x / 24.99x`。它把高弹性周频换手继续降到约 `20x-26x`，但收益/回撤更弱，仍不如稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 与 robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`；候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `weekly_defensive_overlay`。下一轮第一条命令建议在本轮 `turnover6/exit54` 上只加 defensive overlay 复核，而不是继续压换手，例如 `hkconnect_path3_theme_fast_weekly_defensive_turnover6_exit54`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_overlay_next_id>`。

## 本轮执行计划（2026-05-24 05:13 CST）

- 开局 guard 为 `pass`，上一轮 `theme_fast_weekly_cost_guard_turnover8_exit52` 仍有 22x-28x 年化换手；本轮按 `weekly_turnover_reduction` 在同一低换手形态上加 defensive overlay，继续只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_defensive_turnover8_exit52`。实际 HK 合并命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_exit34_cashguard_light,hkconnect_path2_theme_monthly_high_return_cost_control_v2,hkconnect_path3_theme_fast_weekly_defensive_turnover8_exit52`。
- `theme_fast_weekly_defensive_turnover8_exit52` 五窗口 CAGR 为 `14.86% / 19.50% / 20.21% / 45.63% / 14.87%`，最大回撤 `-37.49% / -28.47% / -22.59% / -17.93% / -8.34%`，换手 `22.42x / 21.88x / 22.86x / 28.14x / 26.86x`。它维持 2026 正收益并略低于旧 24x-29x 换手，但收益/回撤仍弱于稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 与 robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`；候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 为 `weekly_turnover_reduction`。下一轮第一条命令建议继续压高弹性周频换手到 `turnover6/exit54` 或回到稳定线的 2026 修复，而不是再只加 defensive overlay，例如 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover6_exit54`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_id>`。

## 本轮执行计划（2026-05-23 23:19 CST）

- 开局 guard 为 `pass`，上一轮 `theme_fast_weekly_defensive_turnover10_exit50` 仍有约 24x-29x 年化换手；本轮按 `weekly_turnover_reduction` 继续压到 `turnover8 / exit52`，只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover8_exit52`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_fast_weekly_cost_guard_turnover8_exit52` 五窗口 CAGR 为 `14.91% / 19.70% / 20.17% / 45.63% / 14.87%`，最大回撤 `-37.76% / -28.47% / -22.59% / -17.93% / -8.34%`，换手 `22.37x / 21.80x / 22.81x / 28.14x / 26.86x`。它相对 turnover10 略降换手且 2026 仍正，但收益/回撤仍弱于稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 与 robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`。候选池未触发 HK explore cap evict。
- 最终 guard 下一轮 focus 转为 `weekly_defensive_overlay`。下一轮第一条命令建议在本轮更低换手形态上加 defensive overlay，而不是继续只压 turnover，例如 `hkconnect_path3_theme_fast_weekly_defensive_turnover8_exit52`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_next_id>`。

## 本轮执行计划（2026-05-23 17:14 CST）

- 开局 guard 为 `pass`，上一轮 `theme_fast_weekly_cost_guard_turnover10_exit50` 保持 2026 正收益但 23x+ 换手和长窗回撤仍高；本轮按 `weekly_defensive_overlay` 在同一高弹性周频低换手形态上加入 defensive overlay，继续只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_defensive_turnover10_exit50`。实际 HK 合并命令为：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_exit34,hkconnect_path2_theme_monthly_high_return_lowturn_reconfirm,hkconnect_path3_theme_fast_weekly_defensive_turnover10_exit50`。
- `theme_fast_weekly_defensive_turnover10_exit50` 五窗口 CAGR 为 `15.95% / 21.41% / 22.47% / 51.93% / 13.49%`，最大回撤 `-41.93% / -28.93% / -22.94% / -14.71% / -8.06%`，换手 `23.94x / 23.04x / 23.89x / 28.92x / 27.89x`。它保持 2026 为正，但换手仍约 `24x-29x`，2017/2020 回撤仍明显弱于稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked payload 与图表同步；2017 window winner 与 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`，本轮候选未改变 winner/robust。
- 候选池未触发 HK explore cap evict。最终 guard 下一轮 focus 为 `weekly_turnover_reduction`；下一轮第一条命令建议继续压高弹性周频换手，而不是只加 defensive overlay，例如 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover8_exit52` 或同等更低换手版本，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_id>`。

## 本轮执行计划（2026-05-23 11:18 CST）

- 开局 guard 为 `pass`，上一轮低换手稳定线 `defensive_turnover9_exit42` 仍不能修复 2026；本轮按 `cost_stress` 回到高弹性周频，并把成本守门进一步压到 `turnover10 / exit50`，继续只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover10_exit50`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_fast_weekly_cost_guard_turnover10_exit50` 五窗口 CAGR 为 `16.03% / 21.61% / 22.30% / 51.93% / 13.49%`，最大回撤 `-41.96% / -28.93% / -22.94% / -14.71% / -8.06%`，换手 `23.87x / 22.94x / 23.85x / 28.92x / 27.89x`。它保持 2026 为正且相对 25x+ 周频略降换手，但 2017/2020 回撤与 23x+ 换手仍弱于稳定周频 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked payload 与图表同步；2017 window winner 与 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`，本轮候选未改变 winner/robust。
- 候选池未触发 HK explore cap evict。收尾 guard 下一轮 focus 为 `weekly_defensive_overlay`；下一轮第一条命令建议在本轮 `turnover10_exit50` 上加防守 overlay 或 cashguard，而不是继续单纯压 turnover，例如 `hkconnect_path3_theme_fast_weekly_defensive_turnover10_exit50`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_next_id>`。

## 本轮执行计划（2026-05-23 05:15 CST）

- 开局 guard 为 `pass`，上一轮建议从 25x 高换手周频转向低换手稳定线的 2026 修复；本轮新增防守型低换手稳定周频版本，继续只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover9_exit42`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `stable_weekly_equal_buffered_defensive_turnover9_exit42` 五窗口 CAGR 为 `19.86% / 21.10% / 25.69% / 35.63% / -9.85%`，最大回撤 `-26.24% / -22.76% / -11.41% / -11.41% / -11.25%`，换手 `8.14x / 7.87x / 8.36x / 9.99x / 10.64x`。它保持约 8-10x 换手和浅长窗回撤，但 2026 仍为负，未能修复低换手稳定线短窗失效。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked payload 与图表同步；2017 window winner 与 robust candidate 当前为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`。本轮候选未改变 winner/robust。
- 候选池未触发 HK explore cap evict。收尾 focus 转向 `cost_stress`；下一轮第一条命令建议不要继续只在低换手负 2026 线上加防守，回到高弹性周频做成本压力，例如 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover10_exit50` 或同等更低换手版本，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_cost_stress_next_id>`。

## 本轮执行计划（2026-05-22 23:15 CST）

- 开局 guard 为 `pass`，上一轮 `cost_guard_turnover12_exit48` 仍有 24x+ 年化换手和深长窗回撤；本轮按 `weekly_defensive_overlay` 在同一低换手高弹性形态上加入 defensive overlay，继续只在 HK 纯周度 Path 3 内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_fast_weekly_defensive_turnover12_exit48` 五窗口 CAGR 为 `15.51% / 21.71% / 23.93% / 54.69% / 8.29%`，最大回撤 `-41.36% / -34.06% / -22.31% / -15.41% / -9.13%`，换手 `24.95x / 23.86x / 24.55x / 29.85x / 29.19x`。它保持 2026 为正，但长窗回撤和高换手仍明显弱于低换手稳定线。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked payload 与图表同步：2017 window winner 与 robust candidate 当前为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`，robust `meanCAGR=24.18% / minCAGR=21.88% / worstMaxDD=-24.83% / meanTurn=9.58x`；2020/2023 仍为 `theme_fast_weekly_buffered`，2025 仍为 `theme_fast_weekly_turnover_guard`。
- 候选池未触发 HK explore cap evict。收尾 guard 给出下一轮 focus `weekly_defensive_overlay`；下一轮不要继续在 25x 换手附近只加防守，第一条命令建议测试一个低换手稳定线的 2026 修复对照，例如 `hkconnect_path3_stable_weekly_equal_buffered_defensive_turnover9_exit42`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_next_id>`。

## 本轮执行计划（2026-05-22 18:19 CST）

- 开局 guard 为 `pass`，上一轮高弹性周频 `turnover16_exit45` 仍在 25x+ 年化换手附近；本轮按 `weekly_turnover_reduction` 把成本守门压到 `turnover12_exit48`，继续只在 HK 纯周度 Path 3 比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_fast_weekly_cost_guard_turnover12_exit48` 五窗口 CAGR 为 `15.43% / 21.64% / 23.64% / 54.69% / 8.29%`，最大回撤 `-41.48% / -34.06% / -22.31% / -15.41% / -9.13%`，换手 `24.78x / 23.65x / 24.42x / 29.85x / 29.19x`。较高弹性版本略降换手并保持 2026 为正，但长窗回撤和 24x+ 换手仍不达 robust 标准。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 仍为 `stable_weekly_equal_buffered_cost_guard`，2020/2023 为 `theme_fast_weekly_buffered`，2025 为 `theme_fast_weekly_turnover_guard`；robust 仍为 `stable_weekly_equal_buffered_cost_guard`，`meanCAGR=26.69% / minCAGR=21.96% / worstMaxDD=-26.67% / meanTurn=10.50x`。
- 候选池未触发 HK explore cap evict。收尾 guard 给出下一轮 focus `weekly_defensive_overlay`；第一条命令建议不要继续只压 turnover，而是在本轮低换手高弹性版本上加防守 overlay，测试 `hkconnect_path3_theme_fast_weekly_defensive_turnover12_exit48` 或 cashguard 同型，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_turn12_id>`。

## 本轮执行计划（2026-05-22 11:17 CST）

- 开局 guard 为 `pass`，上一轮低换手稳定线仍未修复 2026；本轮按 `cost_stress` 回到高弹性周频，但把成本守门从 `turnover14_exit45` 调到 `turnover16_exit45`，继续只在 HK 纯周度路径内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover16_exit45`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `theme_fast_weekly_cost_guard_turnover16_exit45` 五窗口 CAGR 为 `14.96% / 21.81% / 24.57% / 58.31% / 13.00%`，最大回撤 `-42.53% / -36.29% / -22.10% / -15.01% / -8.39%`，换手 `25.79x / 24.68x / 25.48x / 31.25x / 31.17x`。2026 继续为正且 2025 弹性尚可，但长窗回撤和 25x+ 换手仍不达 robust 标准。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 仍为 `stable_weekly_equal_buffered_cost_guard`，2020/2023 为 `theme_fast_weekly_buffered`，2025 为 `theme_fast_weekly_turnover_guard`；robust 仍为 `stable_weekly_equal_buffered_cost_guard`，`meanCAGR=26.69% / minCAGR=21.96% / worstMaxDD=-26.67% / meanTurn=10.50x`。
- 候选池未触发 HK explore cap evict。收尾 guard 的下一轮 focus 为 `weekly_turnover_reduction`；第一条命令建议不要继续在 25x 换手附近微调，先测试 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover12_exit48` 或同等更低换手版本，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_turnover_reduction_id>`。

## 本轮执行计划（2026-05-22 05:14 CST）

- 开局 guard 为 `pass`，上一轮 `theme_fast_weekly_cost_guard_turnover14_exit45` 修复 2026 但换手仍在 `25x-31x`；本轮按下一步回到稳定低换手周频线，测试 `turnover9_exit40` 是否能在约 `10x` 换手下改善 2026。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover9_exit40`。实际命令见 HK Path 1 本轮合并命令，命令类型为五窗口 `--only-strategy-ids` 增量确认。
- `turnover9_exit40` 五窗口 CAGR 为 `20.30% / 21.60% / 26.20% / 35.60% / -9.80%`，最大回撤 `-25.30% / -22.60% / -11.40% / -11.40% / -11.30%`，换手 `8.12x / 7.86x / 8.36x / 9.99x / 10.64x`；换手达标且长窗回撤可控，但 2026 仍为负，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 仍为 `stable_weekly_equal_buffered_cost_guard`，2020/2023 `theme_fast_weekly_buffered`，2025 `theme_fast_weekly_turnover_guard`；候选池未触发 HK explore cap evict。
- 下一轮 focus -> candidates 池切到 `weekly_defensive_overlay`，低换手稳定线连续无法修复 2026。第一条命令建议回到高弹性周频但加防守 overlay，测试 `hkconnect_path3_theme_fast_weekly_defensive_turnover16_exit45` 或 `hkconnect_path3_theme_fast_weekly_cashguard_turnover16_exit45`，五窗口 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_weekly_defensive_id>`。

## 本轮执行计划（2026-05-21 23:16 CST）

- 开局 guard 为 `pass`，上一轮 `theme_fast_weekly_cost_guard_turnover18_exit42` 把 2026 转正但 25x-32x 换手与长窗回撤仍偏高；本轮按 `cost_stress`/低换手检查，把高弹性周频的 cap 和买卖阈值继续放松到 `turnover14_exit45`。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover14_exit45`。实际命令见 HK Path 1 本轮合并命令。
- `theme_fast_weekly_cost_guard_turnover14_exit45` 五窗口 CAGR 为 `15.03% / 21.87% / 24.70% / 57.43% / 13.24%`，最大回撤 `-42.29% / -36.31% / -22.07% / -14.97% / -8.36%`，换手 `25.85x / 24.68x / 25.44x / 31.22x / 31.17x`；相对上一轮 2020/2023/2025 略好，但换手仍未降下来，robust 仍不如稳定周频成本线。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 仍为 `stable_weekly_equal_buffered_cost_guard`，2020/2023 `theme_fast_weekly_buffered`，2025 `theme_fast_weekly_turnover_guard`。候选池未触发 cap evict。
- 下一轮 focus -> candidates 池：高弹性周频已证明能修复 2026 但换手难降，第一条命令建议回到稳定周频线测试 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover9_exit40`，检查更窄退出能否修复 2026，同时保持 `10x` 左右换手；五窗口 `--only-strategy-ids <hk_path3_stable_turnover9_exit40_id>`。

## 本轮执行计划（2026-05-21 18:23 CST）

- 开局 guard 为 `pass / blocking=0 / warning=0`，rotation 指向 `weekly_defensive_overlay`；上一轮低换手稳定线继续 2026 负收益，本轮回到高弹性周频并加成本守门，继续只作为 HK 纯周度 Path 3 比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cost_guard_turnover18_exit42`。实际命令见 HK Path 1 本轮合并命令。
- `theme_fast_weekly_cost_guard_turnover18_exit42` 五窗口 CAGR 为 `14.47% / 20.80% / 23.52% / 52.38% / 12.46%`，最大回撤 `-42.74% / -37.41% / -22.07% / -16.24% / -8.36%`，换手 `25.95x / 24.91x / 25.79x / 31.73x / 31.14x`；2026 转正但长窗回撤和 25x-32x 换手仍过高，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 仍为 `stable_weekly_equal_buffered_cost_guard`，2020/2023 `theme_fast_weekly_buffered`，2025 `theme_fast_weekly_turnover_guard`；robust 仍为 `stable_weekly_equal_buffered_cost_guard`。
- 候选池未触发 cap evict；本轮确认高弹性周频可以修复 2026 方向，但代价仍是长窗回撤和交易成本。
- 收尾 guard 后 HK Path 3 rotation 仍指向 `cost_stress`。下一轮第一条命令建议实现 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover14_exit45`，用更低换手和更宽出场检查是否能保留 2026 正收益，同时降低 2017/2020 回撤；五窗口 `--only-strategy-ids <hk_path3_turnover14_exit45_id>`。

## 本轮执行计划（2026-05-21 11:17 CST）

- 开局 guard 为 `pass / blocking=0 / warning=0`；上一轮 `turnover7_exit45` 降换手但 2026 仍负，本轮继续沿稳定周频成本守门线，测试更窄退出缓冲 `turnover8_exit42`。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover8_exit42`。命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover8_exit42`。
- 该候选五窗口 CAGR 为 `19.90% / 20.90% / 25.47% / 33.94% / -9.52%`，最大回撤 `-25.48% / -22.71% / -11.70% / -11.70% / -11.16%`，换手 `8.20x / 7.92x / 8.42x / 10.14x / 10.64x`；比 `turnover7_exit45` 的 2026 略好，但仍为负且收益不够，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 仍为 `stable_weekly_equal_buffered_cost_guard`，2020/2023 `theme_fast_weekly_buffered`，2025 `theme_fast_weekly_turnover_guard`；HK Path 3 不并入 Path 1/2 月频结论。
- 下一轮 focus -> candidates 池：低换手稳定线已经连续 2026 负收益，第一条命令建议回到高弹性周频但限制成本，测试 `hkconnect_path3_theme_fast_weekly_cost_guard_turnover18_exit42`，五窗口 `--only-strategy-ids <hk_path3_next_weekly_cost_id>`。

## 本轮执行计划（2026-05-21 05:14 CST）

- 开局 guard 为 `pass / blocking=0 / warning=0`；上一轮 `theme_fast_weekly_cashguard_turnover20` 虽把 2026 转正但长窗回撤和约 25-32x 换手仍高，本轮按 `weekly_turnover_reduction` 回到稳定周频低换手线，补 `turnover7_exit45`。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover7_exit45`。实际命令与 HK Path 1/2 合并执行：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_equal_buffered_soft_cashguard_exit45,hkconnect_path2_equal_elastic_monthly_cashguard_v3,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover7_exit45`。
- `turnover7_exit45` 五窗口 CAGR 为 `20.16% / 21.81% / 25.44% / 35.48% / -11.60%`，最大回撤 `-25.98% / -22.88% / -11.74% / -11.74% / -11.88%`，换手 `8.30x / 7.99x / 8.46x / 10.05x / 10.67x`；换手低于当前 robust，但 2026 仍为负、长窗收益不足，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 仍为 `stable_weekly_equal_buffered_cost_guard`，2020/2023 `theme_fast_weekly_buffered`，2025 `theme_fast_weekly_turnover_guard`；robust 仍为 `stable_weekly_equal_buffered_cost_guard`。
- 收尾 guard 为 `pass`，HK all candidates `79/79 complete`；本轮未触发 HK explore cap evict。最终 rotation 为 `stagnation_runs=20 / weekly_turnover_reduction / rotate`。下一轮第一条命令建议实现 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover8_exit42`，继续比较更窄退出缓冲能否在低换手下修复 2026 负收益。

## 本轮执行计划（2026-05-20 23:27 CST）

- 开局 guard 为 `pass / blocking=0 / warning=0`；上一轮稳定低换手现金防守未晋级，计划提示回到高弹性周频并记录成本代价。本轮补 `theme_fast_weekly_cashguard_turnover20`，继续只作为 HK 纯周度 Path 3 比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_cashguard_turnover20`。实际命令见 HK Path 1 本轮合并命令。
- `theme_fast_weekly_cashguard_turnover20` 五窗口 CAGR 为 `13.99% / 20.00% / 21.95% / 55.64% / 8.97%`，最大回撤 `-42.92% / -36.28% / -21.72% / -15.19% / -9.12%`，换手 `25.19x / 24.01x / 25.36x / 31.88x / 31.08x`；2026 转正但 2017/2020 回撤仍深、换手仍约 24-32x，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 仍为 `stable_weekly_equal_buffered_cost_guard`，2020/2023 `theme_fast_weekly_buffered`，2025 `theme_fast_weekly_turnover_guard`；robust 仍为 `stable_weekly_equal_buffered_cost_guard`，`meanCAGR=26.69% / minCAGR=21.96% / worstMaxDD=-26.67% / meanTurn=10.50`。
- 收尾 guard 为 `pass`，HK all candidates `76/76 complete`；最终 rotation 为 `stagnation_runs=17 / cost_stress / rotate`。下一轮 focus -> candidates 池不要继续追 30x 弹性，第一条命令建议实现 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover7_exit45`，五窗口 `--only-strategy-ids <hk_path3_cost_stress_id>` 增量确认。

## 本轮执行计划（2026-05-20 18:06 CST）

- 开局 guard 为 `pass / blocking=0 / warning=0`；上一轮 `turnover8` 继续负 2026，最终 focus 仍在 `weekly_defensive_overlay`。本轮补 `cashguard_turnover9`，继续只作为 HK 纯周度 Path 3 比较，不并入 Path 1/2 月频结论。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9`。实际命令与 HK Path 1/2 合并执行：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_cashguard,hkconnect_path2_theme_monthly_cost_control_v2,hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9`。
- `cashguard_turnover9` 五窗口 CAGR 为 `18.81% / 18.85% / 22.93% / 33.40% / -15.74%`，最大回撤 `-27.79% / -22.13% / -12.27% / -12.27% / -12.21%`，换手 `8.74x / 8.49x / 9.03x / 11.17x / 11.24x`；换手低于高弹性周频，但收益和 2026 防守都不如 robust 所需，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 仍为 `stable_weekly_equal_buffered_cost_guard`，2020/2023 `theme_fast_weekly_buffered`，2025 `theme_fast_weekly_turnover_guard`；robust 仍为 `stable_weekly_equal_buffered_cost_guard`，`meanCAGR=26.69% / minCAGR=21.96% / worstMaxDD=-26.67% / meanTurn=10.50`。
- Guard 显示 HK all candidates `73/73 complete`，本轮未触发 evict；最终 rotation 为 `stagnation_runs=14 / weekly_defensive_overlay / rotate`。下一轮 focus -> candidates 池不要继续在稳定低换手线上加现金防守，第一条命令建议回到高弹性周频的 `hkconnect_path3_theme_fast_weekly_cashguard_turnover20`，并同时记录 30x 换手和长窗回撤代价。

## 本轮执行计划（2026-05-20 13:58 CST）

- 上一轮 focus 为 `weekly_turnover_reduction`，本轮在 `stable_weekly_equal_buffered_cost_guard` 上继续压换手，仍只作为 HK 纯周度 Path 3 观察，不并入 Path 1/2 月频结论。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover8`。实际命令与 HK Path 1/2 合并执行：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_lowvol_cost_guard,hkconnect_path2_equal_elastic_monthly_cost_guard_v2,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover8`。
- `turnover8` 五窗口 CAGR 为 `21.17% / 21.92% / 25.99% / 33.40% / -15.74%`，最大回撤 `-25.62% / -22.03% / -12.27% / -12.27% / -12.21%`，换手 `8.57x / 8.28x / 8.88x / 11.17x / 11.24x`；换手较 robust 下降，但 2020/2023 收益与 2026 防守不足，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 仍为 `stable_weekly_equal_buffered_cost_guard`，2020/2023 `theme_fast_weekly_buffered`，2025 `theme_fast_weekly_turnover_guard`；robust 仍为 `stable_weekly_equal_buffered_cost_guard`，`meanCAGR=26.69% / minCAGR=21.96% / worstMaxDD=-26.67% / meanTurn=10.50`。
- Guard 显示 HK all candidates `70/70 complete`，本轮未触发 evict；最终 rotation 为 `stagnation_runs=11 / weekly_turnover_reduction / rotate`。下一轮 focus -> candidates 池不要继续单纯压到负 2026，第一条命令建议实现 `hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9`，用五窗口 `--only-strategy-ids <hk_path3_weekly_id>` 增量确认。

## 本轮执行计划（2026-05-20 05:20 CST）

- 上一轮提示为高弹性周频防守 overlay 与换手约束；本轮新增 `theme_fast_weekly` 的防守降仓 + `turnover18` 版本，继续只在 HK 纯周度路径内比较。
- 本轮新增并五窗口确认：`hkconnect_path3_theme_fast_weekly_defensive_turnover18`。实际命令与 HK Path 1/2 合并执行：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_equal_buffered_cashguard,hkconnect_path2_breakout_cost_guard_biweekly_exit35,hkconnect_path3_theme_fast_weekly_defensive_turnover18`。
- `defensive_turnover18` 五窗口 CAGR 为 `14.72% / 21.25% / 23.94% / 51.80% / 12.46%`，最大回撤 `-42.73% / -37.41% / -22.06% / -16.67% / -8.36%`，换手 `25.45x-31.72x`；2025/2026 有弹性，但 2017/2020 回撤仍太深，收益也低于现有 robust，不晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 仍为 `stable_weekly_equal_buffered_cost_guard`，2020/2023 `theme_fast_weekly_buffered`，2025 `theme_fast_weekly_turnover_guard`；robust 仍为 `stable_weekly_equal_buffered_cost_guard`，`meanCAGR=26.69% / minCAGR=21.96% / worstMaxDD=-26.67% / meanTurn=10.50`。
- HK candidate_count 为 `67`，未触发 evict；收尾 guard 的 HK Path 3 rotation 为 `stagnation_runs=8 / cost_stress / rotate`。下一轮 focus -> candidates 池优先在 `stable_weekly_equal_buffered_cost_guard` 上做更低换手/更低交易成本压力，而不是继续追 30x 周频弹性。
- 下一轮第一条命令建议先实现 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover8` 与 `hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9`，再用 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path3_cost_stress_ids>` 补跑。

## 本轮执行计划（2026-05-19 23:14 CST）

- 上一轮 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard` 成为 2017 winner 与 robust；本轮按低换手稳定线继续加宽出场成本防守，不并入 HK Path 1/2 月频或双周结论。
- 本轮新增并五窗口确认：`hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。实际命令与 HK Path 1/2 合并执行：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_equal_buffered_cost_guard,hkconnect_path2_breakout_cost_guard_biweekly,hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。
- 新宽出场成本防守五窗口 CAGR 为 `21.94% / 23.56% / 25.46% / 26.64% / -16.07%`，最大回撤 `-24.83% / -21.88% / -13.66% / -13.66% / -12.96%`，换手 `8.60x-11.91x`；回撤改善但收益低于当前 robust，未晋级。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked/robust 未变化：2017 仍为 `stable_weekly_equal_buffered_cost_guard`，2020/2023 `theme_fast_weekly_buffered`，2025 `theme_fast_weekly_turnover_guard`；robust 仍为 `stable_weekly_equal_buffered_cost_guard`，`meanCAGR=26.69% / minCAGR=21.96% / worstMaxDD=-26.67% / meanTurn=10.50`。
- HK candidate_count 为 `64/64 complete`，本轮未触发 evict；收尾 rotation 为 `stagnation_runs=5 / weekly_defensive_overlay / rotate`。下一轮 focus -> candidates 池优先在高弹性周频上加防守 overlay 和换手约束，建议先实现 `hkconnect_path3_theme_fast_weekly_defensive_turnover18` 与 `hkconnect_path3_theme_fast_weekly_cashguard_turnover20`，第一条命令继续用五窗口 `--only-strategy-ids`。

## 本轮执行计划（2026-05-19 17:26 CST）

- 本轮新增并用 `--only-strategy-ids` 五窗口补跑 3 个周频成本/换手候选：`hkconnect_path3_theme_fast_weekly_turnover20`、`hkconnect_path3_theme_fast_weekly_turnover_guard`、`hkconnect_path3_stable_weekly_equal_buffered_cost_guard`；继续只作为 HK 纯周频路径观察。
- `stable_weekly_equal_buffered_cost_guard` 成为 2017 window winner 与 robust：2017 `21.96% CAGR / -26.67% MaxDD / 1.04 Sharpe / 9.66 Turn`，2020 `24.89% / -21.54% / 1.09 / 9.45`，2023 `28.13% / -14.21% / 1.43 / 10.02`，2025 `31.78% / -14.21% / 1.37 / 12.86`。
- `theme_fast_weekly_turnover_guard` 成为 2025 window winner（`71.19% CAGR / -13.25% MaxDD / 1.88 Sharpe / 31.96 Turn`），且 2023 有 `32.28% CAGR`，但 2017/2020 回撤仍有 `-38.54% / -37.31%`，不适合 robust。
- HK Path 3 tracked winners 更新为：2017 `stable_weekly_equal_buffered_cost_guard`，2020/2023 `theme_fast_weekly_buffered`，2025 `theme_fast_weekly_turnover_guard`；robust 切为 `stable_weekly_equal_buffered_cost_guard`，`meanCAGR=26.69% / minCAGR=21.96% / worstMaxDD=-26.67% / meanTurn=10.50`。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 3 rotation 为 `stagnation_runs=1 / weekly_turnover_reduction / continue`；下一轮继续尝试低换手稳定线，避免只追 `30x` 年化换手的短窗弹性。

## 本轮执行计划（2026-05-19 11:12 CST）

- 本轮 `tracked_active` 增量刷新继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；`update_hkconnect_artifacts.py` 已同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 当前窗口指标为：2017 `21.54% CAGR / -33.66% MaxDD / 0.97 Sharpe / 10.84 Turn`，2020 `26.45% / -34.43% / 0.89 / 30.99`，2023 `38.29% / -19.56% / 1.25 / 29.75`，2025 `69.82% / -17.82% / 1.63 / 34.96`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 3 rotation 为 `stagnation_runs=34 / cost_stress / rotate`；下一轮重点压约 `30x` 年化换手和交易成本，不提高周频进攻强度。

## 本轮执行计划（2026-05-19 05:29 CST）

- 本轮按 `weekly_defensive_overlay` 轮换方向新增并用 `--only-strategy-ids` 增量补跑 `hkconnect_path3_theme_fast_weekly_defensive_wide`、`hkconnect_path3_theme_fast_weekly_defensive_cap26`、`hkconnect_path3_theme_fast_weekly_cashguard`，继续只作为 HK 纯周频路径观察。
- `defensive_cap26` 五窗口为：2017 `18.51% CAGR / -40.96% MaxDD / 0.74 Sharpe / 29.57 Turn`，2020 `24.96% / -37.71% / 0.88 / 28.84`，2023 `30.27% / -22.24% / 1.09 / 28.43`，2025 `58.24% / -15.24% / 1.54 / 33.60`，2026 `4.14%`；回撤略收，但收益不如现有 winner。
- `cashguard` 在 2025 几乎复刻现有防守 winner（`69.80% CAGR / -17.81% MaxDD / 1.63 Sharpe / 34.96 Turn`），2023 也有 `36.09% CAGR`，但 2017 长窗回撤扩大到 `-46.10%`，未进入 robust。
- `scripts/update_hkconnect_artifacts.py` 后 HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 3 rotation 仍为 `stagnation_runs=32 / recommended_focus=weekly_defensive_overlay / rotate`；下一轮重点不是提高周频进攻，而是降低约 `30x` 年换手和长窗回撤。

## 本轮执行计划（2026-05-18 23:13 CST）

- 本轮 `tracked_active` 增量回测继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；`update_hkconnect_artifacts.py` 已同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 当前窗口指标为：2017 `21.54% CAGR / -33.66% MaxDD / 0.97 Sharpe / 10.84 Turn`，2020 `26.45% / -34.43% / 0.89 / 30.99`，2023 `38.29% / -19.56% / 1.25 / 29.75`，2025 `69.82% / -17.82% / 1.63 / 34.96`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 高频路线仍有收益弹性，但 2020/2023 winner 换手约 `31x/30x`、2025 防守 winner 换手约 `35x`；收尾 rotation 为 `stagnation_runs=30 / recommended_focus=weekly_defensive_overlay / rotate`，下一轮优先比较周频防守 overlay、换手压降与成本压力。

## 本轮执行计划（2026-05-18 20:34 CST）

- 本轮 `tracked_active` 增量回测继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；`update_hkconnect_artifacts.py` 已同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 当前窗口指标为：2017 `21.54% CAGR / -33.66% MaxDD / 0.972 Sharpe`，2020 `26.45% / -34.43% / 0.887`，2023 `38.29% / -19.56% / 1.250`，2025 `69.82% / -17.82% / 1.631`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 高频路线仍有收益弹性，但 2020/2023 winner 换手约 `31x/30x`、2025 防守 winner 换手约 `35x`；收尾 rotation 为 `stagnation_runs=28 / recommended_focus=weekly_turnover_reduction / rotate`，下一轮优先压周频换手和交易成本。

## 本轮执行计划（2026-05-18 11:11 CST）

- 本轮 `tracked_active` 增量回测继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；`update_hkconnect_artifacts.py` 已同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 高频路线仍有收益弹性，但 2020/2023 winner 换手约 `31x/30x`、2025 防守 winner 换手约 `35x`；交易成本压力仍是主要风险。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 3 rotation 为 `stagnation_runs=23 / recommended_focus=weekly_defensive_overlay / rotate`；下一轮优先做周频防守 overlay、换手压降与成本压力。

## 本轮执行计划（2026-05-18 05:53 CST）

- 本轮 `tracked_active` 增量回测继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；`update_hkconnect_artifacts.py` 已同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 高频路线仍有收益弹性，但 2020/2023 winner 换手约 `30x`、2025 防守 winner 换手约 `35x`；交易成本压力仍是主要风险。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 3 rotation 为 `stagnation_runs=20 / recommended_focus=weekly_turnover_reduction / rotate`；下一轮优先做周频换手压降、成本压力与防守 overlay 敏感性。

## 本轮执行计划（2026-05-17 23:12 CST）

- 本轮 `tracked_active` 增量回测继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；`update_hkconnect_artifacts.py` 已同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`（`21.54% CAGR / -33.66% MaxDD / 0.97 Sharpe / 10.84 Turn`），2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`（`26.45% / 38.29% CAGR`）。
- 2025 winner 仍为 `hkconnect_path3_theme_fast_weekly_defensive`，`69.82% CAGR / -17.82% MaxDD / 1.63 Sharpe / 34.96 Turn`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 高频路线仍有收益弹性，但 2020/2023 winner 换手约 `30x`、2025 防守 winner 换手约 `35x`；交易成本压力仍是主要风险。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 3 rotation 为 `stagnation_runs=18 / recommended_focus=weekly_turnover_reduction / rotate`；下一轮优先做周频换手压降、成本压力与防守 overlay 敏感性。

## 本轮执行计划（2026-05-17 17:25 CST）

- 本轮 `tracked_active` 增量回测继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；`update_hkconnect_artifacts.py` 已同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`（`21.54% CAGR / -33.66% MaxDD / 0.97 Sharpe / 10.84 Turn`），2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`（`26.45% / 38.29% CAGR`）。
- 2025 winner 仍为 `hkconnect_path3_theme_fast_weekly_defensive`，`69.82% CAGR / -17.82% MaxDD / 1.63 Sharpe / 34.96 Turn`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 高频路线仍有收益弹性，但 2020/2023 winner 换手约 `30x`、2025 防守 winner 换手约 `35x`；交易成本压力仍是主要风险。
- 收尾 guard 为 `pass / blocking=0 / warning=0`，HK Path 3 rotation 为 `stagnation_runs=15 / recommended_focus=cost_stress / rotate`；下一轮优先做周频成本压力、换手压降与防守 overlay 敏感性。

## 本轮执行计划（2026-05-17 11:15 CST）

- 本轮 HK 五窗口离线回测继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；`update_hkconnect_artifacts.py` 已同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`（`21.54% CAGR / -33.66% MaxDD / 0.97 Sharpe / 10.84 Turn`），2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`（`26.45% / 38.29% CAGR`）。
- 2025 winner 仍为 `hkconnect_path3_theme_fast_weekly_defensive`，`69.82% CAGR / -17.82% MaxDD / 1.63 Sharpe / 34.96 Turn`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 高频路线仍有收益弹性，但 2020/2023 winner 换手约 `30x`、2025 防守 winner 换手约 `35x`；交易成本压力仍是当前主要风险。
- 收尾 rotation 为 `stagnation_runs=12 / recommended_focus=weekly_defensive_overlay / rotate`；下一轮优先比较周频防守 overlay、换手压降与成本压力。

## 本轮执行计划（2026-05-17 05:15 CST）

- 本轮 HK 五窗口离线回测继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；`update_hkconnect_artifacts.py` 已同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`（`21.54% CAGR / -33.66% MaxDD / 0.97 Sharpe / 10.84 Turn`），2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`（`26.45% / 38.29% CAGR`）。
- 2025 winner 仍为 `hkconnect_path3_theme_fast_weekly_defensive`，`69.82% CAGR / -17.82% MaxDD / 1.63 Sharpe / 34.96 Turn`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 高频路线仍有收益弹性，但 2020/2023 winner 换手约 `30x`、2025 防守 winner 换手约 `35x`；交易成本压力仍是当前主要风险。
- 收尾 rotation 为 `stagnation_runs=10 / recommended_focus=weekly_turnover_reduction / rotate`；下一轮优先压换手和成本压力，再比较防守 overlay。

## 本轮执行计划（2026-05-16 23:12 CST）

- 本轮 HK 五窗口离线回测继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；`update_hkconnect_artifacts.py` 已同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`（`21.54% CAGR / -33.66% MaxDD / 0.97 Sharpe / 10.84 Turn`），2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`（`26.45% / 38.29% CAGR`）。
- 2025 winner 仍为 `hkconnect_path3_theme_fast_weekly_defensive`，`69.82% CAGR / -17.82% MaxDD / 1.63 Sharpe / 34.96 Turn`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 高频路线收益弹性仍在，但 2020/2023 winner 换手约 `30x`、2025 防守 winner 换手约 `35x`；交易成本压力仍是当前主要风险。
- 收尾 rotation 为 `stagnation_runs=8 / recommended_focus=cost_stress / rotate`；下一轮优先做周频成本压力、换手压降与防守 overlay 敏感性。

## 本轮执行计划（2026-05-16 17:14 CST）

- 本轮 HK 五窗口离线回测继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；`update_hkconnect_artifacts.py` 已同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`（`21.54% CAGR / -33.66% MaxDD / 0.97 Sharpe / 10.84 Turn`），2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`（`26.45% / 38.29% CAGR`）。
- 2025 winner 仍为 `hkconnect_path3_theme_fast_weekly_defensive`，`69.82% CAGR / -17.82% MaxDD / 1.63 Sharpe / 34.96 Turn`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 高频路线仍有收益弹性，但 2020/2023 winner 换手约 `30x`，2025 防守 winner 换手约 `35x`；交易成本压力仍是当前主要风险。
- 收尾 rotation 为 `stagnation_runs=6 / recommended_focus=cost_stress / rotate`；下一轮优先做周频成本压力、换手压降与防守 overlay 敏感性。

## 本轮执行计划（2026-05-16 11:20 CST）

- 本轮 HK 五窗口离线回测继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；`update_hkconnect_artifacts.py` 已同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 周频路线仍有收益弹性，但 2020/2023 winner 换手约 `30x`，2025 防守 winner 换手约 `35x`；交易成本压力仍是主风险。
- 收尾 rotation 为 `stagnation_runs=2 / recommended_focus=weekly_turnover_reduction / continue`；下一轮优先压换手和成本压力，再比较防守 overlay。

## 本轮执行计划（2026-05-16 06:56 CST）

- 本轮 HK 五窗口离线回测继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；`update_hkconnect_artifacts.py` 已同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=30.23% / minCAGR=21.54% / worstMaxDD=-33.66% / meanTurn=11.33`。
- 高频路线仍有收益弹性，但 2020/2023 winner 的换手约 `30x`，2025 防守 winner 换手约 `35x`；交易成本压力仍是当前主要风险。
- 收尾 rotation 为 `stagnation_runs=32 / recommended_focus=weekly_defensive_overlay / rotate`；下一轮优先做周频防守 overlay、换手压降与成本压力测试。

## 本轮执行计划（2026-05-15 15:16 CST）

- 本轮 HK 五窗口离线回测继续覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；随后 `update_hkconnect_artifacts.py` 同步 tracked payload 与三张对比图。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`。
- 当前高频路线仍有明显收益弹性，但 2020/2023 winner 的换手约 `30x`，2025 防守 winner 换手约 `34.7x`，交易成本压力仍是主风险。
- 最终 rotation 为 `stagnation_runs=24 / recommended_focus=cost_stress / rotate`；下一轮优先做周频成本压力、换手压降和防守 overlay 敏感性。

## 本轮执行计划（2026-05-15 10:14 CST）

- 本轮港股 Path 3 继续只覆盖纯周度候选，月频与双周结论不并入本路径；五窗口回测与 HK artifact 同步完成后 coverage 为 `pass`。
- HK Path 3 tracked winners 未变：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`；最终 rotation 为 `stagnation_runs=22 / weekly_defensive_overlay`，下一轮继续压周频换手与防守成本。

## 本轮执行计划（2026-05-14 22:55 CST）

- 本轮港股五窗口回测覆盖纯周度 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；HK coverage 收尾为 `pass`。
- HK Path 3 tracked winners 当前为：2017 `hkconnect_path3_stable_weekly_equal_buffered`（`21.78% CAGR / -33.66% MaxDD / 0.9800 Sharpe / 10.83 Turn`），2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`（`27.62% / 40.82% CAGR`），2025 `hkconnect_path3_theme_fast_weekly_defensive`（`78.07% / -17.82% / 1.7678 / 34.72`）。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`；最终 guard 为 `stagnation_runs=18 / weekly_turnover_reduction`，下一轮继续做周频成本压力与换手压降。

## 本轮执行计划（2026-05-14 15:10 CST）

- 本轮 HK 五窗口回测继续覆盖纯周频 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；收尾 guard 对 HK coverage 为 `pass`。
- HK Path 3 rotation 为 `stagnation_runs=13 / recommended_focus=weekly_defensive_overlay`，下一轮新增配额为 HK Path 3 `3` 个候选。
- Path 3 tracked winners 未换身份：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 最新指标为：2017 `21.78% CAGR / -33.66% MaxDD / 0.9800 Sharpe / 10.83 Turnover`；2020 `27.62% / -34.43% / 0.9164 / 30.93`；2023 `40.82% / -19.56% / 1.3156 / 29.62`；2025 `78.07% / -17.82% / 1.7678 / 34.72`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`。
- 下一轮优先在 `weekly_defensive_overlay` 下压降周频换手和回撤，比较风险降仓、宽出场与持仓数量约束；不继续单纯提高周频进攻强度。

## 本轮执行计划（2026-05-14 09:13 CST）

- 本轮 HK 五窗口回测继续覆盖纯周频 Path 3 候选，Path 1/2 月频与双周结论不并入本路径；收尾 guard 对 HK coverage 为 `pass`。
- HK Path 3 rotation 为 `stagnation_runs=11 / recommended_focus=weekly_turnover_reduction`，下一轮新增配额为 HK Path 3 `3` 个候选。
- Path 3 tracked winners 未换身份：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 最新指标为：2017 `21.78% CAGR / -33.66% MaxDD / 0.9800 Sharpe / 10.83 Turnover`；2020 `27.62% / -34.43% / 0.9164 / 30.93`；2023 `40.82% / -19.56% / 1.3156 / 29.62`；2025 `78.07% / -17.82% / 1.7678 / 34.72`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`。
- 下一轮重点仍是周频换手压降与交易成本压力测试，而不是继续提高周频进攻强度。

## 本轮执行计划（2026-05-14 03:17 CST）

- 本轮 HK 五窗口回测继续覆盖纯周频 Path 3 候选，Path 1/2 月频与双周结论不并入本路径。
- Path 3 tracked winners 未换身份：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 最新指标为：2017 `21.78% CAGR / -33.66% MaxDD / 0.9800 Sharpe / 10.83 Turnover`；2020 `27.62% / -34.43% / 0.9164 / 30.93`；2023 `40.82% / -19.56% / 1.3156 / 29.62`；2025 `78.07% / -17.82% / 1.7678 / 34.72`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`。
- 收盘 guard 将 HK Path 3 rotation 推进到 `stagnation_runs=9 / recommended_focus=weekly_turnover_reduction`；下一步重点是周频候选在交易成本和换手压力下是否仍可交易，而不是继续提高进攻强度。

## 本轮执行计划（2026-05-13 21:21 CST）

- 本轮 HK 五窗口回测继续覆盖纯周频 Path 3 候选，Path 1/2 月频与双周结论不并入本路径。
- Path 3 tracked winners 更新后为：2017 `hkconnect_path3_stable_weekly_equal_buffered`，2020/2023 `hkconnect_path3_theme_fast_weekly_buffered`，2025 `hkconnect_path3_theme_fast_weekly_defensive`。
- 最新指标为：2017 `21.78% CAGR / -33.66% MaxDD / 0.9800 Sharpe / 10.83 Turnover`；2020 `27.62% / -34.43% / 0.9164 / 30.93`；2023 `40.82% / -19.56% / 1.3156 / 29.62`；2025 `78.07% / -17.82% / 1.7678 / 34.72`。
- 四窗口 robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered`，`meanCAGR=31.15% / minCAGR=21.78% / worstMaxDD=-33.66% / meanTurn=11.31`。
- rotation 已提示下一轮港股 Path 3 转向 `cost_stress`；当前重点是交易成本与换手压力测试，而不是继续提高周频进攻强度。

## 2026-05-09 21:14 CST 复核

- 本轮在 `hkconnect_path3_theme_fast_weekly` 基础上新增 3 个纯周度降换手/降回撤变体：`_buffered`（宽出场）、`_defensive`（风险降仓）、`_balanced6`（六持仓/降集中），Path 3 候选数从 `13` 扩到 `16`，全部仍为 `weekly`。
- 新 `hkconnect_path3_theme_fast_weekly_defensive` 改写 `since_2017_01 / since_2020_01 / since_2025_01` 窗口 winner：长窗为 `23.86% CAGR / -28.45% MaxDD / 0.9638 Sharpe / 29.23 Turnover`，相对旧 `theme_fast_weekly` 同时改善 CAGR、回撤、Sharpe 与换手。
- `since_2023_01` 窗口小幅切到 `hkconnect_path3_theme_fast_weekly_buffered`，`40.82% CAGR / -19.56% MaxDD / 1.3156 Sharpe / 29.62 Turnover`；改善幅度很小，主要记录为宽出场对照。
- 四窗口 robust candidate 仍是旧 `hkconnect_path3_theme_fast_weekly`，`meanCAGR=41.45% / minCAGR=23.47% / worstMaxDD=-33.61% / meanTurn=31.32`，说明降仓变体改善窗口 winner 但尚未改写四窗口均值排序。
- `since_2026_01` 只观察，当前 raw leader 仍是 `hkconnect_path3_equal_elastic_weekly`；下一轮优先围绕 `defensive` 继续做风险降仓与交易成本敏感性，而不是扩大周频进攻强度。

## 2026-05-09 18:09 CST 复核

- 本轮继续运行五窗口离线回测，Path 3 候选数保持 `13`，全部为 `weekly`；结果单独写入 `results_hkconnect/tracked_winners_hkconnect.json` 与 `docs/strategy_comparison_hkconnect_path3.png`。
- 当前 Path 3 tracked winners 继续全部由 `hkconnect_path3_theme_fast_weekly` 占据：`since_2020_01` 为 `23.47% CAGR / -33.61% MaxDD / 0.9339 Sharpe / 30.48 Turnover`，`since_2023_01` 为 `40.80% / -19.56% / 1.3152 / 29.62`，`since_2025_01` 为 `78.07% / -17.81% / 1.7677 / 34.71`。
- 四窗口 robust candidate 同为 `hkconnect_path3_theme_fast_weekly`，`meanCAGR=41.45% / minCAGR=23.47% / worstMaxDD=-33.61% / meanTurn=31.32`。
- `since_2026_01` 只观察，当前 raw leader 是 `hkconnect_path3_equal_elastic_weekly`；下一轮优先围绕 `theme_fast_weekly` 做降换手/降回撤变体，而不是继续单纯提高 weekly 进攻强度。

## 2026-05-09 三路径拆分基线

- 本轮将沪港通研究线拆为三条独立路径：Path 1 维护实盘稳健线，Path 2 维护月度/双周高收益探索线，Path 3 只维护纯周度信号、纯周度换股候选。
- 代码侧新增 `HK_PATH3_VARIANTS`，从原有单周候选复制为 `hkconnect_path3_*` 独立 ID；Path 1/Path 2 不再承载单周换股候选。
- 当前 Path 3 候选数为 `13`，全部为 `weekly`；五窗口回测完成后已同步 `results_hkconnect/tracked_winners_hkconnect.json` 与 `docs/strategy_comparison_hkconnect_path3.png`。

当前 Path 3 tracked winners：

- `since_2017_01 / since_2020_01`：`hkconnect_path3_theme_fast_weekly`，`23.47% CAGR / -33.61% MaxDD / 0.9339 Sharpe / 30.48 Turnover`。
- `since_2023_01`：`hkconnect_path3_theme_fast_weekly`，`40.80% CAGR / -19.56% MaxDD / 1.3152 Sharpe / 29.62 Turnover`。
- `since_2025_01`：`hkconnect_path3_theme_fast_weekly`，`78.07% CAGR / -17.81% MaxDD / 1.7677 Sharpe / 34.71 Turnover`。
- 四窗口 robust candidate：`hkconnect_path3_theme_fast_weekly`，`meanCAGR=41.45% / minCAGR=23.47% / worstMaxDD=-33.61% / meanTurn=31.32`。

观察结论：

- 纯周度线的收益弹性明显强于 Path 2 的中长窗口月频锚点，但换手也显著更高。
- 当前 Path 3 的核心问题不是短窗强度，而是 `30x+` 年化换手和 `-33.61%` 最差回撤是否能被实际交易成本、流动性和仓位约束接受。
- 下一轮优先围绕 `theme_fast_weekly` 做降换手/降回撤变体，而不是继续单纯提高周度进攻强度。
## 本轮执行计划（2026-06-01 16:23 CST）

- 上一轮候选/结果摘要：上一轮建议在稳定周频等权缓冲线中继续压换手/集中度，本轮实现 `hardcap` 版本，目标是在不扩大周频进攻强度的前提下降低回撤和换手。
- 本轮候选 ID：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover1_exit46_hardcap`。增量命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover1_exit46_hardcap`。
- 五窗口结果：CAGR 为 `19.36% / 19.67% / 21.36% / 40.47% / 2.89%`，最大回撤为 `-28.29% / -19.75% / -13.25% / -11.56% / -9.19%`，换手为 `6.41x / 6.30x / 6.89x / 8.04x / 9.53x`。
- 结论：hardcap 明显低于主题快周频的收益，但换手也远低于 `theme_fast_weekly` 系列；它没有改写 Path 3 window winner 或 robust candidate，适合作为低换手参照而非晋级候选。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> weekly_defensive_overlay`。下一轮不要继续只加硬上限，第一候选建议围绕现有强周频 winner 做防守覆盖：`hkconnect_path3_theme_fast_weekly_defensive_exit62_turnover2_cost_guard`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_exit62_turnover2_cost_guard`。

## 本轮执行计划（2026-06-02 22:30 CST）

- 上一轮候选/结果摘要：上一轮 hardcap 证明低换手参照可交易但收益不足，本轮继续在稳定周频等权缓冲线上测试更高 risk-off 与 `exit44`，目标是检查 defensive overlay 能否在不回到 30x+ 换手的情况下提升 2020/2023。
- 本轮候选 ID：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard`。增量命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard`。
- 五窗口结果：CAGR 为 `20.67% / 21.72% / 25.72% / 33.90% / -11.65%`，最大回撤为 `-25.41% / -22.84% / -11.75% / -11.75% / -10.42%`，换手为 `8.27x / 7.94x / 8.52x / 10.48x / 11.20x`。
- 结论：本轮候选相对 hardcap 提升了 2020/2023，但 2025 和 2026 明显弱，仍未改写 Path 3 window winner 或 robust candidate；它适合作为低换手 defensive 对照，不替代 `theme_fast_weekly` 与 `stable_weekly_equal_buffered_wide_cost_guard`。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> weekly_defensive_overlay`。下一轮第一候选继续围绕强周频 winner 做防守覆盖而非稳定线小修：`hkconnect_path3_theme_fast_weekly_defensive_exit62_turnover2_cost_guard`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_exit62_turnover2_cost_guard`。

## 本轮执行计划（2026-06-03 12:10 CST）

- 上一轮候选/结果摘要：上一轮 `riskoff55_turnover8_exit44_ytd_guard` 提升 2020/2023 但 2025/2026 弱。本轮按 `cost_stress` 加现金防守版本，检查稳定周频线能否降低回撤与 2026 损失。
- 本轮候选 ID：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair`。增量命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair`。
- 五窗口结果：CAGR 为 `18.29% / 18.98% / 22.38% / 33.90% / -11.65%`，最大回撤为 `-28.55% / -22.90% / -11.75% / -11.75% / -10.42%`，换手为 `8.45x / 8.18x / 8.78x / 10.48x / 11.20x`。
- 结论：现金防守没有修复 2026，反而压低长窗收益；`update_hkconnect_artifacts.py` 后 Path 3 window winner 与 robust candidate 未改变，robust 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。该线仅保留为低换手防守对照。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> weekly_turnover_reduction`。下一轮第一候选建议只做稳定线降换手：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit44_2026_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-05-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit44_2026_repair`。

## 本轮执行计划（2026-06-03 10:35 CST）

- 上一轮候选/结果摘要：上一轮 cashguard 稳定周频线没有修复 2026。本轮按开局 `weekly_defensive_overlay / cost_stress` 继续在稳定周频等权缓冲线上测试 `turnover7/exit42`，检查更低换手与年内平衡是否能保住 2020/2023。
- 本轮候选 ID：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover7_exit42_2026_balance`。增量命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover7_exit42_2026_balance`。
- 五窗口结果：CAGR 为 `19.52% / 21.22% / 23.95% / 34.47% / -14.65%`，最大回撤为 `-28.62% / -22.69% / -11.97% / -11.97% / -11.32%`，换手为 `7.84x / 7.47x / 8.13x / 9.77x / 10.50x`。
- 结论：turnover7/exit42 相对上一轮 cashguard 提升了 2020/2023，但 2026 更弱，仍未改写 HK Path 3 window winner 或 robust candidate；继续只作为低换手防守对照，不替代主题快周频或现有 wide cost guard robust。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> cost_stress`。下一轮第一候选建议把稳定线降换手与现金防守分开测试成本压力：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit42_coststress_2026_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit42_coststress_2026_repair`。

## 本轮执行计划（2026-06-04 04:18 CST）

- 上一轮候选/结果摘要：上一轮 `turnover7/exit42` 相对 cashguard 提升了 2020/2023，但 2026 更弱，未改写 Path 3 tracked。最终 guard 继续给出 `weekly_turnover_reduction`，本轮保持 HK Path 3 纯周频口径。
- 巡检结果：`update_hkconnect_artifacts.py` 后 HK Path 3 winners 仍为 2017 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`、2020 `hkconnect_path3_theme_weekly`、2023 `hkconnect_path3_theme_fast_weekly`、2025 `hkconnect_path3_breakout_cashoff_weekly`；robust candidate 仍为 `hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`。本轮未把 Path1/2 月频或双周候选并入 Path 3。
- 本轮候选设计但未回测：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit42_coststress_2026_repair`。未回测原因：HK Path3 stagnation 虽长，但本轮预算优先补 HK 扩展线的新增比较信息；Path3 已完整覆盖 `79` 个候选，先保留下一轮首命令。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> weekly_turnover_reduction`。下一轮首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit42_coststress_2026_repair`；如果 2026 仍负，则停止稳定线小修，回到主题快周频的防守覆盖。

## 本轮执行计划（2026-06-08 06:05 CST）

- 上一轮候选/结果摘要：上一轮建议确认 `turnover6/exit42/coststress`；本轮没有把它作为新增实验单独跑，但 HK `tracked_active` 同步已经覆盖该既有候选的五窗口结果，仍保持纯 weekly Path 3 口径。
- 本轮候选 ID 与命令：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit42_coststress_2026_repair` 经 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --family-scope tracked_active --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01` 同步覆盖。
- 五窗口结果：CAGR 为 `21.43% / 24.12% / 26.02% / 38.04% / -1.01%`，最大回撤为 `-27.92% / -20.09% / -12.02% / -12.40% / -7.25%`，换手为 `7.38x / 7.09x / 7.68x / 9.26x / 9.81x`。
- 结论：该稳定降换手线比 30x+ 周频快线更可交易，但 2026 仍负，未改写 HK Path 3 window winner、robust candidate 或 tracked payload；最终 guard 给出 `weekly_defensive_overlay / rotate`。
- 下一轮 focus：下一轮第一候选建议回到主题快周频防守覆盖，而不是继续稳定线小修：`hkconnect_path3_theme_fast_weekly_defensive_turnover6_exit54_v11`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover6_exit54_v11`。

## 本轮执行计划（2026-06-08 12:13 CST）

- 上一轮候选/结果摘要：上一轮建议回到主题快周频防守覆盖；本轮注册并确认 `turnover6/exit54_v11`，保持 HK Path 3 纯 weekly 口径。
- 本轮候选 ID 与命令：`hkconnect_path3_theme_fast_weekly_defensive_turnover6_exit54_v11`。命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover6_exit54_v11`。
- 五窗口结果：CAGR `16.05% / 21.15% / 25.43% / 47.87% / 25.51%`，最大回撤 `-36.39% / -26.85% / -22.90% / -16.94% / -8.58%`，换手 `21.06x / 20.39x / 21.21x / 27.35x / 25.52x`。
- 结论：v11 收益显著修复并成为 HK Path 3 robust candidate，但换手仍非常高，不能替代低换手稳定线作为可交易基线；`update_hkconnect_artifacts.py` 已同步 HK Path 3 tracked payload。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> weekly_turnover_reduction`。第一候选建议 `hkconnect_path3_theme_fast_weekly_defensive_turnover5_exit56_v12_cost_guard`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover5_exit56_v12_cost_guard`，目标是保持 v11 收益同时压低 20x+ 换手。

## 本轮执行计划（2026-06-08 17:37 CST）

- 上一轮候选/结果摘要：上一轮 v11 成为 HK Path 3 robust 但换手仍约 `20x+`；本轮预算优先给 HK Path1/2/4，Path3 完成巡检和下一轮设计，不新增回测。
- 巡检结论：`update_hkconnect_artifacts.py` 后 HK Path 3 tracked payload 仍保留上一轮 v11 robust；本轮没有把 Path1/2 月频或双周候选并入 Path3。
- 本轮未新增回测候选：`hkconnect_path3_theme_fast_weekly_defensive_turnover5_exit56_v12_cost_guard`。未回测原因：本轮新增 HK 执行预算投给 Path1、Path2 和 Path4；HK `tracked_active` 五窗口同步后来完成，覆盖了既有纯 weekly Path3 活跃候选，但不算新增策略实验。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> cost_stress`。下一轮首条命令仍为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover5_exit56_v12_cost_guard`，重点记录高换手策略在成本压力下是否仍能保留 v11 的收益修复。

## 本轮执行计划（2026-06-08 23:27 CST）

- 上一轮候选/结果摘要：上一轮 v12 仍待回测；本轮 HK 新增执行预算投给 Path1、Path2 和 Path5，Path3 只巡检并保留纯 weekly 口径。
- 巡检结论：`update_hkconnect_artifacts.py` 后 HK Path 3 tracked payload 仍保留上一轮 v11 robust；本轮没有把 Path1/2 月频或双周候选并入 Path3。
- 本轮未新增回测候选：`hkconnect_path3_theme_fast_weekly_defensive_turnover5_exit56_v12_cost_guard`。未回测原因：A股 `refresh_active` 全五窗口同步耗时显著超预期，HK `tracked_active` 未额外启动；本轮 HK 策略实验已执行 Path1/2/5 三个新增 ids。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> weekly_defensive_overlay`。下一轮首条命令为 `.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover5_exit56_v12_cost_guard`，重点验证能否保留 v11 robust 同时压低 20x+ 换手。

## 本轮执行计划（2026-06-09 04:20 CST）

- 上一轮候选/结果摘要：上一轮 v12 待回测；本轮按 weekly defensive/cost focus 确认 `turnover5/exit56`，继续保持 HK Path 3 纯 weekly 口径，不并入 Path 1/2 月频候选。
- 本轮候选 ID 与命令：`hkconnect_path3_theme_fast_weekly_defensive_turnover5_exit56_v12_cost_guard`；实际命令见 HK Path 1 本轮合并命令，使用五窗口 `--only-strategy-ids` 覆盖。
- 五窗口结果：CAGR `15.40% / 19.57% / 22.40% / 42.15% / 14.75%`，最大回撤 `-36.79% / -27.34% / -22.10% / -17.20% / -7.53%`，换手 `20.16x / 19.57x / 20.54x / 26.04x / 23.89x`。
- 结论：v12 比 v11 降低部分换手但收益也下降，未保住 v11 robust 优势；HK Path 3 window winner、robust candidate 与 tracked payload 未改变。高换手仍是主题快周频的主要约束。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> cost_stress`。下一轮第一候选建议不要继续微降 turnover，而是做成本压力版本：`hkconnect_path3_theme_fast_weekly_defensive_turnover5_exit56_v13_cost_stress`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover5_exit56_v13_cost_stress`。

## 本轮执行计划（2026-06-09 20:05 CST）

- 上一轮候选/结果摘要：上一轮 v12 降换手但收益下降，本轮按 `cost_stress` 确认 v13 成本压力版，继续保持 HK Path 3 纯 weekly 口径，不并入 Path 1/2 月频候选。
- 本轮候选 ID 与命令：`hkconnect_path3_theme_fast_weekly_defensive_turnover5_exit56_v13_cost_stress`；实际 HK 合并命令见 HK Path 1 本轮记录。
- 五窗口结果：CAGR `15.28% / 18.97% / 20.55% / 38.36% / 12.82%`，最大回撤 `-35.71% / -26.51% / -24.21% / -17.05% / -6.56%`，换手 `19.63x / 19.13x / 20.28x / 25.66x / 23.76x`。
- 结论：v13 成本压力版继续压低收益但换手仍在 `19x-26x`，未解决主题快周频的核心成本约束；HK Path 3 window winner、robust candidate 与 tracked payload 未改变。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> weekly_turnover_reduction`。下一轮第一候选建议不要继续只调成本参数，改为更硬的换手上限：`hkconnect_path3_theme_fast_weekly_defensive_turnover4_exit56_v14_turnover_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover4_exit56_v14_turnover_repair`。

## 本轮执行计划（2026-06-09 22:26 CST）

- 上一轮候选/结果摘要：上一轮 v13 成本压力版仍有 `19x+` 换手，本轮按 `weekly_turnover_reduction` 把周频快线换手约束再压到 `turnover4`，继续保持 HK Path 3 纯 weekly 口径。
- 本轮候选 ID 与命令：`hkconnect_path3_theme_fast_weekly_defensive_turnover4_exit56_v14_turnover_repair`；实际 HK 合并命令使用五窗口 `--only-strategy-ids <three_hk_new_ids>` 覆盖。
- 五窗口结果：CAGR `14.71% / 18.05% / 17.28% / 32.28% / 4.73%`，最大回撤 `-37.08% / -27.34% / -24.02% / -17.12% / -8.64%`，换手 `19.06x / 18.56x / 19.81x / 25.33x / 23.65x`。
- 结论：v14 换手仍未有效下降，收益也继续低于 v11 robust；HK Path 3 window winner、robust candidate 与 tracked payload 未改变。高换手成本约束仍是主题快周频最大问题。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> weekly_defensive_overlay`。下一轮不要继续单纯压 turnover 数字，建议测试稳定 weekly 与主题快线混合防守：`hkconnect_path3_theme_fast_weekly_defensive_turnover4_exit58_v15_stable_blend`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover4_exit58_v15_stable_blend`。

## 本轮执行计划（2026-06-10 04:41 CST）

- 上一轮候选/结果摘要：上一轮 v14 换手仍未有效下降；本轮按 `weekly_defensive_overlay` 测试稳定 weekly 与主题快线混合防守，不并入 HK Path 1/2 月频或双周口径。
- 本轮候选 ID 与命令：`hkconnect_path3_theme_fast_weekly_defensive_turnover4_exit58_v15_stable_blend`；实际 HK 合并命令使用五窗口 `--only-strategy-ids` 覆盖。
- 五窗口结果：CAGR `14.11% / 17.29% / 16.76% / 30.62% / 1.46%`，最大回撤 `-37.11% / -26.90% / -24.06% / -17.10% / -7.65%`，换手 `18.68x / 18.09x / 19.35x / 24.82x / 23.43x`。
- 结论：stable blend 略改善 2026 为正但换手仍高，且长中窗弱于现有 robust；HK Path 3 winner、robust candidate 与 tracked payload 未改变。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> cost_stress`。下一轮应停止 theme-fast 小修，回到 stable weekly 防守低换手候选并做成本压力：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover3_exit40_v6`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover3_exit40_v6`。

## 本轮执行计划（2026-06-10 10:40 CST）

- 上一轮候选/结果摘要：上一轮 stable blend 仍高换手且收益不足；本轮回到 stable weekly 防守低换手候选，测试 `turnover3/exit40` 是否能降低成本压力，仍保持 HK Path 3 纯 weekly 口径。
- 本轮候选 ID 与命令：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover3_exit40_v6`；实际 HK 合并命令使用五窗口 `--only-strategy-ids` 覆盖。
- 五窗口结果：CAGR `17.54% / 19.28% / 20.80% / 36.04% / -0.28%`，最大回撤 `-30.13% / -19.96% / -12.41% / -12.78% / -8.95%`，换手 `6.57x / 6.48x / 7.09x / 8.00x / 9.04x`。
- 结论：v6 明显低于 theme-fast 周频的换手，但 2026 未转正，且长中窗不改写 HK Path 3 winner 或 robust candidate；`update_hkconnect_artifacts.py` 后 tracked payload 未改变。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> weekly_defensive_overlay`。下一轮第一候选建议停止只压 stable weekly 换手，改测稳定 weekly 与主题快线混合防守：`hkconnect_path3_theme_fast_weekly_defensive_turnover3_exit58_v16_stable_blend`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover3_exit58_v16_stable_blend`。

## 本轮执行计划（2026-06-10 16:31 CST）

- 上一轮候选/结果摘要：上一轮 stable weekly v6 降换手但 2026 仍未转正；本轮按 `weekly_defensive_overlay` 测试 `turnover3/exit58_v16_stable_blend`，继续保持 HK Path3 纯 weekly 口径。
- 本轮候选 ID 与命令：`hkconnect_path3_theme_fast_weekly_defensive_turnover3_exit58_v16_stable_blend`；路径首命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_turnover3_exit58_v16_stable_blend`。
- 五窗口结果：CAGR `13.21% / 15.63% / 14.42% / 35.06% / -1.51%`，最大回撤 `-34.65% / -26.93% / -25.08% / -16.09% / -8.38%`，换手 `17.48x / 16.93x / 18.14x / 23.39x / 22.31x`。
- 结论：v16 没有解决高换手，也没有修复 2026；HK Path3 winner、robust candidate 与 tracked payload 未改变。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> cost_stress`。下一轮应停止 theme-fast 小修，回到 stable weekly 成本压力候选：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover3_exit40_v7_cost_stress`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover3_exit40_v7_cost_stress`。

## 本轮执行计划（2026-06-11 05:45 CST）

- 上一轮候选/结果摘要：上一轮 theme-fast stable blend 没有解决高换手；本轮按计划回到 stable weekly 成本压力候选，继续保持 HK Path3 纯 weekly 口径，不并入 HK Path1/2 月频或双周候选。
- 本轮候选 ID 与命令：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover3_exit40_v7_cost_stress`；实际 HK 合并命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <seven_hk_incremental_ids>`。
- 五窗口结果：CAGR `16.96% / 18.46% / 19.79% / 37.37% / -1.35%`，最大回撤 `-29.83% / -19.71% / -12.94% / -10.95% / -9.31%`，换手 `6.39x / 6.30x / 6.89x / 7.91x / 8.99x`。
- 结论：v7 比 theme-fast 周频更可交易，但 2026 仍未修复，长中窗不改写 HK Path3 robust；`update_hkconnect_artifacts.py` 后 window winner、robust candidate 与 tracked payload 未改变。最终 guard 给出 `hkconnect_path3 -> weekly_turnover_reduction / rotate`。
- 下一轮 focus：下一轮第一候选建议在 stable weekly 上继续压换手：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit40_v8_lowturn_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit40_v8_lowturn_repair`；若 2026 仍负，停止 stable weekly 小修，回到 robust v11 的成本解释。

## 本轮执行计划（2026-06-11 16:10 CST）

- 上一轮候选/结果摘要：上一轮留下 stable weekly `turnover2/exit40_v8_lowturn_repair`；本轮保持 HK Path 3 纯 weekly 口径，不并入 HK Path1/2 月频或双周候选。
- 本轮候选 ID 与命令：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit40_v8_lowturn_repair`；实际命令与 HK Path1/2 合并为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <three_hk_path1_2_3_ids>`。
- 五窗口结果：CAGR `17.98% / 17.91% / 18.99% / 38.05% / 0.42%`，最大回撤 `-28.58% / -19.59% / -13.62% / -11.49% / -9.32%`，换手 `6.22x / 6.11x / 6.64x / 7.77x / 8.92x`。
- 结论：v8 把 2026 拉到小幅正值且比 theme-fast 更可交易，但长中窗仍未超过 HK Path3 robust；`update_hkconnect_artifacts.py` 后 window winner、robust candidate 与 tracked payload 未改变。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> cost_stress`。下一轮第一候选建议在 stable weekly v8 基础上做成本压力确认，而不是回到 theme-fast：`hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit40_v9_cost_stress`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit40_v9_cost_stress`；若未注册，先只增加这一条。

## 本轮执行计划（2026-06-25 21:16 CST）

- 上一轮候选/结果摘要：本轮 HK Path 3 未新增 strategy id，保持纯 weekly 口径；本轮 HK 新增预算优先给 Path 2 和 Path 7，Path 3 完成 tracked_active 刷新、artifact 同步和下一轮候选设计。
- 本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01` 与 `.venv/bin/python scripts/update_hkconnect_artifacts.py`。
- 结论：HK Path 3 window winner、robust candidate、tracked payload 未改变；最终 guard 给出 `hkconnect_path3 -> rotate / weekly_defensive_overlay`，说明下一轮应继续 stable weekly 防守 overlay，而不是扩高弹 theme-fast。
- 下一轮 focus：第一候选 `hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit42_v10_defensive_overlay`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit42_v10_defensive_overlay`。

## 本轮执行计划（2026-06-26 09:46 CST）

- 上一轮候选/结果摘要：上一轮 HK Path 3 留下 stable weekly defensive overlay；本轮新增 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v21_defensive_overlay`，继续保持 HK Path 3 纯 weekly 口径。
- 本轮候选 ID 与命令：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v21_defensive_overlay`；增量命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v44>,<hk_path2_v44>,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v21_defensive_overlay`。
- 五窗口结果：CAGR `11.92% / 10.89% / 11.50% / 24.63% / 0.44%`，最大回撤 `-20.97% / -18.79% / -11.22% / -9.25% / -6.98%`，换手 `3.69x / 3.72x / 4.27x / 5.67x / 6.07x`。
- 结论：v21 可交易性强于 theme-fast 周频，但收益低于现有 HK Path 3 robust `hkconnect_path3_equal_elastic_weekly`，未改变 window winner、robust candidate 或 tracked payload。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> cost_stress`。下一轮第一候选建议在 v21 上进一步降低风险/出场并观察成本压力：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v22_cost_stress`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v22_cost_stress`。

## 本轮执行计划（2026-06-26 20:46 CST）

- 上一轮候选/结果摘要：上一轮留下 stable weekly cost stress v22，本轮保持 HK Path 3 纯 weekly 口径，不并入 HK Path1/2 月频或双周候选。
- 本轮候选 ID 与命令：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v22_cost_stress`；实际命令与 HK Path1/2 合并为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_quality_momentum_weekly_overlay_v45_monthly_weekly_repair,hkconnect_path2_equal_elastic_monthly_cost_guard_v45_elasticity_cost_control,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v22_cost_stress`。
- 五窗口结果：CAGR `11.16% / 9.87% / 10.71% / 23.34% / 0.99%`，最大回撤 `-20.36% / -18.06% / -11.33% / -9.27% / -6.92%`，换手 `3.50x / 3.56x / 4.11x / 5.46x / 5.72x`。
- 结论：v22 比 theme-fast 周频更可交易，2026 小幅为正，但收益低于 HK Path 3 robust `hkconnect_path3_equal_elastic_weekly`，未改变 window winner、robust candidate 或 tracked payload。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> weekly_turnover_reduction`。下一轮第一候选建议继续 stable weekly 低换手修复：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit54_v23_lowturn_repair`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit54_v23_lowturn_repair`。

## 本轮执行计划（2026-06-27 07:44 CST）

- 上一轮候选/结果摘要：上一轮留下 stable weekly 低换手 v23；本轮未新增 HK Path 3 strategy id，保持 HK Path 3 纯 weekly 口径，并通过 tracked_active/public snapshot 同步当前观察集合。
- 本轮候选 ID 与命令：本轮没有新增 HK Path 3 id；执行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01` 与 `.venv/bin/python scripts/update_hkconnect_artifacts.py`。
- 结论：HK Path 3 window winner、robust candidate 与 tracked payload 未改变；本轮没有 HK Path3 evict。同步过程中 comparison/public detail 有更新，但这不是新增策略实验。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> cost_stress`。下一轮第一候选建议在 v23 低换手线基础上做成本压力确认：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit52_v23_cost_stress`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit52_v23_cost_stress`。若未注册，先只加入该一个 HK Path3 weekly variant。

## 本轮执行计划（2026-07-02 07:00 CST）

- 上一轮候选/结果摘要：上一轮留下 stable weekly 成本压力线；本轮新增 `riskoff36/turnover0/exit50`，继续保持 HK Path3 纯 weekly 口径，不并入 HK Path1/2 月频或双周候选。
- 本轮候选 ID 与命令：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`；成功命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v51_elasticity_cost_control,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover0_exit50_v27_cost_stress`。
- 五窗口结果：五个窗口均为 `total_return=0`、`CAGR=0.00%`、`max_drawdown=0.00%`、`turnover=0.00x`，Sharpe 为空。该配置过于严格，形成零仓/无交易结果，不是可用低换手修复。
- 结论：v27 明确失败，未改变 HK Path3 window winner、robust candidate 或 tracked payload；robust 仍为 `hkconnect_path3_equal_elastic_weekly`，mean CAGR `46.06%`、min CAGR `19.08%`，但该 robust 换手仍高达 `30.51x`。本轮没有 HK Path3 evict。
- 下一轮 focus：最终 guard 给出 `hkconnect_path3 -> weekly_turnover_reduction` 且 `stagnation_runs=9 / rotate`。下一轮第一候选不要继续压到零仓，应回到 v22/v23 附近放宽 entry 或 exposure：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v28_lowturn_repair`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v28_lowturn_repair`。

## 本轮执行计划（2026-07-03 07:23 CST）

- 上一轮候选/结果摘要：上一轮 v27 形成零仓/无交易，本轮按要求回到 v22/v23 附近，执行 `riskoff38/exit54` 低换手修复，保持 HK Path3 纯 weekly 口径。
- 本轮候选 ID 与命令：`hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v28_lowturn_repair`；成功命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit54_v28_lowturn_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_core_v19_capacity_cost_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair`。
- 五窗口结果：CAGR `11.49% / 9.97% / 10.14% / 21.54% / -4.04%`，最大回撤 `-19.73% / -19.49% / -11.89% / -9.74% / -8.11%`，Sharpe `0.7791 / 0.6714 / 0.7100 / 1.2194 / -0.2404`。它相对零仓 v27 恢复交易，但 2026 仍为负，长中窗收益仍低于 high-turnover robust。
- 结论：HK Path3 window winner、robust candidate 与 tracked payload 未改变；v28 可作为低换手参照，但不是晋级候选。本轮没有 HK Path3 evict。
- 下一轮 focus：继续 `weekly_turnover_reduction` 时不要再压到零仓；第一候选建议在 v28 上放宽 exit 或 risk-off 到 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit54_v29_lowturn_recovery`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-07-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit54_v29_lowturn_recovery`；若未注册，先只加这一条。
- Final guard 修正：最终轮换为 `hkconnect_path3 -> weekly_defensive_overlay / rotate / stagnation_runs=12`。下一轮不要继续单纯低换手小修，第一候选改为稳定 weekly 与防守 overlay 的恢复版 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`，命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-07-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit56_v29_defensive_overlay`。

## 本轮执行计划（2026-07-07 05:01 CST）

- 上一轮候选/结果摘要：上一轮低换手修复 v28 仍未修复 2026；本轮最终 guard 转为 `cost_stress`。HK Path3 保持纯 weekly 口径，不并入 HK Path1/2 月频或双周候选。
- 本轮候选 ID 与命令：本轮未跑新增 HK Path3 strategy id；未跑原因是本轮 HK 无 blocking，新增实验预算投给 A股 Path1/2/3/4 与 Path5 入口。HK Path3 本轮没有 evict。
- 巡检结论：最终 guard 给出 `hkconnect_path3 -> cost_stress / rotate / stagnation_runs=8`。当前 high-turnover robust 仍未被低换手 stable weekly 替换；window winner、robust candidate 与 tracked payload 未改变。
- 下一轮 focus：不要再压到零仓，先用已注册稳定 weekly 成本压力线复核 `hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit52_v24_cost_stress`；首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover0_exit52_v24_cost_stress`。
- Final guard 修正：最终 guard 轮换为 `hkconnect_path3 -> weekly_turnover_reduction / rotate / stagnation_runs=9`。下一轮首条命令改为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff40_turnover0_exit54_v23_lowturn_repair`；若 2026 仍负，再停止 stable weekly 小修，回到 robust 成本解释。

## 2026-12-29 本轮记录 · hkconnect_path3

### 上一轮候选与结果摘要

最近可确认研究日期来自历史报告；表内日期为证据下界，非日更同步日期。 NOT RUN：本轮优先完成三线预登记机制验证；未分配本路径回测预算。同步/覆盖完整不算实跑。
评分卡：`results/research/iteration_20261229_01/scorecard.json`；逐线记录：`path_inventory.json`。未运行路径不得复用其他路径结果。

### 本轮候选 ID 与命令

冻结诊断候选：`hkconnect_path3_stable_weekly_lowvol`、`hkconnect_path3_theme_fast_weekly_buffered`。

```sh
NOT RUN；恢复命令（仅在有新证据/新增端点时执行）：
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol,hkconnect_path3_theme_fast_weekly_buffered
```

### 下一轮 focus 提示

`weekly_turnover_reduction`：停止新增相邻参数，改为固定候选的风险阶段、持仓、费用或容量诊断；无新结构证据不重复回测。 预期只在同截止、同窗口、同成本下产生新解释；若优势仅单股/单阶段或仍触发3pp/5pp/0.3护栏，停止该机制。未实现项先实现并验收，不将回放当新增实验。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol,hkconnect_path3_theme_fast_weekly_buffered
```

### Focus 候选池

以下是已有ID的诊断对照池，不是允许复活reject或相邻扩参；各focus在固定股票/权重/阶段/成本维度取相应审计，新增结构先写假设。
- `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_lowvol`、`hkconnect_path3_theme_fast_weekly_buffered`。
- `weekly_defensive_overlay`：`hkconnect_path3_stable_weekly_lowvol`、`hkconnect_path3_theme_fast_weekly_buffered`。
- `cost_stress`：`hkconnect_path3_stable_weekly_lowvol`、`hkconnect_path3_theme_fast_weekly_buffered`。

explore universe保留定义与历史；本轮不扩active池。HK entry10归档1条，其它无新evict；Path7旧计划中的未实现质量防御腿需先实现与验收，不能当作已注册命令。

## 2026-12-30 本轮记录 · hkconnect_path3

### 上一轮候选与结果摘要

NOT RUN：三线新假设、A1估值缺陷修复与最久未跑Path7/HK7优先，未分配本路径新增订单实验；禁止以覆盖/同步充数。 上轮承诺落实及相对上轮变化：下一轮固定周频lowvol与buffered主题，核验换手是否来自入口替换或风险overlay，先做实际入口/退出联接和双成本订单重跑；无结构证据不调缓冲邻值。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path3_stable_weekly_lowvol`、`hkconnect_path3_theme_fast_weekly_buffered`。

```sh
# NOT RUN；以下只作精确恢复/补缺，不计新增实验。
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol,hkconnect_path3_theme_fast_weekly_buffered
```

### 下一轮 focus 提示

`weekly_turnover_reduction`：下一轮固定周频lowvol与buffered主题，核验换手是否来自入口替换或风险overlay，先做实际入口/退出联接和双成本订单重跑；无结构证据不调缓冲邻值。 相同截止/窗口/成本比较；涉及未实现结构先写实现与验收，不把当前恢复命令冒充新实验。支持/否定：中窗CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即不得晋级；若仅个股/单阶段贡献支持，保留观察，重复无改善停止。下一步诊断输入的恢复命令：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_lowvol,hkconnect_path3_theme_fast_weekly_buffered
```

### Focus 候选池

本轮不扩active；以下既有候选按focus执行对应信号/风险/成本诊断。规划中的质量防守腿/冻结订单约束尚未实现，不能直接调用不存在ID。
- `weekly_turnover_reduction`：`hkconnect_path3_stable_weekly_lowvol`、`hkconnect_path3_theme_fast_weekly_buffered`；验证任务：下一轮固定周频lowvol与buffered主题，核验换手是否来自入口替换或风险overlay，先做实际入口/退出联接和双成本订单重跑；无结构证据不调缓冲邻值。
- `weekly_defensive_overlay`：`hkconnect_path3_stable_weekly_lowvol`、`hkconnect_path3_theme_fast_weekly_buffered`；验证任务：下一轮固定周频lowvol与buffered主题，核验换手是否来自入口替换或风险overlay，先做实际入口/退出联接和双成本订单重跑；无结构证据不调缓冲邻值。
- `cost_stress`：`hkconnect_path3_stable_weekly_lowvol`、`hkconnect_path3_theme_fast_weekly_buffered`；验证任务：下一轮固定周频lowvol与buffered主题，核验换手是否来自入口替换或风险overlay，先做实际入口/退出联接和双成本订单重跑；无结构证据不调缓冲邻值。

没有新active/evict；reject停止同形扩参并保留历史；HK entry10和A3 hold0仍archive。正式window winner/robust/tracked角色不变。

## 2026-12-31 本轮记录 · hkconnect_path3

### 上一轮候选与结果摘要

`hkconnect_path3_theme_fast_weekly_buffered` **reject**；同窗口scorecard含CAGR/Sharpe/MaxDD/turnover及差值。 本轮兑现/调整：快主题周频2020 CAGR-3.03pp、DD恶化35.54pp，年换手多约2830pp，reject；费用净对数代价0.11866占总缺口0.18976约62.5%，仍有非费用部分。停止缓冲/频率邻值，先同目标集合双成本完整成交诊断。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_stable_weekly_lowvol`。以下为真实隔离实验；复现前改用新唯一output-dir，保留本轮快照。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --capture-selection --only-strategy-ids hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_stable_weekly_lowvol --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-30 --output-dir results/research/iteration_20261231_01/hkconnect_path3_reproduction
```

### 下一轮 focus 提示

`weekly_turnover_reduction`：快主题周频2020 CAGR-3.03pp、DD恶化35.54pp，年换手多约2830pp，reject；费用净对数代价0.11866占总缺口0.18976约62.5%，仍有非费用部分。停止缓冲/频率邻值，先同目标集合双成本完整成交诊断。 先固定截止/窗口/成本/可见性，再验证；CAGR损失>3pp、DD恶化>5pp或Sharpe下降>0.3不得晋级。未实现机制先实现PIT/同目标集合/资金/NAV验收，不创建虚构可执行ID。无独立OOS/成本/容量证据最多keep_watch；连续三轮无信息增量停止邻值扩参。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_stable_weekly_lowvol`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `weekly_defensive_overlay`：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_stable_weekly_lowvol`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `cost_stress`：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_stable_weekly_lowvol`；固定此二者做该focus的机制诊断，非新增相邻参数授权。

完整证据：`results/research/iteration_20261231_01/scorecard.json`、`path_inventory.json`。无新增active/evict/archive；reject停止同形搜索并保留历史定义。

## 2027-01-01 本轮记录 · hkconnect_path3 · 20270101_01

### 上一轮候选与结果摘要

上轮状态RUN，最后有效实跑2026-12-31。 上轮候选/参照`hkconnect_path3_theme_fast_weekly_buffered` / `hkconnect_path3_stable_weekly_lowvol`，判定`reject`；关键证据与原待办：快主题周频2020 CAGR-3.03pp、DD恶化35.54pp，年换手多约2830pp，reject；费用净对数代价0.11866占总缺口0.18976约62.5%，仍有非费用部分。停止缓冲/频率邻值，先同目标集合双成本完整成交诊断。 本轮 **NOT RUN / NOT RUN**。本轮预算用于国产AI风险校准、A5事件与HK4/6配权结构，未实现该路径新机制；保留下一实现任务，不以同步充数。 原始数据、scorecard及相对上轮调整见本轮报告；历史定义不删除。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_stable_weekly_lowvol`。下列为本轮诊断/补缺或未运行的恢复输入命令，不充作探索。复现前复制本轮脚本及冻结配置至新的唯一运行目录并调整输出路径，不覆盖冻结证据。HK新ID仅在隔离runner内存注册，不能直接传正式backtest入口。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --capture-selection --only-strategy-ids hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_stable_weekly_lowvol --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-31 --output-dir results/research/iteration_20261231_01/hkconnect_path3_reproduction
```

### 下一轮 focus 提示

`weekly_defensive_overlay`：快主题周频2020 CAGR-3.03pp、DD恶化35.54pp，年换手多约2830pp，reject；费用净对数代价0.11866占总缺口0.18976约62.5%，仍有非费用部分。停止缓冲/频率邻值，先同目标集合双成本完整成交诊断。 未实现候选先完成实现和验收，candidate_id=null，不编造命令。2020/2023 CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即禁止晋级；新机制的预登记支持条件未达到也不算支持。缺独立OOS/完整费用/容量最多观察，连续3轮无实质改善停止相邻扩参。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_stable_weekly_lowvol`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `weekly_defensive_overlay`：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_stable_weekly_lowvol`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `cost_stress`：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_stable_weekly_lowvol`；以此二者做明确机制诊断/参照，不授权邻值扫参。

证据：`results/research/iteration_20270101_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270101.md`。正式active/evict/archive新增均0；HK5无效干预仅归档本轮研究定义，不改正式弱观察位。

## 2027-01-02 本轮记录 · hkconnect_path3 · 20270102_01

### 上一轮候选与结果摘要

上轮候选/参照`hkconnect_path3_theme_fast_weekly_buffered` / `hkconnect_path3_stable_weekly_lowvol`，状态NOT RUN、判定NOT RUN，证据`results/research/iteration_20270101_01/scorecard.json`。 本轮**NOT RUN / NOT RUN**。本轮优先三线新假设与逾期A3/HK5联接；未分配新机制回测，既有方向维持停止/待实现，不能用同步/旧窗口充配额。 同截止关键指标与差值见本轮scorecard；未跑不覆盖原结论。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_stable_weekly_lowvol`。以下仅补缺或NOT RUN的精确恢复输入，不计新实验；复现前复制runner至新唯一目录并调整输出，保留本轮冻结证据；归档ID仅诊断，不恢复active。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --capture-selection --only-strategy-ids hkconnect_path3_theme_fast_weekly_buffered,hkconnect_path3_stable_weekly_lowvol --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-31 --output-dir results/research/iteration_20261231_01/hkconnect_path3_reproduction
```

### 下一轮 focus 提示

`weekly_defensive_overlay`：快主题周频2020 CAGR-3.03pp、DD恶化35.54pp，年换手多约2830pp，reject；费用净对数代价0.11866占总缺口0.18976约62.5%，仍有非费用部分。停止缓冲/频率邻值，先同目标集合双成本完整成交诊断。 相比上轮：该路径本轮未推进，继续而非假称落实；下一轮按逾期排序。 未实现ID保持null。中窗CAGR下降>3pp、DD恶化>5pp或Sharpe下降>0.3不得promote，独立OOS/费用/容量缺失最多观察。

### Focus 候选池

- `weekly_turnover_reduction`：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_stable_weekly_lowvol`；只用于明确机制诊断，不授权邻值扩参。
- `weekly_defensive_overlay`：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_stable_weekly_lowvol`；只用于明确机制诊断，不授权邻值扩参。
- `cost_stress`：`hkconnect_path3_theme_fast_weekly_buffered`、`hkconnect_path3_stable_weekly_lowvol`；只用于明确机制诊断，不授权邻值扩参。

证据：`results/research/iteration_20270102_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270102.md`。新增正式active/evict/archive均0；旧归档状态保持，历史快照保留。
