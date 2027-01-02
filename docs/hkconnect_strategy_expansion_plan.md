# 沪港通策略空间扩展计划

## 2026-10-13T01:29:50.071355+08:00 hkconnect_path4

### 上一轮候选与结果摘要

上轮记录：[{"candidate_id": "hkconnect_path4_mechanism_20261008_manual", "decision": "robust_observation", "evidence": "results/research/a_share/research_iteration_scorecard_20261009.json", "key_delta": {"since_2020_01": {}, "since_2023_01": {}}}]；最近三轮证据见10/09、10/10、10/12 scorecard。当前参照 `hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。 五窗当前CAGR：since_2017_01 7.81%（2026-10-12）, since_2020_01 7.57%（2026-10-12）, since_2023_01 10.80%（2026-10-12）, since_2025_01 19.86%（2026-10-12）, since_2026_01 -2.50%（2026-10-12）。进入观察位，不是强稳定 winner。

### 本轮候选 ID 与命令

冻结v47与mechanism，检查2026负收益是否集中在risk-on股票；观察位不晋级。

未实跑原因：三轮相邻扩参已停止；本轮优先兑现实际贡献验收与池口径修复，尚无预登记新结构理由。未耗尽整日预算，未达缩量目标。

条件回放（本轮未执行，诊断有新依据后才运行）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality
```

### 下一轮 focus 提示

冻结v47与mechanism，检查2026负收益是否集中在risk-on股票；观察位不晋级。

第一条可执行命令：

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality'"'"'); print(pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality__since_2023_01/annual_returns.csv'"'"').to_string(index=False))'
```

### Focus 候选池

explore保留历史，active不扩张；reject/archive只作显式冻结诊断，不因rotation复活常规刷新。

- `quality_momentum`：`hkconnect_path4_mechanism_20261008_manual`, `hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；仅在该focus有可证伪新证据时探索。
- `liquidity_momentum`：`hkconnect_path4_mechanism_20261008_manual`, `hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；仅在该focus有可证伪新证据时探索。
- `ytd_guard`：`hkconnect_path4_mechanism_20261008_manual`, `hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；仅在该focus有可证伪新证据时探索。

证据：`results/research/a_share/research_iteration_scorecard_20261013.json`；未执行回放、历史复核和同步均不冒充新增。

## 2026-10-13T01:29:50.071355+08:00 hkconnect_path5

### 上一轮候选与结果摘要

上轮记录：[{"candidate_id": "hkconnect_path5_mechanism_20261008_manual", "decision": "reject", "evidence": "results/research/a_share/research_iteration_scorecard_20261009.json", "key_delta": {"since_2020_01": {}, "since_2023_01": {}}}]；最近三轮证据见10/09、10/10、10/12 scorecard。当前参照 `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。 五窗当前CAGR：since_2017_01 4.38%（2026-10-12）, since_2020_01 3.39%（2026-10-12）, since_2023_01 3.86%（2026-10-12）, since_2025_01 6.34%（2026-10-12）, since_2026_01 -6.71%（2026-10-12）。进入观察位，不是强稳定 winner。

### 本轮候选 ID 与命令

冻结frozen_shape与满额mechanism，核对risk-on gross损失/实际股票仓位；维持停止补cap修复假设。

未实跑原因：三轮相邻扩参已停止；本轮优先兑现实际贡献验收与池口径修复，尚无预登记新结构理由。未耗尽整日预算，未达缩量目标。

条件回放（本轮未执行，诊断有新依据后才运行）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907
```

### 下一轮 focus 提示

冻结frozen_shape与满额mechanism，核对risk-on gross损失/实际股票仓位；维持停止补cap修复假设。

第一条可执行命令：

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907'"'"'); print(pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907__since_2023_01/annual_returns.csv'"'"').to_string(index=False))'
```

### Focus 候选池

explore保留历史，active不扩张；reject/archive只作显式冻结诊断，不因rotation复活常规刷新。

- `pullback_definition`：`hkconnect_path5_mechanism_20261008_manual`, `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；仅在该focus有可证伪新证据时探索。
- `retest_confirmation`：`hkconnect_path5_mechanism_20261008_manual`, `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；仅在该focus有可证伪新证据时探索。
- `pause_or_redesign`：`hkconnect_path5_mechanism_20261008_manual`, `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；仅在该focus有可证伪新证据时探索。

证据：`results/research/a_share/research_iteration_scorecard_20261013.json`；未执行回放、历史复核和同步均不冒充新增。

## 2026-10-13T01:29:50.071355+08:00 hkconnect_path6

### 上一轮候选与结果摘要

上轮记录：[{"candidate_id": "hkconnect_path6_mechanism_20261008_manual", "decision": "reject", "evidence": "results/research/a_share/research_iteration_scorecard_20261009.json", "key_delta": {"since_2020_01": {}, "since_2023_01": {}}}]；最近三轮证据见10/09、10/10、10/12 scorecard。当前参照 `hkconnect_path6_lowvol_hold18_20261008`。 五窗当前CAGR：since_2017_01 13.78%（2026-10-12）, since_2020_01 13.91%（2026-10-12）, since_2023_01 21.50%（2026-10-12）, since_2025_01 21.95%（2026-10-12）, since_2026_01 8.00%（2026-10-12）。

### 本轮候选 ID 与命令

冻结lowvol_hold18与mechanism，监控2017、中窗回撤以及集中度/换手，不相邻hold搜索。

未实跑原因：三轮相邻扩参已停止；本轮优先兑现实际贡献验收与池口径修复，尚无预登记新结构理由。未耗尽整日预算，未达缩量目标。

条件回放（本轮未执行，诊断有新依据后才运行）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008
```

### 下一轮 focus 提示

冻结lowvol_hold18与mechanism，监控2017、中窗回撤以及集中度/换手，不相邻hold搜索。

第一条可执行命令：

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path6_lowvol_hold18_20261008'"'"'); print(pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path6_lowvol_hold18_20261008__since_2023_01/annual_returns.csv'"'"').to_string(index=False))'
```

### Focus 候选池

explore保留历史，active不扩张；reject/archive只作显式冻结诊断，不因rotation复活常规刷新。

- `large_liquid_core`：`hkconnect_path6_mechanism_20261008_manual`, `hkconnect_path6_lowvol_hold18_20261008`；仅在该focus有可证伪新证据时探索。
- `lowvol_liquid_core`：`hkconnect_path6_mechanism_20261008_manual`, `hkconnect_path6_lowvol_hold18_20261008`；仅在该focus有可证伪新证据时探索。
- `capacity_cost`：`hkconnect_path6_mechanism_20261008_manual`, `hkconnect_path6_lowvol_hold18_20261008`；仅在该focus有可证伪新证据时探索。

证据：`results/research/a_share/research_iteration_scorecard_20261013.json`；未执行回放、历史复核和同步均不冒充新增。

## 2026-10-13T01:29:50.071355+08:00 hkconnect_path7

### 上一轮候选与结果摘要

上轮记录：[{"candidate_id": "hkconnect_path7_mechanism_20261008_manual", "decision": "robust_observation", "evidence": "results/research/a_share/research_iteration_scorecard_20261009.json", "key_delta": {"since_2020_01": {}, "since_2023_01": {}}}]；最近三轮证据见10/09、10/10、10/12 scorecard。当前参照 `hkconnect_path7_defensive_cap08_20261004`。 五窗当前CAGR：since_2017_01 12.33%（2026-10-12）, since_2020_01 12.24%（2026-10-12）, since_2023_01 17.62%（2026-10-12）, since_2025_01 21.04%（2026-10-12）, since_2026_01 1.62%（2026-10-12）。

### 本轮候选 ID 与命令

冻结cap08与v7，先核对2026正收益来源与风险敞口；不照抄旧v7负收益标签，不相邻cap搜索。

未实跑原因：三轮相邻扩参已停止；本轮优先兑现实际贡献验收与池口径修复，尚无预登记新结构理由。未耗尽整日预算，未达缩量目标。

条件回放（本轮未执行，诊断有新依据后才运行）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_defensive_cap08_20261004
```

### 下一轮 focus 提示

冻结cap08与v7，先核对2026正收益来源与风险敞口；不照抄旧v7负收益标签，不相邻cap搜索。

第一条可执行命令：

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path7_defensive_cap08_20261004'"'"'); print(pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path7_defensive_cap08_20261004__since_2023_01/annual_returns.csv'"'"').to_string(index=False))'
```

### Focus 候选池

explore保留历史，active不扩张；reject/archive只作显式冻结诊断，不因rotation复活常规刷新。

- `barbell_sleeve_structure`：`hkconnect_path7_mechanism_20261008_manual`, `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`, `hkconnect_path7_defensive_cap08_20261004`；仅在该focus有可证伪新证据时探索。
- `biweekly_barbell`：`hkconnect_path7_mechanism_20261008_manual`, `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`, `hkconnect_path7_defensive_cap08_20261004`；仅在该focus有可证伪新证据时探索。
- `turnover_control`：`hkconnect_path7_mechanism_20261008_manual`, `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`, `hkconnect_path7_defensive_cap08_20261004`；仅在该focus有可证伪新证据时探索。

证据：`results/research/a_share/research_iteration_scorecard_20261013.json`；未执行回放、历史复核和同步均不冒充新增。


## 2026-10-12T01:22:55.151898+08:00 沪港通 Path4（quality / liquidity momentum）

### 上一轮候选与结果摘要

`hkconnect_path4_mechanism_20261008_manual` robust_observation。10/10未实跑的路径仍引用10/09历史证据，不计本轮实验。

### 本轮候选 ID 与命令

未新增/确认回测：同10/09周末端点未增加；既有相邻机制已停止，本轮先完成两项承诺及阶段诊断，尚无通过预登记的新结构理由。不是coverage耗尽全天。

候选设计：冻结v47与mechanism，检查2026负收益是否集中在risk-on股票；观察位不晋级。

冻结配置条件回放（本轮未执行；Path5为已执行事件成熟度复核）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality
```

正式window winner/robust/tracked身份未变；无新active/evict/archive，新HK仅隔离runner进程定义。历史快照保留。

### 下一轮 focus 提示

冻结v47与mechanism，检查2026负收益是否集中在risk-on股票；观察位不晋级。

下一轮第一条可执行命令（诊断或精确补缺；固定端点无新假设不重复回测）：

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality'"'"'); print(pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality__since_2023_01/annual_returns.csv'"'"').to_string(index=False))'
```

### Focus 候选池

explore保留历史/诊断定义；active/watchlist不增加。已reject配置仅作冻结归因对照，不能因轮换复活。

- `quality_momentum`：`hkconnect_path4_mechanism_20261008_manual`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `liquidity_momentum`：`hkconnect_path4_mechanism_20261008_manual`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `ytd_guard`：`hkconnect_path4_mechanism_20261008_manual`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。

证据：`results/research/a_share/research_iteration_scorecard_20261012.json`；历史阶段诊断单列，不计新回测。

## 2026-10-12T01:22:55.151898+08:00 沪港通 Path5（breakout retest / pullback continuation）

### 上一轮候选与结果摘要

`hkconnect_path5_mechanism_20261008_manual` reject。10/10未实跑的路径仍引用10/09历史证据，不计本轮实验。

### 本轮候选 ID 与命令

未新增/确认回测：同10/09周末端点未增加；既有相邻机制已停止，本轮先完成两项承诺及阶段诊断，尚无通过预登记的新结构理由。不是coverage耗尽全天。

候选设计：冻结frozen_shape与满额mechanism，核对risk-on gross损失/实际股票仓位；维持停止补cap修复假设。

冻结配置条件回放（本轮未执行；Path5为已执行事件成熟度复核）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907
```

正式window winner/robust/tracked身份未变；无新active/evict/archive，新HK仅隔离runner进程定义。历史快照保留。

### 下一轮 focus 提示

冻结frozen_shape与满额mechanism，核对risk-on gross损失/实际股票仓位；维持停止补cap修复假设。

下一轮第一条可执行命令（诊断或精确补缺；固定端点无新假设不重复回测）：

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907'"'"'); print(pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907__since_2023_01/annual_returns.csv'"'"').to_string(index=False))'
```

### Focus 候选池

explore保留历史/诊断定义；active/watchlist不增加。已reject配置仅作冻结归因对照，不能因轮换复活。

- `pullback_definition`：`hkconnect_path5_mechanism_20261008_manual`、`hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `retest_confirmation`：`hkconnect_path5_mechanism_20261008_manual`、`hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `pause_or_redesign`：`hkconnect_path5_mechanism_20261008_manual`、`hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。

证据：`results/research/a_share/research_iteration_scorecard_20261012.json`；历史阶段诊断单列，不计新回测。

## 2026-10-12T01:22:55.151898+08:00 沪港通 Path6（large liquid core）

### 上一轮候选与结果摘要

`hkconnect_path6_mechanism_20261008_manual` reject。10/10未实跑的路径仍引用10/09历史证据，不计本轮实验。

### 本轮候选 ID 与命令

未新增/确认回测：同10/09周末端点未增加；既有相邻机制已停止，本轮先完成两项承诺及阶段诊断，尚无通过预登记的新结构理由。不是coverage耗尽全天。

候选设计：冻结lowvol_hold18与mechanism，监控2017、中窗回撤以及集中度/换手，不相邻hold搜索。

冻结配置条件回放（本轮未执行；Path5为已执行事件成熟度复核）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008
```

正式window winner/robust/tracked身份未变；无新active/evict/archive，新HK仅隔离runner进程定义。历史快照保留。

### 下一轮 focus 提示

冻结lowvol_hold18与mechanism，监控2017、中窗回撤以及集中度/换手，不相邻hold搜索。

下一轮第一条可执行命令（诊断或精确补缺；固定端点无新假设不重复回测）：

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path6_lowvol_hold18_20261008'"'"'); print(pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path6_lowvol_hold18_20261008__since_2023_01/annual_returns.csv'"'"').to_string(index=False))'
```

### Focus 候选池

explore保留历史/诊断定义；active/watchlist不增加。已reject配置仅作冻结归因对照，不能因轮换复活。

- `large_liquid_core`：`hkconnect_path6_mechanism_20261008_manual`、`hkconnect_path6_lowvol_hold18_20261008`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `lowvol_liquid_core`：`hkconnect_path6_mechanism_20261008_manual`、`hkconnect_path6_lowvol_hold18_20261008`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `capacity_cost`：`hkconnect_path6_mechanism_20261008_manual`、`hkconnect_path6_lowvol_hold18_20261008`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。

证据：`results/research/a_share/research_iteration_scorecard_20261012.json`；历史阶段诊断单列，不计新回测。

## 2026-10-12T01:22:55.151898+08:00 沪港通 Path7（barbell quality growth）

### 上一轮候选与结果摘要

`hkconnect_path7_mechanism_20261008_manual` robust_observation。10/10未实跑的路径仍引用10/09历史证据，不计本轮实验。

### 本轮候选 ID 与命令

未新增/确认回测：同10/09周末端点未增加；既有相邻机制已停止，本轮先完成两项承诺及阶段诊断，尚无通过预登记的新结构理由。不是coverage耗尽全天。

候选设计：冻结cap08与v7，先核对2026正收益来源与风险敞口；不照抄旧v7负收益标签，不相邻cap搜索。

冻结配置条件回放（本轮未执行；Path5为已执行事件成熟度复核）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_defensive_cap08_20261004
```

正式window winner/robust/tracked身份未变；无新active/evict/archive，新HK仅隔离runner进程定义。历史快照保留。

### 下一轮 focus 提示

冻结cap08与v7，先核对2026正收益来源与风险敞口；不照抄旧v7负收益标签，不相邻cap搜索。

下一轮第一条可执行命令（诊断或精确补缺；固定端点无新假设不重复回测）：

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path7_defensive_cap08_20261004'"'"'); print(pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path7_defensive_cap08_20261004__since_2023_01/annual_returns.csv'"'"').to_string(index=False))'
```

### Focus 候选池

explore保留历史/诊断定义；active/watchlist不增加。已reject配置仅作冻结归因对照，不能因轮换复活。

- `barbell_sleeve_structure`：`hkconnect_path7_mechanism_20261008_manual`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_defensive_cap08_20261004`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `biweekly_barbell`：`hkconnect_path7_mechanism_20261008_manual`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_defensive_cap08_20261004`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `turnover_control`：`hkconnect_path7_mechanism_20261008_manual`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_defensive_cap08_20261004`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。

证据：`results/research/a_share/research_iteration_scorecard_20261012.json`；历史阶段诊断单列，不计新回测。

## 2026-10-10T01:20:51.572988+08:00 沪港通 Path4（quality / liquidity momentum）

### 上一轮候选与结果摘要

`hkconnect_path4_mechanism_20261008_manual` robust_observation。按真实scorecard判定；旧plan顶部的手动轮reject标签不覆盖10/09资金修复后结论。

### 本轮候选 ID 与命令

未实跑原因：按连续三轮停止规则暂停旧相邻扩参；本轮优先落实Path2传导/配权机制诊断，未发现有依据的新结构，不为配额复跑已否定形态。coverage仍block但没有声称耗尽整日日更窗口。 候选设计：冻结原机制对照与当前正式robust；先看年度/成本收益归因，有可证伪的新阶段或成本依据再确认，停止旧相邻hold/cap参数。

条件确认命令（本轮未执行）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality
```

### 下一轮 focus 提示

guard focus `quality_momentum`；冻结原机制对照与当前正式robust；先看年度/成本收益归因，有可证伪的新阶段或成本依据再确认，停止旧相邻hold/cap参数。

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality'"'"'); d=pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality__since_2023_01/annual_returns.csv'"'"'); print(d.to_string(index=False))'
```

晋级禁止使用未齐窗口；固定端点无新假设不重复回测。无新active/evict/archive。

### Focus 候选池

两层口径：explore保留诊断定义，active/watchlist不增加。下列为具体冻结诊断对照；已reject配置仅作机制归因/成本敏感性基线，不能复活为新候选。未实现候选先做实现验收。

- `quality_momentum`：`hkconnect_path4_mechanism_20261008_manual`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；先验该focus的信号/状态/成本来源。
- `liquidity_momentum`：`hkconnect_path4_mechanism_20261008_manual`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；先验该focus的信号/状态/成本来源。
- `ytd_guard`：`hkconnect_path4_mechanism_20261008_manual`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；先验该focus的信号/状态/成本来源。

## 2026-10-10T01:20:51.572988+08:00 沪港通 Path5（breakout retest / pullback continuation）

### 上一轮候选与结果摘要

`hkconnect_path5_mechanism_20261008_manual` reject。按真实scorecard判定；旧plan顶部的手动轮reject标签不覆盖10/09资金修复后结论。

### 本轮候选 ID 与命令

未实跑原因：按连续三轮停止规则暂停旧相邻扩参；本轮优先落实Path2传导/配权机制诊断，未发现有依据的新结构，不为配额复跑已否定形态。coverage仍block但没有声称耗尽整日日更窗口。 候选设计：冻结原机制对照与当前正式robust；先看年度/成本收益归因，有可证伪的新阶段或成本依据再确认，停止旧相邻hold/cap参数。

条件确认命令（本轮未执行）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907
```

### 下一轮 focus 提示

guard focus `pullback_definition`；冻结原机制对照与当前正式robust；先看年度/成本收益归因，有可证伪的新阶段或成本依据再确认，停止旧相邻hold/cap参数。

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907'"'"'); d=pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907__since_2023_01/annual_returns.csv'"'"'); print(d.to_string(index=False))'
```

晋级禁止使用未齐窗口；固定端点无新假设不重复回测。无新active/evict/archive。

### Focus 候选池

两层口径：explore保留诊断定义，active/watchlist不增加。下列为具体冻结诊断对照；已reject配置仅作机制归因/成本敏感性基线，不能复活为新候选。未实现候选先做实现验收。

- `pullback_definition`：`hkconnect_path5_mechanism_20261008_manual`、`hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；先验该focus的信号/状态/成本来源。
- `retest_confirmation`：`hkconnect_path5_mechanism_20261008_manual`、`hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；先验该focus的信号/状态/成本来源。
- `pause_or_redesign`：`hkconnect_path5_mechanism_20261008_manual`、`hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；先验该focus的信号/状态/成本来源。

## 2026-10-10T01:20:51.572988+08:00 沪港通 Path6（large liquid core）

### 上一轮候选与结果摘要

`hkconnect_path6_mechanism_20261008_manual` reject。按真实scorecard判定；旧plan顶部的手动轮reject标签不覆盖10/09资金修复后结论。

### 本轮候选 ID 与命令

未实跑原因：按连续三轮停止规则暂停旧相邻扩参；本轮优先落实Path2传导/配权机制诊断，未发现有依据的新结构，不为配额复跑已否定形态。coverage仍block但没有声称耗尽整日日更窗口。 候选设计：冻结原机制对照与当前正式robust；先看年度/成本收益归因，有可证伪的新阶段或成本依据再确认，停止旧相邻hold/cap参数。

条件确认命令（本轮未执行）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008
```

### 下一轮 focus 提示

guard focus `large_liquid_core`；冻结原机制对照与当前正式robust；先看年度/成本收益归因，有可证伪的新阶段或成本依据再确认，停止旧相邻hold/cap参数。

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path6_lowvol_hold18_20261008'"'"'); d=pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path6_lowvol_hold18_20261008__since_2023_01/annual_returns.csv'"'"'); print(d.to_string(index=False))'
```

晋级禁止使用未齐窗口；固定端点无新假设不重复回测。无新active/evict/archive。

### Focus 候选池

两层口径：explore保留诊断定义，active/watchlist不增加。下列为具体冻结诊断对照；已reject配置仅作机制归因/成本敏感性基线，不能复活为新候选。未实现候选先做实现验收。

- `large_liquid_core`：`hkconnect_path6_mechanism_20261008_manual`、`hkconnect_path6_lowvol_hold18_20261008`；先验该focus的信号/状态/成本来源。
- `lowvol_liquid_core`：`hkconnect_path6_mechanism_20261008_manual`、`hkconnect_path6_lowvol_hold18_20261008`；先验该focus的信号/状态/成本来源。
- `capacity_cost`：`hkconnect_path6_mechanism_20261008_manual`、`hkconnect_path6_lowvol_hold18_20261008`；先验该focus的信号/状态/成本来源。

## 2026-10-10T01:20:51.572988+08:00 沪港通 Path7（barbell quality growth）

### 上一轮候选与结果摘要

`hkconnect_path7_mechanism_20261008_manual` robust_observation。按真实scorecard判定；旧plan顶部的手动轮reject标签不覆盖10/09资金修复后结论。

### 本轮候选 ID 与命令

未实跑原因：按连续三轮停止规则暂停旧相邻扩参；本轮优先落实Path2传导/配权机制诊断，未发现有依据的新结构，不为配额复跑已否定形态。coverage仍block但没有声称耗尽整日日更窗口。 候选设计：冻结原机制对照与当前正式robust；先看年度/成本收益归因，有可证伪的新阶段或成本依据再确认，停止旧相邻hold/cap参数。

条件确认命令（本轮未执行）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_defensive_cap08_20261004
```

### 下一轮 focus 提示

guard focus `barbell_sleeve_structure`；冻结原机制对照与当前正式robust；先看年度/成本收益归因，有可证伪的新阶段或成本依据再确认，停止旧相邻hold/cap参数。

```sh
.venv/bin/python -c 'import pandas as pd; print('"'"'hkconnect_path7_defensive_cap08_20261004'"'"'); d=pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path7_defensive_cap08_20261004__since_2023_01/annual_returns.csv'"'"'); print(d.to_string(index=False))'
```

晋级禁止使用未齐窗口；固定端点无新假设不重复回测。无新active/evict/archive。

### Focus 候选池

两层口径：explore保留诊断定义，active/watchlist不增加。下列为具体冻结诊断对照；已reject配置仅作机制归因/成本敏感性基线，不能复活为新候选。未实现候选先做实现验收。

- `barbell_sleeve_structure`：`hkconnect_path7_mechanism_20261008_manual`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_defensive_cap08_20261004`；先验该focus的信号/状态/成本来源。
- `biweekly_barbell`：`hkconnect_path7_mechanism_20261008_manual`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_defensive_cap08_20261004`；先验该focus的信号/状态/成本来源。
- `turnover_control`：`hkconnect_path7_mechanism_20261008_manual`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_defensive_cap08_20261004`；先验该focus的信号/状态/成本来源。

## 2026-10-09 资金修复后机制确认 2026-10-09T02:49:05.774972+08:00

### 上一轮候选与结果摘要

- `hkconnect_path4_mechanism_20261008_manual`：reject；此前资金约束阻断，收益差只诊断；本轮同配置资金修复后验证，详情见20261008_manual与本轮scorecard。
- `hkconnect_path5_mechanism_20261008_manual`：reject；此前资金约束阻断，收益差只诊断；本轮同配置资金修复后验证，详情见20261008_manual与本轮scorecard。
- `hkconnect_path6_mechanism_20261008_manual`：reject；此前资金约束阻断，收益差只诊断；本轮同配置资金修复后验证，详情见20261008_manual与本轮scorecard。
- `hkconnect_path7_mechanism_20261008_manual`：reject；此前资金约束阻断，收益差只诊断；本轮同配置资金修复后验证，详情见20261008_manual与本轮scorecard。

### 本轮候选 ID 与命令

- `hkconnect_path4_mechanism_20261008_manual`：corrected_engine_parameter_confirmation；robust_observation；2020/2023 CAGR差 +0.14/-2.19pp；相对正式参照有部分收益/防守增量，尚未确认全部预登记条件。 当前引擎数值未达到预登记统计条件。 进入观察位，不是强稳定 winner。
```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_mechanism_20261008_manual,hkconnect_path1_biweekly_hybrid,hkconnect_path2_mechanism_20261008_manual,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7
```

- `hkconnect_path5_mechanism_20261008_manual`：corrected_engine_parameter_confirmation；reject；2020/2023 CAGR差 +4.34/+4.43pp；中窗正式参照护栏失守。 当前引擎数值未达到预登记统计条件。
```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_mechanism_20261008_manual,hkconnect_path1_biweekly_hybrid,hkconnect_path2_mechanism_20261008_manual,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7
```

- `hkconnect_path6_mechanism_20261008_manual`：corrected_engine_parameter_confirmation；reject；2020/2023 CAGR差 -0.67/-1.10pp；未形成可验证的关键指标增量。 当前引擎数值未达到预登记统计条件。
```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_mechanism_20261008_manual,hkconnect_path1_biweekly_hybrid,hkconnect_path2_mechanism_20261008_manual,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7
```

- `hkconnect_path7_mechanism_20261008_manual`：corrected_engine_parameter_confirmation；robust_observation；2020/2023 CAGR差 +0.17/-0.63pp；相对正式参照有部分收益/防守增量，尚未确认全部预登记条件。 当前引擎数值未达到预登记统计条件。 进入观察位，不是强稳定 winner。
```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_mechanism_20261008_manual,hkconnect_path1_biweekly_hybrid,hkconnect_path2_mechanism_20261008_manual,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7
```

### 下一轮 focus 提示与第一条命令

- 正式robust `hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality` 的2026 CAGR -5.02%；进入观察位，不是强稳定winner。
- hkconnect_path4 focus `quality_momentum`：只在新增有效交易日或明确成本/归因假设时执行；相同配置/缓存/截止日不重复凑实验。停止邻近持仓、谨慎仓位或cap扩参。 当前正式身份保持；指标/详情更新；无新增active或evict。
```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality
```

- 正式robust `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907` 的2026 CAGR -7.36%；进入观察位，不是强稳定winner。
- hkconnect_path5 focus `pullback_definition`：只在新增有效交易日或明确成本/归因假设时执行；相同配置/缓存/截止日不重复凑实验。停止邻近持仓、谨慎仓位或cap扩参。 当前正式身份保持；指标/详情更新；无新增active或evict。
```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907
```

- hkconnect_path6 focus `large_liquid_core`：只在新增有效交易日或明确成本/归因假设时执行；相同配置/缓存/截止日不重复凑实验。停止邻近持仓、谨慎仓位或cap扩参。 当前正式身份保持；指标/详情更新；无新增active或evict。
```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008
```

- 正式robust `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7` 的2026 CAGR -2.23%；进入观察位，不是强稳定winner。
- hkconnect_path7 focus `barbell_sleeve_structure`：只在新增有效交易日或明确成本/归因假设时执行；相同配置/缓存/截止日不重复凑实验。停止邻近持仓、谨慎仓位或cap扩参。 当前正式身份保持；指标/详情更新；无新增active或evict。
```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7
```

### Focus 候选池

旧扩参池保留为历史；本轮把各focus映射为两个具体冻结配置的机制/成本诊断对照，非继续相邻扩参。轮换时须先完成该focus的诊断验收；有新可证伪依据才设计下一项，不能为了配额复活reject。

- hkconnect_path4 `quality_momentum`：`hkconnect_path4_mechanism_20261008_manual`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path4 `liquidity_momentum`：`hkconnect_path4_mechanism_20261008_manual`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path4 `ytd_guard`：`hkconnect_path4_mechanism_20261008_manual`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path5 `pullback_definition`：`hkconnect_path5_mechanism_20261008_manual`、`hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path5 `retest_confirmation`：`hkconnect_path5_mechanism_20261008_manual`、`hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path5 `pause_or_redesign`：`hkconnect_path5_mechanism_20261008_manual`、`hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path6 `large_liquid_core`：`hkconnect_path6_mechanism_20261008_manual`、`hkconnect_path6_lowvol_hold18_20261008`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path6 `lowvol_liquid_core`：`hkconnect_path6_mechanism_20261008_manual`、`hkconnect_path6_lowvol_hold18_20261008`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path6 `capacity_cost`：`hkconnect_path6_mechanism_20261008_manual`、`hkconnect_path6_lowvol_hold18_20261008`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path7 `barbell_sleeve_structure`：`hkconnect_path7_mechanism_20261008_manual`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path7 `biweekly_barbell`：`hkconnect_path7_mechanism_20261008_manual`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。
- hkconnect_path7 `turnover_control`：`hkconnect_path7_mechanism_20261008_manual`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；按该focus分析信号、风险或成本差异；同窗资金有效后才决定继续。

证据与收轮反思见本轮报告和scorecard。

## 2026-10-08 手动反思轮：机制诊断与停止无效扩参

### 上一轮候选与结果摘要

- 沪港通 Path4：`hkconnect_path4_liquidity_hold14_20261008` reject。旧首命令取消/延后，原因是需要区分机制和执行混杂。
- 沪港通 Path5：`hkconnect_path5_pullback_hold28_20261008` reject。旧首命令取消/延后，原因是需要区分机制和执行混杂。
- 沪港通 Path6：`hkconnect_path6_lowvol_hold18_20261008` promote。旧首命令取消/延后，原因是需要区分机制和执行混杂。
- 沪港通 Path7：`hkconnect_path7_barbell_hold30_20261008` reject。旧首命令取消/延后，原因是需要区分机制和执行混杂。

### 本轮候选 ID 与命令

- `hkconnect_path4_mechanism_20261008_manual` reject；冻结path4_quality_momentum排序、持仓与风控，仅改变权重映射hybrid→signal；验证信号强度配权/市值混合的收益与换手贡献。 父策略假设支持=False；正式角色不变。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_mechanism_20261008_manual,hkconnect_path1_biweekly_hybrid,hkconnect_path2_mechanism_20261008_manual,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7
```

- `hkconnect_path5_mechanism_20261008_manual` reject；冻结回踩信号、32持仓和风险，仅将单票容量上限设为1/32；原32×1.2%=38.4%最高投入，验证低仓位是否掩盖信号而非继续调持仓。 父策略假设支持=False；正式角色不变。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_mechanism_20261008_manual,hkconnect_path1_biweekly_hybrid,hkconnect_path2_mechanism_20261008_manual,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7
```

- `hkconnect_path6_mechanism_20261008_manual` reject；冻结path6_large_liquid_core排序、持仓与风控，仅改变权重映射hybrid→base；验证信号强度配权/市值混合的收益与换手贡献。 父策略假设支持=False；正式角色不变。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_mechanism_20261008_manual,hkconnect_path1_biweekly_hybrid,hkconnect_path2_mechanism_20261008_manual,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7
```

- `hkconnect_path7_mechanism_20261008_manual` reject；冻结path7_barbell_quality_growth排序、持仓与风控，仅改变权重映射hybrid→signal；验证信号强度配权/市值混合的收益与换手贡献。 父策略假设支持=False；正式角色不变。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-08 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_mechanism_20261008_manual,hkconnect_path1_biweekly_hybrid,hkconnect_path2_mechanism_20261008_manual,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_mechanism_20261008_manual,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_mechanism_20261008_manual,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_mechanism_20261008_manual,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_mechanism_20261008_manual,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path7_mechanism_20261008_manual,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7
```


### 下一轮 focus 提示与第一条命令

- 沪港通 Path4：先执行机制/资金/成本归因，停止无依据的相邻扩参；任何新ID先实现并预登记支持/证伪条件。

```sh
.venv/bin/python -c 'import pandas as pd; d=pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path4_mechanism_20261008_manual__since_2023_01/turnover.csv'"'"'); print(d.groupby(d.get('"'"'event_type'"'"',pd.Series('"'"'rebalance'"'"',index=d.index))).two_way_turnover.agg(['"'"'count'"'"','"'"'sum'"'"','"'"'mean'"'"']))'
```

- 沪港通 Path5：先执行机制/资金/成本归因，停止无依据的相邻扩参；任何新ID先实现并预登记支持/证伪条件。

```sh
.venv/bin/python -c 'import pandas as pd; d=pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path5_mechanism_20261008_manual__since_2023_01/weights_history.csv'"'"'); print(d.groupby('"'"'date'"'"').weight.sum().describe()); print(d.groupby('"'"'date'"'"').target_total_exposure.first().describe())'
```

- 沪港通 Path6：先执行机制/资金/成本归因，停止无依据的相邻扩参；任何新ID先实现并预登记支持/证伪条件。

```sh
.venv/bin/python -c 'import pandas as pd; d=pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path6_mechanism_20261008_manual__since_2023_01/turnover.csv'"'"'); print(d.groupby(d.get('"'"'event_type'"'"',pd.Series('"'"'rebalance'"'"',index=d.index))).two_way_turnover.agg(['"'"'count'"'"','"'"'sum'"'"','"'"'mean'"'"']))'
```

- 沪港通 Path7：先执行机制/资金/成本归因，停止无依据的相邻扩参；任何新ID先实现并预登记支持/证伪条件。

```sh
.venv/bin/python -c 'import pandas as pd; d=pd.read_csv('"'"'results/backtests/hkconnect/hkconnect_path7_mechanism_20261008_manual__since_2023_01/turnover.csv'"'"'); print(d.groupby(d.get('"'"'event_type'"'"',pd.Series('"'"'rebalance'"'"',index=d.index))).two_way_turnover.agg(['"'"'count'"'"','"'"'sum'"'"','"'"'mean'"'"']))'
```

### Focus 候选池

既有focus池保留；本轮追加的是已实现的诊断对照池，不宣称诊断命令是新增回测。

- hkconnect_path4 `quality_momentum`：`hkconnect_path4_mechanism_20261008_manual`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；先归因后决定继续/停止，不默认扩大active池。
- hkconnect_path5 `pullback_definition`：`hkconnect_path5_mechanism_20261008_manual`、`hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；先归因后决定继续/停止，不默认扩大active池。
- hkconnect_path6 `large_liquid_core`：`hkconnect_path6_mechanism_20261008_manual`、`hkconnect_path6_lowvol_hold18_20261008`；先归因后决定继续/停止，不默认扩大active池。
- hkconnect_path7 `barbell_sleeve_structure`：`hkconnect_path7_mechanism_20261008_manual`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；先归因后决定继续/停止，不默认扩大active池。

反思与证据见 `docs/research_iteration_20261008.md` 手动轮与 `results/research/a_share/research_iteration_scorecard_20261008_manual.json`；新增预算12、coverage另计、正式身份冻结。


## 2026-10-08 迭代：12个真实新参数实验

### 上一轮候选与结果摘要

- hkconnect_path4：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter` reject; `hkconnect_path4_liquidity_entry13_20261007` reject。上轮完整指标见 research_iteration_scorecard_20261007.json。

- hkconnect_path5：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair` reject; `hkconnect_path5_frozen_caution12_20261007` reject。上轮完整指标见 research_iteration_scorecard_20261007.json。

- hkconnect_path6：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2` keep_watch; `hkconnect_path6_lowvol_caution78_20261007` reject。上轮完整指标见 research_iteration_scorecard_20261007.json。

- hkconnect_path7：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair` reject; `hkconnect_path7_defensive_caution58_20261007` reject。上轮完整指标见 research_iteration_scorecard_20261007.json。

### 本轮候选 ID 与命令

- `hkconnect_path4_liquidity_hold14_20261008`，new_parameter，`reject`。假设：相对当前robust只改流动动量持仓12→14只，检验弱路径分散化能否修复近窗。

- 参数变化：`{"max_holdings": {"candidate": 14, "reference": 12}}`。

- 2020/2023 CAGR差 -1.63/-1.10pp，MaxDD差 -0.24/-0.02pp；收益未形成可验证净改善且出现负CAGR，停止此形态扩参。 存在负CAGR窗口，不能视为强稳定winner。 假设验证支持：False。

- window winner/robust/tracked变化：False；保留观察条件；不扩大A股active池。

- `hkconnect_path5_pullback_hold28_20261008`，new_parameter，`reject`。假设：相对当前robust只改回踩持仓32→28只，检验低权重下仓位减少是否导致容量/收益不足。

- 参数变化：`{"max_holdings": {"candidate": 28, "reference": 32}}`。

- 2020/2023 CAGR差 -0.28/-0.79pp，MaxDD差 +1.71/-0.58pp；收益未形成可验证净改善且出现负CAGR，停止此形态扩参。 存在负CAGR窗口，不能视为强稳定winner。 假设验证支持：False。

- window winner/robust/tracked变化：False；保留观察条件；不扩大A股active池。

- `hkconnect_path6_lowvol_hold18_20261008`，new_parameter，`promote`。假设：相对当前robust只改低波核心持仓20→18只，检验核心集中带来的中窗收益与回撤代价。

- 参数变化：`{"max_holdings": {"candidate": 18, "reference": 20}}`。

- 2020/2023 CAGR差 +0.79/+1.72pp，MaxDD差 -0.08/-0.23pp；五窗净CAGR/Sharpe均增、换手与成本均降，五窗收益正，中窗稳定性通过；2017 MaxDD恶化0.98pp、2020/2023恶化0.08/0.23pp，风险代价小于1pp但需保留监测。真实窗口winner锚点四项ADJACENT_VALIDATION_THRESHOLDS通过，可进入正式robust晋级。 假设验证支持：True。

- window winner/robust/tracked变化：True；保留观察条件；不扩大A股active池。

- `hkconnect_path7_barbell_hold30_20261008`，new_parameter，`reject`。假设：相对当前robust只改杠铃持仓28→30只，检验分散化保住中窗收益与近窗防守。

- 参数变化：`{"max_holdings": {"candidate": 30, "reference": 28}}`。

- 2020/2023 CAGR差 -0.54/-0.71pp，MaxDD差 -0.45/-0.30pp；收益未形成可验证净改善且出现负CAGR，停止此形态扩参。 存在负CAGR窗口，不能视为强稳定winner。 假设验证支持：False。

- window winner/robust/tracked变化：False；保留观察条件；不扩大A股active池。

已执行完整五窗增量命令（候选与同端点参照）：

```sh

AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_hold16_20261008,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_hold7_20261008,hkconnect_path2_theme_entry11_20261007,hkconnect_path3_theme_hold6_20261008,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_liquidity_hold14_20261008,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_pullback_hold28_20261008,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_hold18_20261008,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_hold30_20261008,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7

```

- Path2 blocking 592/832需优先精确增量修复，故预算按规则回落到12（A股5/HK7），未达常规24–36；补缺20-ID与既有事件复核另计。全部12目标path都有review/设计/首命令，Path5只复核已审计篮子。

- explore保留历史定义；A股active不扩张，HK新增前按五窗最差minCAGR各淘汰1个；本轮reject退出刷新、历史不删。

### 下一轮 focus 与第一条命令

- hkconnect_path4 focus `quality_momentum`：检验中窗净收益、回撤及换手；下一轮第一条竞争命令：

```sh

AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v18_liquidity_repair,hkconnect_path4_liquidity_momentum_biweekly_smoke

```

- hkconnect_path5 focus `pullback_definition`：检验中窗净收益、回撤及换手；下一轮第一条竞争命令：

```sh

AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v8_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v9_definition_repair,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907

```

- hkconnect_path6 focus `large_liquid_core`：检验中窗净收益、回撤及换手；下一轮第一条竞争命令：

```sh

AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6,hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v10,hkconnect_path6_lowvol_hold18_20261008

```

- hkconnect_path7 focus `barbell_sleeve_structure`：检验中窗净收益、回撤及换手；下一轮第一条竞争命令：

```sh

AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v25_ytd_guard,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7

```

- 原robust若2026或minCAGR负，归robust_observation：进入观察位，不是强稳定 winner。

### Focus 候选池

- hkconnect_path4 `quality_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v18_liquidity_repair`。
- hkconnect_path4 `liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v18_liquidity_repair`。
- hkconnect_path4 `ytd_guard`：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v18_liquidity_repair`。
- hkconnect_path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v8_definition_repair`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v9_definition_repair`。
- hkconnect_path5 `retest_confirmation`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v6_retest_width`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v7_retest_confirmation`。
- hkconnect_path5 `pause_or_redesign`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v6_retest_width`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v7_retest_confirmation`。
- hkconnect_path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6`、`hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v10`。
- hkconnect_path6 `lowvol_liquid_core`：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6`。
- hkconnect_path6 `capacity_cost`：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6`。
- hkconnect_path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v25_ytd_guard`。
- hkconnect_path7 `biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v25_ytd_guard`。
- hkconnect_path7 `turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v25_ytd_guard`。

## 2026-10-07 迭代：12个新参数与15个首次形态确认

### 上一轮候选与结果摘要

- hkconnect_path4 上轮：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5` archive；`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair` reject。上一轮细项见 research_iteration_scorecard_20261006.json。

- hkconnect_path5 上轮：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn` reject。上一轮细项见 research_iteration_scorecard_20261006.json。

- hkconnect_path6 上轮：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair` reject。上一轮细项见 research_iteration_scorecard_20261006.json。

- hkconnect_path7 上轮：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v14_sleeve_rebalance` reject；`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v15_sleeve_rebalance` reject。上一轮细项见 research_iteration_scorecard_20261006.json。

- `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter`：`reject`；2020/2023 CAGR差 -3.41/+0.37pp，MaxDD差 -5.27/+1.51pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair`：`reject`；2020/2023 CAGR差 +2.18/+1.82pp，MaxDD差 -10.79/-8.94pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`：`keep_watch`；2020/2023 CAGR差 -0.01/-1.18pp，MaxDD差 +2.30/-0.90pp。稳定性阈值通过，但净改善、成本或近窗仍需确认。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair`：`reject`；2020/2023 CAGR差 -6.54/-8.87pp，MaxDD差 +2.22/-0.66pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path4_liquidity_entry13_20261007`：`reject`；2020/2023 CAGR差 -0.77/+0.58pp，MaxDD差 -3.95/-0.89pp。收益未形成可验证净改善且出现负CAGR，停止此形态扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path5_frozen_caution12_20261007`：`reject`；2020/2023 CAGR差 +0.05/-0.07pp，MaxDD差 -1.31/+0.00pp。收益未形成可验证净改善且出现负CAGR，停止此形态扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path6_lowvol_caution78_20261007`：`reject`；2020/2023 CAGR差 -0.23/-0.06pp，MaxDD差 -0.02/-0.20pp。同窗收益/回撤无实质增量，停止此形态扩参。

- `hkconnect_path7_defensive_caution58_20261007`：`reject`；2020/2023 CAGR差 -0.16/-0.26pp，MaxDD差 +0.25/+0.00pp。同窗收益/回撤无实质增量，停止此形态扩参。

### 本轮候选 ID 与命令

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay,hkconnect_path1_biweekly_hybrid,hkconnect_path2_breakout_cashoff_monthly,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff55_turnover8_exit44_ytd_guard,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_caution74_20261007,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_entry11_20261007,hkconnect_path2_theme_entry10_20261006,hkconnect_path3_theme_caution88_20261007,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_liquidity_entry13_20261007,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_frozen_caution12_20261007,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_caution78_20261007,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_defensive_caution58_20261007,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter`（parameter_confirmation）假设：相对正式robust确认hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter形态；按quality_momentum检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.22, "reference": 0.14}, "max_holdings": {"candidate": 30, "reference": 12}, "risk_caution_exposure": {"candidate": 0.56, "reference": 0.78}, "risk_off_exposure": {"candidate": 0.26, "reference": 0.4}, "sell_exit_percentile": {"candidate": 0.38, "reference": 0.32}, "weight_cap": {"candidate": 0.045, "reference": 0.12}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.22, "reference": 0.14}, "max_holdings": {"candidate": 30, "reference": 12}, "risk_caution_exposure": {"candidate": 0.56, "reference": 0.78}, "risk_off_exposure": {"candidate": 0.26, "reference": 0.4}, "sell_exit_percentile": {"candidate": 0.38, "reference": 0.32}, "weight_cap": {"candidate": 0.045, "reference": 0.12}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- `hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair`（parameter_confirmation）假设：相对正式robust确认hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair形态；按pullback_definition检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.42, "reference": 0.6}, "max_holdings": {"candidate": 42, "reference": 32}, "rebalance_frequency": {"candidate": "monthly", "reference": "biweekly"}, "risk_caution_exposure": {"candidate": 0.38, "reference": 0.2}, "risk_off_exposure": {"candidate": 0.02, "reference": 0.0}, "sell_exit_percentile": {"candidate": 0.58, "reference": 0.76}, "weight_cap": {"candidate": 0.028, "reference": 0.012}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.42, "reference": 0.6}, "max_holdings": {"candidate": 42, "reference": 32}, "rebalance_frequency": {"candidate": "monthly", "reference": "biweekly"}, "risk_caution_exposure": {"candidate": 0.38, "reference": 0.2}, "risk_off_exposure": {"candidate": 0.02, "reference": 0.0}, "sell_exit_percentile": {"candidate": 0.58, "reference": 0.76}, "weight_cap": {"candidate": 0.028, "reference": 0.012}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- `hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`（parameter_confirmation）假设：相对正式robust确认hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2形态；按large_liquid_core检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.22, "reference": 0.2}, "max_holdings": {"candidate": 24, "reference": 20}, "rebalance_frequency": {"candidate": "monthly", "reference": "biweekly"}, "risk_caution_exposure": {"candidate": 0.75, "reference": 0.82}, "risk_off_exposure": {"candidate": 0.4, "reference": 0.5}, "sell_exit_percentile": {"candidate": 0.42, "reference": 0.4}, "weight_cap": {"candidate": 0.07, "reference": 0.09}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.22, "reference": 0.2}, "max_holdings": {"candidate": 24, "reference": 20}, "rebalance_frequency": {"candidate": "monthly", "reference": "biweekly"}, "risk_caution_exposure": {"candidate": 0.75, "reference": 0.82}, "risk_off_exposure": {"candidate": 0.4, "reference": 0.5}, "sell_exit_percentile": {"candidate": 0.42, "reference": 0.4}, "weight_cap": {"candidate": 0.07, "reference": 0.09}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：部分支持，仍需成本/近窗复核。

- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair`（parameter_confirmation）假设：相对正式robust确认hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair形态；按barbell_sleeve_structure检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.38, "reference": 0.18}, "max_holdings": {"candidate": 56, "reference": 28}, "risk_caution_exposure": {"candidate": 0.32, "reference": 0.62}, "risk_off_exposure": {"candidate": 0.0, "reference": 0.24}, "sell_exit_percentile": {"candidate": 0.66, "reference": 0.36}, "weight_cap": {"candidate": 0.014, "reference": 0.05}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.38, "reference": 0.18}, "max_holdings": {"candidate": 56, "reference": 28}, "risk_caution_exposure": {"candidate": 0.32, "reference": 0.62}, "risk_off_exposure": {"candidate": 0.0, "reference": 0.24}, "sell_exit_percentile": {"candidate": 0.66, "reference": 0.36}, "weight_cap": {"candidate": 0.014, "reference": 0.05}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- `hkconnect_path4_liquidity_entry13_20261007`（new_parameter）假设：相对当前robust只改买入分位14→13%，检验更严格流动性动量选择。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.13, "reference": 0.14}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- `hkconnect_path5_frozen_caution12_20261007`（new_parameter）假设：相对当前robust只改谨慎仓位20→12%，检验回踩信号近窗防守，不继续退出分位扩参。 明确参数差异：{"risk_caution_exposure": {"candidate": 0.12, "reference": 0.2}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- `hkconnect_path6_lowvol_caution78_20261007`（new_parameter）假设：相对当前robust只改谨慎仓位82→78%，检验低波核心风险控制。 明确参数差异：{"risk_caution_exposure": {"candidate": 0.78, "reference": 0.82}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- `hkconnect_path7_defensive_caution58_20261007`（new_parameter）假设：相对当前robust只改谨慎仓位62→58%，检验杠铃近窗防守及中窗稳定性。 明确参数差异：{"risk_caution_exposure": {"candidate": 0.58, "reference": 0.62}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- 因Path2覆盖阻断618/832，将本轮竞争预算收缩至12个新参数+15个首次形态确认+1历史复核（A股14/HK14）；20补缺IDs、参照与事件复核另计。新参数与既有探索形态分开计数，补缺/历史复核不计有效新增；判定和身份变化以本轮scorecard为准。

- explore universe保留定义和历史；active/watch按本轮判定管理，reject/归档记录详见本轮scorecard；保留定义与历史，不扩大active池。

- 正式身份变化：[]；其余window winner/robust/tracked身份未变。

### 下一轮 focus 与第一条命令

- hkconnect_path4 focus `quality_momentum`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v18_liquidity_repair,hkconnect_path4_liquidity_momentum_biweekly_smoke`。

- hkconnect_path5 focus `pullback_definition`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v8_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v9_definition_repair,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。

- hkconnect_path6 focus `large_liquid_core`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2,hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6,hkconnect_path6_lowvol_liquid_biweekly_smoke`。

- hkconnect_path7 focus `barbell_sleeve_structure`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v20_ytd_guard,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- HK Path4/5当前robust若负minCAGR或2026负，均为robust_observation：进入观察位，不是强稳定 winner。

### Focus 候选池

- hkconnect_path4 `quality_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v18_liquidity_repair`。
- hkconnect_path4 `liquidity_momentum`：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair`。
- hkconnect_path4 `ytd_guard`：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair`。
- hkconnect_path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v8_definition_repair`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v9_definition_repair`。
- hkconnect_path5 `retest_confirmation`：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v6_retest_width`。
- hkconnect_path5 `pause_or_redesign`：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v6_retest_width`。
- hkconnect_path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`、`hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6`。
- hkconnect_path6 `lowvol_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`、`hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6`。
- hkconnect_path6 `capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`、`hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6`。
- hkconnect_path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v20_ytd_guard`。
- hkconnect_path7 `biweekly_barbell`：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair`。
- hkconnect_path7 `turnover_control`：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair`。

## 2026-10-06 迭代：2个新参数与18个形态确认

### 上一轮候选与结果摘要

- hkconnect_path4 上轮：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5` keep_watch；`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair` keep_watch；`hkconnect_path4_liquidity_entry12_20261005` reject。上一轮细项见 research_iteration_scorecard_20261005.json。

- hkconnect_path5 上轮：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition` reject；`hkconnect_path5_frozen_caution10_20261005` reject。上一轮细项见 research_iteration_scorecard_20261005.json。

- hkconnect_path6 上轮：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair` reject；`hkconnect_path6_lowvol_caution76_20261005` reject。上一轮细项见 research_iteration_scorecard_20261005.json。

- hkconnect_path7 上轮：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair` reject；`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance` reject；`hkconnect_path7_defensive_caution56_20261005` reject。上一轮细项见 research_iteration_scorecard_20261005.json。

- `hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`：`archive`；2020/2023 CAGR差 -1.68/+1.63pp，MaxDD差 +1.25/+4.63pp。连续3轮观察无实质改善，停止刷新并保留历史快照。

- `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`：`reject`；2020/2023 CAGR差 -2.25/+1.96pp，MaxDD差 -5.41/+1.50pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn`：`reject`；2020/2023 CAGR差 +3.19/+2.50pp，MaxDD差 -9.10/-8.54pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair`：`reject`；2020/2023 CAGR差 -6.79/-9.47pp，MaxDD差 +4.34/-1.30pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v14_sleeve_rebalance`：`reject`；2020/2023 CAGR差 -2.69/-3.62pp，MaxDD差 -0.15/-1.45pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v15_sleeve_rebalance`：`reject`；2020/2023 CAGR差 -2.53/-3.52pp，MaxDD差 +0.25/-1.78pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

### 本轮候选 ID 与命令

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_cashoff_weekly_overlay,hkconnect_path1_biweekly_hybrid,hkconnect_path2_breakout_cashoff_biweekly,hkconnect_path2_theme_entry09_20261005,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_riskoff45_turnover8_exit42,hkconnect_path3_theme_risk52_20261003,hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v14_sleeve_rebalance,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v15_sleeve_rebalance`。

- `hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`（parameter_confirmation）假设：相对正式robust确认hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5形态；按quality_momentum检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.18, "reference": 0.14}, "max_holdings": {"candidate": 20, "reference": 12}, "risk_caution_exposure": {"candidate": 0.68, "reference": 0.78}, "risk_off_exposure": {"candidate": 0.28, "reference": 0.4}, "sell_exit_percentile": {"candidate": 0.34, "reference": 0.32}, "weight_cap": {"candidate": 0.08, "reference": 0.12}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：部分支持，仍需成本/近窗复核。

- `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`（parameter_confirmation）假设：相对正式robust确认hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair形态；按quality_momentum检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.2, "reference": 0.14}, "max_holdings": {"candidate": 28, "reference": 12}, "risk_caution_exposure": {"candidate": 0.58, "reference": 0.78}, "risk_off_exposure": {"candidate": 0.24, "reference": 0.4}, "sell_exit_percentile": {"candidate": 0.36, "reference": 0.32}, "weight_cap": {"candidate": 0.05, "reference": 0.12}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- `hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn`（parameter_confirmation）假设：相对正式robust确认hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn形态；按pullback_definition检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.4, "reference": 0.6}, "max_holdings": {"candidate": 40, "reference": 32}, "rebalance_frequency": {"candidate": "monthly", "reference": "biweekly"}, "risk_caution_exposure": {"candidate": 0.4, "reference": 0.2}, "risk_off_exposure": {"candidate": 0.04, "reference": 0.0}, "sell_exit_percentile": {"candidate": 0.56, "reference": 0.76}, "weight_cap": {"candidate": 0.03, "reference": 0.012}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair`（parameter_confirmation）假设：相对正式robust确认hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair形态；按large_liquid_core检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.48, "reference": 0.2}, "max_holdings": {"candidate": 52, "reference": 20}, "rebalance_frequency": {"candidate": "monthly", "reference": "biweekly"}, "risk_caution_exposure": {"candidate": 0.3, "reference": 0.82}, "risk_off_exposure": {"candidate": 0.0, "reference": 0.5}, "sell_exit_percentile": {"candidate": 0.66, "reference": 0.4}, "weight_cap": {"candidate": 0.016, "reference": 0.09}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v14_sleeve_rebalance`（parameter_confirmation）假设：相对正式robust确认hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v14_sleeve_rebalance形态；按barbell_sleeve_structure检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.25, "reference": 0.18}, "max_holdings": {"candidate": 40, "reference": 28}, "risk_caution_exposure": {"candidate": 0.48, "reference": 0.62}, "risk_off_exposure": {"candidate": 0.1, "reference": 0.24}, "sell_exit_percentile": {"candidate": 0.5, "reference": 0.36}, "weight_cap": {"candidate": 0.03, "reference": 0.05}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v15_sleeve_rebalance`（parameter_confirmation）假设：相对正式robust确认hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v15_sleeve_rebalance形态；按barbell_sleeve_structure检验2020/2023收益、回撤和换手，五窗排除近窗代价。 明确参数差异：{"buy_entry_percentile": {"candidate": 0.26, "reference": 0.18}, "max_holdings": {"candidate": 42, "reference": 28}, "risk_caution_exposure": {"candidate": 0.46, "reference": 0.62}, "risk_off_exposure": {"candidate": 0.08, "reference": 0.24}, "sell_exit_percentile": {"candidate": 0.52, "reference": 0.36}, "weight_cap": {"candidate": 0.028, "reference": 0.05}}；预期降低风险或换手且不损伤中窗CAGR，实际支持情况由scorecard判定。 实际验证：未支持跨窗口改善。

- 因Path2覆盖阻断642/832，将本轮竞争预算收缩至2个新参数+18个确认（A股10/HK10，其中4已有近期scorecard）；20补缺IDs、参照与事件复核另计。新参数与既有探索形态分开计数，补缺/历史复核不计有效新增；判定和身份变化以本轮scorecard为准。

- explore universe保留定义和历史；active/watch按本轮判定管理，reject/归档记录详见本轮scorecard；保留定义与历史，不扩大active池。

- 正式身份变化：[]；其余window winner/robust/tracked身份未变。

### 下一轮 focus 与第一条命令

- hkconnect_path4 focus `quality_momentum`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair,hkconnect_path4_liquidity_momentum_biweekly_smoke`。

- hkconnect_path5 focus `pullback_definition`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v8_definition_repair,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。

- hkconnect_path6 focus `large_liquid_core`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2,hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6,hkconnect_path6_lowvol_liquid_biweekly_smoke`。

- hkconnect_path7 focus `barbell_sleeve_structure`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- HK Path4/5当前robust若负minCAGR或2026负，均为robust_observation：进入观察位，不是强稳定 winner。

### Focus 候选池

- hkconnect_path4 `quality_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair`。
- hkconnect_path4 `liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair`。
- hkconnect_path4 `ytd_guard`：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair`。
- hkconnect_path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v8_definition_repair`。
- hkconnect_path5 `retest_confirmation`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v6_retest_width`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v7_retest_confirmation`。
- hkconnect_path5 `pause_or_redesign`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v6_retest_width`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v7_retest_confirmation`。
- hkconnect_path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`、`hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6`。
- hkconnect_path6 `lowvol_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`、`hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6`。
- hkconnect_path6 `capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`、`hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6`。
- hkconnect_path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair`。
- hkconnect_path7 `biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair`。
- hkconnect_path7 `turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair`。

## 2026-10-05 迭代：12个单参数挑战与18个历史确认

### 上一轮候选与结果摘要

- hkconnect_path4 上轮：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5` keep_watch；`hkconnect_path4_liquidity_hold22_20261004` reject。上一轮细项见 research_iteration_scorecard_20261004.json。

- hkconnect_path5 上轮：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v12_definition_guard` reject；`hkconnect_path5_frozen_exit80_20261004` reject。上一轮细项见 research_iteration_scorecard_20261004.json。

- hkconnect_path6 上轮：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair` reject；`hkconnect_path6_lowvol_hold28_20261004` reject。上一轮细项见 research_iteration_scorecard_20261004.json。

- hkconnect_path7 上轮：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard` reject；`hkconnect_path7_defensive_cap08_20261004` keep_watch。上一轮细项见 research_iteration_scorecard_20261004.json。

- `hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`：`keep_watch`；2020/2023 CAGR差 -0.80/+2.78pp，MaxDD差 +3.73/+5.43pp。稳定性阈值通过，但净改善、成本或近窗仍需确认。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`：`keep_watch`；2020/2023 CAGR差 -1.95/+1.91pp，MaxDD差 -2.86/+1.97pp。稳定性阈值通过，但净改善、成本或近窗仍需确认。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition`：`reject`；2020/2023 CAGR差 +6.14/+4.16pp，MaxDD差 -6.83/-8.21pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair`：`reject`；2020/2023 CAGR差 -12.77/-19.10pp，MaxDD差 +16.59/+10.62pp。五窗零交易、Sharpe无定义；无可验证策略收益，保留null并停止刷新。

- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair`：`reject`；2020/2023 CAGR差 -7.46/-9.78pp，MaxDD差 +4.38/+1.30pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance`：`reject`；2020/2023 CAGR差 -2.44/-3.55pp，MaxDD差 -0.60/-0.71pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path4_liquidity_entry12_20261005`：`reject`；2020/2023 CAGR差 -1.76/-0.98pp，MaxDD差 -4.61/-1.39pp。收益未形成可验证净改善且出现负CAGR，停止此形态扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path5_frozen_caution10_20261005`：`reject`；2020/2023 CAGR差 +0.03/-0.04pp，MaxDD差 -1.49/+0.00pp。收益未形成可验证净改善且出现负CAGR，停止此形态扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path6_lowvol_caution76_20261005`：`reject`；2020/2023 CAGR差 -0.31/+0.07pp，MaxDD差 +0.07/+0.03pp。同窗收益/回撤无实质增量，停止此形态扩参。

- `hkconnect_path7_defensive_caution56_20261005`：`reject`；2020/2023 CAGR差 -0.30/-0.31pp，MaxDD差 +0.28/-0.00pp。同窗收益/回撤无实质增量，停止此形态扩参。

### 本轮候选 ID 与命令

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_cashoff_weekly_overlay,hkconnect_path1_biweekly_hybrid,hkconnect_path2_breakout_balanced_biweekly,hkconnect_path2_theme_cap25_20261003,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_cashguard_turnover8_exit44_2026_repair,hkconnect_path3_equal_elastic_weekly,hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance`。

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_caution72_20261005,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_entry09_20261005,hkconnect_path2_theme_cap25_20261003,hkconnect_path3_theme_caution86_20261005,hkconnect_path3_equal_elastic_weekly,hkconnect_path4_liquidity_entry12_20261005,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_frozen_caution10_20261005,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_caution76_20261005,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_defensive_caution56_20261005,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- `hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`（parameter_confirmation）假设：相对正式robust改为hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5；按quality_momentum检验中窗收益/回撤/换手，五窗检查近窗代价。 实际验证：部分支持，仍需成本/近窗复核。

- `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`（parameter_confirmation）假设：相对正式robust改为hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair；按quality_momentum检验中窗收益/回撤/换手，五窗检查近窗代价。 实际验证：部分支持，仍需成本/近窗复核。

- `hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition`（parameter_confirmation）假设：相对正式robust改为hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition；按pullback_definition检验中窗收益/回撤/换手，五窗检查近窗代价。 实际验证：未支持跨窗口改善。

- `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair`（parameter_confirmation）假设：相对正式robust改为hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair；按large_liquid_core检验中窗收益/回撤/换手，五窗检查近窗代价。 实际验证：未支持跨窗口改善。

- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair`（parameter_confirmation）假设：相对正式robust改为hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair；按barbell_sleeve_structure检验中窗收益/回撤/换手，五窗检查近窗代价。 实际验证：未支持跨窗口改善。

- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance`（parameter_confirmation）假设：相对正式robust改为hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance；按barbell_sleeve_structure检验中窗收益/回撤/换手，五窗检查近窗代价。 实际验证：未支持跨窗口改善。

- `hkconnect_path4_liquidity_entry12_20261005`（new_parameter）假设：相对当前robust只改买入分位14→12%，检验更严格流动性动量选择。 实际验证：未支持跨窗口改善。

- `hkconnect_path5_frozen_caution10_20261005`（new_parameter）假设：相对当前robust只改谨慎仓位20→10%，检验回踩信号近窗防守，不继续退出分位扩参。 实际验证：未支持跨窗口改善。

- `hkconnect_path6_lowvol_caution76_20261005`（new_parameter）假设：相对当前robust只改谨慎仓位82→76%，检验低波核心风险控制。 实际验证：未支持跨窗口改善。

- `hkconnect_path7_defensive_caution56_20261005`（new_parameter）假设：相对当前robust只改谨慎仓位62→56%，检验杠铃近窗防守及中窗稳定性。 实际验证：未支持跨窗口改善。

- 因667个coverage缺口将新增预算收缩为12个strategy/base IDs；另18个历史确认、20个补缺IDs和事件复核均不计有效新增。reject停止同形扩参；新HK reject移出active保留历史；HK Path2 entry09通过相邻验证，正式接替robust及2026观察窗口；其它新形态未晋级。

- explore universe保留定义和历史；active/watch按本轮判定管理，18个reject IDs退出刷新，未新增archive判定。

- 正式身份变化：[]；其余window winner/robust/tracked身份未变。

### 下一轮 focus 与第一条命令

- hkconnect_path4 focus `quality_momentum`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair,hkconnect_path4_liquidity_momentum_biweekly_smoke`。

- hkconnect_path5 focus `pullback_definition`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。

- hkconnect_path6 focus `large_liquid_core`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair,hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2,hkconnect_path6_lowvol_liquid_biweekly_smoke`。

- hkconnect_path7 focus `barbell_sleeve_structure`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v14_sleeve_rebalance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v15_sleeve_rebalance,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- HK Path4/5/7当前robust若负minCAGR或2026负，均为robust_observation：进入观察位，不是强稳定 winner。

### Focus 候选池

- hkconnect_path4 `quality_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- hkconnect_path4 `liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- hkconnect_path4 `ytd_guard`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- hkconnect_path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair`。
- hkconnect_path5 `retest_confirmation`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- hkconnect_path5 `pause_or_redesign`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- hkconnect_path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair`、`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2`。
- hkconnect_path6 `lowvol_liquid_core`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- hkconnect_path6 `capacity_cost`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- hkconnect_path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v14_sleeve_rebalance`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v15_sleeve_rebalance`。
- hkconnect_path7 `biweekly_barbell`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- hkconnect_path7 `turnover_control`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。

## 2026-10-04 迭代：12个单参数挑战与16个历史确认

### 上一轮候选与结果摘要

- hkconnect_path4 上轮：`hkconnect_path4_quality_momentum_monthly_v51_quality_balance` archive；`hkconnect_path4_liquidity_risk32_20261003` reject。上一轮细项见 research_iteration_scorecard_20261003.json。

- hkconnect_path5 上轮：`hkconnect_path5_pullback_continuation_monthly_v39_definition_balance` reject；`hkconnect_path5_frozen_exit78_20261003` reject。上一轮细项见 research_iteration_scorecard_20261003.json。

- hkconnect_path6 上轮：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost` reject；`hkconnect_path6_lowvol_hold24_20261003` reject。上一轮细项见 research_iteration_scorecard_20261003.json。

- hkconnect_path7 上轮：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control` archive；`hkconnect_path7_barbell_quality_growth_biweekly_defensive_exposure_20261003` reject；`hkconnect_path7_defensive_hold32_20261003` reject。上一轮细项见 research_iteration_scorecard_20261003.json。

- `hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`：`keep_watch`；2020/2023 CAGR差 -0.80/+2.78pp，MaxDD差 +3.73/+5.43pp。稳定性阈值通过，但净改善、成本或近窗仍需确认。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path5_pullback_continuation_monthly_quality_retest_v12_definition_guard`：`reject`；2020/2023 CAGR差 +7.14/+4.70pp，MaxDD差 -9.31/-11.89pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair`：`reject`；2020/2023 CAGR差 -5.89/-10.60pp，MaxDD差 +6.80/+0.83pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard`：`reject`；2020/2023 CAGR差 -6.10/-8.22pp，MaxDD差 +1.71/-1.09pp。2020/2023触发稳定性阈值，停止同形扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path4_liquidity_hold22_20261004`：`reject`；2020/2023 CAGR差 -1.78/+1.33pp，MaxDD差 -0.32/+3.40pp。2026 CAGR比robust下降9.85pp至-14.22%，中窗微幅改善不足以支持扩大持仓。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path5_frozen_exit80_20261004`：`reject`；2020/2023 CAGR差 +0.00/+0.00pp，MaxDD差 +0.00/+0.00pp。收益未形成可验证净改善且出现负CAGR，停止此形态扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path6_lowvol_hold28_20261004`：`reject`；2020/2023 CAGR差 +0.11/-0.45pp，MaxDD差 +0.47/-0.58pp。收益未形成可验证净改善且出现负CAGR，停止此形态扩参。 存在负CAGR窗口，不能视为强稳定winner。

- `hkconnect_path7_defensive_cap08_20261004`：`keep_watch`；2020/2023 CAGR差 -0.53/-0.75pp，MaxDD差 +0.04/-0.17pp。稳定性阈值通过，但净改善、成本或近窗仍需确认。

### 本轮候选 ID 与命令

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_cashoff_weekly_overlay,hkconnect_path1_biweekly_hybrid,hkconnect_path2_breakout_cost_guard_biweekly,hkconnect_path2_theme_cap25_20261003,hkconnect_path3_stable_weekly_equal_buffered_cashguard_turnover9,hkconnect_path3_equal_elastic_weekly,hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_pullback_continuation_monthly_quality_retest_v12_definition_guard,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- 已执行五窗口增量命令（含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_hold18_20261004,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_cap22_20261004,hkconnect_path2_theme_cap25_20261003,hkconnect_path3_theme_risk45_20261004,hkconnect_path3_equal_elastic_weekly,hkconnect_path4_liquidity_hold22_20261004,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_frozen_exit80_20261004,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_hold28_20261004,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_defensive_cap08_20261004,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- `hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`（parameter_confirmation）假设：相对当前robust改用候选定义的hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5；按quality_momentum检验2020/2023收益、回撤与换手改善，五窗核实短窗代价。 实际验证：部分支持，仍需成本/近窗复核。

- `hkconnect_path5_pullback_continuation_monthly_quality_retest_v12_definition_guard`（parameter_confirmation）假设：相对当前robust改用候选定义的hkconnect_path5_pullback_continuation_monthly_quality_retest_v12_definition_guard；按pullback_definition检验2020/2023收益、回撤与换手改善，五窗核实短窗代价。 实际验证：未支持跨窗口改善。

- `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair`（parameter_confirmation）假设：相对当前robust改用候选定义的hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair；按large_liquid_core检验2020/2023收益、回撤与换手改善，五窗核实短窗代价。 实际验证：未支持跨窗口改善。

- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard`（parameter_confirmation）假设：相对当前robust改用候选定义的hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard；按barbell_sleeve_structure检验2020/2023收益、回撤与换手改善，五窗核实短窗代价。 实际验证：未支持跨窗口改善。

- `hkconnect_path4_liquidity_hold22_20261004`（new_parameter）假设：当前流动性动量robust持仓12→22；检验分散是否改善MaxDD和负收益。 实际验证：部分支持，仍需成本/近窗复核。

- `hkconnect_path5_frozen_exit80_20261004`（new_parameter）假设：相对当前robust只改退出分位76→80%；检验更宽退出门槛对续涨、换手和回撤作用。 实际验证：未支持跨窗口改善。

- `hkconnect_path6_lowvol_hold28_20261004`（new_parameter）假设：相对当前robust只改低波核心持仓20→28；检验容量、分散与成本收益权衡。 实际验证：未支持跨窗口改善。

- `hkconnect_path7_defensive_cap08_20261004`（new_parameter）假设：当前防守袖套单票上限5→8%；检验放宽权重限制能否修复收益，并核实集中风险代价。 实际验证：未支持跨窗口改善。

- 新增预算收缩为12个strategy/base IDs；另16个历史确认、20个补缺IDs和事件复核均不计有效新增。reject停止同形扩参；新HK reject移出active保留历史；无正式晋级。

- 本轮reject退出active停止刷新（保留历史定义与快照）：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v12_definition_guard`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard`、`hkconnect_path4_liquidity_hold22_20261004`、`hkconnect_path5_frozen_exit80_20261004`、`hkconnect_path6_lowvol_hold28_20261004`；这是reject处置，没有新增archive判定。

### 下一轮 focus 与第一条命令

- hkconnect_path4 focus `quality_momentum`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair,hkconnect_path4_liquidity_momentum_biweekly_smoke`。

- hkconnect_path5 focus `pullback_definition`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition,hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。

- hkconnect_path6 focus `large_liquid_core`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke`。

- hkconnect_path7 focus `barbell_sleeve_structure`：检验候选相对robust中窗稳定性/成本；下一轮第一条竞争命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

- HK Path4/5/7当前robust若负minCAGR或2026负，均为robust_observation：进入观察位，不是强稳定 winner。

### Focus 候选池

- hkconnect_path4 `quality_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- hkconnect_path4 `liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- hkconnect_path4 `ytd_guard`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- hkconnect_path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn`。
- hkconnect_path5 `retest_confirmation`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v6_retest_width`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v7_retest_confirmation`。
- hkconnect_path5 `pause_or_redesign`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v6_retest_width`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v7_retest_confirmation`。
- hkconnect_path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair`。
- hkconnect_path6 `lowvol_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair`。
- hkconnect_path6 `capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair`。
- hkconnect_path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance`。
- hkconnect_path7 `biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance`。
- hkconnect_path7 `turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance`。

## 2026-10-03 迭代：12个新参数与12个历史复核五窗竞争与精确补缺

### 上一轮候选与结果摘要

- hkconnect_path4 上次实跑 `hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance` 判 `keep_watch`；逐窗指标见 `research_iteration_scorecard_20261001.json`。

- hkconnect_path5 上次实跑 `hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance` 判 `reject`；逐窗指标见 `research_iteration_scorecard_20261002.json`。

- hkconnect_path6 上次实跑 `hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8` 判 `reject`；逐窗指标见 `research_iteration_scorecard_20261002.json`。

- hkconnect_path7 上次实跑 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair` 判 `reject`；逐窗指标见 `research_iteration_scorecard_20260927.json`。

- 本轮 `hkconnect_path4_quality_momentum_monthly_v51_quality_balance` 对当前 robust `hkconnect_path4_liquidity_momentum_biweekly_smoke`：2020/2023 CAGR差 +0.21/+9.78pp，MaxDD差 +24.65/+19.71pp；`archive`。中窗改善尚未解决2026负收益，保留观察。 已连续至少3次keep_watch且2026仍负，停止刷新，加入HK_ARCHIVED_STRATEGY_IDS。

- 本轮 `hkconnect_path5_pullback_continuation_monthly_v39_definition_balance` 对当前 robust `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`：2020/2023 CAGR差 +7.32/+6.16pp，MaxDD差 -10.05/-12.34pp；`reject`。中窗触发稳定性硬阈值，停止同形扩参。

- 本轮 `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost` 对当前 robust `hkconnect_path6_lowvol_liquid_biweekly_smoke`：2020/2023 CAGR差 -5.88/-8.03pp，MaxDD差 +4.25/-1.72pp；`reject`。中窗触发稳定性硬阈值，停止同形扩参。

- 本轮 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control` 对当前 robust `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`：2020/2023 CAGR差 -12.42/-17.95pp，MaxDD差 +15.16/+10.84pp；`archive`。中窗触发稳定性硬阈值，停止同形扩参。 五窗零交易且历史重复reject，停止刷新。

- 本轮 `hkconnect_path7_barbell_quality_growth_biweekly_defensive_exposure_20261003` 对当前 robust `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`：2020/2023 CAGR差 -0.01/-0.08pp，MaxDD差 +0.03/+0.08pp；`reject`。中窗改善尚未解决2026负收益，保留观察。

- 本轮 `hkconnect_path4_liquidity_risk32_20261003` 对当前 robust `hkconnect_path4_liquidity_momentum_biweekly_smoke`：2020/2023 CAGR差 -0.28/-0.08pp，MaxDD差 -0.43/-0.20pp；`reject`。中窗改善尚未解决2026负收益，保留观察。

- 本轮 `hkconnect_path5_frozen_exit78_20261003` 对当前 robust `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`：2020/2023 CAGR差 +0.00/+0.00pp，MaxDD差 +0.00/+0.00pp；`reject`。中窗改善尚未解决2026负收益，保留观察。

- 本轮 `hkconnect_path6_lowvol_hold24_20261003` 对当前 robust `hkconnect_path6_lowvol_liquid_biweekly_smoke`：2020/2023 CAGR差 -0.01/-0.50pp，MaxDD差 +1.16/-0.00pp；`reject`。中窗改善尚未解决2026负收益，保留观察。

- 本轮 `hkconnect_path7_defensive_hold32_20261003` 对当前 robust `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`：2020/2023 CAGR差 -0.40/-1.07pp，MaxDD差 -0.60/-0.02pp；`reject`。中窗改善尚未解决2026负收益，保留观察。

### 本轮候选 ID 与命令

- 已执行五窗参数确认（包含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_quality_momentum_weekly_overlay_v57_return_repair,hkconnect_path1_biweekly_hybrid,hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard,hkconnect_path2_theme_fast_monthly,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,hkconnect_path3_theme_fast_weekly,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_pullback_continuation_monthly_v39_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7 --allow-hk-akshare-fallback`。

- 已执行五窗参数确认（包含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_exposure_20261003,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7 --allow-hk-akshare-fallback`。

- 已执行五窗参数确认（包含同端点参照）：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_hybrid_hold16_20261003,hkconnect_path1_biweekly_hybrid,hkconnect_path2_theme_cap25_20261003,hkconnect_path2_theme_fast_monthly,hkconnect_path3_theme_risk52_20261003,hkconnect_path3_theme_fast_weekly,hkconnect_path4_liquidity_risk32_20261003,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path5_frozen_exit78_20261003,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_hold24_20261003,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_defensive_hold32_20261003,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7 --allow-hk-akshare-fallback`。

- `hkconnect_path4_quality_momentum_monthly_v51_quality_balance` 实验假设：quality balance月频替代流动性双周robust，检验中窗Sharpe/MaxDD和2026修复。 实际验证：支持部分改善，尚不具晋级资格。从active移至archive，保留历史快照。

- `hkconnect_path5_pullback_continuation_monthly_v39_definition_balance` 实验假设：monthly definition balance替代双周frozen形态，检验回踩定义与换手改善且不扩大中窗回撤。 实际验证：不支持跨窗净改善。停止同形扩参，保留历史快照。

- `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost` 实验假设：大市值月频capacity cost替代低波双周robust，检验容量/成本改善及中窗稳定性。 实际验证：不支持跨窗净改善。停止同形扩参，保留历史快照。

- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control` 实验假设：core sleeve turnover control替代defensive袖套，检验换手下降能否保留2020/2023收益。 实际验证：不支持跨窗净改善。从active移至archive，保留历史快照。

- `hkconnect_path7_barbell_quality_growth_biweekly_defensive_exposure_20261003` 实验假设：保持当前robust选股/权重/双周频率，risk_off_exposure 0.24→0.18、risk_caution_exposure 0.62→0.64；检验更快减仓能否改善2026且不破坏中窗。 实际验证：不支持跨窗净改善。停止同形扩参，保留历史快照。

- `hkconnect_path4_liquidity_risk32_20261003` 实验假设：只将当前robust风险仓位0.40→0.32；检验2026负收益和中窗回撤修复。 实际验证：不支持跨窗净改善。停止同形扩参，保留历史快照。

- `hkconnect_path5_frozen_exit78_20261003` 实验假设：只将冻结双周形态退出分位0.76→0.78；检验更宽退出门槛是否改善信号持续性与风险。 实际验证：不支持跨窗净改善。停止同形扩参，保留历史快照。

- `hkconnect_path6_lowvol_hold24_20261003` 实验假设：只将低波robust持仓20→24；检验大市值容量/分散风险且保持中窗收益。 实际验证：不支持跨窗净改善。停止同形扩参，保留历史快照。

- `hkconnect_path7_defensive_hold32_20261003` 实验假设：只将防守袖套robust持仓28→32；检验袖套广度对中窗收益与2026修复的作用。 实际验证：不支持跨窗净改善。停止同形扩参，保留历史快照。

- 本轮只确认现有explore候选，新增12个参数变体；先移出弱候选、结果拒绝后移出新增变体，历史快照保留。HK归档3个旧候选，A股另归档1个逾30交易日未刷新的弱候选。判定全集见 `results/research/a_share/research_iteration_scorecard_20261003.json`。

- archive：Path4 v51 连续多轮keep_watch且2026仍-10.15%；Path7 v41五窗零交易且历史重复reject。Path7新defensive_exposure判reject并退出active；artifact曾推入内部robust观察位，二次scorecard不支持收益改善，最终正式身份保持旧defensive_core_sleeve_v7。

### 下一轮 focus 与第一条命令

- hkconnect_path4 quality_momentum 第一条策略确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair,hkconnect_path4_liquidity_momentum_biweekly_smoke`。假设：按本focus检验同路径当前robust中窗收益/风险与换手改善；执行前复核是否已归档。
- hkconnect_path5 pullback_definition 第一条策略确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v12_definition_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。假设：按本focus检验同路径当前robust中窗收益/风险与换手改善；执行前复核是否已归档。
- hkconnect_path6 large_liquid_core 第一条策略确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke`。假设：按本focus检验同路径当前robust中窗收益/风险与换手改善；执行前复核是否已归档。
- hkconnect_path7 barbell_sleeve_structure 第一条策略确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-10-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。假设：按本focus检验同路径当前robust中窗收益/风险与换手改善；执行前复核是否已归档。

### Focus 候选池

- hkconnect_path4 `quality_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- hkconnect_path4 `liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- hkconnect_path4 `ytd_guard`：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair`、`hkconnect_path4_quality_momentum_monthly_lowdraw_v15_ytd_repair`。
- hkconnect_path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v12_definition_guard`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition`。
- hkconnect_path5 `retest_confirmation`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v6_retest_width`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v7_retest_confirmation`。
- hkconnect_path5 `pause_or_redesign`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v6_retest_width`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v7_retest_confirmation`。
- hkconnect_path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair`。
- hkconnect_path6 `lowvol_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6`、`hkconnect_path6_lowvol_liquid_core_biweekly_quality_lowturn_v17_ytd_repair`。
- hkconnect_path6 `capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair`。
- hkconnect_path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair`。
- hkconnect_path7 `biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair`。
- hkconnect_path7 `turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v20_ytd_guard`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v25_ytd_guard`。


## 2026-10-02 迭代：2026-09-30 同端点竞争与覆盖

### 上一轮候选与结果摘要

- 上轮 Path4 v52 keep_watch；本轮 Path5 `hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance` 对当前 robust `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907` 确认：2020/2023 CAGR +7.93/+3.84pp，但 MaxDD 恶化15.79/18.09pp、2026 CAGR -25.55%，`reject`。Path4/7 本轮因 Path2 阻断补缺占预算未实跑；Path6 v8 对低波 robust 五窗确认，2020/2023 CAGR -2.19/-2.92pp、2026 CAGR仅1.10%，判 reject；Path5 robust 仍为弱观察位，进入观察位，不是强稳定 winner；无 evict/archive。

### 本轮候选 ID 与命令

- Path5 五窗已执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`；完整 scorecard 见 `results/research/a_share/research_iteration_scorecard_20261002.json`。Path4/7 保留下轮精确命令。Path6 五窗已执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`；完整 scorecard 同上。

### 下一轮 focus 与第一条命令

- 继续按 guard recommended_focus 与下列候选池取样；五窗同端点比较 CAGR、Sharpe、MaxDD、换手和成本。未实跑原因已记于本轮候选段。
- HK Path4 quality_momentum 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_smoke`。已实跑 Path4 v52；此命令为下一轮质量动量挑战。
- HK Path5 pullback_definition 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_v39_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- HK Path6 large_liquid_core 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- HK Path7 barbell_sleeve_structure 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### Focus 候选池

- 本轮 `reject` 的 Path5 v36、Path6 v42、Path7 v44 停止同形扩参；下列同 ID 若出现，仅作历史对照，不占 active/watchlist 名额。
- Path4 `quality_momentum`：`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；`liquidity_momentum`：`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`；`ytd_guard`：`hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard`、`hkconnect_path4_quality_momentum_monthly_exit46_v20260907`。
- Path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`、`hkconnect_path5_pullback_continuation_monthly_v39_definition_balance`；`retest_confirmation`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard`；`pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance`。
- Path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`、`hkconnect_path6_large_liquid_core_monthly_smoke`；`lowvol_liquid_core`：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`；`capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost`。
- Path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；`biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`；`turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- Path6 `large_liquid_core` 下一轮：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_large_liquid_core_monthly_smoke`；breadth24 停止同形扩参。
## 2026-10-01 迭代：2026-09-30 同端点竞争与覆盖

### 上一轮候选与结果摘要

- 上轮 Path4-7 均巡检，身份未变；Path4/5 弱路径 robust 仍需观察，其中 Path5 最差 CAGR 为负。
- 本轮五窗实跑 Path4 `hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance` 并对 robust 参照；2023 CAGR +2.41pp、MaxDD 改善4.38pp、换手下降约2.66x，2020 CAGR -2.35pp、2026 为负，判 `keep_watch`；Path4 window winner/robust 身份未变，Path5 robust 仍是 `robust_observation`，进入观察位，不是强稳定 winner。Path5/6/7 因 Path2 补缺占预算未实跑，无 evict/archive。

### 本轮候选 ID 与命令

- 本轮已执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；假设、五窗指标及判定见 `results/research/a_share/research_iteration_scorecard_20261001.json`。

### 下一轮 focus 与第一条命令

- Path4 转质量动量月频以挑战本路径窗口 winner；Path5/6/7 依 focus 池依次确认，保留跨路径实跑预算。
- HK Path4 quality_momentum 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_smoke`。已实跑 Path4 v52；此命令为下一轮质量动量挑战。
- HK Path5 pullback_definition 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- HK Path6 large_liquid_core 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- HK Path7 barbell_sleeve_structure 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-30 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### Focus 候选池

- 本轮 `reject` 的 Path5 v36、Path6 v42、Path7 v44 停止同形扩参；下列同 ID 若出现，仅作历史对照，不占 active/watchlist 名额。
- Path4 `quality_momentum`：`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；`liquidity_momentum`：`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`；`ytd_guard`：`hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard`、`hkconnect_path4_quality_momentum_monthly_exit46_v20260907`。
- Path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`、`hkconnect_path5_pullback_continuation_monthly_v39_definition_balance`；`retest_confirmation`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard`；`pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance`。
- Path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`、`hkconnect_path6_large_liquid_core_monthly_smoke`；`lowvol_liquid_core`：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`；`capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost`。
- Path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；`biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`；`turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- Path6 `large_liquid_core` 下一轮：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_large_liquid_core_monthly_smoke`；breadth24 停止同形扩参。

## 2026-09-29 迭代：同端点补缺与跨市场确认

### 上一轮候选与结果摘要

- hkconnect_path4 上轮 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair` 判 `reject`；2020 CAGR 差 -5.33%。
- hkconnect_path4 现有 robust 仅为 `robust_observation`：进入观察位，不是强稳定 winner。
- hkconnect_path5 上轮 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard` 判 `reject`；2020 CAGR 差 +0.54%。
- hkconnect_path5 现有 robust 仅为 `robust_observation`：进入观察位，不是强稳定 winner。
- hkconnect_path6：2026-09-27 `hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8` 对 `hkconnect_path6_lowvol_liquid_biweekly_smoke` 判 `keep_watch`；2020/2023 CAGR 差 -2.16pp/-2.86pp，MaxDD 差 +0.45pp/-1.31pp。
- hkconnect_path7：2026-09-27 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair` 对 `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7` 判 `reject`；2020/2023 CAGR 差 -7.16pp/-10.80pp，MaxDD 差 +4.22pp/+1.62pp。

### 本轮候选 ID 与命令

- hkconnect_path4 本轮未实跑：Path2 blocking 20-ID 四窗口补缺消耗主要预算；候选设计沿上轮 focus 池，下一节给出精确首命令。
- hkconnect_path5 本轮未实跑：Path2 blocking 20-ID 四窗口补缺消耗主要预算；候选设计沿上轮 focus 池，下一节给出精确首命令。
- hkconnect_path6 本轮未实跑：Path2 blocking 20-ID 四窗口补缺消耗主要预算；候选设计沿上轮 focus 池，下一节给出精确首命令。
- hkconnect_path7 本轮未实跑：Path2 blocking 20-ID 四窗口补缺消耗主要预算；候选设计沿上轮 focus 池，下一节给出精确首命令。
- 待确认候选 `hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance`；未实跑原因见上；完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-28 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- 待确认候选 `hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance`；未实跑原因见上；完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-28 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- 待确认候选 `hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`；未实跑原因见上；完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-28 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- 待确认候选 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`；未实跑原因见上；完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-28 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### 下一轮 focus 与第一条命令

- 下一轮第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-28 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
  候选 `hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance`；预期检验轮换 focus 对中窗收益、回撤与换手的改善。
- 下一轮第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-28 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
  候选 `hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance`；预期检验轮换 focus 对中窗收益、回撤与换手的改善。
- 下一轮第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-28 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
  候选 `hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`；预期检验轮换 focus 对中窗收益、回撤与换手的改善。
- 下一轮第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-28 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。
  候选 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`；预期检验轮换 focus 对中窗收益、回撤与换手的改善。

### Focus 候选池

- 本轮 `reject` 的 Path5 v36、Path6 v42、Path7 v44 停止同形扩参；下列同 ID 若出现，仅作历史对照，不占 active/watchlist 名额。
- Path4 `quality_momentum`：`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；`liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`；`ytd_guard`：`hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard`、`hkconnect_path4_quality_momentum_monthly_exit46_v20260907`。
- Path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`、`hkconnect_path5_pullback_continuation_monthly_v39_definition_balance`；`retest_confirmation`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard`；`pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance`。
- Path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`、`hkconnect_path6_large_liquid_core_monthly_smoke`；`lowvol_liquid_core`：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`；`capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost`。
- Path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；`biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`；`turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- Path6 `large_liquid_core` 下一轮：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_large_liquid_core_monthly_smoke`；breadth24 停止同形扩参。


## 2026-09-28 迭代：Path2 补缺与五窗口候选确认

### 上一轮候选与结果摘要

- hkconnect_path4：上一轮 `hkconnect_path4_quality_momentum_monthly_v51_quality_balance` 对 `hkconnect_path4_liquidity_momentum_biweekly_smoke` 判 `keep_watch`；2020/2023 CAGR 差 +0.18pp/+9.89pp，MaxDD 差 +24.65pp/+20.09pp。
- 本轮 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair` 对 `hkconnect_path4_liquidity_momentum_biweekly_smoke`：`reject`。中窗稳定性阈值触发：since_2020_01:cagr；五窗口同端点指标及假设见 `results/research/a_share/research_iteration_scorecard_20260928.json`。
- hkconnect_path5：上一轮 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard` 对 `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907` 判 `reject`；2020/2023 CAGR 差 +1.75pp/+2.49pp，MaxDD 差 -16.21pp/-13.96pp。
- 本轮 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard` 对 `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`：`reject`。中窗稳定性阈值触发：since_2020_01:max_drawdown,since_2023_01:max_drawdown；2020/2023最大回撤及换手显著恶化，2026收益为负；五窗口同端点指标及假设见 `results/research/a_share/research_iteration_scorecard_20260928.json`。
- hkconnect_path6：上一轮 `hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8` 对 `hkconnect_path6_lowvol_liquid_biweekly_smoke` 判 `keep_watch`；2020/2023 CAGR 差 -2.16pp/-2.86pp，MaxDD 差 +0.45pp/-1.31pp。
- 本轮未实跑：Path2 730 个 blocking 缺口的首批20 ID 批次占用本轮大部分计算预算；沿上一轮 focus 池保留具体候选，不以旧窗口结果晋级。
- hkconnect_path7：上一轮 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair` 对 `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7` 判 `reject`；2020/2023 CAGR 差 -7.16pp/-10.80pp，MaxDD 差 +4.22pp/+1.62pp。
- 本轮未实跑：Path2 730 个 blocking 缺口的首批20 ID 批次占用本轮大部分计算预算；沿上一轮 focus 池保留具体候选，不以旧窗口结果晋级。
- Path4/5 现有 robust 的最差 CAGR 或 2026 收益仍弱，`robust_observation`：进入观察位，不是强稳定 winner。

### 本轮候选 ID 与命令

- hkconnect_path4 参数确认与同窗口参照：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path4_liquidity_momentum_biweekly_smoke`。假设：双周流动性动量加入质量低回撤修复，预期改善2020/2023回撤及2026收益。
- hkconnect_path5 参数确认与同窗口参照：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。假设：突破回踩双周质量确认，预期提高2020/2023收益，同时不显著放大回撤和换手。
- hkconnect_path6 待跑候选 `hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`；本轮未实跑原因见上一节，下一节保留完整增量命令。
- hkconnect_path7 待跑候选 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`；本轮未实跑原因见上一节，下一节保留完整增量命令。

### 下一轮 focus 与第一条命令

- hkconnect_path4 `quality_momentum` 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- hkconnect_path5 `pullback_definition` 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- hkconnect_path6 `large_liquid_core` 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- hkconnect_path7 `barbell_sleeve_structure` 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### Focus 候选池

- 本轮 `reject` 的 Path5 v36、Path6 v42、Path7 v44 停止同形扩参；下列同 ID 若出现，仅作历史对照，不占 active/watchlist 名额。
- Path4 `quality_momentum`：`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；`liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`；`ytd_guard`：`hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard`、`hkconnect_path4_quality_momentum_monthly_exit46_v20260907`。
- Path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`、`hkconnect_path5_pullback_continuation_monthly_v39_definition_balance`；`retest_confirmation`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard`；`pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance`。
- Path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`、`hkconnect_path6_large_liquid_core_monthly_smoke`；`lowvol_liquid_core`：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`；`capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost`。
- Path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；`biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`；`turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- Path6 `large_liquid_core` 下一轮：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_large_liquid_core_monthly_smoke`；breadth24 停止同形扩参。


## 2026-09-27 迭代：12 条路径覆盖及增量竞争

### 上一轮候选与结果摘要

- 上一轮结果见 `results/research/a_share/research_iteration_scorecard_20260926.json`；本轮五窗口竞争卡见 `results/research/a_share/research_iteration_scorecard_20260927.json`。
- hkconnect_path4 `hkconnect_path4_quality_momentum_monthly_v51_quality_balance` 对当前 robust `hkconnect_path4_liquidity_momentum_biweekly_smoke`：`keep_watch`；2020/2023 CAGR 差 +0.18/+9.89pp，MaxDD 差 +24.65/+20.09pp，2026 CAGR -8.66%。中窗未触发阈值，但2026窗口CAGR为负；继续观察。
- hkconnect_path5 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard` 对当前 robust `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`：`reject`；2020/2023 CAGR 差 +1.75/+2.49pp，MaxDD 差 -16.21/-13.96pp，2026 CAGR -19.98%。中窗稳定性阈值触发：since_2020_01:max_drawdown,since_2023_01:max_drawdown
- hkconnect_path6 `hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8` 对当前 robust `hkconnect_path6_lowvol_liquid_biweekly_smoke`：`keep_watch`；2020/2023 CAGR 差 -2.16/-2.86pp，MaxDD 差 +0.45/-1.31pp，2026 CAGR -0.54%。中窗未触发阈值，但2026窗口CAGR为负；继续观察。
- hkconnect_path7 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair` 对当前 robust `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`：`reject`；2020/2023 CAGR 差 -7.16/-10.80pp，MaxDD 差 +4.22/+1.62pp，2026 CAGR -4.09%。中窗稳定性阈值触发：since_2020_01:cagr,since_2023_01:cagr,since_2023_01:sharpe_ratio
- Path4/5 当前 robust 的最差 CAGR 仍为负，属于 `robust_observation`：进入观察位，不是强稳定 winner。

### 本轮候选 ID 与命令

- Path4/6/7 候选及参照五窗口确认：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_quality_momentum_equal_buffered_v46_risk_overlay_cost_guard,hkconnect_path1_biweekly_lowvol,hkconnect_path2_high_return_monthly_quality_liquidity_v32_high_return_monthly_guard,hkconnect_path2_theme_fast_monthly,hkconnect_path3_stable_weekly_lowvol_buffered_v38_return_recovery,hkconnect_path3_theme_fast_weekly,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。实验假设见 scorecard。
- Path5 候选及参照五窗口确认：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。实验假设见 scorecard。

### 下一轮 focus 与第一条命令

- HK Path4 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- HK Path5 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- HK Path6 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- HK Path7 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### Focus 候选池

- 本轮 `reject` 的 Path5 v36、Path6 v42、Path7 v44 停止同形扩参；下列同 ID 若出现，仅作历史对照，不占 active/watchlist 名额。
- Path4 `quality_momentum`：`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；`liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`；`ytd_guard`：`hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard`、`hkconnect_path4_quality_momentum_monthly_exit46_v20260907`。
- Path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`、`hkconnect_path5_pullback_continuation_monthly_v39_definition_balance`；`retest_confirmation`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard`；`pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance`。
- Path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`、`hkconnect_path6_large_liquid_core_monthly_smoke`；`lowvol_liquid_core`：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`；`capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost`。
- Path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；`biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`；`turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- Path6 `large_liquid_core` 下一轮：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_large_liquid_core_monthly_smoke`；breadth24 停止同形扩参。

## 2026-09-26 迭代：A股2026-09-24／沪港通2026-09-25端点的策略竞争与覆盖

### 上一轮候选与结果摘要

- 上一轮结果参见 `results/research/a_share/research_iteration_scorecard_20260925.json`；本轮按同窗口参照复核。
- 本轮完整 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260926.json`；无 evict/archive，reject 变体停止同形扩参。
- 沪港通 2026-09-25 端点通过增量缓存状态修复完成 662/662 只准备；候选与当前 robust 均在同端点五窗口实跑。
- Path4 当前 robust `hkconnect_path4_liquidity_momentum_biweekly_smoke` 的最差 CAGR 为 -1.90%，Path5 当前 robust `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907` 的最差 CAGR 为 -6.08%；两者属于 `robust_observation`，进入观察位，不是强稳定 winner。
- `hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance` 对 `hkconnect_path4_liquidity_momentum_biweekly_smoke`：`keep_watch`；since_2020_01 CAGR差-2.33pp、MaxDD差-0.43pp、Sharpe差-0.06；since_2023_01 CAGR差+2.44pp、MaxDD差+4.38pp、Sharpe差+0.10；2026 CAGR -5.81%。中窗未触发硬护栏，但2026收益为负，继续观察。
- `hkconnect_path5_pullback_continuation_monthly_v39_definition_balance` 对 `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`：`reject`；since_2020_01 CAGR差+7.39pp、MaxDD差-10.05pp、Sharpe差+0.32；since_2023_01 CAGR差+6.27pp、MaxDD差-12.34pp、Sharpe差+0.17；2026 CAGR -19.47%。触发中窗稳定性护栏：since_2020_01:max_drawdown,since_2023_01:max_drawdown
- `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair` 对 `hkconnect_path6_lowvol_liquid_biweekly_smoke`：`reject`；since_2020_01 CAGR差-6.23pp、MaxDD差+3.20pp、Sharpe差-0.19；since_2023_01 CAGR差-8.47pp、MaxDD差-1.74pp、Sharpe差-0.24；2026 CAGR -5.73%。触发中窗稳定性护栏：since_2020_01:cagr,since_2023_01:cagr
- `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control` 对 `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`：`reject`；since_2020_01 CAGR差-6.74pp、MaxDD差+4.20pp、Sharpe差-0.23；since_2023_01 CAGR差-10.00pp、MaxDD差+1.23pp、Sharpe差-0.33；2026 CAGR -3.43%。触发中窗稳定性护栏：since_2020_01:cagr,since_2023_01:cagr,since_2023_01:sharpe_ratio

### 本轮候选 ID 与命令

- 本轮 HK Path1-7 候选及参照的五窗口批次：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_quality_momentum_weekly_overlay_v57_return_repair,hkconnect_path1_biweekly_lowvol,hkconnect_path2_high_return_monthly_quality_liquidity_v31_ytd_recovery_guard,hkconnect_path2_theme_fast_monthly,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,hkconnect_path3_theme_fast_weekly,hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_v39_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。

### 下一轮 focus 与第一条命令

- HK Path4 对应 focus：第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- HK Path5 对应 focus：第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- HK Path6 对应 focus：第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- HK Path7 对应 focus：第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-25 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### Focus 候选池

- 本轮 `reject` 的 Path5 v36、Path6 v42、Path7 v44 停止同形扩参；下列同 ID 若出现，仅作历史对照，不占 active/watchlist 名额。
- Path4 `quality_momentum`：`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；`liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`；`ytd_guard`：`hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard`、`hkconnect_path4_quality_momentum_monthly_exit46_v20260907`。
- Path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`、`hkconnect_path5_pullback_continuation_monthly_v39_definition_balance`；`retest_confirmation`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard`；`pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance`。
- Path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`、`hkconnect_path6_large_liquid_core_monthly_smoke`；`lowvol_liquid_core`：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`；`capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost`。
- Path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；`biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`；`turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- Path6 `large_liquid_core` 下一轮：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_large_liquid_core_monthly_smoke`；breadth24 停止同形扩参。

## 2026-09-25 迭代：2026-09-24 端点的策略竞争与覆盖

### 上一轮候选与结果摘要

- `tracked_active` 同端点刷新后，Path4 v47 与 Path5 frozen 的 robust 最差 CAGR 仍为负，均为 `robust_observation`：进入观察位，不是强稳定 winner。Path5 的 2023/2025 窗口、Path6 的 2025 窗口及 Path7 的 2017/2025 窗口 winner 有同步换位；均为活跃集合刷新结果，不把本轮 reject 候选写成晋级。
- 上一轮 Path4 v50 keep_watch、Path5 v35 reject、Path6 breadth24 reject、Path7 risk15 reject；Path4 v47 和 Path5 frozen 若在内部观察位，仍不是强稳定 winner。
- `hkconnect_path4_quality_momentum_monthly_v51_quality_balance` 对 `hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`：`keep_watch`；2020/2023 CAGR 差 +1.98/+1.61 个百分点，MaxDD 差 +6.52/+0.06 个百分点，Sharpe 差 +0.12/+0.11，2026 CAGR -7.36%。2020/2023收益与回撤改善，但2026收益为负且明显落后参照；观察近窗恢复。
- `hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition` 对 `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`：`reject`；2020/2023 CAGR 差 -3.68/-4.39 个百分点，MaxDD 差 +9.01/+6.55 个百分点，Sharpe 差 +nan/+nan，2026 CAGR +0.00%。五窗口零交易，定义过严且2020/2023收益均低于参照；停止该形态扩参。
- `hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair` 对 `hkconnect_path6_large_liquid_core_monthly_smoke`：`reject`；2020/2023 CAGR 差 -12.21/-15.28 个百分点，MaxDD 差 +2.12/-0.17 个百分点，Sharpe 差 -0.76/-0.93，2026 CAGR -4.68%。2020/2023 CAGR和Sharpe大幅退化、2026转负，即使部分回撤改善也不能晋级。
- `hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance` 对 `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`：`reject`；2020/2023 CAGR 差 -1.53/-0.45 个百分点，MaxDD 差 +0.15/-0.82 个百分点，Sharpe 差 -0.12/-0.10，2026 CAGR -4.37%。2020/2023收益和Sharpe均退化，2026由正转负，停止该形态扩参。
- Path4-7 各有候选五窗口实跑；正式 winner/robust 身份按 HK artifact 与相邻验证记录。
- 本轮各新增/确认候选的完整五窗口 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260925.json`；无 evict/archive，未以单一短窗 CAGR 晋级。

### 本轮候选 ID 与命令

- 本轮执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-24 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。
- 本轮实跑 Path4/5/6/7 的候选与同窗口参照。

### 下一轮 focus 与第一条命令

- Path4 quality_momentum：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-24 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 pullback_definition：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-24 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_v39_definition_balance,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- Path6 large_liquid_core：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-24 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair,hkconnect_path6_large_liquid_core_monthly_smoke`。
- Path7 barbell_sleeve_structure：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-24 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### Focus 候选池

- 本轮 `reject` 的 Path5 v36、Path6 v42、Path7 v44 停止同形扩参；下列同 ID 若出现，仅作历史对照，不占 active/watchlist 名额。
- Path4 `quality_momentum`：`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；`liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`；`ytd_guard`：`hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard`、`hkconnect_path4_quality_momentum_monthly_exit46_v20260907`。
- Path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`、`hkconnect_path5_pullback_continuation_monthly_v39_definition_balance`；`retest_confirmation`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard`；`pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance`。
- Path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`、`hkconnect_path6_large_liquid_core_monthly_smoke`；`lowvol_liquid_core`：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`；`capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost`。
- Path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；`biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`；`turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- Path6 `large_liquid_core` 下一轮：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_large_liquid_core_monthly_smoke`；breadth24 停止同形扩参。


## 2026-09-24 迭代：2026-09-23 端点的覆盖与候选竞争

### 上一轮候选与结果摘要

- Path4 v50 keep_watch；Path5 v35 reject；Path6 monthly-smoke 为已确认优势参照；Path7 risk15 reject。
- hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907 对 hkconnect_path6_large_liquid_core_monthly_smoke：reject；2020/2023 CAGR Δ -2.77/-4.33pp，MaxDD Δ -1.07/-0.96pp，Sharpe Δ -0.18/-0.29，2026 CAGR -0.16%。2020/2023 CAGR分别低2.77/4.33个百分点，回撤均约恶化1个百分点，2026为负；breadth24假设不成立。
- Path6 2025-window winner 因同端点参照刷新回到 `hkconnect_path6_large_liquid_core_monthly_smoke`；新增 breadth24 reject，无 robust 晋级。Path4 v47、Path5 frozen-shape 若处观察位，仍是 `robust_observation`，进入观察位，不是强稳定 winner。Path4/5/7 本轮因 Path2 覆盖批次耗时未实跑。

### 本轮候选 ID 与命令

- 已实跑：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-23 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907,hkconnect_path6_large_liquid_core_monthly_smoke`。五窗口 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260924.json`。
- 假设：月频大流动核心增加 breadth24，预期分散风险并守住 monthly-smoke 的中窗收益。
- Path4/5/7 的本轮候选设计与完整首命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-23 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；因 blocking 批次耗时暂未实跑，不据旧结果晋级。

### 下一轮 focus 与第一条命令

- Path4 `quality_momentum`、Path5 `pullback_definition`、Path6 `large_liquid_core`、Path7 `barbell_sleeve_structure`。优先补尚未实跑的 Path4/5/7 完整命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-23 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；Path6 停止 breadth24 同形扩参，下一首命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-23 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path6_large_liquid_core_monthly_smoke`。

### Focus 候选池

- Path4 `quality_momentum`：`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；`liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`；`ytd_guard`：`hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard`、`hkconnect_path4_quality_momentum_monthly_exit46_v20260907`。
- Path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`、`hkconnect_path5_pullback_continuation_monthly_v39_definition_balance`；`retest_confirmation`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard`；`pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance`。
- Path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`、`hkconnect_path6_large_liquid_core_monthly_smoke`；`lowvol_liquid_core`：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`；`capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost`。
- Path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；`biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`；`turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- Path6 `large_liquid_core` 下一轮：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_large_liquid_core_monthly_smoke`；breadth24 停止同形扩参。


## 2026-09-21 迭代：五窗口增量竞争与覆盖复核

### 上一轮候选与结果摘要

- 上轮 Path4 v49、Path5 v34、Path7 risk15 仅观察，Path6 monthly-smoke 为 2025-window winner；本轮对 Path4–7 各做五窗确认，所有正式 winner/robust ID 不变。
- `hkconnect_path4_quality_momentum_monthly_v50_return_restore` 对 `hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`：**keep_watch**。since_2020_01: CAGR 15.29%（Δ+5.10pp）、MaxDD Δ+5.92pp、Sharpe Δ+0.22、换手 Δ+0.93x；since_2023_01: CAGR 15.96%（Δ+4.39pp）、MaxDD Δ-0.54pp、Sharpe Δ+0.16、换手 Δ+0.80x；since_2026_01: CAGR -10.27%（Δ-8.54pp）、MaxDD Δ-3.20pp、Sharpe Δ-0.46、换手 Δ+1.44x。质量动量收益修复预期提高2020/2023收益；中窗提高4-5个百分点，但2026亏损10.27%，只保留观察。
- `hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair` 对 `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`：**reject**。since_2020_01: CAGR 3.94%（Δ+0.25pp）、MaxDD Δ+0.38pp、Sharpe Δ+0.17、换手 Δ-0.48x；since_2023_01: CAGR 3.49%（Δ-0.93pp）、MaxDD Δ-2.08pp、Sharpe Δ-0.02、换手 Δ-0.44x；since_2026_01: CAGR -8.45%（Δ-2.82pp）、MaxDD Δ-1.85pp、Sharpe Δ+0.02、换手 Δ-0.66x。月频回踩修复预期改善2026并保留中窗；2026仍亏8.45%，2025亦退化，停止同形扩参。
- `hkconnect_path6_large_liquid_core_monthly_smoke` 对 `hkconnect_path6_lowvol_liquid_biweekly_smoke`：**promote**。since_2020_01: CAGR 17.36%（Δ+4.18pp）、MaxDD Δ+2.89pp、Sharpe Δ+0.46、换手 Δ-0.86x；since_2023_01: CAGR 23.78%（Δ+3.85pp）、MaxDD Δ+0.22pp、Sharpe Δ+0.51、换手 Δ-0.75x；since_2026_01: CAGR 3.00%（Δ-0.17pp）、MaxDD Δ+0.04pp、Sharpe Δ+0.22、换手 Δ-1.46x。月频大市值流动核心确认预期守住中窗收益和风险；五窗口收益为正，2020/2023 CAGR高4.18/3.85个百分点，既有2025窗口winner资格确认。
- `hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907` 对 `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`：**reject**。since_2020_01: CAGR 11.63%（Δ-1.53pp）、MaxDD Δ-0.26pp、Sharpe Δ-0.08、换手 Δ-0.06x；since_2023_01: CAGR 17.95%（Δ-1.36pp）、MaxDD Δ-0.23pp、Sharpe Δ-0.07、换手 Δ+0.04x；since_2026_01: CAGR 1.37%（Δ-1.79pp）、MaxDD Δ+0.17pp、Sharpe Δ-0.11、换手 Δ+0.13x。风险仓位下调预期改善近窗回撤；各窗收益与Sharpe均低于稳健参照，停止同形扩参。
- Path4 v50 仅留在 `keep_watch`；Path5 frozen 仍是弱路径内部的 `robust_observation`：进入观察位，不是强稳定 winner。Path6 monthly-smoke 本轮 `promote` 是既有 2025 winner 的同端点确认；Path7 risk15 本轮 `reject`，停止同形扩参。

### 本轮候选 ID 与命令

- 五窗口同成本增量批次，本路径等价复现命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。逐窗 CAGR、Sharpe、MaxDD、换手、交易成本及参照差值见 `results/research/a_share/research_iteration_scorecard_20260921.json`；仅以上候选计入策略实验，参照确认和产物同步不计新增。

### 下一轮 focus 与第一条命令

- `Path4 quality_momentum / Path5 pullback_definition / Path6 large_liquid_core / Path7 barbell_sleeve_structure`；第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。若新交易端点可用，先更新 `--end-date`，继续同窗口比较。

### Focus 候选池

- Path4 `quality_momentum`：`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；`liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`；`ytd_guard`：`hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard`、`hkconnect_path4_quality_momentum_monthly_exit46_v20260907`。
- Path5 `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`、`hkconnect_path5_pullback_continuation_monthly_v39_definition_balance`；`retest_confirmation`：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard`；`pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance`。
- Path6 `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`、`hkconnect_path6_large_liquid_core_monthly_smoke`；`lowvol_liquid_core`：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`；`capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost`。
- Path7 `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；`biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`；`turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。

## 2026-09-20 迭代：扩展 Path4–7 均已巡检

### 上一轮候选与结果摘要

- Path4 v49 五窗收益略低且 2026 -2.28%，keep_watch；v47 仅 robust_observation，进入观察位不是强稳定 winner。Path5 v34 2026 -8.96%，keep_watch；frozen-shape 同为弱观察。Path6 monthly-smoke 五窗为正，上轮接替 2025-window winner；Path7 risk15 五窗为正但低于 v7，keep_watch。本轮 Path2 coverage 优先，四路没有新增回测，不得以同步或旧排名当本轮晋级；无 evict/archive。

### 本轮候选 ID 与命令

- 已注册方向设计：Path4 v50 对 v47、Path5 v35 对 frozen-shape、Path6 monthly-smoke 对 lowvol、Path7 risk15 对 v7；均未执行，留出首命令精确 ID 与五窗口。

### 下一轮 focus 与第一条命令

- Path4 `quality_momentum`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- Path6 `large_liquid_core`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### Focus 候选池

- Path4 `quality_momentum`：v50、v47；Path5 `pullback_definition`：v35、frozen-shape；Path6 `large_liquid_core`：monthly-smoke、lowvol-liquid；Path7 `barbell_sleeve_structure`：risk15/caution50、defensive-v7。

## 2026-09-19 迭代：Path6 晋级，Path4/5/7 保持观察（端点 2026-09-18）

### 上一轮候选与结果摘要

- Path4 v49：风险/换手略改善但五窗收益略低、2026 `-2.28%`，`keep_watch`；v47 仍为 `robust_observation`，不是强稳定 winner。Path5 v34 中窗略改善且降换手，但 2026 `-8.96%`，`keep_watch`；frozen-shape 仍仅观察位。
- Path6 monthly-smoke 五窗为正，相对 lowvol 的 2020/2023 CAGR 提高 `4.18/3.85pp`且风险/换手改善，`promote` 并接替 2025 winner。Path7 risk15 五窗为正但 CAGR/Sharpe 全面略低于 v7，`keep_watch`。

### 本轮候选 ID 与命令

- `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-18 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### 下一轮 focus 与第一条命令

- Path4 `quality_momentum`：先跑 v50/v47；Path5 `pullback_definition`：先跑 v35/frozen-shape；Path6 `large_liquid_core`：确认 monthly-smoke/lowvol；Path7 `barbell_sleeve_structure`：确认 risk15/v7。第一条统一命令沿本轮命令推进新端点，其中每组保留候选与参照两条 ID。

### Focus 候选池

- Path4：v50、v47；Path5：v35、frozen-shape；Path6：monthly-smoke、lowvol-liquid；Path7：risk15/caution50、defensive-v7。达到 active cap 时优先淘汰连续三轮无改善的同形弱候选。

## 2026-09-18 迭代：Path6 再确认，其余三路留观（端点 2026-09-17）

### 上一轮候选与结果摘要

- Path4 v49：风险与换手改善但五窗 CAGR 略低、2026 `-2.87%`，`keep_watch`。Path5 v34：2020/2023 小幅改善且降换手，但回撤变差、2026 `-9.43%`，`keep_watch`。
- Path6 monthly-smoke：2020/2023 CAGR 提高 `4.12/3.73pp`，Sharpe、回撤、换手同步改善且五窗为正，`promote`（既有资格再确认；本轮身份不变）。Path7 risk15 五窗为正但收益全面低 `1.31–1.95pp`，`keep_watch`。

### 本轮候选 ID 与命令

- 统一命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-17 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### 下一轮 focus 与第一条命令

- Path4 `quality_momentum`、Path5 `pullback_definition`、Path6 `large_liquid_core`、Path7 `barbell_sleeve_structure` 均继续；优先复核唯一通过的 Path6。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-17 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。

### Focus 候选池

- Path4：v49/v47；Path5：v34/frozen-shape；Path6：monthly-smoke/lowvol-biweekly；Path7：risk15/v7。四组均为已注册策略。

## 2026-09-17 手动追加：Path4/5 留观，Path6/7 淘汰（端点 2026-09-16）

### 上一轮候选与结果摘要

- Path4 v49 五窗 CAGR 均略低于 v47，但 MaxDD 与换手改善、2026仍为 `-2.74%`，判 `keep_watch`。Path5 v34 的 2020/2023 CAGR提高 `1.31/0.35pp`且降换手，但回撤恶化、2026为 `-9.38%`，判 `keep_watch`。
- Path6 lowturn-v4 的 2020/2023 CAGR下降 `4.55/5.78pp`、2023 Sharpe下降 `0.363`，判 `reject`。Path7 core-sleeve-v3 五窗 CAGR/Sharpe均低于 v7，判 `reject`。正式身份均不变；Path5 frozen-shape 仍是弱 `robust_observation`，进入观察位，不是强稳定 winner。无 evict/archive。

### 本轮候选 ID 与命令

- 统一命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### 下一轮 focus 与第一条命令

- Path4：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- Path6：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### Focus 候选池

- Path4 `quality_momentum`：v49、v47；Path5 `pullback_definition`：v34、frozen-shape。均已注册。
- Path6 `large_liquid_core`：monthly-smoke、lowvol-liquid；Path7 `barbell_sleeve_structure`：risk15/caution50、defensive-v7。lowturn-v4/core-sleeve-v3 停止同形扩展。

## 2026-09-17 迭代：Path4/5/7 留观，Path6 月频确认晋级（端点 2026-09-16）

### 上一轮候选与结果摘要

- Path4 v50 相对 v47 的 2020/2023 CAGR 提高 `5.16/4.51pp`，但 2026 CAGR `-10.27%`、换手增加，判 `keep_watch`。Path5 v35 无中窗护栏且换手下降，但 2026 CAGR `-8.82%`，判 `keep_watch`；既有 frozen-shape 仍只是弱观察位，不是强稳定 winner。
- Path6 monthly-smoke 相对 lowvol robust 的 2020/2023 CAGR 提高 `4.10/3.69pp`，Sharpe、MaxDD、换手同步改善且 2026 为正，判 `promote`，并接替 2025 window winner；robust 仍为 lowvol。Path7 risk15 五窗为正且无护栏，但收益略低于 v7，判 `keep_watch`。无 evict/archive。

### 本轮候选 ID 与命令

- 实跑 `hkconnect_path4_quality_momentum_monthly_v50_return_restore`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`、`hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`，并分别与 v47、frozen-shape、monthly-smoke、v7 同窗比较。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### 下一轮 focus 与第一条命令

- Path4 `quality_momentum`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- Path6 `large_liquid_core`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_large_liquid_core_monthly_smoke`。
- Path7 `barbell_sleeve_structure`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-16 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### Focus 候选池

- Path4 `quality_momentum`：v49-capacity-guard、v47-totalmv-quality；Path5 `pullback_definition`：v34-definition-rewrite、frozen-shape。
- Path6 `large_liquid_core`：monthly-lowturn-v4、monthly-smoke；Path7 `barbell_sleeve_structure`：core-sleeve-v3、defensive-core-sleeve-v7。

## 2026-09-16 迭代：Path4 中窗改善，Path5-7 未通过（端点 2026-09-15）

### 上一轮候选与结果摘要

- Path4 v51 相对正式 v47 的 2017/2020/2023 CAGR 提高 `2.42/3.11/1.84pp`，但 2025 下降 `1.96pp`、2026 CAGR 为 `-8.37%`，判 `keep_watch`。Path5 v36 五窗均零交易，2020/2023 收益护栏失败，判 `reject`。
- Path6 breadth24 相对 monthly-smoke 的 2023 CAGR 下降 `4.07pp`，判 `reject`；Path7 v33 的 2020/2023 CAGR 下降 `6.35/10.16pp`，判 `reject`。本轮无 promote，Path4-7 winner/robust/tracked 均不变，无 evict/archive。

### 本轮候选 ID 与命令

- 实跑 `hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`、`hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure`，各自与当前 robust 同窗对照。
- 复现命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-15 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；记分卡：`results/research/a_share/research_iteration_scorecard_20260916.json`。

### 下一轮 focus 与第一条命令

- Path4 `quality_momentum`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-15 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-15 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- Path6 `large_liquid_core`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-15 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path6_large_liquid_core_monthly_smoke`。
- Path7 `barbell_sleeve_structure`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-09-15 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### Focus 候选池

- Path4：v50-return-restore、v51-quality-balance、v47；Path5：v35-ytd-repair、frozen-shape，v36 停止同形。
- Path6：lowvol-liquid、monthly-smoke，breadth24 不再同形扩展；Path7：risk15/caution50、defensive-core-sleeve-v7，v33 不再同形扩展。

## 2026-09-15 迭代：Path6 继续晋级确认，Path4/5 短窗未修复（端点 2026-09-14）

### 上一轮候选与结果摘要

- Path4 v50 相对 v47 的 2017/2020/2023 CAGR 提高 `5.20/7.02/5.37pp` 且中长窗回撤改善，但 2026 CAGR `-5.69%`，判 `keep_watch`。Path5 v34 中窗仅小幅增益、换手下降，但回撤变差且 2026 CAGR `-7.91%`，判 `keep_watch`。
- Path6 monthly-smoke 相对 lowvol-liquid 的 2017/2020/2023 CAGR 提高 `1.28/3.97/3.75pp`，Sharpe、MaxDD、换手同步改善且五窗为正，判 `promote`，接替 Path6 robust 与 2026 窗口 winner。Path7 risk15/caution50 五窗为正但 CAGR 均低于 v7，判 `keep_watch`。
- Path4/5/7 正式身份未变化；Path3 live 刷新产生的 2025 单窗伪轮换因邻窗稳定性不通过已冻结。无 evict/archive。港股使用 2026-09-11 代码切换前静态池，行情端点 2026-09-14。

### 本轮候选 ID 与命令

- Path4 `hkconnect_path4_quality_momentum_monthly_v50_return_restore` 对 v47；Path5 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite` 对 frozen-shape；Path6 `hkconnect_path6_large_liquid_core_monthly_smoke` 对 lowvol-liquid；Path7 `hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907` 对 defensive-core-sleeve-v7。
- 命令：`.venv/bin/python /tmp/aiinvestor_hk_backtest_20260915.py --end-date 2026-09-14 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；scorecard：`results/research/a_share/research_iteration_scorecard_20260915.json`。

### 下一轮 focus 与第一条命令

- Path4 `quality_momentum`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-14 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v50_return_restore`。
- Path5 `pullback_definition`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-14 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- Path6 `large_liquid_core`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-14 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907,hkconnect_path6_large_liquid_core_monthly_smoke`。
- Path7 `barbell_sleeve_structure`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-14 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### Focus 候选池

- Path4：v51-quality-balance、v50-return-restore、v47。Path5：v36-lowturn-definition、frozen-shape、v35-ytd-repair。
- Path6：breadth24、monthly-smoke、lowvol-liquid。Path7：v33-sleeve-structure、defensive-core-sleeve-v7、risk15/caution50。

## 2026-09-14 迭代：Path6 再晋级确认，Path4/5 短窗仍负（端点 2026-09-11）

### 上一轮候选与结果摘要

- Path4 `v49_capacity_guard` 未命中护栏，但 2026 CAGR `-2.30%`，判 `keep_watch`。Path5 `v35_ytd_repair` 降低换手并略改善中窗 Sharpe，但 2026 CAGR `-8.83%`，判 `keep_watch`。
- Path6 `monthly_smoke` 相对 lowvol robust 的 2020/2023 CAGR 提高 `3.96/3.72pp`、换手下降约 `0.83/0.76x`，五窗全正，判 `promote`。Path7 `defensive_core_sleeve_v7` 五窗全正，作为 incumbent 再次 `promote`确认。
- 两个 promote 都是已有资格/现任确认；Path4-7 的 window winner/robust/tracked 身份均未变，无 evict/archive。

### 本轮候选 ID 与命令

- 实跑 `hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`；scorecard：`results/research/a_share/research_iteration_scorecard_20260914.json`。

### 下一轮 focus 与第一条命令

- Path4 `quality_momentum`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- Path6 `large_liquid_core`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`。

### Focus 候选池

- Path4：v50-return-restore、v47-totalmv-quality；v49-capacity-guard、exit46。Path5：v34-definition-rewrite、frozen-shape；v35-ytd-repair、v28-redesign-probe。
- Path6：monthly-smoke、lowvol-liquid；monthly-v45、v46 只作历史对照。Path7：defensive-core-sleeve-v7、risk15-caution50；dual-sleeve-v4、core-sleeve-v3。

## 2026-09-13 迭代：Path4 中窗修复但年内仍负，Path6 incumbent 稳定（端点 2026-09-11）

### 上一轮/本轮结果摘要

- Path4 `v50_return_restore` 相对 v47 的 2020/2023 CAGR提高 `6.96/5.26pp`，但 2026 CAGR `-7.17%`，判 `keep_watch`；v47仍只是弱观察位。Path5 frozen-shape 同端点确认，2026 CAGR `-6.35%`，判 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 lowvol-liquid 五窗全正，2020/2023/2026 CAGR `13.46%/20.57%/6.66%`，判 `promote`（incumbent 确认），不是新 winner。Path7 risk15 相对 v7 的 2020/2023 CAGR低 `0.99/0.70pp`、换手略低，2026 CAGR `3.32%`，判 `keep_watch`。Path4-7 正式 winner/robust/tracked 均不变，无 evict/archive。

### 本轮候选 ID 与命令

- 实跑 `hkconnect_path4_quality_momentum_monthly_v50_return_restore`、`hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`、`hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`。

### 下一轮 focus 与第一条命令

- Path4 `quality_momentum`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- Path6 `large_liquid_core`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`。

### Focus 候选池

- Path4：v50-return-restore、v47；v49-capacity-guard、exit46。Path5：v34-definition-rewrite、frozen-shape；v32未注册，不列可执行池。
- Path6：monthly-smoke、lowvol-liquid；monthly-v45、v46只作历史。Path7：defensive-core-sleeve-v7、risk15-caution50；dual-sleeve-v8、core-sleeve-v3。

## 2026-09-12 迭代：Path4-7 各完成一条五窗竞争（端点 2026-09-11）

### 上一轮/本轮结果摘要

- Path4 `v49_capacity_guard`：相对v47五窗换手/回撤普遍改善，2020/2023 CAGR仅下降 `0.97/1.94pp`，但2026仍 `-2.30%`，判 `keep_watch`；v47继续只是 `robust_observation`，进入观察位，不是强稳定winner。
- Path5 `v34_pullback_definition_rewrite`：2020/2023小幅改善并降换手，2026为 `-8.59%`，判 `keep_watch`；计划中的v32未注册被安全跳过，已用v34补齐实跑。frozen-shape仍只是弱观察位。
- Path6 `monthly_smoke`：相对lowvol的2020/2023 CAGR提高 `3.96/3.72pp`，换手下降约 `0.83/0.76x`，五窗全正，判 `promote`（既有window资格确认），正式身份未变化。
- Path7 `dual_sleeve_v8`：2025 CAGR下降 `7.40pp`、2026转负，换手增加 `4.81x`，判 `reject`。四条路径均无新evict/archive。

### 本轮候选 ID 与命令

- 实跑 `hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v8`。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v8`。

### 下一轮 focus 与第一条命令

- Path4 `quality_momentum`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- Path6 `large_liquid_core`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-11 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`。

### Focus 候选池

- Path4：v50-return-restore、v47；v49-capacity-guard、exit46为观察池。Path5：v34-definition-rewrite、frozen-shape；v32未注册，暂不列可执行池。
- Path6：monthly-smoke、lowvol-liquid；monthly-v45、v46仅历史对照。Path7：defensive-core-sleeve-v7、risk15-caution50；dual-sleeve-v8已reject。

## 2026-09-11 迭代：Path4-7 同端点确认（端点 2026-09-10）

### 上一轮/本轮结果摘要

- Path4 `exit46`：2020/2023 CAGR 相对 v47 高 `3.62/2.24pp`，但 2026 `-4.87%`，`keep_watch`；既有 v47 仍仅是 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `v34`：中窗略有改善且降换手，但 2026 `-7.84%`，`keep_watch`；既有 frozen-shape 仍是弱观察位，不是强稳定 winner。
- Path6 `v46_return_balance`：2023 CAGR 下降 `3.43pp` 触发护栏，`reject`；该 ID 已在 archive 口径，继续保留历史、不恢复 active。
- Path7 `risk15/caution50`：五窗均正、换手略降，但各窗 CAGR 小幅落后 v7，`keep_watch`。Path4-7 均未改变正式 winner/robust/tracked，无新增 evict。

### 本轮候选 ID 与命令

- 实跑 `hkconnect_path4_quality_momentum_monthly_exit46_v20260907`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path6_large_liquid_core_monthly_v46_return_balance`、`hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-10 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_exit46_v20260907,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path6_large_liquid_core_monthly_v46_return_balance,hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`。

### 下一轮 focus 与第一条命令

- Path4 `quality_momentum`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-10 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v50_return_restore`。
- Path5 `pullback_definition`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-10 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v32,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`。
- Path6 `large_liquid_core`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-10 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-10 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v8,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### Focus 候选池

- Path4：v49-capacity-guard、v50-return-restore；exit46、v47 作为参照。
- Path5：monthly-quality-retest-v32、v34-definition-rewrite；frozen-shape 仅观察。
- Path6：monthly-smoke、lowvol-liquid-biweekly-smoke；v46 只保留 archive 历史。
- Path7：dual-sleeve-v8、defensive-core-sleeve-v7；risk15/caution50、core-sleeve-v3。

## 2026-09-10 迭代：Path4-7 五窗确认（端点 2026-09-09）

### 沪港通 Path4（quality / liquidity momentum）

- 上一轮/本轮：exit46 相对 v47 的 2020/2023 CAGR 高 `3.56/2.13pp`，但 2026 `-5.23%`，留 `keep_watch`。v47 是 `robust_observation`：进入观察位，不是强稳定 winner；身份不变，无 evict/archive。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-09 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_exit46_v20260907,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- 下一 focus `quality_momentum`：继续同跑 exit46/v47，要求中窗改善转化为年内非负；第一条命令沿用上行。Focus pool：exit46、v47；v49-capacity-guard、v50-return-restore。

### 沪港通 Path5（breakout retest / pullback continuation）

- 上一轮/本轮：v34 相对 frozen-shape 的 2020/2023 CAGR 仅高 `0.51/0.33pp`，2026 `-7.91%`，继续 `keep_watch`。frozen-shape 是 `robust_observation`：进入观察位，不是强稳定 winner；身份不变。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-09 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- 下一 focus `pullback_definition`：继续 v34/frozen-shape 同跑；第一条命令沿用上行。Focus pool：v34、frozen-shape；monthly-quality-retest-v32/v33。

### 沪港通 Path6（large liquid core）

- 上一轮/本轮：monthly-smoke 相对 lowvol 的 2020/2023 CAGR 高 `3.92/3.65pp`，2026 `6.33%`；两者都 `promote`（资格确认/正式 incumbent 确认），正式身份不变，无 evict/archive。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-09 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- 下一 focus `large_liquid_core`：继续 monthly-smoke/lowvol 对照，观察短窗稳定与换手；第一条命令沿用上行。Focus pool：monthly-smoke、lowvol；monthly-v45、v46-return-balance。

### 沪港通 Path7（barbell）

- 上一轮/本轮：risk15 相对正式 v7 的 2020/2023 CAGR 低 `0.95/0.63pp`，2026 `4.22%`，留 `keep_watch`；v7 五窗 `promote`（incumbent 确认）。正式身份不变，无 evict/archive。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-09 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。
- 下一 focus `barbell_sleeve_structure`：继续 risk15/v7 同跑，以正式 v7 为锚；第一条命令沿用上行。Focus pool：risk15、v7；risk13-caution52、core-sleeve-v8。

## 2026-09-09 迭代：Path4-7 五窗确认（端点 2026-09-08）

### 沪港通 Path4（quality / liquidity momentum）

- 上一轮/本轮：`hkconnect_path4_quality_momentum_monthly_exit46_v20260907` 继续 `keep_watch`；2020/2023 CAGR 相对 v47 为 `+3.61/+2.22pp`，2026 `-5.29%`。身份不变，无 evict/archive。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-08 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_exit46_v20260907,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- 下一 focus `quality_momentum`：继续同跑 exit46/v47，原因是中窗改善尚未转化为年内正收益；第一条命令沿用上行。Focus pool：`exit46_v20260907`、`v47_totalmv_quality`；`v49_capacity_guard`、`v50_return_restore`。

### 沪港通 Path5（breakout retest / pullback continuation）

- 上一轮/本轮：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite` 继续 `keep_watch`；2020/2023 CAGR 仅 `+0.50/+0.31pp`，2026 `-8.19%`。既有 frozen-shape 是 `robust_observation`，进入观察位，不是强稳定 winner；身份不变。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-08 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。
- 下一 focus `pullback_definition`：继续 v34/frozen-shape 同跑；第一条命令沿用上行。Focus pool：`v34_pullback_definition_rewrite`、`biweekly_frozen_shape`；`monthly_quality_retest_v32`、`monthly_quality_retest_v33`。

### 沪港通 Path6（large liquid core）

- 上一轮/本轮：`hkconnect_path6_large_liquid_core_monthly_smoke` 五窗 `promote`（incumbent 确认），2020/2023/2026 CAGR `17.49%/24.45%/7.20%`；`v46_return_balance` 因 2023 CAGR `-3.50pp` 判 `reject`。正式身份不变，无 evict/archive。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-08 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_monthly_v46_return_balance`。
- 下一 focus `large_liquid_core`：以 monthly-smoke 对 lowvol-liquid；第一条命令把 v46 替换为 `hkconnect_path6_lowvol_liquid_biweekly_smoke`。Focus pool：`monthly_smoke`、`lowvol_liquid_biweekly_smoke`；`monthly_v45`、`monthly_v46_return_balance`。

### 沪港通 Path7（barbell sleeve）

- 上一轮/本轮：`hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907` 继续 `keep_watch`；2020/2023 CAGR `-0.95/-0.63pp`，2026 `4.66%`、turnover `6.21x`。身份不变，无 evict/archive。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-08 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。
- 下一 focus `barbell_sleeve_structure`：继续 risk15/v7 对照，原因是风险仓位尚未形成中窗增益；第一条命令沿用上行。Focus pool：`risk15_caution50_v20260907`、`defensive_core_sleeve_v7`；`risk14_caution55`、`risk16_caution45`。

## 2026-09-08 迭代：Path4-7 新端点同窗确认（端点 2026-09-07）

### 沪港通 Path4（quality / liquidity momentum）

#### 上一轮候选与结果摘要

- 上轮 exit46 中窗改善但 2026 为负，判 `keep_watch`；正式 robust 保持 v47-totalmv-quality。

#### 本轮候选 ID 与命令

- `hkconnect_path4_quality_momentum_monthly_exit46_v20260907`：`keep_watch`。相对 v47 的 2020 CAGR/MaxDD `+3.56/+6.22pp`，2023 CAGR `+2.12pp`，但 2026 CAGR `-5.12%`；风险改善未转化为年内正收益。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-07 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_exit46_v20260907`。正式 winner/robust/tracked 不变，无 evict/archive。

#### 下一轮 focus 提示

- `quality_momentum`：继续以 v47 为基准，要求 exit46 把 2026 修到非负；本轮未扩跑是 A股 Path2 coverage blocker 降档。第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-07 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_exit46_v20260907,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。

#### Focus 候选池

- `quality_momentum` / `liquidity_momentum`：`hkconnect_path4_quality_momentum_monthly_exit46_v20260907`；`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- `ytd_guard`：`hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`；`hkconnect_path4_quality_momentum_monthly_v50_return_restore`。

### 沪港通 Path5（breakout retest / pullback continuation）

#### 上一轮候选与结果摘要

- 上轮 frozen-shape 双周形态被 artifact 推入路径 robust，但 minCAGR/2026 仍为负，属于 `robust_observation`：进入观察位，不是强稳定 winner。

#### 本轮候选 ID 与命令

- `hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`：`keep_watch`。相对 frozen-shape robust 的 2020/2023 CAGR仅提高 `0.52/0.34pp`，MaxDD恶化 `0.73/2.41pp`，2026 CAGR `-7.93%`，未形成稳定恢复。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-07 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`。正式 winner/robust/tracked 不变，无 evict/archive。

#### 下一轮 focus 提示

- `pullback_definition`：v34 与 frozen-shape 同端点对照，要求年内转正且中窗回撤不恶化；本轮未扩跑是 coverage blocker 降档。第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-07 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。

#### Focus 候选池

- `pullback_definition` / `retest_confirmation`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`；`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- `pause_or_redesign`：v34 rewrite；frozen-shape v20260907（仅弱观察基准）。

### 沪港通 Path6（large liquid core）

#### 上一轮候选与结果摘要

- 上轮 breadth24 相对旧 monthly-smoke 在旧端点取得 promote 资格；本轮以新端点和正式 monthly-smoke 重新确认。

#### 本轮候选 ID 与命令

- `hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`：`reject`。相对 monthly-smoke 的 2020/2023 CAGR下降 `2.74/4.17pp`，2023 命中稳定性护栏；即使 2026 CAGR `2.67%` 为正，也不再具备晋级资格。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-07 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`。正式 winner/robust/tracked 不变，无 evict/archive。

#### 下一轮 focus 提示

- `large_liquid_core`：停止 breadth24 同形扩参，回到 monthly-smoke/lowvol-smoke 风险收益前沿。第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-07 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。

#### Focus 候选池

- `large_liquid_core` / `lowvol_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_smoke`；`hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- `capacity_cost`：`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`；`hkconnect_path6_large_liquid_core_monthly_v46_return_balance`。

### 沪港通 Path7（barbell quality growth）

#### 上一轮候选与结果摘要

- 上轮 risk15/caution50 相对 v9 获 promote 资格但未替换正式 robust；当前 artifact robust 为 defensive-core-sleeve-v7。

#### 本轮候选 ID 与命令

- `hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`：`keep_watch`。相对正式 robust 的 2020/2023 CAGR仅低 `0.95/0.62pp`，未触发护栏且 2026 CAGR `4.79%` 为正，但回撤/换手没有形成明确新前沿。
- 命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-07 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`。正式 winner/robust/tracked 不变，无 evict/archive。

#### 下一轮 focus 提示

- `barbell_sleeve_structure`：对照 defensive-core-sleeve-v7，优先降低换手并保住 2026 正收益；本轮未扩跑是 coverage blocker 降档。第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-07 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

#### Focus 候选池

- `barbell_sleeve_structure` / `biweekly_barbell`：`hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`；`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。
- `turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`；`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

## 2026-09-07 迭代：新参数竞争与弱候选退出（端点2026-09-04）

### 沪港通 Path4（quality / liquidity momentum）

### 上一轮候选与结果摘要

- `hkconnect_path4_quality_momentum_monthly_v51_quality_balance`：`keep_watch`。未触发中窗硬护栏，但跨窗仍有权衡；2020 CAGR/MaxDD差分=0.0293/0.0571，2023=0.0143/-0.0014，2026 CAGR=-0.0213，继续观察。
- `hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard`：`reject`。2020/2023稳定性护栏命中since_2023_01:cagr；2020 CAGR/MaxDD差分=-0.0148/0.0342，2023=-0.0448/0.0032，2026 CAGR=-0.0441，不支持晋级。

### 本轮候选 ID 与命令

- 候选 `hkconnect_path4_quality_momentum_monthly_exit46_v20260907`：`keep_watch`。假设：相对v51把出场52%收紧至46%，检验更早退出能否修复2026负收益而不损害2020/2023。2020 CAGR/MaxDD差分 3.30/5.71pp，2023差分 1.72/0.20pp；2026 CAGR -2.22%，年均换手 2.45x。未触发中窗护栏；中窗改善或风险边界可观察，但短窗、绝对收益或成本未同时改善。
  - 五窗口同指标详情：`results/research/a_share/research_iteration_scorecard_20260907.json`；window winner/robust变化：False，tracked身份变化：False。
- 五窗实跑批次保存在 `research_iteration_manifest_20260907.json`；本路径等价增量重现命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_exit46_v20260907`。覆盖 since_2017_01 / since_2020_01 / since_2023_01 / since_2025_01 / since_2026_01。
- evict/archive：`hkconnect_path4_quality_momentum_monthly_lowvol_drawdown_v4`。当前端点非winner/robust集合内minCAGR最弱，退出active避免候选池净扩张；保留定义与历史结果证据：`{"min_cagr": -0.13080938, "worst_maxdd": -0.2083258, "windows": ["since_2017_01", "since_2020_01", "since_2023_01", "since_2025_01", "since_2026_01"]}`。

### 下一轮 focus 提示

- guard focus：`quality_momentum`。下一轮第一条可执行命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_exit46_v20260907,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- 本轮此路径已经实跑；没有把同步、coverage或candidate-pass算作新增实验。其余候选未跑原因：Path2阻塞场景将证券新参数预算降至14个，优先满足12条path的竞争动作；下一轮端点推进或上述观察条件满足后继续。

### Focus 候选池

- `quality_momentum`：`hkconnect_path4_quality_momentum_monthly_exit46_v20260907`；`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- `liquidity_momentum`：`hkconnect_path4_quality_momentum_monthly_exit46_v20260907`；`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- `ytd_guard`：`hkconnect_path4_quality_momentum_monthly_exit46_v20260907`；`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。

### 沪港通 Path5（breakout retest / pullback continuation）

### 上一轮候选与结果摘要

- `hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`：`reject`。2020/2023稳定性护栏命中since_2020_01:cagr,since_2023_01:cagr；2020 CAGR/MaxDD差分=-0.0350/0.0756，2023=-0.0414/0.0756，2026 CAGR=0.0000，不支持晋级。
- `hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance`：`reject`。2020/2023稳定性护栏命中since_2020_01:max_drawdown,since_2023_01:max_drawdown；2020 CAGR/MaxDD差分=0.0956/-0.1387，2023=0.0517/-0.1387，2026 CAGR=-0.2257，不支持晋级。

### 本轮候选 ID 与命令

- 候选 `hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`：`reject`。假设：相对v35保持信号仓位不变改双周执行，检验回踩信号及时性是否改善正收益覆盖且不会造成成本爆表。2020 CAGR/MaxDD差分 0.09/-1.33pp，2023差分 -0.07/-0.03pp；2026 CAGR -6.32%，年均换手 1.87x。未触发中窗护栏；收益风险退化或成本上升且年内仍负，停止同形扩参。
  - 五窗口同指标详情：`results/research/a_share/research_iteration_scorecard_20260907.json`；window winner/robust变化：False，tracked身份变化：False。
- 五窗实跑批次保存在 `research_iteration_manifest_20260907.json`；本路径等价增量重现命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_biweekly_frozen_shape_v20260907`。覆盖 since_2017_01 / since_2020_01 / since_2023_01 / since_2025_01 / since_2026_01。
- evict/archive：`hkconnect_path5_pullback_continuation_monthly_ytd_repair_v2`。当前端点非winner/robust集合内minCAGR最弱，退出active避免候选池净扩张；保留定义与历史结果证据：`{"min_cagr": -0.28978985, "worst_maxdd": -0.27292596, "windows": ["since_2017_01", "since_2020_01", "since_2023_01", "since_2025_01", "since_2026_01"]}`。

### 下一轮 focus 提示

- guard focus：`pullback_definition`。下一轮第一条可执行命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`。
- 本轮此路径已经实跑；没有把同步、coverage或candidate-pass算作新增实验。其余候选未跑原因：Path2阻塞场景将证券新参数预算降至14个，优先满足12条path的竞争动作；下一轮端点推进或上述观察条件满足后继续。

### Focus 候选池

- `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`；`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`。
- `retest_confirmation`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`；`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`。
- `pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`；`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`。

### 沪港通 Path6（large liquid core）

### 上一轮候选与结果摘要

- `hkconnect_path6_large_liquid_core_monthly_v46_return_balance`：`promote`。未触发中窗护栏；2020 CAGR/Sharpe/MaxDD差分=-0.0203/0.0659/0.0335，2023=-0.0295/0.0281/0.0017，具备晋级资格但须服从artifact相邻验证。
- `hkconnect_path6_lowvol_liquid_biweekly_v47_return_balance`：`reject`。2020/2023稳定性护栏命中since_2020_01:cagr,since_2023_01:cagr；2020 CAGR/MaxDD差分=-0.0376/0.0061，2023=-0.0490/-0.0179，2026 CAGR=0.0163，不支持晋级。

### 本轮候选 ID 与命令

- 候选 `hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`：`promote`。假设：相对monthly-smoke把持仓18只扩至24只、单票10%降至7.5%，检验降低集中风险且保住多窗正收益。2020 CAGR/MaxDD差分 1.30/0.87pp，2023差分 0.32/-0.37pp；2026 CAGR 5.66%，年均换手 2.11x。未触发中窗护栏；关键风险收益改善且五窗正收益，具备正式相邻验证资格。
  - 五窗口同指标详情：`results/research/a_share/research_iteration_scorecard_20260907.json`；window winner/robust变化：False，tracked身份变化：False。
- 五窗实跑批次保存在 `research_iteration_manifest_20260907.json`；本路径等价增量重现命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`。覆盖 since_2017_01 / since_2020_01 / since_2023_01 / since_2025_01 / since_2026_01。
- evict/archive：`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11`。当前端点非winner/robust集合内minCAGR最弱，退出active避免候选池净扩张；保留定义与历史结果证据：`{"min_cagr": 0.04709397, "worst_maxdd": -0.23834911, "windows": ["since_2017_01", "since_2020_01", "since_2023_01", "since_2025_01", "since_2026_01"]}`。

### 下一轮 focus 提示

- guard focus：`large_liquid_core`。下一轮第一条可执行命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- 本轮此路径已经实跑；没有把同步、coverage或candidate-pass算作新增实验。其余候选未跑原因：Path2阻塞场景将证券新参数预算降至14个，优先满足12条path的竞争动作；下一轮端点推进或上述观察条件满足后继续。

### Focus 候选池

- `large_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`；`hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- `lowvol_liquid_core`：`hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`；`hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- `capacity_cost`：`hkconnect_path6_large_liquid_core_monthly_breadth24_v20260907`；`hkconnect_path6_lowvol_liquid_biweekly_smoke`。

### 沪港通 Path7（barbell quality growth）

### 上一轮候选与结果摘要

- `hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`：`keep_watch`。未触发中窗硬护栏，但跨窗仍有权衡；2020 CAGR/MaxDD差分=-0.0016/-0.0042，2023=0.0081/-0.0000，2026 CAGR=0.0085，继续观察。
- `hkconnect_path7_barbell_quality_growth_biweekly_v45_quality_balance`：`reject`。虽未触发中窗硬护栏，但2026 CAGR=-0.0499、换手=10.64，短窗收益或成本不可接受，判定reject。

### 本轮候选 ID 与命令

- 候选 `hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`：`promote`。假设：相对v9把熊市/谨慎仓位20%/58%降至15%/50%，检验2026收益风险是否改善且不中断双袖中窗收益。2020 CAGR/MaxDD差分 -0.05/-1.12pp，2023差分 0.49/1.09pp；2026 CAGR 8.36%，年均换手 5.86x。未触发中窗护栏；关键风险收益改善且五窗正收益，具备正式相邻验证资格。
  - 五窗口同指标详情：`results/research/a_share/research_iteration_scorecard_20260907.json`；window winner/robust变化：False，tracked身份变化：False。
- 五窗实跑批次保存在 `research_iteration_manifest_20260907.json`；本路径等价增量重现命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`。覆盖 since_2017_01 / since_2020_01 / since_2023_01 / since_2025_01 / since_2026_01。
- evict/archive：`hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6`。当前端点非winner/robust集合内minCAGR最弱，退出active避免候选池净扩张；保留定义与历史结果证据：`{"min_cagr": -0.0484574, "worst_maxdd": -0.18880598, "windows": ["since_2017_01", "since_2020_01", "since_2023_01", "since_2025_01", "since_2026_01"]}`。

### 下一轮 focus 提示

- guard focus：`barbell_sleeve_structure`。下一轮第一条可执行命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 本轮此路径已经实跑；没有把同步、coverage或candidate-pass算作新增实验。其余候选未跑原因：Path2阻塞场景将证券新参数预算降至14个，优先满足12条path的竞争动作；下一轮端点推进或上述观察条件满足后继续。

### Focus 候选池

- `barbell_sleeve_structure`：`hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`；`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- `biweekly_barbell`：`hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`；`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- `turnover_control`：`hkconnect_path7_barbell_biweekly_risk15_caution50_v20260907`；`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。


## 2026-09-06 迭代：Path4质量平衡待观察，Path6 v46获晋级资格（端点 2026-09-04）

### 上一轮候选与结果摘要

- 上轮Path4 v50、Path5 v34仅 `keep_watch`，Path6 monthly-smoke与Path7 v9取得 `promote`资格；本轮Path4-7各五窗确认2个候选。

### 本轮候选 ID 与命令

- 完整命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance,hkconnect_path6_large_liquid_core_monthly_v46_return_balance,hkconnect_path6_lowvol_liquid_biweekly_v47_return_balance,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_v45_quality_balance`。
- Path4 v51相对v47的2020/2023 CAGR提高 `2.93/1.43pp`、2020 MaxDD改善 `5.71pp`，但2026 CAGR `-2.13%`，判 `keep_watch`；v46触发2023 CAGR护栏且2026为负，`reject`。v47仍为正式robust观察基准。
- Path5 v36五窗零交易，`reject`；v40虽提高中窗CAGR，但2020/2023 MaxDD均恶化约 `13.87pp`且2026 CAGR `-22.57%`，`reject`。v35仍是 `robust_observation`：进入观察位，不是强稳定 winner。
- Path6 v46相对lowvol基准的2020/2023 CAGR仅低 `2.03/2.95pp`，Sharpe/回撤/换手改善且五窗为正，判 `promote`；artifact未替换正式robust/tracked。v47命中2020/2023 CAGR护栏，`reject`。
- Path7 v44中窗稳定、2023/2025略优，但2026仅 `0.85%`，判 `keep_watch`；v45换手增加约 `3.7-6.8x`且2026为负，`reject`。正式robust/tracked不变，Path4-7无 evict/archive。

### 下一轮 focus 提示

- Path4 `quality_momentum` 首条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 首条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 首条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_v46_return_balance,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 首条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum`：v51-quality-balance、v47-totalmv；`liquidity_momentum`：v50-return、v49-capacity。Path5 `pullback_definition`：v34-rewrite、v35-ytd；`retest_confirmation`：v23-lowturn、v35-ytd。Path6 `large_liquid_core`：v46-return-balance、monthly-smoke；`capacity_cost`：lowvol-smoke、v35-capacity-cost。Path7 `barbell_sleeve_structure`：v44-sleeve-balance、v9-lowturn-dual；`turnover_control`：v41-turnover-control、v9-lowturn-dual。

## 2026-09-05 迭代：Path4-7 全线实跑，核心与杠铃保持晋级资格（端点 2026-09-04）

### 上一轮候选与结果摘要

- 上轮 Path4 v49、Path5 v28 未晋级，Path6 monthly-smoke 与 Path7 v9 获得 `promote` 资格；本轮按 Path4-7 同等待遇各五窗确认1个候选。

### 本轮候选 ID 与命令

- 完整命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`。
- Path4 `v50-return-restore` 相对 v47 的2020/2023 CAGR提高 `6.13/3.60pp`、2020 MaxDD改善 `5.99pp`，但2025 Sharpe下降 `0.357`、2026 CAGR `-5.63%`，判 `keep_watch`；v47仍为正式 robust，candidate ID不变。
- Path5 `v34-pullback-definition-rewrite` 的2020/2023 CAGR仅提高 `0.69/0.94pp`，回撤和换手略差，2026 CAGR `-7.95%`，判 `keep_watch`。当前 v35 robust 的 minCAGR仍为负，只是 `robust_observation`：进入观察位，不是强稳定 winner。
- Path6 `monthly-smoke` 相对 lowvol-smoke 的2020/2023 CAGR提高 `3.82/3.26pp`、Sharpe提高约 `0.402`、换手降低 `0.88/0.70x`，且2026 CAGR仍为 `8.12%`，判 `promote`；继续保留2017/2020/2023 window winners，robust ID不变。
- Path7 `lowturn-dual-v9` 相对 core-sleeve-v3 的2020/2023 CAGR提高 `0.63/0.75pp`、Sharpe提高 `0.056/0.077`，五窗为正，判 `promote`；尚未替换 window winner/robust。Path4-7 均无 evict/archive。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard`。
- Path5 `pullback_definition` 第一条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance`。
- Path6 `large_liquid_core` 第一条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_v46_return_balance,hkconnect_path6_lowvol_liquid_biweekly_v47_return_balance`。
- Path7 `barbell_sleeve_structure` 第一条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-04 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_v45_quality_balance`。

### Focus 候选池

- Path4 `quality_momentum`：v51-quality-balance、v46-lowdraw-ytd-guard；`liquidity_momentum`：v52-return-balance、v49-capacity-guard。Path5 `pullback_definition`：v36-lowturn、v40-definition-balance；`retest_confirmation`：v33-ytd-guard、v23-lowturn。Path6 `large_liquid_core`：v46-return-balance、monthly-smoke；`capacity_cost`：v47-return-balance、v35-capacity-cost。Path7 `barbell_sleeve_structure`：v44-sleeve-balance、v45-quality-balance；`turnover_control`：v41-turnover-control、v40-ytd-guard。

## 2026-09-04 迭代：Path4-7 容量、回踩、核心与杠铃再确认（端点 2026-09-03）

### 上一轮候选与结果摘要

- 上轮 Path4 v50、Path5 v34 为 `keep_watch`，Path6 monthly-smoke 与 Path7 v9 取得 `promote` 资格；Path4 v47 与 Path5 v35 仍是弱路径观察位。

### 本轮候选 ID 与命令

- 五窗实跑 Path4 `hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、Path5 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`、Path6 `hkconnect_path6_large_liquid_core_monthly_smoke`、Path7 `hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`。完整命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-03 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`。
- Path4 v49 相对 v47 的2020/2023 CAGR仅低 `0.53/1.50pp`，回撤/换手改善且五窗为正，`keep_watch`；v47 仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 v28 的2020 MaxDD恶化 `12.80pp`、2026 CAGR `-9.70%`，`reject`；v35 的 robust 为负 minCAGR，仍只是观察位，不是强稳定 winner。
- Path6 monthly-smoke 的2020/2023 CAGR提高 `3.72/3.09pp`、Sharpe提高 `0.399/0.395`、换手更低且2026为正，`promote`；Path7 v9 的2020/2023 CAGR提高 `0.64/0.77pp`且五窗为正，`promote`。正式 robust/tracked 主体未替换，无 evict/archive。

### 下一轮 focus 提示

- Path4 首条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-03 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 首条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-03 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 首条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-03 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 首条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-03 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum`：v49-capacity、v50-return；`liquidity_momentum`：monthly-smoke、v49-capacity。Path5 `pullback_definition`：v34-rewrite、v35-ytd；`retest_confirmation`：v23-lowturn、v35-ytd。Path6 `large_liquid_core`：monthly-smoke、quality-mix-v8；`capacity_cost`：lowvol-smoke、monthly-smoke。Path7 `barbell_sleeve_structure`：lowturn-dual-v9、core-sleeve-v3；`turnover_control`：defensive-lowturn-v10、lowturn-dual-v9。

## 2026-09-03 迭代：Path4-7 收益修复、回踩、核心与杠铃再竞争（端点 2026-09-02）

### 上一轮候选与结果摘要

- 上轮 Path4 v49、Path6 v8、Path7 v7 为 `keep_watch`，Path5 v28 `reject`；Path4 v47 与 Path5 v35 仍只在观察位，不是强稳定 winner。

### 本轮候选 ID 与命令

- 五窗实跑 Path4 `hkconnect_path4_quality_momentum_monthly_v50_return_restore`、Path5 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、Path6 `hkconnect_path6_large_liquid_core_monthly_smoke`、Path7 `hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`。完整命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`。
- Path4 v50 相对 v47 的2020/2023 CAGR高 `6.20/3.72pp`，但2026为 `-7.16%`，`keep_watch`；Path5 v34 中窗小幅改善但2026为 `-8.96%`，`keep_watch`，v35仍仅观察位。Path6 monthly-smoke 的2020/2023 CAGR高 `3.73/3.10pp`、Sharpe高 `0.399/0.395`且换手更低，2026仍正 `6.20%`，`promote`。Path7 v9 的2020/2023 CAGR高 `0.62/0.73pp`且五窗为正，`promote`；正式 robust/tracked 尚未替换，无 evict/archive。

### 下一轮 focus 提示

- Path4 首条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 首条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 首条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 首条：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-02 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum`：v49-capacity、v50-return；`liquidity_momentum`：monthly-smoke、v49-capacity。Path5 `pullback_definition`：v28-redesign、v35-ytd；`retest_confirmation`：v23-lowturn、v35-ytd。Path6 `large_liquid_core`：monthly-smoke、quality-mix-v8；`capacity_cost`：lowvol-smoke、monthly-smoke。Path7 `barbell_sleeve_structure`：lowturn-dual-v9、core-sleeve-v3；`turnover_control`：defensive-lowturn-v10、lowturn-dual-v9。


## 2026-09-02 迭代：Path4-7 容量、回踩、核心与杠铃五窗再竞争（端点 2026-09-01）

### 上一轮候选与结果摘要

- 上轮 Path4 v50、Path5 v34 只 `keep_watch`；Path6 monthly-smoke 与 Path7 lowturn-dual-v9 取得 promote 资格但未替换正式 robust/tracked。

### 本轮候选 ID 与命令

- IDs：Path4 `v49_capacity_guard`、Path5 `v28_redesign_probe`、Path6 `quality_liquidity_mix_v8`、Path7 `defensive_core_sleeve_v7`。命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-01 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。
- Path4 v49 五窗正、2020/2023 CAGR仅低 `0.52/1.50pp`且回撤/换手改善，2026 `2.20%`，`keep_watch`；Path5 v28 的2020 MaxDD恶化 `12.82pp`且2026 `-10.06%`，`reject`；Path6 v8 中窗损失在3pp内、2026 `7.12%`，`keep_watch`；Path7 v7 改善中窗 CAGR/Sharpe但2026仅 `1.33%`，`keep_watch`。正式 winner/robust/tracked 未变，无 evict/archive；既有 Path4 v47 与 Path5 v35 仍只是观察位，不是强稳定 winner。

### 下一轮 focus 提示

- Path4：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-01 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-01 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-01 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7：`.venv/bin/python backtest_hkconnect.py --end-date 2026-09-01 --allow-hk-akshare-fallback --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum / liquidity_momentum`：v50-return、v47-totalmv；Path5 `pullback_definition / retest_confirmation`：v34-definition、v35-ytd；Path6 `large_liquid_core / capacity_cost`：monthly-smoke、lowvol-smoke；Path7 `barbell_sleeve_structure / turnover_control`：lowturn-dual-v9、core-sleeve-v3。

## 2026-09-01 迭代：Path4-7 收益恢复、定义与杠铃再确认（端点 2026-08-31）

### 上一轮候选与结果摘要

- Path4 `v50_return_restore` 的2020/2023 CAGR提高 `6.23/3.79pp`，但2026为 `-5.93%`且成本较高，`keep_watch`。Path5 `v34_definition_rewrite` 中窗略优但2026为 `-8.16%`，`keep_watch`；两条弱路径观察位都不是强稳定 winner。
- Path6 `large_liquid_core_monthly_smoke` 的2020/2023 CAGR提高 `3.70/3.04pp`、风险/成本更优且2026为正，`promote`；Path7 `lowturn_dual_sleeve_v9` 的2020/2023 CAGR提高 `0.63/0.74pp`且五窗为正，`promote`。两者取得正式晋级流程资格，但本轮尚未改写 formal robust/tracked；无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`。

### 下一轮 focus 提示

- Path4：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum / liquidity_momentum`：v49-capacity、v47-totalmv；Path5 `pullback_definition / retest_confirmation`：v28-redesign、v35-ytd；Path6 `large_liquid_core / capacity_cost`：quality-mix-v8、lowvol-smoke；Path7 `barbell_sleeve_structure / turnover_control`：defensive-sleeve-v7、core-sleeve-v3。

## 2026-08-31 迭代：Path4-7 回撤、定义、核心与杠铃再竞争（端点 2026-08-28）

### 上一轮候选与结果摘要

- Path4 `hkconnect_path4_quality_momentum_monthly_smoke` 虽令2020/2023 CAGR提高 `16.23/16.57pp`，但2023 MaxDD恶化 `8.69pp`、2026 CAGR `-9.89%`，触发护栏并 `reject`；正式 robust/tracked 未变。
- Path5 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair` 的2020/2023 MaxDD均恶化 `9.76pp`左右、2026 CAGR `-14.12%`且换手增约 `2.0x`，判 `reject`；假设“definition repair 可修复回踩质量”不获支持。
- Path6 `hkconnect_path6_large_liquid_core_monthly_smoke` 的2020/2023 CAGR提高 `3.61/2.85pp`、Sharpe提高 `0.411/0.425`、换手下降且2026为正，判 `promote`，取得正式晋级流程资格；artifact 未替换 formal robust/tracked。
- Path7 `hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10` 五窗均正，2020/2023 CAGR仅低 `0.69/1.05pp`且回撤接近，2026为 `5.99%`，判 `keep_watch`。四条 path 均无 evict/archive；完整卡见 `results/research/a_share/research_iteration_scorecard_20260831.json`。

### 本轮候选 ID 与命令

- 实跑 IDs：`hkconnect_path4_quality_momentum_monthly_smoke`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair`、`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum / liquidity_momentum`：v49-capacity、v50-return；Path5 `pullback_definition / retest_confirmation`：v34-definition、v28-redesign；Path6 `large_liquid_core / capacity_cost`：monthly-smoke、quality-mix-v8；Path7 `barbell_sleeve_structure / turnover_control`：lowturn-dual-v9、defensive-lowturn-v10。

## 2026-08-30 迭代：Path4-7 五窗口确认与防守前沿竞争（端点 2026-08-28）

### 上一轮候选与结果摘要

- Path4 `hkconnect_path4_quality_momentum_monthly_v49_capacity_guard` 五窗均正，相对 v47 的 2020/2023 CAGR `-0.54/-1.53pp`，但 MaxDD 改善 `2.71/0.85pp`、turnover 略降，判 `keep_watch`；正式 winner/robust/tracked 未变。
- Path5 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe` 的 2020 MaxDD 恶化 `12.82pp`、2023恶化 `4.76pp`，2026 CAGR `-8.76%`，`reject`；假设“重写 probe 可修复回踩定义”不获支持。
- Path6 `hkconnect_path6_large_liquid_core_monthly_smoke` 相对 lowvol-liquid 双周参考的 2020 CAGR/Sharpe/MaxDD 改善 `3.61pp/0.411/3.28pp`，2023 CAGR提高 `2.85pp`，2026仍正 `4.89%`，判 `promote`，获得正式晋级流程资格；本轮 artifact 未改 formal robust/tracked。
- Path7 `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7` 的 2020/2023 CAGR提高 `1.04/1.40pp` 且五窗均正，但 2026仅 `1.77%`、低参考 `7.27pp`，判 `keep_watch`。四条 path 均无 evict/archive。

### 本轮候选 ID 与命令

- 实跑 IDs：`hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`、`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`。
- Path6 `large_liquid_core` 第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum`：`...monthly_v49_capacity_guard`、`...monthly_v47_totalmv_quality`；`liquidity_momentum`：`...monthly_smoke`、`...v49_capacity_guard`。
- Path5 `pullback_definition`：`...quality_retest_v10_definition_repair`、`...quality_retest_v35_ytd_repair`；`breakout_retest`：`...quality_retest_v28_redesign_probe`、`...quality_retest_v31_pause_redesign_probe`。
- Path6 `large_liquid_core`：`...large_liquid_core_monthly_smoke`、`...large_liquid_core_biweekly_lowvol_liquidity_mix_v7`；`capacity_cost`：`...lowvol_liquid_biweekly_smoke`、`...monthly_lowvol_liquidity_mix_v6`。
- Path7 `barbell_sleeve_structure`：`...defensive_core_sleeve_v7`、`...core_sleeve_v3`；`barbell_turnover_control`：`...core_defensive_lowturn_v10`、`...core_sleeve_lowturn_v12`。

## 2026-08-29 迭代：Path4-7 质量、回踩、核心与杠铃竞争（端点 2026-08-28）

### 上一轮候选与结果摘要

- Path4：`v50/v51` 的2020 CAGR分别提高 `6.26/2.86pp`、2023提高 `3.82/1.30pp`，但2026为 `-6.21/-4.45%`，均 `keep_watch`；v47 五窗转为正但绝对收益仍弱，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：`v34` 中窗未破坏稳定性但2026为 `-8.26%`，`keep_watch`；`v23` 的2020/2023 MaxDD恶化 `16.52/13.36pp`且2026 `-14.92%`，`reject`；v35 仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：`monthly_smoke` 的2020/2023 CAGR提高 `3.61/2.85pp`、2026保持 `4.89%`，取得 `promote` 资格；`quality_mix_v8` 中窗损失控制在3pp内且2026为正，`keep_watch`；lowvol-liquid `promote` incumbent。
- Path7：`lowturn_dual_v9` 改善2020/2023 CAGR且2026为 `6.83%`，取得 `promote` 资格；`defensive-lowturn-v10` 五窗为正但略弱，`keep_watch`；core-sleeve-v3 `promote` incumbent。正式 HK Path4-7 winner/robust/tracked ID 未变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v50_return_restore`、`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum / liquidity_momentum`：v49-capacity、monthly-smoke；Path5 `pullback_definition / retest_confirmation`：v28-redesign、v10-definition；Path6 `large_liquid_core / lowvol_liquid_core`：monthly-smoke、lowvol-mix-v7；Path7 `barbell_sleeve_structure / turnover_control`：defensive-sleeve-v7、defensive-lowturn-v10。

## 2026-08-28 迭代：Path4-7 质量、回踩、核心与杠铃再竞争（端点 2026-08-27）

### 上一轮候选与结果摘要

- Path4：`v49_capacity` 五窗为正、换手约 `1.4-1.9x`，但绝对收益略弱于v47，`keep_watch`；`monthly_smoke` 虽显著提高中窗CAGR，却使2023 MaxDD恶化 `8.69pp`且2026为负，`reject`。v47继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：`v28/v10` 均触发中窗MaxDD护栏且2026为负，`reject`；v35继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：`monthly_smoke` 的2020/2023 CAGR提高 `3.59/2.83pp`、Sharpe提高 `0.411/0.425`，2026仍正，取得 `promote` 资格；`quality_mix_v8` 五窗正收益且无护栏，`keep_watch`；lowvol-liquid `promote` incumbent。
- Path7：`lowturn_dual_v9` 改善中窗且2026为正，取得 `promote` 资格；`defensive_sleeve_v7` 中窗改善但2026仅 `1.65%`，`keep_watch`；core-sleeve-v3 `promote` incumbent。正式 HK Path4-7 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path4_quality_momentum_monthly_smoke`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-27 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum / liquidity_momentum`：v50-return、v51-quality；Path5 `pullback_definition / retest_confirmation`：v34-rewrite、v23-lowturn；Path6 `large_liquid_core / lowvol_liquid_core`：monthly-smoke、quality-mix-v8；Path7 `barbell_sleeve_structure / turnover_control`：lowturn-dual-v9、defensive-lowturn-v10。

## 2026-08-27 迭代：Path4-7 收益、回踩、核心与杠铃竞争（端点 2026-08-26）

### 上一轮候选与结果摘要

- Path4：`v50/v51` 的 2020/2023 CAGR分别提高 `6.30/3.89pp` 与 `2.85/1.27pp`，无中窗护栏命中，但 2026 CAGR为 `-5.56/-4.37%`，均 `keep_watch`；v47 minCAGR弱，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：`v34` 中窗稳定但2026 CAGR `-8.56%`，`keep_watch`；`v17` 的2020/2023 MaxDD恶化 `16.43/13.56pp`、2026 `-17.30%`且换手 `12.77x`，`reject`；v35 继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：`monthly_smoke` 的 2020/2023 CAGR提高 `3.57/2.78pp`、Sharpe提高 `0.411/0.425`、换手下降且2026为正，取得 `promote` 资格；`quality_mix_v8` 中窗损失控制在3pp内且2026为正，`keep_watch`；lowvol-liquid `promote` incumbent。
- Path7：`lowturn_dual_v9` 改善2020/2023 CAGR且2026为正，取得 `promote` 资格；`defensive-lowturn-v10` 中窗稳定但收益略弱，`keep_watch`；core-sleeve-v3 `promote` incumbent。正式 HK Path4-7 robust/tracked ID 未改变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v50_return_restore`、`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v17_retest_confirmation`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v17_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum / liquidity_momentum`：v49-capacity、monthly-smoke；Path5 `pullback_definition / retest_confirmation`：v28-redesign、v10-definition；Path6 `large_liquid_core / lowvol_liquid_core`：monthly-smoke、quality-mix-v8；Path7 `barbell_sleeve_structure / turnover_control`：lowturn-dual-v9、defensive-sleeve-v7。

## 2026-08-26 迭代：Path4-7 质量、回踩、核心与杠铃再竞争（端点 2026-08-25）

### 上一轮候选与结果摘要

- Path4：`v49` 五窗全正、2020/2023 CAGR仅低于 v47 `0.54/1.54pp` 且换手更低，判 `keep_watch`；`monthly_smoke` 虽令2020/2023 CAGR提高 `16.42/16.93pp`，但2023 MaxDD恶化 `8.69pp`且2026 CAGR `-8.66%`，触发护栏并 `reject`。v47 绝对 minCAGR 仅 `3.89%`，维持 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：`v28/v10` 虽改善部分 CAGR，但2020 MaxDD分别恶化 `12.82/9.76pp`，2026 CAGR为 `-9.82/-15.68%`，均 `reject`；v35 的2026 CAGR仍为 `-6.50%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：`quality_mix_v8` 的2020/2023 CAGR仅下降 `2.23/2.55pp`、2025提高 `2.73pp`且2026保持正收益，判 `keep_watch`；`lowvol_mix_v7` 的2023 CAGR下降 `3.37pp`并触发护栏，`reject`；lowvol-liquid 五窗确认 `promote` incumbent。
- Path7：`defensive-lowturn-v10` 五窗全正、中窗稳定且2025提高 `1.39pp`，但2026 CAGR下降 `2.98pp`，判 `keep_watch`；`defensive-sleeve-v7` 改善2020/2023/2025，2026仍正但下降 `7.24pp`，判 `keep_watch`；core-sleeve-v3 `promote` incumbent。正式 HK Path4-7 robust/tracked ID 未改变，无 evict/archive；完整卡见 `results/research/a_share/research_iteration_scorecard_20260826.json`。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path4_quality_momentum_monthly_smoke`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`、`hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v17_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum / liquidity_momentum`：v50-return、v51-quality；Path5 `pullback_definition / retest_confirmation`：v34-definition、v17-confirmation；Path6 `large_liquid_core / lowvol_liquid_core`：monthly-smoke、quality-mix-v8；Path7 `barbell_sleeve_structure / turnover_control`：lowturn-dual-v9、defensive-lowturn-v10。

## 2026-08-25 迭代：Path4-7 质量、回踩、核心与杠铃竞争（端点 2026-08-24）

### 上一轮候选与结果摘要

- Path4：`v50/v51` 均改善2020/2023 CAGR且未触发中窗护栏，但2026 CAGR为 `-4.98/-4.70%`，均 `keep_watch`；v47 2026为正但绝对 minCAGR 仍弱，维持 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：`ytd-repair-v2` 的2020/2023 MaxDD均恶化约 `19.74pp`且2026 CAGR `-32.76%`，`reject`；`v34` 中窗稳定但2026 `-9.33%`，`keep_watch`；v35 继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：`monthly_smoke` 的2020/2023 CAGR提高 `3.59/2.83pp`、Sharpe提高 `0.411/0.425`、换手下降且2026为正，判 `promote` 资格；`lowvol_mix_v7` 的2023 CAGR下降 `3.38pp`，触发护栏并 `reject`；lowvol-liquid `promote` incumbent。
- Path7：`v44` 中窗稳定但2026 CAGR `-1.06%`，`keep_watch`；`lowturn_dual_v9` 改善2020/2023 CAGR且五窗保持正收益，判 `promote` 资格；core-sleeve-v3 `promote` incumbent。正式 HK Path4-7 robust/tracked ID 未改变，无 evict/archive。
- 首批 plan 中 `Path5 v36/v39、Path6 v46/v47、Path7 v45` 共5个历史 ID 已不在当前生成集合，实际空跑不计实验数；本轮以 `Path5 ytd-v2/v34、Path6 monthly-smoke/lowvol-v7、Path7 lowturn-v9` 补足，最终 Path4-7 有效实跑 `3/3/3/3`。完整卡见 `results/research/a_share/research_iteration_scorecard_20260825.json`。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v50_return_restore`、`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_ytd_repair_v2`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`、`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_ytd_repair_v2,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum / liquidity_momentum`：v49-capacity、monthly-smoke；Path5 `pullback_definition / retest_confirmation`：v28-redesign、v10-definition；Path6 `large_liquid_core / lowvol_liquid_core`：quality-mix-v8、lowvol-mix-v7；Path7 `barbell_sleeve_structure / turnover_control`：defensive-lowturn-v10、defensive-sleeve-v7。

## 2026-08-24 迭代：Path4-7 质量、定义、核心与杠铃再竞争（端点 2026-08-21）

### 上一轮候选与结果摘要

- Path4：`monthly_smoke` 的 2020/2023 CAGR提高 `16.42/16.93pp`，但 2023 MaxDD恶化 `8.69pp`且2026为负，`keep_watch`；`v43` 多项护栏命中并 `reject`；v47 仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：`v13/v23` 虽提高中窗CAGR，但 MaxDD恶化 `13-18pp`、turnover增至约 `8-12x`且2026为负，均 `reject`；v35继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：`monthly_smoke` 的 2020/2023 CAGR提高 `3.60/2.84pp`、Sharpe提高 `0.411/0.425`、换手下降且2026仍正，判 `promote` 资格；相邻 artifact 未替换正式 robust。`lowvol_mix_v7` 因2023 CAGR下降 `3.45pp`而 `reject`，lowvol-liquid `promote` incumbent。
- Path7：`defensive-lowturn-v10` 中窗稳定且2026为正，`keep_watch`；`growth-dynamic-v6` 2026近零且换手增加约 `4x`，`reject`；core-sleeve-v3 `promote` incumbent。Path4-7 正式 winner/robust/tracked 未变，无 evict/archive。完整卡见 `results/research/a_share/research_iteration_scorecard_20260824.json`。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_smoke`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v13_ytd_guard`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v13_ytd_guard,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_pullback_continuation_monthly_v39_definition_balance,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_v46_return_balance,hkconnect_path6_lowvol_liquid_biweekly_v47_return_balance,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：下一轮第一条命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_v45_quality_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum / liquidity_momentum`：v50-return、v51-quality；Path5 `pullback_definition / retest_confirmation`：v36-lowturn、v39-balance；Path6 `large_liquid_core / lowvol_liquid_core`：v46-return、v47-return；Path7 `barbell_sleeve_structure / turnover_control`：v44-balance、v45-quality。

## 2026-08-23 迭代：Path4-7 质量、回踩、核心与杠铃再竞争（端点 2026-08-21）

### 上一轮候选与结果摘要

- Path4：`v49/v51` 均未形成跨窗新前沿，`keep_watch`；v51 虽改善中窗但 2026为负。v47 仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：`v28` 的 2020 MaxDD恶化 `12.82pp`，`reject`；`v34` 中窗未破坏但 2026仍负，`keep_watch`；v35 继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：`monthly_smoke` 的 2020/2023 CAGR提高 `3.60/2.84pp`、Sharpe提高 `0.411/0.425`，但 2026落后 `6.87pp`，本轮从前次 `promote` 降为 `keep_watch`；`quality_mix_v8` 也 `keep_watch`，lowvol-liquid 五窗确认 `promote` incumbent。
- Path7：`lowturn_dual_sleeve_v9` 的 2020/2023 CAGR提高 `0.62/0.72pp`、Sharpe提高 `0.056/0.076`，2026保持正且未触发护栏，判 `promote` 资格；相邻 artifact 同步后未成为新 window winner/robust。`defensive_core_sleeve_v7` `keep_watch`，core-sleeve-v3 `promote` incumbent。Path4-7 无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v13_ytd_guard,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum / capacity_cost`：monthly-smoke、v49-capacity；`liquidity_momentum / ytd_guard`：v43-ytd、v47-totalmv。Path5 `pullback_definition / pause_or_redesign`：v28-redesign、v34-rewrite；`retest_confirmation`：v13-ytd、v23-lowturn。Path6 `large_liquid_core / capacity_cost`：monthly-smoke、quality-mix-v8；`lowvol_liquid_core`：lowvol-liquid、lowvol-mix-v7。Path7 `barbell_sleeve_structure / turnover_control`：lowturn-dual-v9、defensive-sleeve-v7；`biweekly_barbell`：core-sleeve-v3、defensive-lowturn-v10。

## 2026-08-22 迭代：Path4-7 流动性、回踩、核心与杠铃复核（端点 2026-08-21）

### 上一轮候选与结果摘要

- Path4：`liquidity_v40/v43` 相对 v47 的 2023 CAGR下降 `4.85/5.43pp`、Sharpe下降 `0.438/0.451`、MaxDD恶化 `14.17/13.53pp`，且 2026为负，均 `reject`；v47 五窗 minCAGR仅 `6.13%`，维持 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：`monthly_ytd_v2` 的 2020/2023 MaxDD均恶化约 `19.7pp`、2026 CAGR `-30.96%`，`reject`；`v34_rewrite` 中窗无硬护栏但 2026 `-8.36%`，`keep_watch`；v35 minCAGR为负，仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：`lowvol_mix_v7` 的 2023 CAGR下降 `3.45pp`，`reject`；`monthly_smoke` 的 2020/2023 CAGR改善 `3.60/2.84pp`，回撤、Sharpe和换手同步改善，2026仍为正 `6.38%`，判 `promote` 资格；lowvol-liquid 同窗 `promote` incumbent。artifact 正式 robust 仍为 lowvol-liquid。
- Path7：`defensive_lowturn_v10` 中窗未破坏稳定性但 2026 CAGR低 `3.81pp`，`keep_watch`；`growth_dynamic_v6` 2026仅 `0.14%`且 turnover高约 `4.18x`，`reject`；core-sleeve-v3 同窗 `promote` incumbent。Path4-7 无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_ytd_repair_v2`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7`、`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_ytd_repair_v2,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum / capacity_cost`：v49-capacity、v51-quality；`liquidity_momentum / ytd_guard`：v47-totalmv、v43-ytd。Path5 `pullback_definition / pause_or_redesign`：v28-redesign、v34-rewrite；`retest_confirmation`：v13-ytd、v35-ytd。Path6 `large_liquid_core / capacity_cost`：monthly-smoke、quality-mix-v8；`lowvol_liquid_core`：lowvol-liquid、lowvol-mix-v7。Path7 `barbell_sleeve_structure / turnover_control`：lowturn-dual-v9、defensive-sleeve-v7；`biweekly_barbell`：core-sleeve-v3、defensive-lowturn-v10。

## 2026-08-21 迭代：Path4-7 质量、回踩、核心与杠铃竞争（端点 2026-08-20）

### 上一轮候选与结果摘要

- Path4：`monthly_smoke` 的 2020/2023 CAGR提高 `16.48/17.05pp`，但 2023 MaxDD恶化 `8.69pp`、2026 CAGR `-9.70%`，`reject`；`v49_capacity_guard` 未触发中窗护栏且 2026为正 `1.92%`，`keep_watch`；v47 仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：breakout `v13/v23` 的 2020/2023 MaxDD恶化约 `13-18pp`、2026 CAGR为 `-14.71/-16.03%`，均 `reject`；v35 minCAGR为负，维持 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：`monthly_smoke` 的 2020/2023 CAGR改善 `3.50/2.64pp`、2026为 `3.94%`，获 `promote` 资格；`quality_mix_v8` 中窗无硬护栏且 2026 `5.53%`，`keep_watch`；lowvol-liquid 同窗 `promote` incumbent。
- Path7：`lowturn_dual_v9` 与 `defensive_sleeve_v7` 均改善 2020/2023 CAGR且未触发中窗护栏，2026分别为 `6.96/1.92%`，均获 `promote` 资格；core-sleeve-v3 同窗 `promote` incumbent。artifact 与运行前 `HEAD` 一致，Path4-7 正式 winner/robust/tracked 未变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_smoke`、`hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v13_ytd_guard`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-20 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v13_ytd_guard,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_ytd_repair_v2,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：v40-liquidity、v43-ytd；`capacity_cost` / `ytd_guard`：v49-capacity、v47-totalmv。
- Path5 `pullback_definition` / `pause_or_redesign`：monthly-ytd-v2、v34-rewrite；`retest_confirmation`：v13-ytd、v35-ytd。
- Path6 `large_liquid_core` / `capacity_cost`：lowvol-mix-v7、monthly-smoke；`lowvol_liquid_core`：lowvol-liquid、quality-mix-v8。
- Path7 `barbell_sleeve_structure` / `turnover_control`：defensive-lowturn-v10、growth-dynamic-v6；`biweekly_barbell`：core-sleeve-v3、lowturn-dual-v9。

## 2026-08-20 迭代：Path4-7 容量、回踩、核心与杠铃确认（端点 2026-08-19）

### 上一轮候选与结果摘要

- Path4：`v49_capacity_guard` 未触发中窗护栏且回撤/换手改善，但 2026 CAGR 仅 `0.62%`，`keep_watch`；`ytd_guard_v3` 触发 2023 MaxDD 护栏且 2026 `-13.64%`，`reject`；`v47_totalmv_quality` minCAGR 仅 `1.46%`，为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：`v28_redesign_probe` 触发 2020 MaxDD 护栏且 2026 `-13.20%`，`reject`；`v34_pullback_definition_rewrite` 中窗未触发硬阈值但 2026 `-10.10%`，`keep_watch`；`v35_ytd_repair` 2026 `-7.55%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：`monthly_lowturn_v4` 2026 仅 `0.15%`，`keep_watch`；`monthly_smoke` 的 2020/2023 CAGR 改善 `3.56/2.75pp`、风险和换手同步改善、2026 `3.03%`，获 `promote` 资格；`lowvol_liquid_biweekly_smoke` 同窗 `promote` incumbent。
- Path7：`lowturn_dual_sleeve_v9` 的 2020/2023 CAGR 改善 `0.55/0.58pp`、无护栏命中且 2026 `5.33%`，获 `promote` 资格；`core_defensive_lowturn_v10` 虽风险改善但短窗 CAGR 下降 `4.53pp`，`keep_watch`；`core_sleeve_v3` 同窗 `promote` incumbent。Path4-7 正式 winner/robust/tracked ID 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path4_quality_momentum_monthly_ytd_guard_v3`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_lowturn_v4`、`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-19 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_ytd_guard_v3,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v13_ytd_guard,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `capacity_cost`：monthly-smoke、v49-capacity；`liquidity_momentum` / `ytd_guard`：v47-totalmv、v3-ytd。
- Path5 `pullback_definition` / `pause_or_redesign`：v13-ytd、v23-lowturn；`retest_confirmation`：v34-rewrite、v35-ytd。
- Path6 `large_liquid_core` / `capacity_cost`：monthly-smoke、quality-mix-v8；`lowvol_liquid_core`：lowvol-liquid、monthly-lowturn-v4。
- Path7 `barbell_sleeve_structure` / `turnover_control`：lowturn-dual-v9、defensive-sleeve-v7；`biweekly_barbell`：core-sleeve-v3、defensive-lowturn-v10。

## 2026-08-19 迭代：Path4-7 全路径竞争复核（端点 2026-08-18）

### 上一轮候选与结果摘要

- Path4：`liquidity_v10/v27` 的 2023 CAGR下降 `7.72/3.67pp`、Sharpe下降 `0.559/0.397`、MaxDD恶化 `17.35/13.66pp`，2026 CAGR为 `-13.95/-7.99%`，均 `reject`；v47 2026 CAGR仅 `1.35%`，仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：`v34_pullback_definition` 中窗小幅改善但 2026 CAGR `-9.16%`，`keep_watch`；`v10_definition_repair` 的 2020/2023 MaxDD均恶化 `9.76pp` 且 2026 `-15.21%`，`reject`；v35 仍为负 minCAGR 的 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：lowvol-mix-v7 的 2023 CAGR下降 `3.56pp`，但 2026仍为正 `1.67%`，`keep_watch`；quality-lowturn-v11 的 2023 CAGR下降 `3.73pp` 且 2026转负，`reject`；lowvol-liquid 同窗 `promote` incumbent。
- Path7：defensive-sleeve-v7 的 2020/2023/2025 CAGR提高 `1.03/1.39/2.29pp`，中窗无护栏命中且 2026仍为正，取得 `promote` 资格；growth-dynamic-v6 2026为负且 turnover增至 `10.25x`，`reject`；core-sleeve-v3 同窗 `promote` incumbent。artifact 同步后 Path4-7 所有 window winner/robust/tracked 与 `HEAD` 相同，v7 未替换正式 robust；无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7`、`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_ytd_guard_v3,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：v49-capacity、ytd-guard-v3；`capacity_cost`：v49、v47。Path5 `pullback_definition` / `pause_or_redesign`：v28-redesign、v34-rewrite；`retest_confirmation`：v13-ytd、v35-ytd。Path6 `large_liquid_core` / `capacity_cost`：monthly-lowturn-v4、monthly-smoke；`lowvol_liquid_core`：lowvol-liquid、quality-mix-v8。Path7 `barbell_sleeve_structure` / `turnover_control`：lowturn-dual-v9、defensive-lowturn-v10；`biweekly_barbell`：core-sleeve-v3、v7-defensive-sleeve。

## 2026-08-18 迭代：Path4/5 新参数确认与 Path6/7 排队（端点 2026-08-18）

### 上一轮候选与结果摘要

- Path4：`v50_return_restore` / `v51_quality_balance` 相对 v47 改善 2020 CAGR `6.38/2.86pp`，但 2026 CAGR降至 `-7.94/-7.43%`，分别触发 CAGR 或 Sharpe 护栏，只作 `keep_watch`；v47 仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：`breakout_v5` / `pullback_v4` 虽改善中窗 CAGR，却让 2020/2023 MaxDD恶化约 `10-14pp`，2026 CAGR降至 `-18.63/-20.80%`，且 turnover显著上升，均 `reject`；v35 仍是负 minCAGR 的 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6/7：复核上一轮，Path6 `lowvol_liquid` 与 Path7 `core_sleeve_v3` 维持 `promote` incumbent；本轮因 23:07 启动、HK 新增预算已给 Path2/4/5 且需完成全 tracked 同端点同步，Path6/7 未实跑新 ID。artifact 同步后 Path6 ID 不变；Path7 `since_2023_01` window winner 由 `defensive_v2` 更新为 `biweekly_smoke`，robust 仍为 `core_sleeve_v3`，属于端点同步变化，不是新增候选晋级。无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v50_return_restore`、`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v5`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v4`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- 实跑命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-08-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v5,hkconnect_path5_pullback_continuation_monthly_quality_retest_v4,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11,hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 转 `liquidity_momentum`，硬条件是 2026 转正；Path5 暂停 breakout/pullback 同形扩参，先重定义风险边界；Path6/7 因本轮未新增实跑，下一轮优先执行上述两条精确命令。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：v50-return、v51-quality；`ytd_guard` / `capacity_cost`：v49-capacity、v47-totalmv。
- Path5 `pullback_definition` / `pause_or_redesign`：breakout-v5、pullback-v4；`retest_confirmation`：v34-rewrite、v35-ytd。
- Path6 `large_liquid_core` / `capacity_cost`：lowvol-mix-v7、quality-lowturn-v11；`lowvol_liquid_core`：lowvol-liquid、quality-mix-v8。
- Path7 `barbell_sleeve_structure` / `turnover_control`：defensive-sleeve-v7、growth-dynamic-v6；`biweekly_barbell`：core-sleeve-v3、lowturn-dual-v9。

## 2026-08-16 迭代：Path4-7 独立风险收益竞争（端点 2026-08-14）

### 上一轮候选与结果摘要

- Path4：`v49_capacity_guard` 未触发中窗护栏且 turnover 更低，但 2026 CAGR `-1.72%`，`keep_watch`；`ytd_guard_v3` 虽大幅改善中窗 CAGR，却令 2023 MaxDD恶化 `8.14pp`、2026 CAGR `-15.98%`，`reject`；v47 minCAGR `-1.16%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：`v34_rewrite` 中窗小幅改善但 2026 CAGR `-10.16%`，`keep_watch`；`v10_definition_repair` 在 2020/2023 MaxDD均恶化 `9.76pp`，`reject`；v35 minCAGR `-7.49%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：`liquidity_mix_v3` / `quality_mix_v8` 中窗未破坏稳定性，但 2026 CAGR仅 `-0.03%/0.74%`，均 `keep_watch`；`lowvol_liquid` 五窗全正，同窗 `promote` incumbent。
- Path7：`lowturn_dual_sleeve_v9` 的 2020/2023 CAGR改善 `0.63/0.74pp`，2025 CAGR/MaxDD改善 `1.52/1.23pp`，2026 CAGR保持 `2.69%`，确认 `promote` 资格；`core_defensive_lowturn_v10` 仅 `keep_watch`，`core_sleeve_v3` 同窗 `promote` incumbent。Path4-7 正式 window winner/robust/tracked 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path4_quality_momentum_monthly_ytd_guard_v3`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_biweekly_liquidity_mix_v3`、`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-14 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_ytd_guard_v3,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_biweekly_liquidity_mix_v3,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v5,hkconnect_path5_pullback_continuation_monthly_quality_retest_v4,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：v50-return、v51-quality；`ytd_guard` / `capacity_cost`：v49-capacity、v47-totalmv。
- Path5 `pullback_definition` / `pause_or_redesign`：breakout-v5、pullback-v4；`retest_confirmation`：v34-rewrite、v35-ytd。
- Path6 `large_liquid_core` / `capacity_cost`：lowvol-mix-v7、quality-lowturn-v11；`lowvol_liquid_core`：lowvol-liquid、quality-mix-v8。
- Path7 `barbell_sleeve_structure` / `turnover_control`：defensive-sleeve-v7、growth-dynamic-v6；`biweekly_barbell`：core-sleeve-v3、lowturn-dual-v9。

## 2026-08-15 迭代：Path4-7 收益恢复与结构确认（端点 2026-08-14）

### 上一轮候选与结果摘要

- Path4：`v50_return_restore` / `v51_quality_balance` 相对 robust v47 将 2020/2023 CAGR改善 `6.39/4.06pp` 与 `2.87/1.31pp`，但 2026 CAGR为 `-10.11%/-9.75%`，均 `keep_watch`；v47 minCAGR `-1.16%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：`v34_pullback_definition_rewrite` 中窗小幅改善但 2026 `-10.16%`，`keep_watch`；`v31_pause_redesign` 的 2020 MaxDD恶化 `5.33pp` 且 2026 `-12.31%`，`reject`；v35 minCAGR `-7.49%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：`monthly_lowturn_v4` / `monthly_smoke` 为 `keep_watch`；后者 2020/2023 CAGR改善 `3.56/2.76pp`，但 2026仍为 `-0.61%`。`lowvol_liquid_biweekly_smoke` 五窗全正并同窗 `promote` incumbent。
- Path7：`lowturn_dual_sleeve_v9` 的 2020/2023 CAGR改善 `0.63/0.74pp`，2023/2025 MaxDD改善，2026 CAGR保持 `2.69%`，取得 `promote` 资格；`core_defensive_dynamic_v11` 2026为 `-3.55%`，`keep_watch`；`core_sleeve_v3` 同窗 `promote` incumbent。Path4-7 正式 robust/tracked 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v50_return_restore`、`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_lowturn_v4`、`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_dynamic_v11`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-14 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_dynamic_v11,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_ytd_guard_v3,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_liquidity_mix_v3,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：v49-capacity、ytd-guard-v3；`ytd_guard` / `capacity_cost`：v49、v47。
- Path5 `pullback_definition` / `pause_or_redesign`：v34-rewrite、v10-repair；`retest_confirmation`：v30-ytd、v35-ytd。
- Path6 `large_liquid_core` / `capacity_cost`：liquidity-mix-v3、quality-mix-v8；`lowvol_liquid_core`：lowvol-liquid、monthly-smoke。
- Path7 `barbell_sleeve_structure` / `turnover_control`：lowturn-dual-v9、defensive-lowturn-v10；`biweekly_barbell`：core-sleeve-v3、lowturn-dual-v9。

## 2026-08-14 迭代：Path4-7 风险修复与杠铃确认（端点 2026-08-13）

### 上一轮候选与结果摘要

- Path4：`liquidity_momentum_biweekly_quality_lowdraw_v10` 与 `...quality_lowdraw_v27_liquidity_momentum_repair` 均触发 2020/2023 CAGR、Sharpe 或 MaxDD 护栏且 2026 为负，均 `reject`；`quality_momentum_monthly_v47_totalmv_quality` 的 2026 CAGR 仅约 `0.2%`，仍为 `robust_observation`，进入观察位，不是强稳定 winner。假设中的流动性动量风险修复未成立。
- Path5：`breakout_retest_biweekly_quality_confirm_v11_retest_confirmation`、`...v23_retest_confirmation_lowturn` 的中窗 MaxDD 恶化超过 `5pp` 且 2026 为负，均 `reject`；`...v35_ytd_repair` 的 minCAGR 约 `-6.8%`，仅为 `robust_observation`，进入观察位，不是强稳定 winner。回踩定义仍未建立稳定风险边界。
- Path6：`biweekly_liquidity_mix_v3`、`biweekly_quality_liquidity_mix_v8` 未触发 2020/2023 护栏，但 2026 CAGR 仅约 `1.3%/2.3%`，均 `keep_watch`；`lowvol_liquid_biweekly_smoke` 同窗确认 incumbent `promote`。
- Path7：`lowturn_dual_sleeve_v9` 在 2020/2023 CAGR 提升约 `0.6/0.7pp`，2023/2025/2026 MaxDD 均改善，2026 CAGR 保持约 `4.5%`，判定 `promote` 资格；`core_defensive_lowturn_v10` 为 `keep_watch`，`core_sleeve_v3` 同窗确认 incumbent `promote`。artifact 同步后 Path4-7 正式 winner/robust/tracked ID 均未改变；无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260814.json`。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_biweekly_liquidity_mix_v3`、`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-13 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_biweekly_liquidity_mix_v3,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_dynamic_v11,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：v50-return、v51-quality；`ytd_guard` / `capacity_cost`：v49-capacity、v47-totalmv。
- Path5 `pullback_definition` / `pause_or_redesign`：v34-rewrite、v31-redesign；`retest_confirmation`：v30-ytd、v35-ytd。
- Path6 `large_liquid_core` / `capacity_cost`：monthly-lowturn-v4、monthly-smoke；`lowvol_liquid_core`：lowvol-liquid、quality-mix-v8。
- Path7 `barbell_sleeve_structure` / `turnover_control`：lowturn-dual-v9、defensive-dynamic-v11；`biweekly_barbell`：core-sleeve-v3、lowturn-dual-v9。

## 2026-08-13 二次迭代：Path4-7 风险收益边界复核（端点 2026-08-12）

### 上一轮候选与结果摘要

- Path4：v50/v51 在 2020/2023 CAGR 改善 `6.40/4.07pp` 与 `2.94/1.44pp`，但 2026 为 `-10.26%/-9.26%`，均 `keep_watch`；v47 绝对收益弱且 2026 为负，只作 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：v34 的 2020/2023/2025 CAGR 小幅改善，但 2026 为 `-10.32%`，`keep_watch`；v35 仍为负 minCAGR 的 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：monthly-lowturn-v4 / monthly-smoke 的 2026 CAGR 为 `-2.02%/0.27%`，均 `keep_watch`；lowvol-liquid incumbent `promote`。
- Path7：`lowturn_dual_sleeve_v9` 在 2020/2023/2025 CAGR 提高 `0.58/0.64/1.27pp`，2023/2025/2026 MaxDD 改善 `1.16/1.23/1.44pp`，2026 CAGR 仍为正且仅下降 `2.95pp`，判定 `promote`；artifact 同步后未替换正式 robust/tracked。core-sleeve-v3 为 incumbent `promote`。无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260813_iter2.json`。

### 本轮候选 ID 与命令

- Path4：`hkconnect_path4_quality_momentum_monthly_v50_return_restore`、`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6：`hkconnect_path6_large_liquid_core_monthly_lowturn_v4`、`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_liquidity_mix_v3,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：liquidity-v10、v27；`capacity_cost`：v49、v47。Path5 `pullback_definition` / `retest_confirmation`：v34、retest-v23；`pause_or_redesign`：v31、v35。Path6 `large_liquid_core` / `capacity_cost`：liquidity-v3、quality-v8；`lowvol_liquid_core`：lowvol-liquid、monthly-smoke。Path7 `barbell_sleeve_structure` / `turnover_control`：v9、v10；`biweekly_barbell`：v9、core-sleeve-v3。

## 2026-08-13 迭代：Path4-7 独立竞争（端点 2026-08-12）

### 上一轮候选与结果摘要

- Path4：capacity-v49 的 2020/2023 CAGR `7.60%/10.40%`、turnover `1.36x/1.50x`，容量假设得到支持，但 2026 为 `-1.44%`，`keep_watch`；v47 的 2026 为 `-1.28%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：pause-v31 的 2020 MaxDD 相对 v35 恶化 `5.33pp` 且 2026 为 `-12.47%`，`reject`；v35 绝对收益弱且 2026 为 `-7.66%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：monthly-smoke 的 2020/2023 CAGR `17.16%/23.25%`、turnover `1.20x/1.11x`，但 2026 CAGR 仅 `0.27%`，`keep_watch`；lowvol-liquid 同窗确认 `promote` incumbent。
- Path7：structure-v33 的 2020/2023 CAGR 相对 core-sleeve-v3 下降 `6.05pp/9.91pp` 且 2026 为负，`reject`；core-sleeve-v3 同窗确认 `promote` incumbent。Path4-7 正式 winner/robust/tracked 未改变，无新增 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260813.json`。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：v50-return、v51-quality；`capacity_cost`：v49-capacity、v47-totalmv。
- Path5 `pullback_definition` / `pause_or_redesign`：v34-rewrite、v31-pause；`retest_confirmation`：v34-rewrite、v35-ytd-repair。
- Path6 `large_liquid_core` / `capacity_cost`：monthly-lowturn-v4、monthly-smoke；`lowvol_liquid_core`：lowvol-liquid、monthly-smoke。
- Path7 `barbell_sleeve_structure` / `turnover_control`：lowturn-dual-v9、core-sleeve-v3；`biweekly_barbell`：core-sleeve-v3、lowturn-dual-v9。

## 2026-08-12 四次迭代：Path4-7 终端竞争（端点 2026-08-11）

### 上一轮候选与结果摘要

- Path4：v37 为 2020/2023/2026 CAGR `11.79%/12.06%/-10.71%`，`keep_watch`；v34 绝对收益更弱，`reject`；v47 的 2026 仍 `-0.49%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：v34 为 `4.08%/4.91%/-10.50%`，回撤浅但短窗仍负，`keep_watch`；v25 `reject`；v35 绝对收益弱且 2026 为负，`robust_observation`，进入观察位，不是强稳定 winner。
- Path6：v32 的 2026 CAGR `-7.99%`，`reject`；monthly-smoke 五窗为正但 2026 仅 `2.04%`，`keep_watch`；lowvol-liquid 以 `13.79%/20.87%/9.46%` 同窗确认 `promote` incumbent。
- Path7：turnover-v34 / monthly-v37 的 2026 CAGR `-4.11%/-9.15%`，均 `reject`；core-sleeve-v3 以 `12.94%/19.45%/7.45%` 同窗确认 `promote` incumbent。Path4-7 正式 winner/robust/tracked 均未改变，无新增 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260812_iter4.json`。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_lowdraw_v37_quality_momentum_ytd_guard`、`hkconnect_path4_quality_momentum_monthly_ytd_positive_v34_ytd_guard`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`...v25_pullback_definition_lowturn`、`...v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_ytd_positive_v32_large_liquid_ytd_repair`、`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`、`hkconnect_path7_barbell_monthly_quality_sleeve_v37_barbell_trigger_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v37_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_ytd_positive_v34_ytd_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v25_pullback_definition_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_ytd_positive_v32_large_liquid_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control,hkconnect_path7_barbell_monthly_quality_sleeve_v37_barbell_trigger_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：v49、v47；`capacity_cost`：v49、monthly-smoke。
- Path5 `pullback_definition` / `pause_or_redesign`：v31、v35；`retest_confirmation`：v34、v35。
- Path6 `large_liquid_core` / `capacity_cost`：monthly-smoke、lowvol-liquid；`lowvol_liquid_core`：lowvol-liquid、v37。
- Path7 `barbell_sleeve_structure` / `turnover_control`：v33、core-sleeve-v3；`biweekly_barbell`：core-sleeve-v3、v35。

## 2026-08-12 三次迭代：Path4-7 独立竞争（端点 2026-08-11）

### 上一轮候选与结果摘要

- Path4：v48 为 `9.97%/11.61%/-10.41%`（2020/2023/2026 CAGR），`reject`；v49 为 `7.65%/10.50%/-0.91%`，回撤/容量较好但相邻短窗仍负，`keep_watch`；v47 为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：v28 为 `4.29%/5.39%/-14.44%`，`reject`；v31 回撤更浅但 2026 `-12.81%`，`keep_watch`；v35 绝对收益弱且 2026 `-7.80%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：v35 为 `7.39%/12.39%/-4.60%`，`keep_watch`；v39 为 `7.36%/11.75%/-7.68%`，`reject`；lowvol-liquid 以 `13.79%/20.87%/9.46%` 同窗确认 `promote` incumbent。
- Path7：v33 的 MaxDD/turnover 改善，但 CAGR 为 `6.80%/9.36%/-1.85%`，`keep_watch`；v36 五窗零交易，`reject`；core-sleeve-v3 以 `12.94%/19.45%/7.45%` 同窗确认 `promote` incumbent。Path4-7 winner/robust/tracked 均未改变，无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260812_iter3.json`。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v48_quality_drawdown_balance`、`hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v48_quality_drawdown_balance,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v37_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_ytd_positive_v34_ytd_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v25_pullback_definition_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_ytd_positive_v32_large_liquid_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control,hkconnect_path7_barbell_monthly_quality_sleeve_v37_barbell_trigger_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：lowdraw-v37、ytd-positive-v34；`ytd_guard` / `capacity_cost`：v49、v47。
- Path5 `pullback_definition` / `pause_or_redesign`：v34-rewrite、v25-lowturn；`retest_confirmation`：v34、v35。
- Path6 `large_liquid_core` / `capacity_cost`：ytd-positive-v32、monthly-smoke；`lowvol_liquid_core`：lowvol-liquid、monthly-smoke。
- Path7 `barbell_sleeve_structure` / `turnover_control`：turnover-control-v34、monthly-trigger-v37；`biweekly_barbell`：core-sleeve-v3、turnover-control-v34。

## 2026-08-12 二次迭代记录（端点 2026-08-11）

### 上一轮候选与结果摘要

- Path4：v50/v51 的 2020/2023/2026 CAGR 为 `14.60%/16.12%/-9.48%`、`11.12%/13.45%/-8.50%`，中窗改善但 2026 为负，均 `keep_watch`；v47 仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：原计划 v30/v33 已归档并被 CLI 跳过，替补 active v24/v25 为 `4.50%/5.92%/-18.86%`、`4.15%/5.71%/-16.97%`，中窗 MaxDD 恶化 `7–18pp`，均 `reject`；v35 继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：liquidity-mix-v3 / quality-mix-v8 为 `12.41%/19.54%/2.87%`、`11.54%/18.28%/3.86%`，五窗为正且无护栏命中，但未改善 incumbent，均 `keep_watch`；lowvol-liquid 同窗确认 `promote`。Path7：lowturn-v12 因 2026 `-3.46%` 为 `keep_watch`，balance-v17 命中中窗 CAGR 护栏 `reject`，core-sleeve-v3 同窗确认 `promote`。
- 同步后 Path4-7 正式 winner/robust/tracked 均未被挑战者替换，无 evict/archive；scorecard：`results/research/a_share/research_iteration_scorecard_20260812_iter2.json`。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v50_return_restore`、`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 实际 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v24_pullback_definition_repair`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v25_pullback_definition_lowturn`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_biweekly_liquidity_mix_v3`、`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v12`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v17_biweekly_balance`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v24_pullback_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v25_pullback_definition_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_biweekly_liquidity_mix_v3,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v12,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v17_biweekly_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v48_quality_drawdown_balance,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：v48-drawdown、v49-capacity；`ytd_guard` / `capacity_cost`：v49、v47。
- Path5 `pullback_definition` / `pause_or_redesign`：v28-redesign、v31-pause；`retest_confirmation`：v34、v35。
- Path6 `large_liquid_core` / `capacity_cost`：v35-capacity、v39-capacity-repair；`lowvol_liquid_core`：lowvol-liquid、monthly-smoke。
- Path7 `barbell_sleeve_structure` / `turnover_control`：v33-structure、v36-quality; `biweekly_barbell`：core-sleeve-v3、v36-quality。

## 2026-08-12 迭代记录（端点 2026-08-11）

### 上一轮候选与结果摘要

- Path4：v49 的 2020/2023/2026 CAGR `7.65%/10.50%/-0.91%`，回撤与换手改善但绝对收益弱，`keep_watch`；monthly-smoke 的中窗收益很强，但 2023 MaxDD 恶化超过 5pp 且 2026 `-11.52%`，`reject`；v47 为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：v34 低回撤但 2026 `-10.50%`，`keep_watch`；v10 中窗 MaxDD 恶化超过 5pp 且 2026 `-19.06%`，`reject`；v35 继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：monthly-smoke 以 2020/2023/2026 CAGR `17.33%/23.59%/2.04%`、平均 turnover `1.44x` 取得 `promote` 资格；monthly-lowturn-v4 因 2026 略负 `keep_watch`；lowvol-liquid 同窗确认 `promote` incumbent。
- Path7：lowturn-dual-v9 中窗收益/Sharpe/回撤均小幅改善且五窗为正，取得 `promote` 资格；dual-sleeve-v4 因 turnover 近翻倍且 2026 为负 `keep_watch`；core-sleeve-v3 同窗确认 `promote` incumbent。同步后 Path4-7 正式 robust/tracked ID 均未被挑战者替换，无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path4_quality_momentum_monthly_smoke`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_large_liquid_core_monthly_lowturn_v4`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`；scorecard：`results/research/a_share/research_iteration_scorecard_20260812.json`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_liquidity_mix_v3,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v12,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v17_biweekly_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：v50-return、v51-quality；`ytd_guard` / `capacity_cost`：v49、v47。
- Path5 `pullback_definition` / `pause_or_redesign`：v30-ytd、v33-ytd；`retest_confirmation`：v30、v35。
- Path6 `large_liquid_core` / `capacity_cost`：liquidity-mix-v3、quality-mix-v8；`lowvol_liquid_core`：lowvol-liquid、monthly-smoke。
- Path7 `barbell_sleeve_structure` / `turnover_control`：lowturn-v12、balance-v17；`biweekly_barbell`：core-sleeve-v3、lowturn-v12。

## 2026-08-11 二次迭代记录（约 07:38 CST）

### 上一轮候选与结果摘要

- Path4：v48 的 2020/2023/2026 CAGR 为 `10.19%/12.02%/-8.26%`，`keep_watch`；v49 为 `7.91%/10.99%/2.06%`，中窗 CAGR 仅小幅让步，但最差回撤由 `-28.58%` 改善到 `-23.89%`、平均 turnover 由 `1.93x` 降至 `1.65x`，五窗全正且无护栏命中，判定 `promote` 资格；v47 仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：v28/v31 的 2020 MaxDD 相对 v35 恶化超过 `5pp`，且 2026 分别 `-10.05%/-10.52%`，均 `reject`；v35 因 2026 `-6.07%` 继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：capacity-v9 的 2023 CAGR 下降 `3.43pp`，v23 中窗 CAGR 下降 `7.79–10.73pp`，均 `reject`；lowvol-liquid 以 `14.03%/21.34%/11.86%` 同窗确认 `promote` incumbent。
- Path7：lowturn-dual-v9 的 2020/2023 CAGR `13.79%/20.63%`、Sharpe `0.852/1.137`，均小幅优于 core-sleeve 且五窗为正，判定 `promote` 资格；quality-v30 触发中窗 CAGR 护栏并 `reject`；core-sleeve-v3 同窗确认 `promote` incumbent。同步后 Path4-7 正式 window winner/robust/tracked ID 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v48_quality_drawdown_balance`、`hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9`、`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v23`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_biweekly_barbell`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v48_quality_drawdown_balance,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v23,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：v49-capacity、monthly-smoke；`ytd_guard` / `capacity_cost`：v49、v47。
- Path5 `pullback_definition` / `pause_or_redesign`：v34-rewrite、v10-repair；`retest_confirmation`：v34、v35。
- Path6 `large_liquid_core` / `capacity_cost`：monthly-smoke、monthly-lowturn-v4；`lowvol_liquid_core`：lowvol-liquid、monthly-smoke。
- Path7 `barbell_sleeve_structure` / `turnover_control`：lowturn-dual-v9、dual-sleeve-v4；`biweekly_barbell`：core-sleeve-v3、lowturn-dual-v9。

## 2026-08-11 迭代记录

### 上一轮候选与结果摘要

- Path4：v50/v51 分别为 2020/2023/2026 CAGR `14.81%/16.52%/-7.46%`、`11.46%/14.09%/-5.04%`，均 `keep_watch`；v47 为 `8.43%/12.50%/2.45%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：v22 与 breakout-retest-v5 因中窗 MaxDD 恶化 `7–14pp` 均 `reject`；v35 为 `3.59%/4.33%/-6.07%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：v20/v24 的中窗 CAGR 下降 `5.49–10.77pp`，均 `reject`；lowvol-liquid 以 `14.03%/21.34%/11.86%` 确认 `promote` incumbent。Path7：v12 `keep_watch`、v18 因中窗 CAGR 护栏 `reject`，core-sleeve-v3 以 `13.18%/19.93%/10.10%` 确认 `promote` incumbent。Path4-7 正式 ID 未变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_v50_return_restore`、`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v22_pullback_definition_repair`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v5`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v20_ytd_repair`、`hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v24_ytd_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v12`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v18_sleeve_balance`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v22_pullback_definition_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v5,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v20_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v24_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v12,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v18_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。原计划 Path5 v36/v30 未被当前 variant set 生成，以 v22/v5 完成替代。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v48_quality_drawdown_balance,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v23,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-10 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：v48-drawdown、v49-capacity；`ytd_guard` / `capacity_cost`：v47、v49。
- Path5 `pullback_definition` / `pause_or_redesign`：v28-redesign、v31-pause；`retest_confirmation`：v28、v35。
- Path6 `large_liquid_core` / `capacity_cost`：capacity-v9、quality-ytd-v23；`lowvol_liquid_core`：lowvol-liquid、v23。
- Path7 `barbell_sleeve_structure` / `turnover_control`：lowturn-dual-v9、quality-v30；`biweekly_barbell`：core-sleeve-v3、quality-v30。

## 2026-08-10 二次迭代记录（约 07:27 CST）

### 上一轮候选与结果摘要

- Path4：quality-lowdraw-v10 与 ytd-guard-v2 因中窗回撤/收益护栏 `reject`；v47 为 `7.75%/11.21%/0.44%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：v28/v31 因 MaxDD 护栏 `reject`；v35 为 `3.56%/4.28%/-6.98%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：capacity-v9 `reject`；monthly-lowturn-v4 为 `12.72%/18.19%/0.46%`、平均 turnover `1.48x`，`keep_watch`；lowvol-liquid 确认 `promote` incumbent。Path7：lowturn-dual-v9 与 dual-v4 分别 `keep_watch`，core-sleeve-v3 确认 `promote` incumbent。
- Path4-7 正式 window winner / robust / tracked ID 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10`、`hkconnect_path4_liquidity_momentum_biweekly_ytd_guard_v2`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9`、`hkconnect_path6_large_liquid_core_monthly_lowturn_v4`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`、`hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述12个ID>`；scorecard：`results/research/a_share/research_iteration_scorecard_20260810_iter2.json`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v20_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v24_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v12,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v18_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：v50-return、v51-quality；`ytd_guard` / `capacity_cost`：v47、v49。
- Path5 `pullback_definition` / `pause_or_redesign`：v36-lowturn、v30-ytd；`retest_confirmation`：v30、v35。
- Path6 `large_liquid_core` / `capacity_cost`：v20-capacity、v24-lowvol-quality；`lowvol_liquid_core`：lowvol-liquid、v23-ytd。
- Path7 `barbell_sleeve_structure` / `turnover_control`：v12-lowturn、v18-balance；`biweekly_barbell`：core-sleeve-v3、v30-quality.

## 2026-08-10 迭代记录

### 上一轮候选与结果摘要

- Path4：lowvol-v4 `reject`（2023 MaxDD 恶化 `6.57pp`）；v49 `keep_watch`；v47 为 `7.75%/11.21%/0.44%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：v16/v23 因中窗 MaxDD 恶化均 `reject`；v35 为 `3.56%/4.28%/-6.98%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：v7/v11 的 2023 CAGR 相对 lowvol 分别下降 `3.50pp/3.44pp`，均 `reject`；lowvol-liquid `13.58%/20.56%/10.59%`，确认 `promote` incumbent。Path7：v7/v10 分别 `keep_watch`；core-sleeve-v3 `12.66%/19.17%/8.58%`，确认 `promote` incumbent。
- Path4-7 正式 window winner / robust / tracked ID 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_lowvol_drawdown_v4`、`hkconnect_path4_quality_momentum_monthly_v49_capacity_guard`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5 IDs：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v16_lowturn_retest`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7`、`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述12个ID>`；scorecard：`results/research/a_share/research_iteration_scorecard_20260810.json`。

### 下一轮 focus 提示

- Path4 `quality_momentum`：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10,hkconnect_path4_liquidity_momentum_biweekly_ytd_guard_v2,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core`：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9,hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum` / `liquidity_momentum`：quality-lowdraw-v10、biweekly-ytd-guard-v2；`capacity_cost`：v49-capacity-guard、v47-totalmv-quality。
- Path5 `pullback_definition` / `pause_or_redesign`：v28-redesign-probe、v31-pause-redesign-probe；`retest_confirmation`：v35-ytd-repair、v23-lowturn。
- Path6 `large_liquid_core` / `capacity_cost`：capacity-cost-v9、monthly-lowturn-v4；`lowvol_liquid_core`：lowvol-liquid-smoke、v7-lowvol-liquidity-mix。
- Path7 `barbell_sleeve_structure` / `turnover_control`：lowturn-dual-sleeve-v9、dual-sleeve-v4；`barbell_quality_growth`：core-sleeve-v3、defensive-core-sleeve-v7。

## 2026-08-09 二次迭代记录（约 08:00 CST）

### 上一轮候选与结果摘要

- Path4：v43 与 biweekly-smoke 的 2020/2023/2026 CAGR 为 `6.52%/7.24%/-3.37%`、`9.90%/2.12%/-7.27%`，均 `reject`；v47 为 `7.75%/11.21%/0.44%`，只作 `robust_observation`：进入观察位，不是强稳定 winner。
- Path5：v11/v15 为 `7.33%/7.54%/-12.12%`、`6.44%/6.22%/-16.89%`，均 `reject`；v35 的 2026 为 `-6.98%`，只作 `robust_observation`：进入观察位，不是强稳定 winner。
- Path6：quality-ytd v19/v23 触发稳定性护栏，`reject`；lowvol-liquid 为 `13.58%/20.56%/10.59%`，确认 `promote` incumbent。Path7：v41 五窗零交易、v34 中短窗退化，均 `reject`；core-sleeve-v3 为 `12.66%/19.17%/8.58%`，确认 `promote` incumbent。
- Path4-7 正式 window winner / robust / tracked ID 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`、`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 IDs：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation`、`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v15_retest_confirmation`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v19`、`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v23`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述12个ID>`。

### 下一轮 focus 提示

- Path4 `quality_momentum`：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowvol_drawdown_v4,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v16_lowturn_retest,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core`：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum`：`...monthly_lowvol_drawdown_v4`、`...monthly_v49_capacity_guard`；`liquidity_momentum` / `ytd_guard`：`...v43_liquidity_momentum_ytd_repair`、`...biweekly_ytd_guard_v2`。
- Path5 `pullback_definition`：`...v16_lowturn_retest`、`...v23_retest_confirmation_lowturn`；`retest_confirmation` / `pause_or_redesign`：`...v28_redesign_probe`、`...v35_ytd_repair`。
- Path6 `large_liquid_core`：`...lowvol_liquidity_mix_v7`、`...quality_liquidity_lowturn_v11`；`lowvol_liquid_core` / `capacity_cost`：`hkconnect_path6_lowvol_liquid_biweekly_smoke`、`...capacity_cost_v9`。
- Path7 `barbell_sleeve_structure`：`...defensive_core_sleeve_v7`、`...core_defensive_lowturn_v10`；`biweekly_barbell` / `turnover_control`：`...core_sleeve_v3`、`...lowturn_dual_sleeve_v9`。

## 2026-08-09 迭代记录

### 上一轮候选与结果摘要

- Path4：`v44_drawdown_guard` 为 `reject`（2020/2023/2026 CAGR `6.86%/7.85%/-8.79%`），`v48_quality_balance` 为 `keep_watch`（`9.94%/11.48%/-10.62%`），`v47_totalmv_quality` 为 `robust_observation`（`7.75%/11.21%/0.44%`）：进入观察位，不是强稳定 winner。
- Path5：`v34_definition_rewrite` 为 `keep_watch`（`4.11%/4.96%/-9.50%`），替代补跑 `v10_definition_repair` 为 `reject`（`9.94%/9.49%/-16.78%`），`v35_ytd_repair` 为 `robust_observation`（`3.56%/4.28%/-6.98%`）：进入观察位，不是强稳定 winner。
- Path6：替代补跑 v31/v32 分别 `reject`（`8.39%/13.65%/-5.07%`、`7.67%/12.06%/-7.19%`）；`hkconnect_path6_lowvol_monthly_biweekly_smoke` 为现有稳健锚点确认，CAGR `13.58%/20.56%/10.59%`，`promote`。
- Path7：`v33_sleeve_structure` 为 `reject`，`v44_sleeve_balance` 为 `keep_watch`（2026 `-1.44%`），`core_sleeve_v3` 为锚点确认，CAGR `12.66%/19.17%/8.58%`，`promote`。Path4-7 的 window winner / robust / tracked 均未改变；无 evict。

### 本轮候选 ID 与命令

- Path4 IDs：`hkconnect_path4_quality_momentum_monthly_ytd_positive_v44_quality_momentum_drawdown_guard`、`hkconnect_path4_quality_momentum_monthly_v48_quality_drawdown_balance`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 IDs：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 IDs：`hkconnect_path6_large_liquid_core_monthly_ytd_positive_v31_large_liquid_core`、`hkconnect_path6_large_liquid_core_monthly_ytd_positive_v32_large_liquid_ytd_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 IDs：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure`、`hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 命令：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述12个ID>`；原 P5 v36、P6 v38/v46 不在 active registry，已用 P5 v10、P6 v31/v32 增量补足。

### 下一轮 focus 提示

- Path4 `quality_momentum`：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v15_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core`：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v19,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v23,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure`：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum`：`...v43_liquidity_ytd_repair`、`...biweekly_smoke`；`liquidity_momentum`：`...v47_quality_momentum`、`...v48_quality_balance`。
- Path5 `pullback_definition`：`...quality_retest_v11_retest`、`...quality_retest_v15_retest`；`breakout_retest`：`...v34_definition_rewrite`、`...v35_ytd_repair`。
- Path6 `large_liquid_core`：`...ytd_guard_v19`、`...ytd_guard_v23`；`lowvol_core`：`hkconnect_path6_lowvol_monthly_biweekly_smoke`、`hkconnect_path6_large_liquid_core_monthly_ytd_positive_v31_large_liquid_core`。
- Path7 `barbell_sleeve_structure`：`...monthly_turnover_v41`、`...monthly_turnover_v34`；`barbell_quality_growth`：`...core_sleeve_v3`、`...v44_sleeve_balance`。

## 2026-08-08 二次迭代记录（约 07:30 CST）

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：v41/v51 为 `7.998%/9.385%/-7.017%`、`10.915%/13.069%/-6.897%`，长窗有局部改善但 2026 仍负，均 `keep_watch`；v47 为 `7.752%/11.208%/0.435%`，属 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `pullback_definition`：v14/v31 触发 CAGR/MaxDD 护栏，均 `reject`；v35 为 `3.562%/4.277%/-6.978%`，属 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `large_liquid_core`：v24/v27 的 2026 CAGR 为 `-7.33%/-4.76%`，均 `reject`；lowvol-liquid-biweekly 为 `13.584%/20.556%/10.590%`，确认 `promote` incumbent。
- Path7 `barbell_sleeve_structure`：v38 中窗退化，`reject`；v44 为 `12.352%/19.554%/-1.445%`，`keep_watch`；core-sleeve-v3 为 `12.662%/19.174%/8.584%`，确认 `promote` incumbent。四条 path winner/robust/tracked ID 均无变化，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v14_definition_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v24_ytd_repair,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v27_activity_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v38_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### 下一轮 focus 提示

- 最终 guard focus 仍为 Path4 `quality_momentum`、Path5 `pullback_definition`、Path6 `large_liquid_core`、Path7 `barbell_sleeve_structure`；下一轮分别换验相邻质量、定义、收益平衡与袖结构参数。第一条合并命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v44_quality_momentum_drawdown_guard,hkconnect_path4_quality_momentum_monthly_v48_quality_drawdown_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_quality_ytd_v38_large_liquid_core_repair,hkconnect_path6_large_liquid_core_monthly_v46_return_balance,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4：`quality_momentum` v44/v48，`liquidity_momentum` v43/biweekly-smoke，`ytd_guard` v46/v14；Path5：`pullback_definition` v34/v36，`retest_confirmation` v11/v33，`pause_or_redesign` v31/v40；Path6：`large_liquid_core` v38/v46，`lowvol_liquid_core` v47/v42，`capacity_cost` v27/v39；Path7：`barbell_sleeve_structure` v33/v44，`turnover_control` v41/v34，`biweekly_barbell` v30/v37。

## 2026-08-08 迭代记录（约 01:30 CST）

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：v36/v37 的 2020/2023/2026 CAGR 为 `11.57%/11.83%/-13.24%`、`11.67%/11.85%/-10.87%`，均 `keep_watch`；v47 为 `7.75%/11.21%/0.44%`，维持 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `pullback_definition`：v10 触发护栏而 `reject`；v34 为 `4.11%/4.96%/-9.50%`，`keep_watch`；v35 为 `3.56%/4.28%/-6.98%`，维持 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `large_liquid_core`：v31/v32 的 2026 CAGR 为 `-5.07%/-7.19%` 且触发护栏，均 `reject`；lowvol-biweekly 为 `13.58%/20.56%/10.59%`，确认 `promote` incumbent。
- Path7 `barbell_sleeve_structure`：v22 中窗退化、v24 零交易，均 `reject`；core-sleeve-v3 为 `12.66%/19.17%/8.58%`，确认 `promote` incumbent。四条 path 的 winner/robust/tracked 均无变化，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v36_quality_momentum,hkconnect_path4_quality_momentum_monthly_lowdraw_v37_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_ytd_positive_v31_large_liquid_core,hkconnect_path6_large_liquid_core_monthly_ytd_positive_v32_large_liquid_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v22_structure_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v24_structure_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### 下一轮 focus 提示

- 继续 Path4 `quality_momentum`、Path5 `pullback_definition`、Path6 `large_liquid_core`、Path7 `barbell_sleeve_structure`；分别换用 v41/v51、v14/v31、v24/v27、v38/v44，并保留各自 robust。第一条合并命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v14_definition_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v24_ytd_repair,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v27_activity_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v38_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `quality_momentum`：v41、v51；`liquidity_momentum`：v10、biweekly-smoke；`ytd_guard`：v14、v43。
- Path5 `pullback_definition`：v14、v31；`retest_confirmation`：v15、v23；`pause_or_redesign`：v28、v31。
- Path6 `large_liquid_core`：v24、v27；`lowvol_liquid_core`：v19、v23；`capacity_cost`：core-v19、monthly-lowturn-v4。
- Path7 `barbell_sleeve_structure`：v38、v44；`biweekly_barbell`：v30、v36；`turnover_control`：v34、v41。

## 2026-08-07 二次迭代记录（约 07:24 CST）

### 上一轮候选与结果摘要

- Path4 `liquidity_momentum`：v40/v43 的 2020/2023/2026 CAGR 为 `6.74%/7.24%/-10.39%`、`6.21%/6.64%/-6.62%`，均触发回撤/收益护栏并 `reject`；v47 为 `7.65%/11.02%/-0.87%`，只作 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `retest_confirmation`：v17/v21 的 MaxDD 相对 v35 明显恶化且 2026 为负，均 `reject`；v35 的 2026 CAGR `-7.72%`，仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `lowvol_liquid_core`：v21/v22 中窗 CAGR/Sharpe 护栏触发，均 `reject`；lowvol-biweekly 五窗均正，确认 `promote` incumbent。Path7 `biweekly_barbell`：v16 因 2020/2023 CAGR 分别下降 `3.62/4.68pp` 而 `reject`；计划 v23 已归档并被生成器跳过，core-sleeve-v3 确认 `promote` incumbent。四条 path 的正式 winner/robust/tracked 均未改变，无新增 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v17_retest_confirmation,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v21_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v21,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v22,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v16_sleeve_rebalance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### 下一轮 focus 提示

- 最终 guard 仍指向 Path4 `liquidity_momentum`、Path5 `retest_confirmation`、Path6 `lowvol_liquid_core`、Path7 `biweekly_barbell`；本轮失败组合停止，分别换用 active v10/smoke、v15/v23、v19/v23、v30/v36，并保留当前 robust。第一条合并命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v15_retest_confirmation,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v19,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v23,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `quality_momentum`：v36、v37；`liquidity_momentum`：v10、biweekly-smoke（v40/v43 本轮 reject）；`ytd_guard`：v14、v43。
- Path5 `pullback_definition`：v10、v34；`retest_confirmation`：v15、v23（v17/v21 本轮 reject）；`pause_or_redesign`：v28、v31。
- Path6 `large_liquid_core`：v31、v32；`lowvol_liquid_core`：v19、v23（v21/v22 本轮 reject）；`capacity_cost`：core-v19、monthly-lowturn-v4。
- Path7 `barbell_sleeve_structure`：v22、v24；`biweekly_barbell`：v30、v36（v23 已归档，v16 本轮 reject）；`turnover_control`：v34、v41。

## 2026-08-07 迭代记录

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：当前 tracked robust 的 source of truth 是 v47，不是旧 plan 沿用的 v49。v36/v37 的 2020/2023/2026 CAGR 为 `11.52%/11.75%/-13.82%`、`11.59%/11.71%/-11.76%`，中窗改善但短窗为负，均 `keep_watch`；v49 为 `7.52%/10.26%/-1.17%`，相对 v47 未形成跨窗优势，也判 `keep_watch`。v47 的 minCAGR 为负，仍只作 `robust_observation`：进入观察位，不是强稳定 winner。
- Path5 `pullback_definition`：v22/v24 为 `5.80%/7.76%/-17.81%`、`4.50%/5.93%/-18.10%`，均触发护栏并 `reject`；v35 的 2026 CAGR `-7.72%`，只作 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `large_liquid_core`：v31/v32 因中窗收益护栏且 2026 为负均 `reject`；lowvol-biweekly 为 `13.61%/20.53%/11.12%`，确认 `promote` incumbent。Path7 v38 因中窗破坏 `reject`，v44 为 `12.34%/19.45%/-1.48%`、`keep_watch`；core-sleeve-v3 为 `12.67%/19.12%/9.08%`，确认 `promote` incumbent。Path4-7 正式 robust/tracked 暂未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-06 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v36_quality_momentum,hkconnect_path4_quality_momentum_monthly_lowdraw_v37_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v22_pullback_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v24_pullback_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_ytd_positive_v31_large_liquid_core,hkconnect_path6_large_liquid_core_monthly_ytd_positive_v32_large_liquid_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v38_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### 下一轮 focus 提示

- 最终 guard focus 确认为 Path4 `quality_momentum`、Path5 `pullback_definition`、Path6 `large_liquid_core`、Path7 `barbell_sleeve_structure`；下一轮分别验证 v41/v51、v10/v34、v38/v4、v22/v24，并保留各自 robust。第一条合并命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_quality_ytd_v38_large_liquid_core_repair,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v22_structure_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v24_structure_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `quality_momentum`：v41、v51；`liquidity_momentum`：v40、v43；`ytd_guard`：v34、v43。
- Path5 `pullback_definition`：v10、v34；`retest_confirmation`：v17、v21；`pause_or_redesign`：v28、v31。
- Path6 `large_liquid_core`：v38、monthly-lowturn-v4；`lowvol_liquid_core`：v21、v22；`capacity_cost`：v20、v25。
- Path7 `barbell_sleeve_structure`：v22、v24；`biweekly_barbell`：v16、v23；`turnover_control`：v34、v41。

## 2026-08-06 迭代记录

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：v36/v37 的 2020/2023/2026 CAGR 为 `11.68%/12.05%/-12.29%`、`11.73%/11.95%/-10.45%`，中窗较 v49 改善但 2026 仍负，均 `keep_watch`；v49-capacity-guard 的 minCAGR 仅 `1.05%`，仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `pullback_definition`：v28 因 MaxDD 护栏 `reject`，v34 为 `3.96%/4.69%/-9.76%`、判 `keep_watch`；v35 的 minCAGR `-7.25%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `large_liquid_core`：v24/v27 因 2020/2023 CAGR 分别下降 `7.41/10.63pp`、`6.48/8.58pp` 而 `reject`；lowvol-biweekly 五窗均正，确认 `promote` incumbent。
- Path7 `barbell_sleeve_structure`：turnover-control v34/v41 因中窗收益破坏而 `reject`；core-sleeve-v3 五窗均正，确认 `promote` incumbent。Path4-7 的正式 winner/robust/tracked 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v36_quality_momentum,hkconnect_path4_quality_momentum_monthly_lowdraw_v37_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v24_ytd_repair,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v27_activity_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### 下一轮 focus 提示

- 最终 guard 已轮转为 Path4 `liquidity_momentum`、Path5 `retest_confirmation`、Path6 `lowvol_liquid_core`、Path7 `biweekly_barbell`；下一轮分别验证 v40/v43、v17/v21、v21/v22、v16/v23，并保留各自当前 robust。第一条合并命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v17_retest_confirmation,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v21_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v21,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v22,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v16_sleeve_rebalance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v23_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `liquidity_momentum`：v40、v43；`quality_momentum`：v36、v37；`ytd_guard`：v34、v43。
- Path5 `retest_confirmation`：v17、v21；`pullback_definition`：v22、v24；`pause_or_redesign`：v28、v31。
- Path6 `lowvol_liquid_core`：v21、v22；`large_liquid_core`：v31、v32；`capacity_cost`：v20、v25。
- Path7 `biweekly_barbell`：v16、v23；`barbell_sleeve_structure`：v38、v44；`turnover_control`：v34、v41（本轮 reject）。

## 2026-08-05 二次迭代记录（约 07:29 CST）

### 上一轮候选与结果摘要

- Path4 `liquidity_momentum`：v40/v43 的 2020/2023/2026 CAGR 为 `6.60%/6.99%/-12.31%`、`6.07%/6.39%/-8.19%`，分别触发 2023 CAGR 或回撤/Sharpe 护栏，均 `reject`；v49-capacity-guard 为 `7.61%/10.43%/0.26%`、minCAGR 仅 `0.26%`，维持 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `retest_confirmation`：v16/v23 虽改善 2020/2023 CAGR，但最差 MaxDD 约 `-27.75%/-26.93%`，相对 v35 明显恶化且 2026 为负，均 `reject`；v35 为 `3.48%/4.13%/-8.13%`，只作 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `lowvol_liquid_core`：v21/v22 的 2020/2023 CAGR 下降 `5.89/7.93pp`、`7.33/10.19pp`，均 `reject`；lowvol-biweekly 五窗全正，确认 `promote` 并维持 incumbent robust。
- Path7 `biweekly_barbell`：v17/v31 因中窗 CAGR 下降超过 3pp 均 `reject`；core-sleeve-v3 五窗全正，确认 `promote` 并维持 incumbent robust。Path4-7 正式 winner/robust/tracked ID 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v16_lowturn_retest,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v21,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v22,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v17_biweekly_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v31_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### 下一轮 focus 提示

- 本轮各 focus 的 active 边界均已确认且挑战失败；下一轮改验 Path4 quality v36/v37、Path5 redesign v28/v34、Path6 large-liquid v24/v27、Path7 turnover-control v34/v41，并分别保留当前 robust。第一条合并命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v36_quality_momentum,hkconnect_path4_quality_momentum_monthly_lowdraw_v37_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v24_ytd_repair,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v27_activity_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `quality_momentum`：v36、v37；`liquidity_momentum`：v40、v43；`ytd_guard`：v34、v43。
- Path5 `pullback_definition`：v28、v34；`retest_confirmation`：v16、v23；`pause_or_redesign`：v28、v31。
- Path6 `large_liquid_core`：v24、v27；`lowvol_liquid_core`：v21、v22；`capacity_cost`：v20、v25。
- Path7 `barbell_sleeve_structure`：v38、v44；`biweekly_barbell`：v17、v31；`turnover_control`：v34、v41。

## 2026-08-05 迭代记录（约 01:28 CST）

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：v50/v41/v47 的 2020/2023/2026 CAGR 分别为 `14.53%/15.99%/-9.00%`、`7.98%/9.36%/-7.03%`、`7.75%/11.21%/-0.13%`，均为 `keep_watch`；artifact robust 从 v47 刷新为 v49-capacity-guard，但 minCAGR 仅约 `0.26%`，进入观察位，不是强稳定 winner。
- Path5 `pullback_definition`：v28 `reject`，v34 `keep_watch`；v35 的 2026 CAGR `-8.13%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `large_liquid_core`：monthly-ytd 与 monthly-lowturn 分别 `keep_watch`；lowvol-biweekly 五窗均正，确认 `promote` 并维持 incumbent robust。
- Path7 `barbell_sleeve_structure`：v44 `keep_watch`，原计划 v45 已不在 active 生成集合，改验 v33 后因中窗退化 `reject`；core-sleeve-v3 五窗均正，确认 `promote` 并维持 incumbent robust。各挑战者均未替换正式 tracked，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_ytd_guard,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### 下一轮 focus 提示

- 最终 guard 的 Path4-7 focus 仍为 `quality_momentum / pullback_definition / large_liquid_core / barbell_sleeve_structure`；停止本轮失败同形，只使用其它 active selector，并分别保留当前 robust 对照。第一条合并命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v36_quality_momentum,hkconnect_path4_quality_momentum_monthly_lowdraw_v37_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v22_pullback_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v24_pullback_definition_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_ytd_positive_v31_large_liquid_core,hkconnect_path6_large_liquid_core_monthly_ytd_positive_v32_large_liquid_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v38_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `quality_momentum`：v36、v37；`liquidity_momentum`：v43、biweekly-smoke；`ytd_guard`：v34、v43。
- Path5 `pullback_definition`：v22、v24；`retest_confirmation`：v16、v23；`pause_or_redesign`：v31、v28。
- Path6 `large_liquid_core`：v31、v32；`capacity_cost`：v20、v25；`lowvol_liquid_core`：v21、v22。
- Path7 `barbell_sleeve_structure`：v38、v44；`turnover_control`：v34、v41；`biweekly_barbell`：v30、v36。

## 2026-08-04 二次迭代记录（约 07:29 CST）

### 上一轮候选与结果摘要

- Path4 `liquidity_momentum`：v10 与 biweekly-smoke 的 2020/2023/2026 CAGR 分别为 `7.41%/3.27%/-18.58%`、`9.73%/1.81%/-9.29%`，均破坏中窗稳定性，判 `reject`；v47 为 `7.83%/11.37%/0.86%`，绝对收益仍弱，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `retest_confirmation`：v15/v21 为 `6.25%/5.86%/-19.06%`、`5.77%/7.05%/-18.28%`，回撤/换手与短窗均不合格，均 `reject`；v35 为 `3.45%/4.08%/-8.47%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `lowvol_liquid_core`：v19/v23 为 `7.90%/11.65%/-5.33%`、`5.96%/10.09%/-5.79%`，均 `reject`；lowvol-biweekly-smoke 为 `14.17%/21.66%/17.08%`，确认 `promote` 并维持 incumbent robust。
- Path7 `biweekly_barbell`：quality-v30 为 `7.15%/12.30%/-4.08%`，`reject`；quality-v36 五窗零交易，`reject`；core-sleeve-v3 为 `13.13%/20.04%/14.41%`，确认 `promote` 并维持 incumbent robust。四条 path 均未改变 window winner/robust/tracked，无新增 evict/archive；既有归档项 HK Path3 v32、Path6 v30/v37、Path7 v28/v35 不再作为下一轮 active 入口。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v15_retest_confirmation,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v21_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v19,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v23,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

完整五窗口 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260804_iter2.json`。

### 下一轮 focus 提示

- 最终 guard 已轮换为 Path4 `ytd_guard`、Path5 `pause_or_redesign`、Path6 `capacity_cost`、Path7 `turnover_control`。下一轮只使用未归档 active 候选：Path4 v14/v43、Path5 v28/v34、Path6 quality-core-v19/monthly-lowturn-v4、Path7 v34/v41，并分别保留当前 robust 对照；第一条合并命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_core_v19_capacity_cost_repair,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `ytd_guard`：v14-ytd-repair、v43-ytd-repair；`liquidity_momentum`：v40-repair、v43-ytd-repair。
- Path5 `pause_or_redesign`：v28-redesign、v34-definition-rewrite；`retest_confirmation`：v17、v23-lowturn。
- Path6 `capacity_cost`：quality-core-v19、monthly-lowturn-v4；`lowvol_liquid_core`：v21、v22。
- Path7 `turnover_control`：v34、v41；`biweekly_barbell`：v17-biweekly-balance、v31-ytd-repair。

## 2026-08-04 迭代记录（约 01:30 CST）

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：v50、v41 分别 `keep_watch`，v47 的 2020/2023/2026 CAGR `7.83%/11.37%/0.86%`，仅 `robust_observation`；进入观察位，不是强稳定 winner。
- Path5 `pullback_definition`：v28 因 2020 MaxDD 护栏 `reject`，v34 `keep_watch`；v35 为 `3.45%/4.08%/-8.47%`，`robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `large_liquid_core`：monthly-ytd、monthly-lowturn 分别 `keep_watch`；lowvol-biweekly 为 `14.17%/21.66%/17.08%`，确认 `promote` 并维持 robust。
- Path7 `barbell_sleeve_structure`：v44 `keep_watch`；core-sleeve-v3 为 `13.13%/20.04%/14.41%`，确认 `promote` 并维持 robust。四条 path 的挑战者均未改 robust/tracked，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-08-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_ytd_guard,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

完整五窗口 scorecard：`results/research/a_share/research_iteration_scorecard_20260804.json`。

### 下一轮 focus 提示

- 最终 guard 分别继续 Path4 `quality_momentum`、Path5 `pullback_definition`、Path6 `large_liquid_core`、Path7 `barbell_sleeve_structure`；第一条合并命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard,hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_monthly_ytd_guard,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `quality_momentum`：v50-return-restore、v47-totalmv；`liquidity_momentum`：v43-ytd-repair、biweekly-smoke；`ytd_guard`：v41、v43。
- Path5 `pullback_definition`：v34-rewrite、v35-ytd-repair；`retest_confirmation`：v21、v23；`breakout_retest`：v15、v21。
- Path6 `large_liquid_core`：monthly-ytd、monthly-lowturn-v4；`lowvol_liquid_core`：v30、v37；`capacity_cost`：monthly-smoke、lowturn-v4。
- Path7 `barbell_sleeve_structure`：v44-sleeve-balance、core-sleeve-v3；`turnover_control`：v34、v41；`biweekly_barbell`：quality-v28、quality-v30。

## 2026-08-03 二次迭代记录（07:18 CST）

### 上一轮候选与结果摘要

- Path4 `liquidity_momentum`：v29 的 2020/2023/2026 CAGR 为 `6.14%/6.56%/-13.00%`，中窗 MaxDD 相对 v47 恶化超过 12pp，`reject`；v47 minCAGR 仅 `1.81%`，仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `retest_confirmation`：v23 的 2020/2023/2026 CAGR 为 `5.78%/7.71%/-17.19%`，中窗 MaxDD 护栏命中，`reject`；v35 minCAGR 为 `-8.13%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `lowvol_liquid_core`：v42 中窗 CAGR/Sharpe 破坏稳定性且 2026 为 `-11.65%`，`reject`；lowvol-biweekly 五窗均正，确认 `promote` 并维持 robust。
- Path7 `biweekly_barbell`：v35 中窗退化且 2026 为 `-7.02%`，`reject`；v36 五窗零交易，`reject`；core-sleeve-v3 五窗均正，确认 `promote` 并维持 robust。Path4-7 均无 winner/robust/tracked 变化，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v29_liquidity_momentum_cost_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260803_iter2.json`。

### 下一轮 focus 提示

- Path4-7 继续对齐 `liquidity_momentum / retest_confirmation / lowvol_liquid_core / biweekly_barbell`，改验 v10/smoke、v21/v15、v37/v30、quality-v28/v30，并保留各自 robust 对照。第一条合并命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v21_retest_confirmation,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v15_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v37_lowvol_liquid_core_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v30_lowvol_liquid_core,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v28_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `liquidity_momentum`：v10-lowdraw、biweekly-smoke；`quality_momentum`：v50-return-restore、v47-totalmv；`ytd_guard`：v34-ytd、v43-ytd-repair。
- Path5 `retest_confirmation`：v21-confirm、v15-confirm；`pullback_definition`：v28-redesign、v35-ytd；`pause_or_redesign`：v31-probe、v28-redesign。
- Path6 `lowvol_liquid_core`：v37-repair、v30-core；`large_liquid_core`：monthly-lowturn-v4、lowvol-biweekly；`capacity_cost`：quality-core-v19、monthly-lowturn-v4。
- Path7 `biweekly_barbell`：quality-v28、quality-v30；`barbell_sleeve_structure`：v44-balance、core-sleeve-v3；`turnover_control`：v34-turnover、v41-turnover。

## 2026-08-03 迭代记录（01:18 CST）

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：v50 的 2020/2023 CAGR 提高到 `14.70%/16.34%`，但 2026 为 `-7.22%`，只 `keep_watch`；v47 minCAGR 仅 `1.81%`，仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `pullback_definition`：v28 的 2026 CAGR `-15.36%` 且 MaxDD 护栏命中，`reject`；v35 minCAGR `-8.13%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `large_liquid_core`：monthly-lowturn-v4 的 2020/2023/2026 CAGR 为 `13.10%/18.98%/4.70%`、平均 turnover `1.40x`，`keep_watch`；lowvol-biweekly 五窗为正，确认 `promote` 并维持 robust。
- Path7 `barbell_sleeve_structure`：v44 的 2020/2023/2026 CAGR 为 `12.79%/20.38%/3.25%`，中窗稳定但短窗弹性不足，`keep_watch`；core-sleeve-v3 五窗为正，确认 `promote` 并维持 robust。Path4-7 的 winner/robust/tracked 均未改变，无 evict。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260803.json`。

### 下一轮 focus 提示

- 最终 guard 将 Path4-7 分别轮换为 `liquidity_momentum / retest_confirmation / lowvol_liquid_core / biweekly_barbell`；确认 v29、v23、v42、v35/v36，并保留各自 robust 对照。第一条合并命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v29_liquidity_momentum_cost_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `quality_momentum`：v50-return-restore、v47-totalmv；`liquidity_momentum`：v29-cost-guard、biweekly-smoke；`ytd_guard`：v34-ytd、v47-totalmv。
- Path5 `pullback_definition`：v28-redesign、v35-ytd；`retest_confirmation`：v23-lowturn、v35-ytd；`pause_or_redesign`：v31-probe、v28-redesign。
- Path6 `large_liquid_core`：monthly-lowturn-v4、lowvol-biweekly；`capacity_cost`：v11-lowturn、monthly-lowturn-v4；`lowvol_liquid_core`：v42-repair、lowvol-biweekly。
- Path7 `barbell_sleeve_structure`：v44-balance、core-sleeve-v3；`turnover_control`：v34-turnover、dual-sleeve-v4；`biweekly_barbell`：v35-repair、v36-quality。

## 2026-08-02 二次迭代记录（08:42 CST）

### 上一轮候选与结果摘要

- Path4：新增确认 ytd-guard-v3，2020/2023/2026 CAGR `20.90%/25.51%/-12.91%`，2023 MaxDD 恶化约 5.9pp，`reject`；v34 `keep_watch`，v47 仍是弱收益 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：v31 `reject`；v35 的 2026 CAGR `-8.13%`，仍是 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：v11 的 2023 CAGR 相对 lowvol robust 下降 `3.76pp`，`reject`；lowvol-biweekly 五窗均正，确认 `promote` 并维持 robust。
- Path7：dual-sleeve-v4 2026 CAGR `4.10%`、平均 turnover `10.20x`，`keep_watch`；core-sleeve-v3 五窗均正，确认 `promote` 并维持 robust。Path4-7 均无 winner/robust/tracked 变化与 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v34_ytd_guard,hkconnect_path4_quality_momentum_monthly_ytd_guard_v3,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260802_iter2.json`。

### 下一轮 focus 提示

- Path4-7 分别转 `quality_momentum / pullback_definition / large_liquid_core / barbell_sleeve_structure`，确认 v50、v28、monthly-lowturn-v4、v44 并保留 robust 对照。第一条合并命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `quality_momentum`：v50-return-restore、v47-totalmv；`ytd_guard`：v34-ytd、v47-totalmv；`liquidity_momentum`：v29-cost、biweekly-smoke。
- Path5 `pullback_definition`：v28-redesign、v35-ytd；`pause_or_redesign`：v31-probe、v28-redesign；`retest_confirmation`：v21-confirm、v23-lowturn。
- Path6 `large_liquid_core`：monthly-ytd、monthly-lowturn-v4；`capacity_cost`：v11-lowturn、monthly-lowturn-v4；`lowvol_liquid_core`：lowvol-biweekly、monthly-ytd。
- Path7 `barbell_sleeve_structure`：v44-balance、core-sleeve-v3；`turnover_control`：dual-sleeve-v4、core-sleeve-v33；`biweekly_barbell`：v34-turnover、core-sleeve-v3。

## 2026-08-02 迭代记录（08:12 CST）

### 上一轮候选与结果摘要

- Path4 `ytd_guard`：v34 的 2020/2023/2026 CAGR 为 `8.13%/9.35%/-8.21%`，未触发硬阈值但短窗为负，`keep_watch`；v47 minCAGR `1.81%`，只作 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `pause_or_redesign`：v31 为 `4.10%/5.01%/-15.41%`，2020 MaxDD 护栏命中，`reject`；v35 minCAGR `-8.13%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `capacity_cost`：v11 为 `11.33%/18.05%/8.32%`，2023 CAGR 相对 lowvol robust 下降 `3.76pp`，`reject`；lowvol-biweekly 五窗均正，确认 `promote` 并维持 robust。
- Path7 `turnover_control`：dual-sleeve-v4 为 `13.95%/20.96%/4.10%`，中窗无硬阈值但五窗平均 turnover `10.20x`、2026 明显弱于 v3，`keep_watch`；core-sleeve-v3 五窗均正，确认 `promote` 并维持 robust。四条 path 的 window winner/robust/tracked 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v34_ytd_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260802.json`。

### 下一轮 focus 提示

- 最终 guard 将 Path4-7 依次轮换到 `quality_momentum / pullback_definition / large_liquid_core / barbell_sleeve_structure`。下一轮分别确认 v50、v28、monthly-lowturn-v4、v44，并保留各 path robust 对照。第一条合并命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `ytd_guard`：v34-ytd、v47-totalmv；`liquidity_momentum`：v29-cost-guard、biweekly-smoke；`quality_momentum`：v50-return-restore、v47-totalmv。
- Path5 `pause_or_redesign`：v31-probe、v28-redesign；`pullback_definition`：v28-redesign、v35-ytd；`retest_confirmation`：v21-confirm、v23-lowturn。
- Path6 `capacity_cost`：v11-lowturn、monthly-lowturn-v4；`lowvol_liquid_core`：lowvol-biweekly、monthly-ytd。
- Path7 `turnover_control`：dual-sleeve-v4、core-sleeve-v33；`barbell_sleeve_structure`：v44-balance、core-sleeve-v3。

## 2026-08-01 二次迭代记录（07:26 CST）

### 上一轮候选与结果摘要

- Path4 `liquidity_momentum`：v29 与 biweekly-smoke 的 2020/2023/2026 CAGR 为 `6.14%/6.56%/-13.00%`、`9.77%/1.86%/-9.16%`，分别触发中窗 CAGR/MaxDD/Sharpe 护栏，均 `reject`；current v47 minCAGR `1.81%`、绝对收益偏弱，`robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `retest_confirmation`：v21 的 2020/2023/2026 CAGR `5.88%/7.25%/-17.62%`，中窗 MaxDD 相对 v35 恶化超过 5pp，`reject`；v35 minCAGR `-8.13%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `lowvol_liquid_core`：lowvol-biweekly 五窗均正，2026 CAGR `18.61%`，确认 `promote` 并维持 robust；monthly-ytd/monthly-lowturn 的 2026 CAGR 为 `9.01%/4.70%`，回撤与换手更低但收益不足，均 `keep_watch`。
- Path7 `biweekly_barbell`：原计划 v35 已归档，active 替代 v36 五窗口零交易/零收益，`reject`；core-sleeve-v3 五窗均正、2026 CAGR `16.02%`，确认 `promote` 并维持 robust。Path4-7 window winner/robust/tracked 未改变，无新增 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v29_liquidity_momentum_cost_guard,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v21_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path6_large_liquid_core_monthly_ytd_guard,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260801_iter2.json`。

### 下一轮 focus 提示

- 最终 guard 已轮换为 Path4 `ytd_guard`、Path5 `pause_or_redesign`、Path6 `capacity_cost`、Path7 `turnover_control`：分别确认 v34-ytd、v31-redesign、v11-capacity 与 dual-sleeve-v4，并继续保留各 path current robust 对照。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v34_ytd_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `liquidity_momentum`：v40-repair、v47-totalmv-quality；`quality_momentum`：v50-return-restore、v47-totalmv-quality。
- Path5 `retest_confirmation`：v23-lowturn、v35-ytd-repair；`pullback_definition`：v28-redesign、v34-rewrite。
- Path6 `lowvol_liquid_core`：v22-ytd-guard、lowvol-biweekly；`large_liquid_core`：monthly-ytd、monthly-lowturn-v4。
- Path7 `biweekly_barbell`：v34-turnover-control、core-sleeve-v3；`turnover_control`：v34-turnover-control、defensive-v10。

## 2026-08-01 迭代记录（01:20 CST）

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：v41/v49/v34 的 2020/2023/2026 CAGR 分别为 `8.08%/9.55%/-5.97%`、`7.72%/10.66%/1.46%`、`8.13%/9.35%/-8.21%`，均未触发中窗硬护栏但绝对收益弱，只 `keep_watch`；current robust v47 minCAGR `1.81%`，未被替换。
- Path5 `pullback_definition`：v34 为 `3.89%/4.56%/-10.68%`，`keep_watch`；current robust v35 为 `3.49%/4.14%/-8.13%`、minCAGR 仍负，`robust_observation`：进入观察位，不是强稳定 winner。
- Path6 `large_liquid_core`：monthly-ytd-guard、monthly-smoke 分别 `keep_watch`，2026 CAGR `9.01%/8.70%`；lowvol-biweekly 五窗为正、2026 `18.61%`，确认 `promote` 并维持 robust。
- Path7 `barbell_sleeve_structure`：v44 sleeve-balance 五窗为正但 2026 仅 `3.25%`，`keep_watch`；core-sleeve-v3 2026 `16.02%`，确认 `promote` 并维持 robust。Path4-7 的 window winner/robust/tracked 未改变，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path4_quality_momentum_monthly_ytd_positive_v34_ytd_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_ytd_guard,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### 下一轮 focus 提示

- Path4 `quality_momentum`：转 v50 return-restore 对照 v47；Path5 `pullback_definition`：转 v28 redesign 对照 v35；Path6 `large_liquid_core`：确认 monthly-lowturn-v4 对 lowvol robust；Path7 `barbell_sleeve_structure`：转 v35 biweekly-repair 对 v3。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-31 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `quality_momentum`：v50-return-restore、v47-totalmv-quality；`liquidity_momentum`：v29-cost-guard、biweekly-smoke。
- Path5 `pullback_definition`：v28-redesign、v35-ytd-repair；`retest_confirmation`：v21-confirmation、v23-lowturn。
- Path6 `large_liquid_core`：monthly-lowturn-v4、monthly-smoke；`lowvol_liquid_core`：lowvol-biweekly、monthly-ytd-guard。
- Path7 `barbell_sleeve_structure`：v35-biweekly-repair、core-sleeve-v3；`turnover_control`：v34-turnover-control、defensive-v10。

## 2026-07-31 迭代记录（07:55 CST）

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：v34、v51 分别 `keep_watch`，2020/2023 CAGR 为 `8.09%/9.26%`、`11.13%/13.48%`，但 2026 为负；liquidity-v10 触发四项护栏，`reject`。current robust v49 minCAGR `1.13%`，未被替换。
- Path5 `pullback_definition`：v22 与 breakout-v5 分别触发两项护栏，均 `reject`。artifact robust v35 minCAGR `-9.12%`，只判 `robust_observation`：进入观察位，不是强稳定 winner。
- Path6 `large_liquid_core`：monthly-smoke 五窗稳定且相对 lowvol robust 无硬阈值，`promote`；monthly-lowturn-v4 `keep_watch`；lowvol-biweekly 复核 `promote`，仍为 robust（minCAGR `14.36%`）。
- Path7 `barbell_sleeve_structure`：defensive-v38 触发三项护栏，`reject`；core-sleeve-v3 五窗确认 `promote`，仍为 robust（minCAGR `12.88%`）。本轮无 active-cap evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v34_ytd_guard,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10,hkconnect_path5_pullback_continuation_monthly_quality_retest_v22_pullback_definition_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v5,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v38_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### 下一轮 focus 提示

- Path4 focus=`quality_momentum`：先跑 v41 与 v49；Path5 focus=`pullback_definition`：先跑 v34 rewrite 与 v35；Path6 focus=`large_liquid_core`：先跑 monthly-ytd-guard 与 lowvol robust；Path7 focus=`barbell_sleeve_structure`：先跑 v44 balance 与 v3。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v49_capacity_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_ytd_guard,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

### Focus 候选池

- Path4 `quality_momentum`：v41-ytd-guard、v49-capacity-guard；`liquidity_momentum`：biweekly-v10、monthly-v51。
- Path5 `pullback_definition`：v34-rewrite、v35-ytd-repair；`breakout_retest`：biweekly-v5、monthly-v22。
- Path6 `large_liquid_core`：monthly-ytd-guard、monthly-smoke；`lowvol_liquid`：biweekly-smoke、monthly-lowturn-v4。
- Path7 `barbell_sleeve_structure`：v44-sleeve-balance、v3-core-sleeve；`defensive_sleeve`：v38-defensive、v33-defensive.

## 2026-07-30 二次迭代记录（07:24 CST）

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：v51、liquidity-smoke 相对 current robust v10 严重破坏 2020/2023 CAGR，均 `reject`；v47 把回撤/换手降到较低水平且 2026 为 `1.47%`，但中窗 CAGR 差距仍大，只 `keep_watch`。Path4 robust 不变。
- Path5 `pullback_definition`：v14/v35 的 2020/2023 CAGR 相对 current robust v5 下降 `24.5pp-53.6pp`，且 2026 为 `-20.39%/-8.53%`，均 `reject`。原计划 v36 被当前 HK variant generator 跳过，不用缺失结果做晋级。
- Path6 `large_liquid_core`：monthly-lowturn-v4 五窗为正、换手较低，但 2026 仅 `3.77%`，`keep_watch`；lowvol-biweekly 五窗确认 `promote`。Path7 `barbell_sleeve_structure`：v33 触发中窗 CAGR/Sharpe 护栏，`reject`；core-sleeve-v3 五窗确认 `promote`。
- 四条路径的正式 window winner、robust candidate 与 tracked payload 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4：`hkconnect_path4_quality_momentum_monthly_v51_quality_balance`、`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v14_definition_lowturn`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`；`...v36_lowturn_pullback_definition` 未生成。
- Path6：`hkconnect_path6_large_liquid_core_monthly_lowturn_v4`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure`、`...core_sleeve_v3`。

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-29 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_pullback_continuation_monthly_quality_retest_v14_definition_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

实际生成 9/10 个扩展 ID；完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260730_iter2.json`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-29 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v34_ytd_guard,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10`。
- Path5 `pullback_definition` 第一条可执行替代命令：同命令替换为 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v22_pullback_definition_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v5`。v36 未跑原因为 generator 未生成；修复注册后首条补跑命令仍是 `--only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`。
- Path6 `large_liquid_core`：替换为 `hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 `barbell_sleeve_structure`：替换为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v38_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum`：v34 YTD-guard、v51 quality-balance；`liquidity_momentum`：v10 lowdraw、liquidity-smoke。
- Path5 `pullback_definition`：v22 definition-repair、v36 lowturn-definition；`retest_confirmation`：v23 lowturn、v30 YTD-guard。
- Path6 `large_liquid_core`：monthly-smoke、monthly-lowturn-v4；`lowvol_liquid_core`：lowvol-biweekly-smoke、monthly-YTD-guard。
- Path7 `barbell_sleeve_structure`：v38 defensive-structure、core-sleeve-v3；`turnover_control`：v34 turnover-control、defensive-lowturn-v10。

## 2026-07-30 迭代记录

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：v50/v19/v47 的 2020/2023/2026 CAGR 分别为 `14.73%/16.39%/-7.59%`、`12.42%/13.60%/-7.77%`、`7.89%/11.51%/1.54%`；相对复权修复后的 `liquidity_momentum_biweekly_smoke` 均触发中窗 CAGR 护栏，全部 `reject`。
- Path5 `pullback_definition`：v34/v35 的 2020/2023/2026 CAGR 为 `3.88%/4.54%/-11.18%` 与 `3.48%/4.12%/-8.54%`；相对修复后的 `...v14_definition_lowturn` 均 `reject`。
- Path6 `large_liquid_core`：monthly-smoke/monthly-ytd-guard 五窗为正但 2026 仅 `7.82%/8.14%`，均 `keep_watch`；`lowvol_liquid_biweekly_smoke` 五窗为正、2026 `17.54%`，确认 `promote` 并进入 robust。Path7 `barbell_sleeve_structure`：growth-dynamic-v6 因 2026 `-0.45%`、defensive-lowturn-v10 因收益弱，均 `keep_watch`；core-sleeve-v3 五窗为正、2026 `15.65%`，确认 `promote` 并进入 robust。
- `02525.HK` 复权连续性修复后已用 `tracked_active` 五窗口重建，Path4/5 robust 与部分 window winner 属于数据纠偏，不是弱候选晋级。无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-29 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_monthly_ytd_guard,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

修复后另执行 `--family-scope tracked_active` 五窗口刷新；Scorecard：`results/research/a_share/research_iteration_scorecard_20260730.json`。

### 下一轮 focus 提示

- Path4 最终 focus `quality_momentum`：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_liquidity_momentum_biweekly_smoke`
- Path5 最终 focus `pullback_definition`：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path5_pullback_continuation_monthly_quality_retest_v14_definition_lowturn`
- Path6 `large_liquid_core`：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke`
- Path7 最终 focus `barbell_sleeve_structure`：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`

### Focus 候选池

- Path4：`liquidity_momentum` -> v29 cost-guard、liquidity-smoke；`quality_momentum` -> v51 quality-balance、v47 totalmv-quality。
- Path5：`retest_confirmation` -> v21 confirmation、v14 definition-lowturn；`pullback_definition` -> v36 lowturn-definition、v14 definition-lowturn。
- Path6：`large_liquid_core` -> monthly-lowturn-v4、monthly-smoke；`lowvol_liquid_core` -> lowvol-biweekly-smoke、monthly-ytd-guard。
- Path7：`biweekly_barbell` -> v35 repair、core-sleeve-v3；`barbell_sleeve_structure` -> v33 structure、core-sleeve-v3；`turnover_control` -> defensive-lowturn-v10、core-sleeve-v3。

## 2026-07-29 二次迭代记录（07:23 CST）

### 上一轮候选与结果摘要

- Path4：v29 liquidity-momentum cost-guard `reject`；monthly-smoke `keep_watch`；v47 totalmv-quality 为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：v21 retest-confirmation `reject`；v35 YTD-repair 为 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：monthly-smoke 与 lowvol-biweekly-smoke 均 `promote`；`hkconnect_path6_lowvol_liquid_biweekly_v47_return_balance` 不在当前生成集合，实际未跑。
- Path7：defensive-core-sleeve-v7 `keep_watch`；core-sleeve-v3 `promote`。四条 path 的 window winner、robust candidate 与 tracked payload 均未变化。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v29_liquidity_momentum_cost_guard,hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v21_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path6_lowvol_liquid_biweekly_v47_return_balance,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3
```

未实跑原因：Path6 v47 被当前 HK variant generator 跳过；不以缺失结果作 promote。下一轮先确认注册状态，再执行下方 Path6 第一条命令。

### 下一轮 focus 提示

- Path4 `liquidity_momentum`：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`
- Path5 `retest_confirmation`：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v21_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`
- Path6 `lowvol_liquid_core`：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_v47_return_balance,hkconnect_path6_lowvol_liquid_biweekly_smoke`
- Path7 `biweekly_barbell`：
  `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`

### Focus 候选池

- Path4：`liquidity_momentum` -> monthly-smoke、v47 totalmv-quality；`quality_momentum` -> v47 totalmv-quality、v29 cost-guard。
- Path5：`retest_confirmation` -> v21 confirmation、v35 YTD-repair；`pullback_continuation` -> v35 YTD-repair、monthly-quality-retest。
- Path6：`lowvol_liquid_core` -> lowvol-biweekly-smoke、v47 return-balance；`large_liquid_core` -> monthly-smoke、lowvol-biweekly-smoke。
- Path7：`biweekly_barbell` -> defensive-core-sleeve-v7、core-sleeve-v3；`barbell_quality_growth` -> core-sleeve-v3、defensive-core-sleeve-v7。

## 2026-07-29 迭代记录

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：v50/v19 的 2026 CAGR 为 `-9.13%/-10.35%`，均 `keep_watch`；v47 的 2026 CAGR 为 `-2.93%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `pullback_definition`：v28 的 2026 CAGR `-20.67%`，且 2020/2023 MaxDD 相对 v35 恶化约 `10.3pp/6.1pp`，判定 `reject`；v35 的 2026 CAGR `-11.70%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `large_liquid_core`：monthly-smoke/monthly-ytd-guard 的 2026 CAGR 为 `4.37%/4.80%`，均 `keep_watch`；lowvol-biweekly 以 `12.64%` 确认 `promote`。Path7 `barbell_sleeve_structure`：growth-dynamic-v6 为 `-2.56%`、`keep_watch`，defensive-lowturn-v10 为 `3.97%`、`keep_watch`，core-sleeve-v3 以 `11.02%` 确认 `promote`。
- Path4-7 的 window winner、robust candidate 与 tracked payload 均未改变，无 evict/archive。

### 本轮候选 ID 与命令

- Path4：`hkconnect_path4_quality_momentum_monthly_v50_return_restore`、`hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6：`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_large_liquid_core_monthly_ytd_guard`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7：`hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6`、`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_monthly_ytd_guard,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260729.json`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-28 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_smoke,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition`：同命令替换为 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。Path6 `large_liquid_core`：替换为 `hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 `barbell_sleeve_structure`：替换为 `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum/ytd_guard`：monthly-smoke、v47；`liquidity_momentum`：v29 cost-guard、v47。Path5 `pullback_definition/pause_or_redesign`：v34 rewrite、v28 redesign；`retest_confirmation`：v21、v35。
- Path6 `large_liquid_core/capacity_cost`：monthly-lowturn-v4、monthly-ytd-guard；`lowvol_liquid_core`：monthly-smoke、lowvol-biweekly。Path7 `barbell_sleeve_structure/biweekly_barbell`：defensive-core-sleeve-v7、core-sleeve-v3；`turnover_control`：defensive-lowturn-v10、dual-sleeve-v4。

## 2026-07-28 二次迭代记录（07:23 CST）

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：v50/v19 的 2020/2023 CAGR 为 `16.62%/17.76%` 与 `14.43%/14.11%`，高于弱 robust v47，但 2026 为 `-8.29%/-9.11%`，均 `keep_watch`。v47 的 2026/minCAGR `-1.73%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `pullback_definition`：v34 的 2020/2023/2026 CAGR 为 `4.59%/4.39%/-13.75%`，只 `keep_watch`；v35 的 2026/minCAGR `-10.23%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `large_liquid_core`：monthly-smoke/monthly-ytd-guard 五窗均正，2020/2023 CAGR `17.79%/24.65%` 与 `15.38%/23.43%`，但 2026 仅 `2.61%/2.97%`，均 `keep_watch`；lowvol-biweekly 以 2026 `11.79%` 确认 `promote`。Path7 `barbell_sleeve_structure`：defensive-lowturn-v10 五窗为正但 2026 仅 `2.08%`，`keep_watch`；core-sleeve-v3 2026 `8.96%`，确认 `promote`。Path4-7 正式 winner/robust/tracked 未变化，无 evict/archive。

### 本轮候选 ID 与命令

- Path4：`hkconnect_path4_quality_momentum_monthly_v50_return_restore`、`...v19_signal_quality_repair`、`...v47_totalmv_quality`。Path5：`...v34_pullback_definition_rewrite`、`...v35_ytd_repair`。
- Path6：`hkconnect_path6_large_liquid_core_monthly_smoke`、`...monthly_ytd_guard`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7：`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`...core_sleeve_v3`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_monthly_ytd_guard,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260728_iter2.json`。

### 下一轮 focus 提示

- 最终 guard 的 Path4 `liquidity_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v29_liquidity_momentum_cost_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `retest_confirmation`：替换为 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v21_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。Path6 `lowvol_liquid_core`：替换为 `hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 `biweekly_barbell`：替换为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum/ytd_guard`：monthly-ytd-guard、v47；`liquidity_momentum`：v29 cost-guard、v47。Path5 `pullback_definition/pause_or_redesign`：v28 redesign、v34 rewrite；`retest_confirmation`：v21、v35。
- Path6 `large_liquid_core/capacity_cost`：v11 lowturn、monthly-ytd-guard；`lowvol_liquid_core`：monthly-smoke、lowvol-biweekly。Path7 `barbell_sleeve_structure/biweekly_barbell`：growth-dynamic-v6、core-sleeve-v3；`turnover_control`：defensive-lowturn-v10、dual-sleeve-v4。

## 2026-07-28 迭代记录

### 上一轮候选与结果摘要

- Path4 `ytd_guard`：v3 的 2020/2023 CAGR 高于弱 robust v47 `14.49pp/14.00pp`，但 2023 MaxDD 恶化 `6.01pp`、2026 CAGR `-15.25%`；v41 的 2026 CAGR `-7.76%`，两条均 `keep_watch`。v47 的 2026/minCAGR `-1.73%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `pause_or_redesign`：v31 的 2026 CAGR `-16.57%`，只 `keep_watch`；v35 的 2026/minCAGR `-10.23%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `capacity_cost`：v11 的 2023 CAGR相对正式 robust低 `3.92pp`，只 `keep_watch`；lowvol-biweekly 五窗全正，确认 `promote`。Path7 `turnover_control`：dual-sleeve-v4 的 2026 CAGR `-2.76%`，`keep_watch`；core-sleeve-v3 五窗全正，确认 `promote`。Path4-7 正式 winner/robust/tracked 未改变，无 evict。

### 本轮候选 ID 与命令

- Path4：`hkconnect_path4_quality_momentum_monthly_ytd_guard_v3`、`...lowdraw_v41_quality_momentum_ytd_guard`、`...v47_totalmv_quality`。Path5：`...v31_pause_redesign_probe`、`...v35_ytd_repair`。
- Path6：`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7：`hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4`、`...core_sleeve_v3`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_guard_v3,hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260728.json`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pullback_definition` 第一条命令：同命令替换为 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。Path6 `large_liquid_core`：替换为 `hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 `barbell_sleeve_structure`：替换为 `hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `ytd_guard/quality_momentum`：monthly-ytd-guard、v47；`liquidity_momentum`：v29 cost-guard、v47。Path5 `pause_or_redesign/pullback_definition`：v34、v35；`retest_confirmation`：v21、v35。
- Path6 `capacity_cost/large_liquid_core`：monthly-ytd-guard、lowvol-biweekly；`lowvol_liquid_core`：monthly-smoke、lowvol-biweekly。Path7 `turnover_control`：defensive-lowturn-v10、core-sleeve-v3；`biweekly_barbell/barbell_sleeve_structure`：dual-sleeve-v4、core-sleeve-v3。

## 2026-07-27 二次迭代记录（07:25 CST）

### 上一轮候选与结果摘要

- Path4 `liquidity_momentum`：v27 的 2020 CAGR 比弱 robust v47 高 `1.24pp`，但 2020/2023 MaxDD 分别恶化约 `14.94pp/11.65pp`、2026 CAGR `-10.94%`，触发护栏并 `reject`。v47 的 minCAGR/2026 CAGR 仍为 `-1.73%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `retest_confirmation`：v23 的 2020/2023 CAGR 比 v35 高 `1.94pp/2.83pp`，但 MaxDD 恶化约 `18.74pp/12.52pp`、2026 CAGR `-20.35%`，`reject`。v35 的 2026 CAGR `-10.23%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `lowvol_liquid_core`：v42 的 2020/2023 CAGR 相对正式 robust 下降 `8.91pp/13.15pp`，且 2026 `-11.65%`，`reject`；lowvol-biweekly 五窗口确认 `promote`。Path7 `biweekly_barbell`：v36 五窗口均为零交易/零收益，直接 `reject`；core-sleeve-v3 五窗口确认 `promote`。Path4-7 正式 window winner/robust/tracked 未改变，无 evict。

### 本轮候选 ID 与命令

- Path4：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6：`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260727_iter2.json`。

### 下一轮 focus 提示

- 最终 guard 给出 Path4 `ytd_guard`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_guard_v3,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pause_or_redesign` 第一条命令：同命令替换为 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `capacity_cost` 第一条命令：同命令替换为 `hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11,hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7 `turnover_control` 第一条命令：同命令替换为 `hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `liquidity_momentum`：v29 cost-guard、v47 observation；`quality_momentum/ytd_guard`：v50、v3。Path5 `retest_confirmation`：v21、v35 observation；`pullback_definition/pause_or_redesign`：v34、v31。
- Path6 `lowvol_liquid_core`：monthly-smoke、lowvol-biweekly；`large_liquid_core/capacity_cost`：monthly-ytd-guard、v11。Path7 `biweekly_barbell`：v10 defensive-lowturn、core-sleeve-v3；`barbell_sleeve_structure/turnover_control`：dual-sleeve-v4、growth-dynamic-v6。

## 2026-07-27 迭代记录

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：v50/v19 的 2020/2023 CAGR 相对弱 robust v47 分别提高 `8.13pp/6.70pp` 与 `5.95pp/3.05pp`，且回撤更浅，但 2026 CAGR 为 `-8.29%/-9.11%`，均 `keep_watch`；v47 的 minCAGR/2026 CAGR 仍为 `-1.73%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `pullback_definition`：v34 的 2020/2023 CAGR 略高于 v35，但 2026 CAGR `-13.75%`，`keep_watch`；v35 的 2026 CAGR `-10.23%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `large_liquid_core`：monthly-smoke 五窗全正、2020/2023 CAGR 比 lowvol-biweekly 高 `3.52pp/2.68pp`，但 2026 仅 `2.61%`，风险调整后不足以替换 incumbent，`keep_watch`；lowvol-biweekly 确认 `promote`。Path7 `barbell_sleeve_structure`：defensive-lowturn-v10 五窗全正、2023 turnover `4.75x`，但 2020/2023/2026 CAGR 均低于 core-sleeve-v3，`keep_watch`；core-sleeve-v3 确认 `promote`。四条路径的实验假设均完成同窗验证，正式 robust/tracked 未变化，无新增注册、无 evict。

### 本轮候选 ID 与命令

- Path4：`hkconnect_path4_quality_momentum_monthly_v50_return_restore`、`hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。Path5：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6：`hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`。Path7：`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 五窗口确认命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260727.json`。

### 下一轮 focus 提示

- Path4 `liquidity_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `retest_confirmation` 第一条命令：同命令替换为 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `lowvol_liquid_core` 第一条命令：同命令替换为 `hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `biweekly_barbell` 第一条命令：同命令替换为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `liquidity_momentum`：v27 repair、v47 observation；`quality_momentum`：v50、v47；`ytd_guard`：v3、v41。
- Path5 `retest_confirmation`：v23 lowturn、v35 observation；`pullback_definition`：v34、v35；`pause_or_redesign`：v31、v34。
- Path6 `lowvol_liquid_core`：v42 repair、lowvol-biweekly-smoke；`large_liquid_core`：monthly-smoke、monthly-ytd-guard；`capacity_cost`：v11、monthly-ytd-guard。
- Path7 `biweekly_barbell`：v36 quality、core-sleeve-v3；`barbell_sleeve_structure`：v10、core-sleeve-v3；`turnover_control`：dual-sleeve-v4、v10。

## 2026-07-26 二次迭代记录（07:19 CST）

### 上一轮候选与结果摘要

- Path4 `quality_momentum`：YTD-guard-v3 的 2020/2023 CAGR 高于弱 robust `14.5pp/14.0pp`，但 2023 MaxDD 恶化约 `6.0pp`、2026 CAGR `-15.25%`，判定 `keep_watch`；v47 的 2026 CAGR `-1.73%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `pullback_definition`：v34 未触发中窗护栏且略优于 v35，但 2026 CAGR `-13.75%`，`keep_watch`；v35 的 2026 CAGR `-10.23%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `large_liquid_core`：v11 的 2023 CAGR 比正式 robust 低约 `3.92pp`，触发护栏并 `reject`；lowvol-biweekly 五窗口全正，确认 `promote`。Path7 `barbell_sleeve_structure`：dual-sleeve-v4 未触发中窗护栏，但 2026 CAGR `-2.76%`，`keep_watch`；core-sleeve-v3 五窗口全正，确认 `promote`。Path4-7 robust/tracked 未被挑战者替换，无 evict。

### 本轮候选 ID 与命令

- Path4/5/6/7 候选依次为：`hkconnect_path4_quality_momentum_monthly_ytd_guard_v3`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`；`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`；`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11`、`hkconnect_path6_lowvol_liquid_biweekly_smoke`；`hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_guard_v3,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260726_iter2.json`。

### 下一轮 focus 提示

- Path4 `quality_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `retest_confirmation` 第一条命令：同命令替换为 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core` 第一条命令：同命令替换为 `hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `barbell_sleeve_structure` 第一条命令：同命令替换为 `hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum`：v50、v47；`liquidity_momentum/ytd_guard`：v27、v3。Path5 `pullback_definition`：v34、v35；`retest_confirmation/pause_or_redesign`：v23、v31。
- Path6 `large_liquid_core`：monthly-smoke、lowvol-biweekly；`lowvol_liquid_core/capacity_cost`：monthly-ytd-guard、v11。Path7 `barbell_sleeve_structure`：v10、core-sleeve-v3；`biweekly_barbell/turnover_control`：v36、dual-sleeve-v4。

## 2026-07-26 迭代记录

### 上一轮候选与结果摘要

- Path4 `ytd_guard`：v38/v41 的中窗收益或回撤较弱 robust v47 有改善，但 2026 CAGR 为 `-9.30%/-7.76%`，均 `keep_watch`；v47 的 minCAGR/2026 CAGR 仍为 `-1.73%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5 `pause_or_redesign`：v31 的 2020 MaxDD 比 v35 恶化 `5.51pp`，且 2026 CAGR `-16.57%`，判定 `reject`；v35 的 2026 CAGR `-10.23%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6 `capacity_cost`：biweekly capacity-cost v9 的 2023 CAGR 低于 robust `3.87pp`，判定 `reject`；monthly-ytd-guard 五窗全正且风险成本改善，但 2026 明显弱于 robust，`keep_watch`；monthly-smoke 五窗全正、中窗 CAGR/Sharpe/MaxDD/turnover 均改善，判定 `promote`，具备正式晋级资格。
- Path7 `turnover_control`：defensive-lowturn-v10 五窗全正且部分回撤改善，但中窗与 2026 收益均弱于 core-sleeve-v3，判定 `keep_watch`；core-sleeve-v3 五窗确认 `promote`。Path4-7 robust/tracked 未被本轮挑战者替换，无 evict。

### 本轮候选 ID 与命令

- Path4：`hkconnect_path4_quality_momentum_monthly_ytd_positive_v38_ytd_guard`、`hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6：`hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9`、`hkconnect_path6_large_liquid_core_monthly_ytd_guard`、`hkconnect_path6_large_liquid_core_monthly_smoke`。
- Path7：`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v38_ytd_guard,hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9,hkconnect_path6_large_liquid_core_monthly_ytd_guard,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260726.json`。

### 下一轮 focus 提示

- Path4 `ytd_guard` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_guard_v3,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `pause_or_redesign` 第一条命令：同命令替换为 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `capacity_cost` 第一条命令：同命令替换为 `hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `turnover_control` 第一条命令：同命令替换为 `hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `quality_momentum`：v47、v50 return-restore；`liquidity_momentum`：v27 repair、v47；`ytd_guard`：v3、v41。
- Path5 `pullback_definition`：v34 rewrite、v35 YTD-repair；`retest_confirmation`：v23 lowturn、v35；`pause_or_redesign`：v31 probe、v34 rewrite。
- Path6 `large_liquid_core`：monthly-smoke、monthly-ytd-guard；`lowvol_liquid_core`：v42 repair、lowvol-biweekly-smoke；`capacity_cost`：v11 lowturn、monthly-ytd-guard。
- Path7 `barbell_sleeve_structure`：v10 defensive-lowturn、core-sleeve-v3；`biweekly_barbell`：v36 quality、core-sleeve-v3；`turnover_control`：dual-sleeve-v4、v10 defensive-lowturn。

## 2026-07-25 二次迭代记录（07:25 CST）

### 上一轮候选与结果摘要

- Path4：v40/v43 同时触发中窗回撤与 CAGR/Sharpe 护栏，均 `reject`；v47 的 minCAGR/2026 CAGR 为 `-1.73%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path5：retest v11/v17 的中窗 MaxDD 恶化约 `12.6pp-16.5pp` 且 2026 为负，均 `reject`；v35 的 2026 CAGR `-10.23%`，继续 `robust_observation`，进入观察位，不是强稳定 winner。
- Path6：lowvol-biweekly 与 large-liquid-monthly 五窗全正，分别确认 robust/长中窗 window winner，均 `promote`；v19 命中 2020/2023 CAGR 与 Sharpe 护栏，`reject`。
- Path7：core-sleeve-v3 五窗全正，确认 `promote`；biweekly-smoke 虽中窗改善，但 2026 `-4.77%`、换手 `11.40x`，`reject`；defensive-lowturn-v10 五窗为正且低回撤，跨窗未胜 incumbent，`keep_watch`。Path4-7 robust/tracked 未被新挑战者替换，无 evict。

### 本轮候选 ID 与命令

- Path4：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair`、`...v43_liquidity_momentum_ytd_repair`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation`、`...v17_retest_confirmation`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6：`hkconnect_path6_lowvol_liquid_biweekly_smoke`、`...quality_core_v19_capacity_cost_repair`、`hkconnect_path6_large_liquid_core_monthly_smoke`。
- Path7：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`、`...biweekly_smoke`、`...core_defensive_lowturn_v10`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v17_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path6_lowvol_liquid_biweekly_quality_core_v19_capacity_cost_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260725_iter2.json`。

### 下一轮 focus 提示

- Path4 `liquidity_momentum`：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 `retest_confirmation`：同命令替换为 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `lowvol_liquid_core`：同命令替换为 `hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- Path7 `biweekly_barbell`：同命令替换为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

### Focus 候选池

- Path4 `liquidity_momentum`：v27 repair、v47 current observation；`quality_momentum`：v47、v50 return-restore。
- Path5 `retest_confirmation`：v23 lowturn、v35 current observation；`pullback_definition`：v34 rewrite、v35 YTD-repair。
- Path6 `lowvol_liquid_core`：v42 repair、lowvol-biweekly-smoke；`large_liquid_core/capacity_cost`：monthly-smoke、monthly-ytd-guard。
- Path7 `biweekly_barbell`：v36 quality、core-sleeve-v3；`barbell_sleeve_structure/turnover_control`：v10 defensive-lowturn、v34 turnover-control。

## 2026-07-25 迭代记录

### 上一轮候选与结果摘要

- Path4：v40/v43 的 2023 CAGR 比 weak robust v47 低 `4.16pp/4.64pp`，2026 为 `-12.34%/-8.98%`，均 `reject`；v47 仍为 `robust_observation`，minCAGR 为负，进入观察位，不是强稳定 winner。
- Path5：retest v11/v17 的 2026 CAGR `-17.03%/-18.99%`，换手 `13.66x/12.08x`，均 `reject`；weak robust v35 未因本轮候选改写。
- Path6：lowvol-biweekly-smoke 五窗 incumbent 确认 `promote`；v19 的 2020/2023 CAGR 相对 robust 低 `5.91pp/11.27pp`，`reject`；large-liquid-monthly-smoke 五窗为正且 2020/2023 CAGR 高 `3.52pp/2.68pp`，`promote`，确认 window winner。
- Path7：core-sleeve-v3 五窗 incumbent 确认 `promote`；biweekly-smoke 虽改善 2020/2023，但 2026 CAGR `-4.77%`、换手 `11.40x`，`reject`。Path4-7 无新 robust/tracked 替换，无 evict。

### 本轮候选 ID 与命令

- Path4：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair`、`...v43_liquidity_momentum_ytd_repair`、`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation`、`...v17_retest_confirmation`。
- Path6：`hkconnect_path6_lowvol_liquid_biweekly_smoke`、`hkconnect_path6_lowvol_liquid_biweekly_quality_core_v19_capacity_cost_repair`、`hkconnect_path6_large_liquid_core_monthly_smoke`。
- Path7：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`、`hkconnect_path7_barbell_quality_growth_biweekly_smoke`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-23 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v17_retest_confirmation,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path6_lowvol_liquid_biweekly_quality_core_v19_capacity_cost_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_smoke`；v43/v17/v19 另补齐到 `2026-07-24`。

- stale 修复：对上述全部候选把同一 `--only-strategy-ids` 命令的 `--end-date` 改为 `2026-07-24` 后完成五窗增量复跑；最终 scorecard 与 strategy JSON 均采用该终点。

### 下一轮 focus 提示

- Path4 `quality_momentum`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path4_quality_momentum_monthly_v50_return_restore`。
- Path5 `pullback_definition`：同命令替换为 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 `large_liquid_core`：同命令替换为 `hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_monthly_ytd_guard`。
- Path7 `barbell_sleeve_structure`：同命令替换为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`。

### Focus 候选池

- Path4 `quality_momentum`：v47、v50；`liquidity_momentum`：v40、v43。
- Path5 `pullback_definition`：v34、v35；`retest_confirmation`：v11、v17。
- Path6 `large_liquid_core`：monthly-smoke、monthly-ytd-guard；`capacity_cost`：v19、biweekly-v11；`lowvol_liquid_core`：lowvol-biweekly-smoke、v19。
- Path7 `barbell_sleeve_structure`：core-sleeve-v3、defensive-lowturn-v10；`turnover_control`：biweekly-smoke、growth-dynamic-v6；`biweekly_barbell`：core-sleeve-v3、biweekly-smoke。

## 2026-07-24 二次迭代记录（07:25 CST）

### 上一轮候选与结果摘要

- HK Path4：v19 的 2020/2023 CAGR `14.56%/14.33%`、低回撤，但 2026 `-7.87%`，`keep_watch`；v29/v40 的中窗回撤深且 2023 稳定性破坏，均 `reject`。
- HK Path5：v34 低换手但 2026 CAGR `-12.68%`，`keep_watch`；v14 的中窗 MaxDD 恶化 `7.4pp-10.6pp`，`reject`。
- HK Path6：monthly-ytd-guard 的 2020/2023/2026 CAGR `15.45%/23.55%/3.20%`，未胜过 incumbent robust，`keep_watch`；monthly-v4 与 biweekly-v11 均命中中窗护栏，`reject`。
- HK Path7：defensive-lowturn-v10 五窗稳定、2026 CAGR `2.50%`，`keep_watch`；growth-dynamic-v6 中窗未破坏但 2026 `-5.21%` 且换手更高，`keep_watch`。Path4-7 无正式 promote、无 tracked 改写、无 evict；弱路径内部若出现排序观察位，也不是强稳定 winner。

### 本轮候选 ID 与命令

- Path4：`hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v29_liquidity_momentum_cost_guard`、`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair`。
- Path5：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v14_definition_lowturn`。
- Path6：`hkconnect_path6_large_liquid_core_monthly_ytd_guard`、`hkconnect_path6_large_liquid_core_monthly_lowturn_v4`、`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11`。
- Path7：`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`、`hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-23 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v29_liquidity_momentum_cost_guard,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v14_definition_lowturn,hkconnect_path6_large_liquid_core_monthly_ytd_guard,hkconnect_path6_large_liquid_core_monthly_lowturn_v4,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11,hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10,hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6`。

### 下一轮 focus 提示

- Path4 最终 focus `liquidity_momentum` 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`。
- Path5 最终 focus `retest_confirmation` 第一条命令：同命令仅替换为 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v17_retest_confirmation`。
- Path6 最终 focus `lowvol_liquid_core` 第一条命令：同命令仅替换为 `hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path6_lowvol_liquid_biweekly_quality_core_v19_capacity_cost_repair`。
- Path7 最终 focus `biweekly_barbell` 第一条命令：同命令仅替换为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_smoke`。

### Focus 候选池

- Path4 `quality_momentum`：v19 signal-quality-repair、v47 totalmv-quality；`liquidity_momentum`：v29 cost-guard、v40 repair。
- Path5 `pullback_definition`：v34 definition-rewrite、v35 YTD-repair；`retest_confirmation`：v11、v17。
- Path6 `large_liquid_core`：monthly-ytd-guard、monthly-smoke；`capacity_cost`：monthly-v4、biweekly-v11。
- Path7 `barbell_sleeve_structure`：defensive-lowturn-v10、core-sleeve-v3；`turnover_control`：growth-dynamic-v6、turnover-control-v34。
- Path6 `lowvol_liquid_core`：lowvol-biweekly-smoke、v19 capacity-cost-repair。
- Path7 `biweekly_barbell`：core-sleeve-v3、biweekly-smoke。

## 2026-07-24 收尾记录

### 上一轮候选与结果摘要

- HK Path4：v50 的 2020/2023 CAGR `16.71%/17.93%`，但 2026 `-7.99%`，`keep_watch`；v47 minCAGR `-0.22%`，继续 `robust_observation`，进入观察位，不是强稳定 winner；v43 中窗弱、回撤及换手高，`reject`。
- HK Path5：v11 2026 CAGR `-16.53%`、换手 `13.70x`，`reject`；v35 长窗低回撤但 2026 `-9.05%`，仅 `robust_observation`，进入观察位，不是强稳定 winner。
- HK Path6：monthly-smoke 与 lowvol-biweekly 五窗全正，均 `promote`（分别确认长中窗 winner 与 robust）；v9 相对 robust 的 2023 CAGR 下降约 `3.90pp`，判 `reject`。HK Path7：v3 五窗全正并继续 `promote`（确认 robust）；biweekly-smoke 的 2026 `-5.41%` 且换手 `11.39x`，`reject`。

### 本轮候选 ID 与命令

- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-23 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_smoke`。

### 下一轮 focus 提示

- Path4 最终 focus `quality_momentum` 首条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`。
- Path5 最终 focus `pullback_definition` 首条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- Path6 最终 focus `large_liquid_core` 首条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_monthly_ytd_guard`。
- Path7 最终 focus `barbell_sleeve_structure` 首条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`。

### Focus 候选池

- Path4 `quality_momentum`：v19 signal-quality-repair、v47 totalmv-quality。
- Path5 `pullback_definition`：v34 definition-rewrite、v35 YTD-repair。
- Path6 `large_liquid_core`：monthly smoke、monthly YTD-guard。
- Path7 `barbell_sleeve_structure`：v3 core-sleeve、v36 sleeve-quality。

## 2026-07-23 收尾记录

### 上一轮候选与结果摘要

- HK Path4：v50/v51 的 2020/2023 CAGR 高于 weak robust v47，但 2026 为 `-10.09%/-9.77%`，均 `keep_watch`；v47 仍为 `robust_observation`，进入观察位，不是强稳定 winner。
- HK Path5：v34 `keep_watch`；v35 仍为 `robust_observation`，minCAGR `-9.67%`，进入观察位，不是强稳定 winner。HK Path6：large-liquid monthly smoke 长中窗改善但 2026 `-0.38%`，`keep_watch`；v9/v19 `reject`。HK Path7：v3 五窗口全正并确认 robust，`promote`（确认 incumbent）；v34 因中窗 CAGR 退化 `reject`。

### 本轮候选 ID 与命令

- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-22 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9,hkconnect_path6_lowvol_liquid_biweekly_quality_core_v19_capacity_cost_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`。

### 下一轮 focus 提示

- 第一条扩展命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-22 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_large_liquid_core_monthly_smoke,hkconnect_path6_lowvol_liquid_biweekly_smoke,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3,hkconnect_path7_barbell_quality_growth_biweekly_smoke`。

### Focus 候选池

- Path4 `quality_momentum`：v50、v51；`liquidity_momentum`：v47、v43。Path5 `pullback_definition`：v34、v35；`retest_confirmation`：v11、v17。Path6 `large_liquid_core`：monthly-smoke、lowvol-smoke；`capacity_cost`：v9、v19。Path7 `barbell_sleeve_structure`：v3、biweekly-smoke；`turnover_control`：v34、v41。无 evict；历史结果保留。scorecard：`results/research/a_share/research_iteration_scorecard_20260723.json`。

## 2026-07-22 收尾记录

- 上一轮候选与结果摘要：上一轮 Path4 v50/v51、Path7 v44 只留观察；本轮 HK Path4-7 按 guard 配额实跑 10 个 strategy ids（Path4 3、Path5 2、Path6 3、Path7 2），全部覆盖五窗口并与各 path robust 同端点比较。
- 本轮候选 ID 与命令：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair`、`...v43_liquidity_momentum_ytd_repair`、`...v45_quality_momentum_repair`；`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard`、`...v33_retest_confirmation_ytd_guard`；`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v28_lowvol_liquid_core`、`...v30_lowvol_liquid_core`、`...v37_lowvol_liquid_core_repair`；`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v23_biweekly_barbell`、`...v28_biweekly_barbell`。完整命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v45_quality_momentum_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v28_lowvol_liquid_core,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v30_lowvol_liquid_core,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v37_lowvol_liquid_core_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v23_biweekly_barbell,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v28_biweekly_barbell`。
- HK Path4 scorecard：v40/v43 的 2023 CAGR 相对 robust 改善约 `3.19pp/2.46pp`，2020 未触发护栏，但 2026 仍 `-8.59%/-6.19%`，均 `keep_watch`；v45 触发 2020 CAGR 护栏，`archive`。winner/robust/tracked 未变。
- HK Path5 scorecard：v30/v33 的中窗 CAGR 局部改善，但 MaxDD 恶化约 `12.3pp-18.9pp`、2026 为负且换手约 `9x-10x`，均 `archive`；Path5 robust 仍是 v35，且它仍属 `robust_observation`，进入观察位，不是强稳定 winner。
- HK Path6 scorecard：v28/v30/v37 的 2020/2023 CAGR 低 robust `6.5pp-10.8pp`，2026 全负，三条均 `archive`；winner/robust/tracked 未变。
- HK Path7 scorecard：v23/v28 的 2020/2023 CAGR 低 robust `4.3pp-9.5pp`，2026 为负，均 `archive`；winner/robust/tracked 未变。
- 下一轮 focus 提示与第一命令：Path4 最终为 `liquidity_momentum`，先跑 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-21 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`；Path5 最终为 `pause_or_redesign`，先跑同命令仅替换为 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`；Path6 最终为 `capacity_cost`，先跑 `hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9,hkconnect_path6_lowvol_liquid_biweekly_quality_core_v19_capacity_cost_repair`；Path7 最终为 `turnover_control`，先跑 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- Focus 候选池：Path4 `liquidity_momentum` -> v43、v40；Path4 `quality_momentum` -> v50、v51；Path5 `pause_or_redesign` -> v34、v35；Path5 `retest_confirmation` -> v11、v17；Path6 `capacity_cost` -> v9、v19；Path6 `lowvol_liquid_core` -> smoke、v19；Path7 `turnover_control` -> v34、v41；Path7 `biweekly_barbell` -> v3、v30。13 条本轮弱候选已加入 `HK_ARCHIVED_STRATEGY_IDS`，历史结果不删除。

## 2026-07-21 收尾记录

- 上一轮候选与结果摘要：上一轮 Path4 v50/v51/v52 与 Path7 v44 仅留观察；本轮 HK Path4-7 共有效实跑 10 个 strategy ids（Path4 3、Path5 2、Path6 3、Path7 2），全部覆盖五窗口并与各 path 当前 robust 同指标比较。Path6 首次命令误写未注册的 `...v42_large_liquid_core_repair`，未落盘；随后用已注册 `...v42_lowvol_liquid_core_repair` 补齐 quota。
- 本轮候选 ID 与命令：执行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-20 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path6_large_liquid_core_monthly_quality_ytd_v38_large_liquid_core_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v41_large_liquid_core_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`。
- HK Path4 scorecard：v50/v51 的 2020/2023 CAGR 为 `16.37%/17.32%` 与 `12.80%/13.68%`，未触发中窗硬护栏，但 2026 分别 `-16.29%/-15.81%`，均 `keep_watch`；v52 的 2023 CAGR `5.09%`、换手约 `7.8x`，判 `reject`。无 window winner/robust/tracked 变化。下一轮 focus 为 `quality_momentum`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-20 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v51_quality_balance`。
- HK Path5 scorecard：v35 的 2020/2023 CAGR `4.37%/4.51%`、2026 `-8.12%`；artifact 仍将其放在弱路径 robust，判 `robust_observation`：进入观察位，不是强稳定 winner。v36 五窗口均无有效交易，判 `reject`。最终 focus 为 `retest_confirmation`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-20 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。
- HK Path6 scorecard：v38/v41/v42 的 2020 CAGR 仅 `7.05%/5.90%/5.37%`，2023 `9.87%/8.90%/8.82%`，2026 全负；三条均命中稳定性护栏，全部 `reject`。winner/robust/tracked 不变。最终 focus 为 `lowvol_liquid_core`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-20 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v37_lowvol_liquid_core_repair`。
- HK Path7 scorecard：v35 的 2020/2023 CAGR `5.98%/7.54%`，虽回撤更浅但收益下降超过护栏，判 `reject`；v44 的 2020/2023 `12.07%/18.49%`，2023/2025 小幅改善，但 2026 `-12.41%`、换手偏高，判 `keep_watch`。最终 focus 为 `biweekly_barbell`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-20 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance`。
- 下一轮 focus 提示：按最终 guard 依次执行 Path4 `quality_momentum`、Path5 `retest_confirmation`、Path6 `lowvol_liquid_core`、Path7 `biweekly_barbell`；各路径第一条完整命令已在上方对应 scorecard 段给出，未跑原因是本轮 10 条扩展线 quota 已用满。
- Focus 候选池：Path4 `quality_momentum` -> v50、v51；Path4 `liquidity_momentum` -> v12 quality-filter、v52；Path5 `pullback_definition` -> v35、v39；Path5 `retest_confirmation` -> v35、`hkconnect_path5_retest_confirmation_biweekly_smoke`；Path6 `large_liquid_core` -> v38、`hkconnect_path6_large_liquid_core_monthly_smoke`；Path6 `lowvol_liquid_core` -> v37、`hkconnect_path6_lowvol_liquid_biweekly_smoke`；Path7 `barbell_sleeve_structure` -> v44、v3；Path7 `biweekly_barbell` -> v44、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- evict/归档：Path4 v52、Path5 v36、Path6 v38/v41/v42、Path7 v35 加入 `HK_ARCHIVED_STRATEGY_IDS`；Path4 v50/v51、Path5 v35、Path7 v44 留 watch，历史 comparison 全保留。完整 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260721.json`。

## 2026-07-20 收尾记录

- 上一轮候选与结果摘要：上一轮 Path4 仅弱观察、Path5-7 未晋级；本轮四条扩展线共实跑 9 个 strategy ids：Path4 三条、Path5 两条、Path6 两条、Path7 两条，全部覆盖五窗口并与各 path robust 同端点比较。
- 本轮候选 ID 与命令：执行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v50_return_restore,hkconnect_path4_quality_momentum_monthly_v51_quality_balance,hkconnect_path4_liquidity_momentum_biweekly_v52_return_balance,hkconnect_path5_pullback_continuation_monthly_v39_definition_balance,hkconnect_path5_pullback_continuation_biweekly_v40_definition_balance,hkconnect_path6_large_liquid_core_monthly_v46_return_balance,hkconnect_path6_lowvol_liquid_biweekly_v47_return_balance,hkconnect_path7_barbell_quality_growth_biweekly_v44_sleeve_balance,hkconnect_path7_barbell_quality_growth_biweekly_v45_quality_balance`。
- HK Path4 scorecard：v50/v51/v52 相对 robust 的 2020/2023 CAGR 分别改善 `6.43/12.72pp`、`2.86/9.07pp`、`0.63/0.49pp`，风险/换手也有局部改善；但 2026 CAGR 为 `-16.29%/-15.81%/-6.16%`，三者均 `keep_watch`，不是强稳定 winner。
- artifact 同步：为阻止 5 月/6 月旧端点虚假占优，`update_hkconnect_artifacts.py` 新增 21 天 freshness guard，并排除 cutoff `2026-06-26` 之前的 strategy-window；同步后旧候选 `hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality` 进入 Path4 robust 观察位，minCAGR 仅 `0.38%`，判定 `robust_observation`：进入观察位，不是强稳定 winner，也不是本轮新增候选。
- HK Path5 scorecard：v39/v40 虽改善部分 2020/2023 CAGR，但 MaxDD 恶化 `7.22pp-11.77pp`、2026 CAGR `-20.51%/-31.30%`，均 `reject`。
- HK Path6 scorecard：v46/v47 的 2023 CAGR 低 robust `4.91pp/6.09pp`，v47 Sharpe 低 `0.319`，2026 CAGR `-20.20%/-12.73%`，均 `reject`。
- HK Path7 scorecard：v44 的 2020/2023 CAGR 与 robust 基本持平（`-0.03pp/+0.47pp`），但 2026 降至 `-12.41%`，判定 `keep_watch`；v45 收益更弱且平均换手 `9.75x`，判定 `reject`。
- 下一轮 focus 提示：先修复观察项的 2026 风险，而不是扩大弱 path 的同形参数。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v53_ytd_risk_repair,hkconnect_path5_pullback_continuation_monthly_v41_drawdown_guard,hkconnect_path6_lowvol_liquid_biweekly_v48_ytd_risk_repair,hkconnect_path7_barbell_quality_growth_biweekly_v46_ytd_sleeve_repair`；上述未注册，原因是本轮先清理 7 条 reject。
- Focus 候选池：Path4 `quality_momentum` -> `v53_ytd_risk_repair`、`v54_quality_lowturn`；Path4 `liquidity_momentum` -> `v52_return_balance`、`v54_lowturn_reconfirm`；Path5 `pullback_definition` -> `v41_drawdown_guard`、`v42_ytd_positive_definition`；Path5 `retest_confirmation` -> `v41_lowturn_retest`、`v42_quality_confirm`；Path6 `large_liquid_core` -> `v48_ytd_core_repair`、`v49_capacity_balance`；Path6 `lowvol_liquid_core` -> `v48_ytd_risk_repair`、`v49_capacity_guard`；Path7 `barbell_sleeve_structure` -> `v46_ytd_sleeve_repair`、`v47_quality_growth_reconfirm`；Path7 `biweekly_barbell` -> `v44_sleeve_balance`、`v46_lowturn_barbell`。
- evict/归档：Path5 v39/v40、Path6 v46/v47、Path7 v45 写入 `HK_ARCHIVED_STRATEGY_IDS`；Path4 v50-v52 与 Path7 v44 留 active/watch，历史 comparison 全保留。

## 2026-07-19 收尾记录

- 上一轮候选与结果摘要：上一轮 Path4-7 都没有强稳定晋级；本轮四条扩展线共实跑 10 个 strategy ids、全部覆盖五窗口：Path4 质量/流动性动量 3 条、Path5 回踩续涨 2 条、Path6 大市值高流动核心 3 条、Path7 杠铃 2 条，仍独立于 A股和 HK Path1-3。
- 本轮候选 ID 与命令：`hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality`、`...v48_quality_drawdown_balance`、`...v49_capacity_guard`，`hkconnect_path5_pullback_continuation_monthly_v37_definition_reopen`、`...biweekly_v38_definition_reopen`，`hkconnect_path6_large_liquid_core_monthly_v43_core_reopen`、`...v44_capacity_balance`、`hkconnect_path6_lowvol_liquid_biweekly_v45_core_balance`，`hkconnect_path7_barbell_monthly_quality_sleeve_v42_trigger_reopen`、`hkconnect_path7_barbell_quality_growth_biweekly_v43_sleeve_reopen`；统一命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <上述 10 个完整 IDs>`。
- HK Path4 scorecard：v47 在 2020/2023 CAGR `8.78%/11.69%`，较 robust 提升 `0.21pp/2.49pp`，MaxDD 改善 `17.70pp/12.37pp`、turnover 仅 `1.56x/1.74x`，但 2026 CAGR 仅 `0.38%`、明显弱于 robust；v48/v49 同样未触发 2020/2023 硬护栏，但 2026 为 `-10.53%/-2.13%`。三者均 `keep_watch`，robust/window winner/tracked 未改变。
- HK Path5 scorecard：v37/v38 的 2020/2023 CAGR 为 `6.28%/5.97%` 与 `7.68%/6.17%`，虽部分收益高于当前弱 robust，但 MaxDD 恶化约 `9-22pp` 且 2026 CAGR `-19.13%/-18.81%`，均 `reject`，不是 robust_observation。
- HK Path6 scorecard：v43/v44/v45 的 2020 CAGR `6.23%/7.35%/7.07%`、2023 CAGR `9.19%/10.38%/9.96%`，相对 robust 均显著退化且 2026 为 `-25.12%/-23.30%/-19.80%`，均 `reject`。
- HK Path7 scorecard：v42/v43 在 2020/2023 CAGR `7.34%/11.13%` 与 `6.03%/10.47%`，均低 robust 超过 3pp，2026 为 `-19.55%/-14.47%`，均 `reject`。
- 下一轮 focus 提示：最终 guard 为 Path4 `quality_momentum`、Path5 `pullback_definition`、Path6 `large_liquid_core`、Path7 `barbell_sleeve_structure`。第一条可执行扩展命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_v47_totalmv_quality,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- Focus 候选池：Path4 `quality_momentum` -> `v47_totalmv_quality`、`v50_quality_ytd_guard`；Path4 `liquidity_momentum` -> `v43_liquidity_momentum_ytd_repair`、`v51_lowturn_reconfirm`；Path5 `pullback_definition` -> `v36_lowturn_pullback_definition`、`v39_ytd_positive_definition`；Path5 `retest_confirmation` -> `v21_retest_confirmation`、`v40_lowturn_retest`；Path6 `large_liquid_core` -> `v42_lowvol_liquid_core_repair`、`v46_ytd_core_repair`；Path6 `lowvol_liquid_core` -> `lowvol_liquid_biweekly_smoke`、`v47_capacity_guard`；Path7 `barbell_sleeve_structure` -> `v41_core_sleeve_turnover_control`、`v44_ytd_sleeve_repair`；Path7 `biweekly_barbell` -> `core_sleeve_v3`、`v45_quality_growth_reconfirm`。
- evict/归档：Path4 v47-v49 保留 active watch；Path5 v37/v38、Path6 v43-v45、Path7 v42/v43 已从 active variants 移除，历史 comparison snapshot 保留。

## 2026-07-09 收尾记录

- 上一轮候选与结果摘要：上一轮 HK Path4-7 已全部实跑但没有强稳定晋级；本轮四条扩展线继续全部五窗口确认，仍独立于 A股 winner，也不并入 HK Path1/2/3 结论。
- 本轮候选 ID 与命令：实跑 `hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`、`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_quality_momentum_equal_buffered_v53_biweekly_buffer_ytd_repair,hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v53_drawdown_guard,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- HK Path4 scorecard：v46 五窗口 CAGR `8.57% / 7.72% / 8.12% / 16.05% / -10.33%`、MaxDD 最差 `-16.58%`、turnover 最高 `2.30x`；长中窗收益弱于 robust `v27` 且 2026 为负，判定 `reject`。
- HK Path5 scorecard：v36 五窗口均为 `0.00%` 收益、`0.00x` turnover，说明 pullback definition 过严且零交易，判定 `reject`，不是 robust_observation。
- HK Path6 scorecard：v42 五窗口 CAGR `6.83% / 5.32% / 8.59% / 13.89% / -13.72%`、MaxDD 最差 `-14.34%`、turnover 最高 `2.34x`；低换手有效但 2020/2023/2026 弱于 robust，判定 `reject`。
- HK Path7 scorecard：v41 五窗口均为 `0.00%` 收益、`0.00x` turnover，core/sleeve 触发过严，判定 `reject`。
- 下一轮 focus 提示：最终 guard 轮换为 Path4 `liquidity_momentum`、Path5 `retest_confirmation`、Path6 `lowvol_liquid_core`、Path7 `biweekly_barbell`。下一轮第一条扩展命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v47_liquidity_momentum_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v37_retest_confirmation_ytd_guard,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v43_lowvol_liquid_core_ytd_guard,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v42_biweekly_barbell`；若未注册，先按各 path cap evict 非 winner/robust 弱项后注册。
- Focus 候选池：Path4 `liquidity_momentum` -> `v47_liquidity_momentum_repair`、`v48_lowdraw_ytd_guard`；Path5 `retest_confirmation` -> `v37_retest_confirmation_ytd_guard`、`v38_lowturn_retest_confirmation`；Path6 `lowvol_liquid_core` -> `v43_lowvol_liquid_core_ytd_guard`、`v44_lowvol_liquid_core_repair`；Path7 `biweekly_barbell` -> `v42_biweekly_barbell`、`v43_core_sleeve_turnover_control`。
- evict/归档：本轮 HK Path4-7 无代码 evict；Path5/7 零交易候选标记 `reject`，下一轮注册前优先归档同槽位旧零交易样本。

## 2026-07-08 收尾记录

- 上一轮候选与结果摘要：上一轮 HK Path4-7 均留下下一步候选；本轮四条扩展线全部实跑五窗口，仍独立于 A股 winner，也不并入 HK Path1/2/3 结论。
- 本轮候选 ID 与命令：实跑 `hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition`、`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_quality_momentum_equal_buffered_v53_biweekly_buffer_ytd_repair,hkconnect_path2_high_return_monthly_quality_liquidity_v46_ytd_guard,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff42_turnover0_exit58_v32_turnover_reduction_retest,hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`。
- HK Path4 scorecard：v46 在 2020/2023 CAGR `7.72% / 8.12%`、Sharpe `0.654 / 0.667`、MaxDD `-14.46% / -9.67%`、turnover `1.41x / 1.58x`，收益仍弱于 robust `v27`，判定 `keep_watch`。
- HK Path5 scorecard：v36 在 2020/2023 为零交易 `0.00% / 0.00%`，Path5 robust 本身 minCAGR 仍为负；该候选只作 pullback definition 观察，判定 `robust_observation`，进入观察位，不是强稳定 winner。
- HK Path6 scorecard：v42 在 2020/2023 CAGR `5.32% / 8.59%`、MaxDD `-11.51% / -9.37%`、turnover `1.39x / 1.44x`，仍未解决 2026 负收益，判定 `keep_watch`。
- HK Path7 scorecard：v41 在 2020/2023 为零交易 `0.00% / 0.00%`，未挑战 robust `v3`，判定 `keep_watch`，但不得写成稳定 winner。
- 下一轮 focus 提示：最终 guard 分别给 Path4 `quality_momentum`、Path5 `pullback_definition`、Path6 `large_liquid_core`、Path7 `barbell_sleeve_structure`。下一轮第一条扩展命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v47_quality_momentum_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v37_ytd_positive_pullback_definition,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v43_large_liquid_core_ytd_guard,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v42_barbell_sleeve_ytd_guard`。
- Focus 候选池：Path4 `quality_momentum` -> `v47_quality_momentum_repair`、`v48_lowdraw_ytd_guard`；Path5 `pullback_definition` -> `v37_ytd_positive_pullback_definition`、`v38_lowturn_pullback_definition`；Path6 `large_liquid_core` -> `v43_large_liquid_core_ytd_guard`、`v44_lowvol_liquid_core_repair`；Path7 `barbell_sleeve_structure` -> `v42_barbell_sleeve_ytd_guard`、`v43_core_sleeve_turnover_control`。
- evict/归档：本轮 HK Path4-7 无 evict；Path5/7 的零交易/弱收益观察位若下轮仍无有效交易，应优先归档同槽位旧样本。

## 2026-07-08 扩展复核结果

- 上一轮候选/结果摘要：上一轮 HK Path5 v34 切入 robust 观察位，Path4/6/7 未晋级；本轮四条扩展线全部按五窗口增量确认，所有 HK 扩展结果仍不并入 A股 winner。
- 本轮候选 ID 与命令：新增/确认 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v45_quality_momentum_repair`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v41_large_liquid_core_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v40_ytd_guard`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v45_2023_repair,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v45_quality_momentum_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v41_large_liquid_core_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v40_ytd_guard`。
- HK Path4 scorecard：v45 五窗口 CAGR `8.80% / 7.44% / 7.70% / 34.95% / 4.52%`，Sharpe `0.565 / 0.468 / 0.454 / 1.618 / 0.433`，MaxDD 最差 `-34.25%`，turnover 最高 `5.91x`；相对 robust `v27`，2020/2023 CAGR 分别低 `4.28pp / 4.87pp`，命中稳定性破坏阈值，判定 `reject`。
- HK Path5 scorecard：v35 五窗口 CAGR `4.74% / 4.25% / 4.55% / 6.53% / -6.57%`，Sharpe `0.756 / 0.627 / 0.644 / 0.729 / -0.602`，MaxDD 最差 `-8.00%`，turnover 均值约 `1.06x`；相对 v34，2020/2023 CAGR 仅低 `0.82pp / 0.96pp`，MaxDD 改善 `2.89pp / 0.51pp`，2026 CAGR 改善 `5.27pp`，未触发稳定性破坏阈值。判定 `promote`，`scripts/update_hkconnect_artifacts.py` 后 HK Path5 robust candidate 切到 v35。
- HK Path6 scorecard：v41 五窗口 CAGR `7.07% / 5.50% / 8.07% / 13.21% / -16.40%`，Sharpe `0.634 / 0.490 / 0.629 / 1.074 / -1.688`，MaxDD 最差 `-17.42%`；相对 robust `hkconnect_path6_lowvol_liquid_biweekly_smoke`，2020/2023/2026 CAGR 和 Sharpe 明显退化，判定 `reject`。
- HK Path7 scorecard：v40 五窗口 CAGR `6.38% / 5.48% / 8.09% / 12.53% / -12.27%`，Sharpe `0.663 / 0.548 / 0.709 / 1.218 / -1.504`，MaxDD 最差 `-13.49%`，turnover 比 v3 大幅下降；但 2020/2023 CAGR 分别低 `6.65pp / 10.04pp`，2026 也更差，判定 `reject`。
- evict/归档：本轮 HK Path4-7 无 evict；v35 promoted 后，下一轮若 Path5 2026 仍为负，需要归档更早 pullback/retest 负样本，避免 active 池堆积。
- 下一轮 focus：第一条扩展命令建议 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-07 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v46_lowdraw_ytd_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v36_lowturn_pullback_definition,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v42_lowvol_liquid_core_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v41_core_sleeve_turnover_control`；若未注册，先按各 path cap evict 非 winner/robust 弱项后注册。
- Focus 候选池：Path4 `quality_momentum` -> `v46_lowdraw_ytd_guard`、`v47_quality_momentum_repair`；Path5 `pullback_definition` -> `v36_lowturn_pullback_definition`、`v37_ytd_positive_pullback_definition`；Path6 `large_liquid_core` -> `v42_lowvol_liquid_core_repair`、`v43_large_liquid_core_ytd_guard`；Path7 `barbell_sleeve_structure` -> `v41_core_sleeve_turnover_control`、`v42_barbell_sleeve_ytd_guard`。

## 2026-07-07 扩展复核结果

- 上一轮候选/结果摘要：上一轮 HK Path4-7 留下 v44/v34/v40/v39；本轮四条扩展线全部完成五窗口增量确认，所有 HK 扩展结果仍不并入 A股 winner。
- 本轮候选 ID 与命令：新增/确认 `hkconnect_path4_quality_momentum_monthly_ytd_positive_v44_quality_momentum_drawdown_guard`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite`、`hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair`、`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v52>,<hk_path2_v53>,<hk_path3_v31>,hkconnect_path4_quality_momentum_monthly_ytd_positive_v44_quality_momentum_drawdown_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair`；首次固定 `--end-date 2026-07-03` 后 public snapshot 拒绝 stale preview，已按最新 raw cache 无 `--end-date` 复跑。
- HK Path4 scorecard：v44 CAGR `8.51% / 7.76% / 8.00% / 16.86% / -11.47%`，MaxDD 最差 `-21.03%`，turnover 最高 `2.51x`；相对 robust `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair`，2020/2023 CAGR 分别低 `3.96pp / 4.57pp` 且 2026 转负，判定 `reject`，不替换 robust/tracked。
- HK Path5 scorecard：v34 CAGR `5.37% / 5.06% / 5.51% / 9.30% / -11.84%`，MaxDD 最差 `-12.23%`，turnover `1.22x / 1.10x / 1.30x / 1.62x / 1.41x`。它相对上一轮 v33 明显降低回撤和换手，`scripts/update_hkconnect_artifacts.py` 后进入 HK Path5 robust candidate；判定 `promote` 到 Path5 robust 观察位，但绝对收益弱且 2026 为负，不能升级为强稳定 winner。
- HK Path6 scorecard：v40 CAGR `6.42% / 6.11% / 8.35% / 15.03% / -21.05%`，MaxDD 最差 `-20.87%`，turnover 最高 `1.75x`；相对 robust `hkconnect_path6_lowvol_liquid_biweekly_smoke` 在 2020/2023/2026 明显退化，判定 `reject`。
- HK Path7 scorecard：v39 CAGR `6.83% / 5.77% / 8.38% / 13.01% / -13.38%`，MaxDD 最差 `-14.08%`，turnover 最高 `4.41x`；相对 robust `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3` 在 2020/2023/2026 退化，判定 `reject`。
- evict/归档：本轮 HK Path4-7 无 evict；Path5 v34 进入 robust 观察位后，下一轮若 2026 仍负且 10 个交易日内无改善，应把更早 retest 负样本归档。
- 下一轮 focus：第一条扩展命令建议 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v45_quality_momentum_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v41_large_liquid_core_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v40_ytd_guard`；若未注册，先按各 path cap evict 非 winner/robust 弱项后注册。
- Focus 候选池：Path4 `quality_momentum` -> `v45_quality_momentum_repair`、`v46_lowdraw_ytd_guard`；Path5 `pullback_definition` -> `v35_ytd_repair`、`v36_lowturn_pullback_definition`；Path6 `large_liquid_core` -> `v41_large_liquid_core_repair`、`v42_lowvol_liquid_core_repair`；Path7 `barbell_sleeve_structure` -> `v40_ytd_guard`、`v41_core_sleeve_turnover_control`。

## 2026-07-06 扩展复核结果

- 上一轮候选/结果摘要：上一轮 HK Path4-7 留下 v43/v33/v39/v38 方向；本轮四条扩展线均完成五窗口确认，所有 HK 扩展结果仍不并入 A股 winner。
- HK Path4 本轮：新增 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`，命令并入 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v51>,<hk_path2_v44>,<hk_path3_v30>,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,<hk_path5_v33>,<hk_path6_v39>,<hk_path7_v38>`。五窗口 CAGR `9.90% / 8.57% / 9.20% / 41.15% / 8.47%`，最大回撤最差 `-36.97%`；短窗弹性可见但长窗回撤太深，不替换 robust/tracked。
- HK Path5 本轮：新增 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard`，五窗口 CAGR `7.40% / 5.49% / 7.84% / 25.19% / -13.79%`，最大回撤最差 `-20.76%`；retest confirmation 仍未修复 2026，不替换 robust/tracked。
- HK Path6 本轮：新增 `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair`，五窗口 CAGR `6.81% / 6.48% / 8.69% / 15.04% / -22.25%`，最大回撤最差 `-25.82%`；大市值容量成本线有效交易但收益/2026 均弱，不替换 robust/tracked。
- HK Path7 本轮：新增 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v38_barbell_sleeve_structure`，五窗口 CAGR `6.43% / 5.22% / 9.07% / 14.06% / -13.13%`，最大回撤最差 `-18.67%`；杠铃袖结构可交易但防守不足，不替换 robust/tracked。
- evict/归档：本轮 HK Path4-7 无 evict；四条新增候选均作为有效但未晋级样本保留。
- 下一轮第一条扩展命令：最终 guard 给 HK Path4 `quality_momentum`、Path5 `pullback_definition`、Path6 `large_liquid_core`、Path7 `barbell_sleeve_structure`；首条命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v44_quality_momentum_drawdown_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v34_pullback_definition_rewrite,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v40_ytd_cashguard_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v39_ytd_repair`；若未注册，先按各 path cap evict 一条非 winner/robust 弱项后注册。

## 2026-07-05 扩展复核结果

- 上一轮候选/结果摘要：上一轮 HK Path4-7 留下 v42/v32/v38/v37 方向；本轮新增回测预算实际确认 HK Path6 v38 与 HK Path7 v37，Path4/5 完成巡检、tracked_active/public/live 同步和下一轮候选设计，所有 HK 扩展结果仍不并入 A股 winner。
- HK Path4 本轮：未新增 `--only-strategy-ids`；原因是本轮 HK 新增预算给 Path2/6/7。tracked/robust 未改，当前 robust 仍为 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair`。最终 guard 已轮换到 `liquidity_momentum`；下一轮第一候选改为 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`。
- HK Path5 本轮：未新增 `--only-strategy-ids`；上一轮 v31 收益偏弱且 2026 为负，本轮只完成巡检和下一轮候选设计。tracked/robust 未改。最终 guard 已轮换到 `retest_confirmation`；下一轮第一候选改为 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard`。
- HK Path6 本轮：新增 `hkconnect_path6_large_liquid_core_monthly_quality_ytd_v38_large_liquid_core_repair`，命令并入 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_v43>,hkconnect_path6_large_liquid_core_monthly_quality_ytd_v38_large_liquid_core_repair,<hk_path7_v37>`。五窗口 CAGR `7.25% / 7.30% / 10.09% / 16.44% / -23.30%`，最大回撤最差 `-25.26%`，2026 明显为负；它恢复有效交易但不能替换 tracked/robust。
- HK Path7 本轮：新增 `hkconnect_path7_barbell_monthly_quality_sleeve_v37_barbell_trigger_repair`，五窗口 CAGR `6.91% / 7.04% / 10.37% / 15.23% / -15.52%`，最大回撤最差 `-20.15%`，2026 仍为负；说明月频质量袖触发可交易但防守不足，不替换 tracked/robust。
- evict/归档：本轮 HK Path4-7 无 evict；Path6/7 的新增候选只作为零交易修复后的有效但负收益样本。
- 下一轮第一条扩展命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v38_barbell_sleeve_structure`；若未注册，先按各 path cap evict 一条非 winner/robust 弱项后注册。

## 2026-07-04 07:03 CST 扩展复核结果

- 上一轮候选/结果摘要：上一轮 HK Path4-7 留下 v39/v31/v38/v37 方向；本轮新增预算实际确认 HK Path4 v41 与 HK Path5 v31，Path6/7 完成巡检、tracked_active/public/live 同步和下一轮候选设计，所有 HK 扩展结果仍不并入 A股 winner。
- HK Path4 本轮：新增 `hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard`，命令并入 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path2_v52>,<hk_path3_v29>,hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard,<hk_path5_v31>`。五窗口 CAGR `9.11% / 9.01% / 9.70% / 19.29% / -6.70%`，最大回撤最差 `-20.32%`，不替换 robust/tracked；robust 仍为 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair`。
- HK Path5 本轮：新增 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`，五窗口 CAGR `6.00% / 5.65% / 5.97% / 11.02% / -13.06%`，最大回撤最差 `-15.78%`，换手较低但收益过弱且 2026 负，不替换 robust/tracked。
- HK Path6 本轮：未新增 `--only-strategy-ids`；原因是本轮 HK 新增确认量已给 Path2/3/4/5，且 Path6 coverage 完整。tracked 当前 2026/robust 仍被零交易 `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair` 占用，下一轮必须优先用有效大市值核心候选替代。
- HK Path7 本轮：未新增 `--only-strategy-ids`；coverage 完整，tracked 当前 2026/robust 仍为零交易 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v24_structure_repair`，下一轮先修 sleeve 触发条件。
- evict/归档：本轮 HK Path4-7 无 evict；最终 guard 显示 HK all complete，Path4/5/6/7 候选数分别为 `41/29/36/35`。
- 下一轮第一条扩展命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v42_quality_momentum_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v32_pullback_definition_rewrite,hkconnect_path6_large_liquid_core_monthly_quality_ytd_v38_large_liquid_core_repair,hkconnect_path7_barbell_monthly_quality_sleeve_v37_barbell_trigger_repair`；若未注册，先按各 path cap evict 一条非 winner/robust 弱项后注册。

## 2026-07-01 20:58 CST 扩展复核结果

- 上一轮候选/结果摘要：上一轮 HK Path4-7 已完成巡检且留下下一轮候选；本轮新增回测预算优先给 HK Path1/2/3，扩展线只做 coverage 巡检、public/live stale preview 补跑与下一轮候选设计，所有结果仍不并入 A股 winner。
- HK Path4 本轮：未新增 `--only-strategy-ids`；同步补跑的 21 条 HK stale preview 中包含 HK Path4 旧月频/双周策略，只用于刷新 public snapshot，不算新增实验。tracked/robust 未改，当前 robust 仍为 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair`。最终 guard focus `quality_momentum`，第一候选 `hkconnect_path4_quality_momentum_monthly_ytd_positive_v39_quality_momentum_repair`。
- HK Path5 本轮：未新增实验；stale preview 补跑包含 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v24_pullback_definition_repair`、`v25_pullback_definition_lowturn` 等旧策略，仅为同步 public/live。tracked/robust 未改，下一轮 focus `pullback_definition`，第一候选 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pullback_definition_rewrite`。
- HK Path6 本轮：未新增实验；stale preview 同步未改变 window winner/robust，当前 robust 仍为零交易的 `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair`，需要用有效大市值核心候选替代。下一轮 focus `large_liquid_core`，第一候选 `hkconnect_path6_large_liquid_core_monthly_quality_ytd_v38_large_liquid_core_repair`。
- HK Path7 本轮：未新增实验；stale preview 同步未改变 window winner/robust，当前 robust 仍为零交易的 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v24_structure_repair`，下一轮必须先修复 sleeve 触发条件。下一轮 focus `barbell_sleeve_structure`，第一候选 `hkconnect_path7_barbell_monthly_quality_sleeve_v37_barbell_trigger_repair`。
- 下一轮第一条扩展命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v39_quality_momentum_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pullback_definition_rewrite,hkconnect_path6_large_liquid_core_monthly_quality_ytd_v38_large_liquid_core_repair,hkconnect_path7_barbell_monthly_quality_sleeve_v37_barbell_trigger_repair`；若未注册，先按各 path cap evict 一条非 winner/robust 弱项后注册。

## 2026-07-01 05:26 CST 扩展复核结果

- 上一轮候选/结果摘要：上一轮 HK Path5/6/7 只完成设计；本轮新增回测预算覆盖 HK Path5/6/7，HK Path4 完成巡检、同步和下一轮候选设计。所有 HK 扩展结果均不并入 A股 winner 结论。
- HK Path4 本轮：未新增 `--only-strategy-ids`，原因是本轮 HK 新增预算给 Path5/6/7；coverage 完整，tracked/robust 未变。最终 focus `liquidity_momentum`，下一轮第一候选建议 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair`，命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair`；若未注册，先注册。
- HK Path5 本轮：新增并五窗口确认 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v37_lowvol_liquid_core_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`。五窗口 CAGR `8.96% / 6.90% / 8.82% / 28.59% / -16.76%`，最大回撤最差 `-27.61%`；2026 失败且换手偏高，不替换 robust/tracked。下一轮 focus `pullback_definition`，第一命令建议回到 pullback definition 重写。
- HK Path6 本轮：新增并五窗口确认 `hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v37_lowvol_liquid_core_repair`；五窗口 CAGR `7.77% / 6.48% / 9.31% / 16.14% / -19.25%`，最大回撤最差 `-21.74%`；低换手信息可用但 2026 明显为负，不替换 robust/tracked。下一轮 focus `large_liquid_core`，第一命令建议测试更大市值核心且保留 YTD 守门。
- HK Path7 本轮：新增并五窗口确认 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`；五窗口 CAGR 全为 `0.00%`、最大回撤 `0.00%`、换手 `0.00x`，说明该参数无有效交易，不替换 robust/tracked。下一轮 focus `barbell_sleeve_structure`，第一命令必须先修复 core/sleeve 触发条件，避免继续产生零交易线。
- 扩展线收尾：已运行 `scripts/update_hkconnect_artifacts.py`、`scripts/export_live_platform_data.py`、`scripts/generate_public_snapshot.py`；最终 guard 为 `pass`，HK all complete，HK Path4-7 无 blocking/warning 缺口。本轮没有 HK Path4-7 evict。

## 2026-06-30 17:26 CST 扩展复核结果

- 上一轮候选/结果摘要：上一轮 HK Path4 只留下 `v38_ytd_guard` 候选；本轮新增回测预算覆盖 HK Path1/2/3 与 HK Path4，Path5/6/7 完成巡检和下一轮候选设计。所有 HK 结果均不并入 A股 winner 结论。
- HK Path4 本轮：新增并五窗口确认 `hkconnect_path4_quality_momentum_monthly_ytd_positive_v38_ytd_guard`，命令并入 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <hk_path1_v48>,<hk_path2_v48>,<hk_path3_v25>,hkconnect_path4_quality_momentum_monthly_ytd_positive_v38_ytd_guard`。五窗口 CAGR `13.26% / 13.75% / 13.86% / 28.80% / -2.64%`，最大回撤最差 `-21.13%`；Path4 coverage `39/39`，guard `changed=true` 后最终 `continue`，但 tracked/robust 未替换。下一轮 focus `quality_momentum`，第一命令建议 `hkconnect_path4_quality_momentum_monthly_ytd_positive_v39_quality_momentum_repair`。
- HK Path5 本轮：未回测，原因是本轮 10 个新增/确认 ID 已用于 A股 6 个与 HK Path1-4 4 个；已巡检 coverage `27/27`，tracked/robust 未变。最终 focus `retest_confirmation`，下一轮第一候选建议 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard`，命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard`；若未注册，先注册。
- HK Path6 本轮：未回测，原因同上；coverage `34/34`，tracked/robust 未变。最终 focus `lowvol_liquid_core`，下一轮第一候选建议 `hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v37_lowvol_liquid_core_repair`，命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v37_lowvol_liquid_core_repair`；若未注册，先注册。
- HK Path7 本轮：未回测，原因同上；coverage `33/33`，tracked/robust 未变。最终 focus `biweekly_barbell`，下一轮第一候选建议 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`，命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`；若未注册，先注册。
- 扩展线收尾：已运行 `scripts/update_hkconnect_artifacts.py`、`scripts/export_live_platform_data.py`、`scripts/generate_public_snapshot.py`；最终 guard 为 `pass`，HK all `461/461`，HK Path4-7 无 blocking/warning 缺口。本轮没有 HK Path4-7 evict。

## 2026-06-30 06:12 CST 扩展复核结果

- 上一轮候选/结果摘要：上一轮 HK Path4 已回测，Path5/6/7 留下已注册候选；本轮实际新增回测 HK Path5/6/7，同时 HK Path4 完成巡检、同步和下一轮候选设计。所有 HK 结果均不并入 A股 winner 结论。
- HK Path4 本轮：未新增 `--only-strategy-ids`，原因是本轮 HK 新增预算给 Path2 与 Path5/6/7；最终 focus 为 `ytd_guard`。下一轮第一条命令建议 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v38_ytd_guard`；若未注册，先注册。
- HK Path5 本轮：运行 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`，五窗口 CAGR `6.86% / 6.08% / 6.69% / 16.97% / -12.04%`，最大回撤最差 `-23.16%`，2026 仍为负；不替换 robust/tracked。下一轮 focus `pullback_definition`，第一命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v29_pullback_definition_rewrite`；若未注册，先注册。
- HK Path6 本轮：运行 `hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v30_lowvol_liquid_core`，五窗口 CAGR `7.62% / 6.07% / 9.11% / 15.39% / -23.26%`，最大回撤最差 `-23.35%`，2026 明显为负；不替换 robust/tracked。下一轮 focus `large_liquid_core`，第一命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_ytd_positive_v36_large_liquid_core_repair`；若未注册，先注册。
- HK Path7 本轮：运行 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_biweekly_barbell`，五窗口 CAGR `8.01% / 6.76% / 10.37% / 17.32% / -17.67%`，最大回撤最差 `-21.02%`，2026 为负；不替换 robust/tracked。下一轮 focus `barbell_sleeve_structure`，第一命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v35_barbell_sleeve_structure`；若未注册，先注册。
- 扩展线收尾：已运行 `scripts/update_hkconnect_artifacts.py`、`scripts/export_live_platform_data.py`、`scripts/generate_public_snapshot.py`；最终 guard 为 `pass`，HK Path4-7 无 blocking/warning 缺口。本轮没有 HK Path4-7 evict。

## 2026-06-29 17:30 CST 扩展复核结果

- 上一轮候选/结果摘要：上一轮 HK Path4-7 扩展仍未替换 tracked；本轮预算只回测 HK Path4，Path5/6/7 完成巡检与下一轮候选设计。
- HK Path4 本轮：新增并运行 `hkconnect_path4_quality_momentum_monthly_lowdraw_v37_quality_momentum_ytd_guard`；五窗口 CAGR `13.22% / 13.68% / 14.34% / 27.19% / -4.50%`，最大回撤最差 `-20.74%`。guard 对 HK Path4 显示 `changed=true` 后再次计为 `continue`，但 tracked winner payload 未替换，2026 仍为负。
- HK Path5 本轮：未回测，原因是本轮新增实验预算给 A股 Path2/3/4 与 HK Path1-4；已巡检代码实际候选，下一轮 focus 为 `retest_confirmation`。下一轮第一条命令建议使用已注册 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe` 做 retest 对照：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`。
- HK Path6 本轮：未回测，下一轮 focus 为 `lowvol_liquid_core`；候选使用已注册 `hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v30_lowvol_liquid_core`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v30_lowvol_liquid_core`。
- HK Path7 本轮：未回测，下一轮 focus 为 `biweekly_barbell`；候选使用已注册 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_biweekly_barbell`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_biweekly_barbell`。
- 扩展线收尾：已运行 `scripts/update_hkconnect_artifacts.py`、`scripts/export_live_platform_data.py`、`scripts/generate_public_snapshot.py`；最终 guard 为 pass，HK Path4-7 无 blocking/warning 缺口。本轮没有 HK Path4-7 evict。

## 2026-06-29 05:25 CST 扩展复核结果

本轮 HK Path4-7 扩展线按上一轮 plan 全部执行五窗口确认，命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v34_ytd_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`。执行时使用本地缓存/交易日历回退，退出码为 `0`；随后执行 `scripts/update_hkconnect_artifacts.py`、live/public 同步。没有 HK 主 Path1/2/3 window winner、robust candidate 或 tracked/live/public 主 tracks 切换。

- Path4 多因子质量/流动性动量：新增 `hkconnect_path4_quality_momentum_monthly_ytd_positive_v34_ytd_guard`，五窗口 CAGR `9.86% / 9.91% / 10.98% / 22.87% / -4.67%`，最大回撤 `-20.53% / -14.91% / -9.65% / -9.27% / -8.07%`，换手 `1.75x / 1.64x / 1.90x / 2.41x / 2.63x`。结论：质量月频长窗稳定但 2026 仍负，不替换 robust/tracked。最终 focus `quality_momentum`，下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v35_quality_momentum_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：新增 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`，五窗口 CAGR `6.86% / 6.08% / 6.69% / 16.97% / -12.04%`，最大回撤 `-23.16% / -21.75% / -13.39% / -10.54% / -9.56%`，换手 `1.91x / 1.76x / 2.11x / 2.66x / 2.70x`。结论：redesign probe 仍未修复 2026，且中长窗收益低，不替换 robust/tracked。最终 focus `pullback_definition`，下一轮第一动作继续重写定义：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v29_pullback_definition_rewrite`；若未注册，先注册。
- Path6 大市值高流动核心：新增 `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost`，五窗口 CAGR `7.89% / 8.49% / 12.81% / 25.04% / -0.83%`，最大回撤 `-23.05% / -13.25% / -9.17% / -4.63% / -5.46%`，换手 `1.30x / 1.16x / 1.23x / 1.52x / 2.04x`。结论：2023/2025 风险收益较好但 2026 小幅为负，仍不替换 robust/tracked。最终 focus `large_liquid_core`，下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_ytd_positive_v36_large_liquid_core_repair`；若未注册，先注册。
- Path7 杠铃组合：新增 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`，五窗口 CAGR `7.13% / 6.28% / 8.02% / 12.65% / -10.55%`，最大回撤 `-14.51% / -10.76% / -9.74% / -7.38% / -7.29%`，换手 `2.86x / 2.78x / 3.02x / 4.19x / 3.99x`。结论：换手低于早期高换手杠铃，但收益与 2026 都不足，不替换 robust/tracked。最终 focus `barbell_sleeve_structure`，下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v35_barbell_sleeve_structure`；若未注册，先注册。

最终 guard 为 `pass`，HK 总候选 `452/452 complete`，扩展覆盖为 Path4 `37/37`、Path5 `27/27`、Path6 `34/34`、Path7 `33/33`；本轮无 HK Path4-7 evict，四条扩展 rotation 因新增可比较候选重置为 `continue`。

## 2026-06-28 17:40 CST 扩展复核结果

本轮 HK Path4-7 扩展线完成 guard 巡检、候选设计、`scripts/update_hkconnect_artifacts.py` 与 live/public 同步，没有新增扩展 `--only-strategy-ids` 回测。原因是 A股 `refresh_active` 尝试展开为 99 个 base ids 后占用长时预算并被预算控制中断；本轮优先保证 HK 扩展覆盖、下一轮命令和同步产物完整。最终 guard 为 `pass`，HK 总候选 `448/448 complete`，扩展覆盖为 Path4 `36/36`、Path5 `26/26`、Path6 `33/33`、Path7 `32/32`；本轮无 HK Path4-7 evict，也没有 HK window winner、robust candidate、tracked/live/public 主 tracks 切换。

- Path4 多因子质量/流动性动量：coverage 完整，最终 focus `ytd_guard`。下一轮第一条命令应检查质量动量月频的年内正收益守门，而不是复跑普通流动性动量：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v34_ytd_guard`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：coverage 完整，最终 focus `pause_or_redesign`。下一轮第一动作应先重写候选定义并在 plan 中记录设计差异；若完成注册，再执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v28_redesign_probe`。
- Path6 大市值高流动核心：coverage 完整，最终 focus `capacity_cost`。下一轮第一条命令应给大市值高流动核心加容量/成本约束：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v35_capacity_cost`；若未注册，先注册。
- Path7 杠铃组合：coverage 完整，最终 focus `turnover_control`。下一轮第一条命令应继续修核心袖/成长袖结构并压换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`；若未注册，先注册。

## 2026-06-27 19:24 CST 扩展复核结果

本轮 HK 新增策略预算投给 Path4/5/6 三条五窗口确认；命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v31_quality_momentum_ytd_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v25_pullback_definition_lowturn,hkconnect_path6_large_liquid_core_monthly_ytd_positive_v32_large_liquid_ytd_repair`。随后执行 `tracked_active` 到 `2026-06-26`、`scripts/update_hkconnect_artifacts.py`、live/public 导出；没有 HK 主 window winner、robust candidate 或 live/public 主 tracks 切换。

- Path4 多因子质量/流动性动量：新增 `hkconnect_path4_quality_momentum_monthly_ytd_positive_v31_quality_momentum_ytd_repair`，五窗口 CAGR `10.93% / 10.75% / 11.74% / 23.71% / -5.94%`，最大回撤 `-22.76% / -17.37% / -12.54% / -10.59% / -9.21%`。结论：质量月频较流动性动量更稳，但 2026 更弱为负，不替换 Path4 robust/tracked。下一轮 focus `quality_momentum`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v32_quality_momentum_ytd_guard`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：新增 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v25_pullback_definition_lowturn`，五窗口 CAGR `7.66% / 6.15% / 6.96% / 18.35% / -16.16%`，最大回撤 `-26.16% / -25.59% / -14.99% / -12.15% / -11.88%`。结论：pullback definition 低换手仍未修复 2026，且中长窗收益低，不替换 Path5 robust/tracked。下一轮 focus `pullback_definition`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v26_pullback_definition_ytd_guard`；若未注册，先注册。
- Path6 大市值高流动核心：新增 `hkconnect_path6_large_liquid_core_monthly_ytd_positive_v32_large_liquid_ytd_repair`，五窗口 CAGR `8.68% / 8.99% / 13.47% / 29.04% / -4.47%`，最大回撤 `-24.76% / -14.96% / -10.95% / -5.61% / -6.35%`。结论：2023/2025 风险收益较好，但 2017 回撤加深且 2026 仍为负，不替换 Path6 robust/tracked。下一轮 focus `large_liquid_core`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_ytd_positive_v33_large_liquid_core_risk_guard`；若未注册，先注册。
- Path7 杠铃组合：本轮只做巡检和 tracked/public 同步，未新增 `--only-strategy-ids`；原因是新增确认预算已覆盖 HK Path4/5/6，且 public snapshot 需要优先修复 HK preview freshness。tracked 同步后 Path7 2025 window winner 记录为 `hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`，但 robust 仍异常停在 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v24_structure_repair` 的零交易线，下一轮必须优先修复 sleeve structure。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v34_barbell_sleeve_structure`；若未注册，先注册。

## 2026-06-25 06:56 CST 扩展复核结果

本轮 HK 新增策略预算投给 Path4/5/6 三条五窗口确认；命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v30_quality_momentum_lowdraw,hkconnect_path5_pullback_continuation_monthly_quality_retest_v24_pullback_definition_repair,hkconnect_path6_large_liquid_core_monthly_ytd_positive_v31_large_liquid_core`。执行时有离线缓存/交易日历回退警告但退出码为 `0`。随后执行 HK `tracked_active` 同步与 `scripts/update_hkconnect_artifacts.py`，没有 HK 主 window winner、robust candidate 或 live/public 主 tracks 切换。

- Path4 多因子质量/流动性动量：新增 `hkconnect_path4_quality_momentum_monthly_ytd_positive_v30_quality_momentum_lowdraw`，五窗口 CAGR `9.70% / 9.55% / 10.78% / 24.45% / -3.40%`，最大回撤 `-22.78% / -17.92% / -11.51% / -9.35% / -8.44%`，换手 `1.83x / 1.72x / 1.99x / 2.62x / 3.06x`。结论：比高换手流动性动量更稳，但 2026 仍为负，不替换 Path4 robust/tracked。下一轮 focus `quality_momentum`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v31_quality_momentum_ytd_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：新增 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v24_pullback_definition_repair`，五窗口 CAGR `8.32% / 6.94% / 8.17% / 21.73% / -15.97%`，最大回撤 `-25.48% / -24.67% / -14.59% / -12.13% / -11.90%`，换手 `2.29x / 2.12x / 2.52x / 3.18x / 3.43x`。结论：pullback definition 仍未修复 2026，且中长窗收益低，不替换 Path5 robust/tracked。下一轮 focus `pullback_definition`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v25_pullback_definition_lowturn`；若未注册，先注册。
- Path6 大市值高流动核心：新增 `hkconnect_path6_large_liquid_core_monthly_ytd_positive_v31_large_liquid_core`，五窗口 CAGR `10.03% / 9.74% / 14.89% / 28.74% / -2.90%`，最大回撤 `-21.28% / -13.76% / -9.93% / -5.84% / -6.17%`，换手 `1.24x / 1.16x / 1.21x / 1.65x / 2.35x`。结论：本轮三条中最接近可用，2023/2025 风险收益较好，但 2026 仍为负，不替换 Path6 robust/tracked。下一轮 focus `large_liquid_core`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_ytd_positive_v32_large_liquid_ytd_repair`；若未注册，先注册。
- Path7 杠铃组合：本轮只做巡检和候选设计，未新增回测；原因是本轮总新增确认量已达 9 个 strategy/base ids，且优先覆盖 guard focus 更明确的 HK Path4/5/6。下一轮 focus `turnover_control`，第一条命令优先执行杠铃袖内换手控制候选：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v31_ytd_repair`；若未注册，先注册。

## 2026-06-24 19:22 CST 扩展复核结果

本轮 HK 新增策略预算投给 Path4/6/7 三条五窗口确认；命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v29_liquidity_momentum_cost_guard,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v30_lowvol_liquid_core,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_biweekly_barbell`。执行时有离线缓存/交易日历回退警告但退出码为 `0`。随后已执行 HK `tracked_active` 同步与 `scripts/update_hkconnect_artifacts.py`，本轮没有 HK 主 window winner、robust candidate 或 live/public 主 tracks 切换。

- Path4 多因子质量/流动性动量：新增 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v29_liquidity_momentum_cost_guard`，五窗口 CAGR `11.02% / 9.63% / 10.49% / 44.26% / 4.60%`，最大回撤 `-37.80% / -37.80% / -25.00% / -12.61% / -6.95%`，换手 `4.76x / 4.70x / 5.30x / 6.97x / 6.69x`。结论：2025/2026 保持正收益，但长窗回撤仍过深，不替换 Path4 robust/tracked。下一轮第一条命令应回到质量动量低回撤修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v30_quality_momentum_lowdraw`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：本轮未新增回测，原因是近几轮 retest/pullback 同形均未修复 2026 负收益且换手偏高；coverage 仍由 guard 完成巡检。最终 guard focus 转为 `pullback_definition`，第一动作不是复跑 retest，而是重写 pullback definition：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v24_pullback_definition_repair`；若未注册，先注册。
- Path6 大市值高流动核心：新增 `hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v30_lowvol_liquid_core`，五窗口 CAGR `8.53% / 7.38% / 11.72% / 22.32% / -10.18%`，最大回撤 `-23.35% / -14.41% / -11.75% / -7.28% / -6.83%`，换手 `2.37x / 2.23x / 2.22x / 2.82x / 3.28x`。结论：长窗回撤可控但收益低，2026 仍明显为负，不替换 Path6 robust/tracked。下一轮第一条命令应放松低波防守、回到大市值高流动核心主线：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_ytd_positive_v31_large_liquid_core`；若未注册，先注册。
- Path7 杠铃组合：新增 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_biweekly_barbell`，五窗口 CAGR `8.89% / 8.03% / 12.92% / 24.16% / -4.80%`，最大回撤 `-21.02% / -14.97% / -12.94% / -5.67% / -5.53%`，换手 `4.40x / 4.19x / 4.39x / 5.97x / 5.66x`。结论：2017-2025 可比但 2026 转负且换手仍高，不替换 Path7 robust/tracked。下一轮第一条命令应继续修核心袖/成长袖结构并压 2026 负收益：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v31_ytd_repair`；若未注册，先注册。

## 2026-06-24 06:57 CST 扩展复核结果

本轮 HK 新增策略预算投给 Path1/2/3 三条五窗口确认；HK Path4-7 扩展线完成 guard 巡检、artifact 同步和下一轮候选设计，没有新增扩展 `--only-strategy-ids` 回测。`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；最终 guard 为 `pass`，HK 总候选 `425/425 complete`，扩展覆盖为 Path4 `32/32`、Path5 `24/24`、Path6 `30/30`、Path7 `29/29`。本轮扩展线无 evict，也没有 HK 主 window winner、robust candidate 或 live/public 主 tracks 切换。

- Path4 多因子质量/流动性动量：本轮未新增回测，原因是新增 HK 预算投给 Path1/2/3 主线；coverage 仍 complete，无 evict，不改变 robust/tracked。最终 focus `quality_momentum`，下一轮第一条命令继续沿用质量动量 + ytd 正收益修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v29_quality_momentum_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：本轮未新增回测，coverage 仍 complete；最终 focus `retest_confirmation`，下一轮应只给 retest confirmation 一次低换手复核，不回到普通高换手 breakout：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v24_retest_confirmation_ytd_guard`；若未注册，先注册。
- Path6 大市值高流动核心：本轮未新增回测，coverage 仍 complete；最终 focus 转到 `lowvol_liquid_core`，下一轮第一条命令先修低波高流动核心的 2026 负收益，而不是直接回大市值月频：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v30_lowvol_liquid_core`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测，coverage 仍 complete；最终 focus 转到 `biweekly_barbell`，下一轮第一条命令先做双周杠铃收益修复，再回到 sleeve 结构微调：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_biweekly_barbell`；若未注册，先注册。

## 2026-06-23 17:21 CST 扩展复核结果

本轮 HK 新增策略预算投给 Path6/7 各一条五窗口确认；命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v28_lowvol_liquid_core,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v28_biweekly_barbell`。执行时港股 trade calendar 更新失败并回退本地缓存，退出码为 `0`。最终 guard 为 `pass`，HK 总候选 `422/422 complete`，扩展覆盖为 Path4 `32/32`、Path5 `24/24`、Path6 `30/30`、Path7 `29/29`。`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；本轮扩展线无 evict，也没有 HK 主 window winner、robust candidate 或 live/public 主 tracks 切换。

- Path4 多因子质量/流动性动量：本轮未新增回测，原因是新增 HK 扩展预算投给 Path6/7；coverage 仍 complete，无 evict，不改变 robust/tracked。最终 focus `quality_momentum`，下一轮第一条命令建议回到质量动量并加强正收益守门：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v29_quality_momentum_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：本轮未新增回测，coverage 仍 complete；上一轮 retest 低换手修复仍无法解决 2026 负收益。最终 focus `pullback_definition`，下一轮第一条命令应回到 pullback definition 重写而不是继续 breakout retest 同形：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v24_pullback_definition_repair`；若未注册，先注册。
- Path6 大市值高流动核心：新增 `hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v28_lowvol_liquid_core`，五窗口 CAGR `8.65% / 7.91% / 11.65% / 21.67% / -10.71%`，最大回撤 `-23.47% / -13.93% / -11.14% / -6.62% / -7.12%`，换手 `2.27x / 2.15x / 2.13x / 2.79x / 3.28x`。结论：中长窗与 v22 同形可比但 2026 仍明显为负，不替换 robust/tracked；Path6 rotation 因新增候选重置为 `continue`。下一轮 focus `large_liquid_core`，第一条命令建议放松低波防守、回到大市值高流动核心主线：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_ytd_positive_v30_large_liquid_core`；若未注册，先注册。
- Path7 杠铃组合：新增 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v28_biweekly_barbell`，五窗口 CAGR `9.81% / 9.05% / 13.75% / 25.94% / -1.41%`，最大回撤 `-21.45% / -15.21% / -13.09% / -6.13% / -4.60%`，换手 `4.48x / 4.29x / 4.50x / 6.08x / 5.87x`。结论：2017-2025 收益较 v27 改善，但 2026 转负且换手较高，不替换 robust/tracked；Path7 rotation 因新增候选重置为 `continue`。下一轮 focus `barbell_sleeve_structure`，第一条命令建议继续修核心袖/成长袖结构并压换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_barbell_sleeve_structure`；若未注册，先注册。

## 2026-06-23 05:27 CST 扩展复核结果

本轮 HK 新增策略预算投给 Path4/5 各一条五窗口确认；命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v28_liquidity_momentum_risk_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn`。执行时港股 trade calendar 更新失败并回退本地缓存，退出码为 `0`。最终 guard 为 `pass`，HK 总候选 `420/420 complete`，扩展覆盖为 Path4 `32/32`、Path5 `24/24`、Path6 `29/29`、Path7 `28/28`。`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；本轮扩展线无 evict，也没有 HK 主 window winner、robust candidate 或 live/public 主 tracks 切换。

- Path4 多因子质量/流动性动量：新增 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v28_liquidity_momentum_risk_repair`，五窗口 CAGR `11.73% / 10.55% / 10.87% / 44.12% / 4.32%`，最大回撤 `-35.94% / -35.94% / -24.07% / -12.50% / -7.02%`，换手 `4.88x / 4.80x / 5.32x / 7.00x / 6.55x`。结论：2025 弹性仍强、2026 转正但较弱，长窗回撤过深，不替换 Path4 robust/tracked；Path4 rotation 因新增候选重置为 `continue`。下一轮 focus `quality_momentum`，第一条命令建议回到质量动量并加强正收益守门：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v29_quality_momentum_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：新增 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn`，五窗口 CAGR `8.97% / 6.89% / 9.17% / 30.92% / -11.17%`，最大回撤 `-27.86% / -27.86% / -20.87% / -10.78% / -8.72%`，换手 `8.18x / 7.95x / 9.28x / 13.43x / 11.92x`。结论：retest 低换手修复仍无法解决 2026 负收益，且换手仍高于月频 robust，不替换 Path5 robust/tracked；Path5 rotation 因新增候选重置为 `continue`。下一轮 focus `pullback_definition`，第一条命令应回到 pullback definition 重写而不是继续 breakout retest 同形：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v24_pullback_definition_repair`；若未注册，先注册。
- Path6 大市值高流动核心：本轮未新增回测，原因是 HK 新增预算已投给 Path4/5；coverage 仍 complete，无 evict，不改变 robust/tracked。最终 focus `large_liquid_core`，下一轮第一条命令建议放松低波防守、回到大市值高流动核心主线：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_ytd_positive_v30_large_liquid_core`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测，原因同上；coverage 仍 complete，无 evict，不改变 robust/tracked。最终 focus `barbell_sleeve_structure`，下一轮第一条命令建议继续修核心袖/成长袖结构并压换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v30_barbell_sleeve_structure`；若未注册，先注册。

## 2026-06-22 17:34 CST 扩展复核结果

本轮 HK 新增策略预算投给 Path1/2/3 三条五窗口确认，Path4-7 扩展线完成 guard 巡检、artifact 同步和下一轮候选设计，没有新增 Path4-7 `--only-strategy-ids` 回测。最终 guard 为 `pass`，HK 总候选 `415/415 complete`，扩展覆盖为 Path4 `31/31`、Path5 `23/23`、Path6 `29/29`、Path7 `28/28`。`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；本轮扩展线无 evict，也没有 HK 主 window winner、robust candidate 或 live/public 主 tracks 切换。

- Path4 多因子质量/流动性动量：本轮未新增回测，原因是新增 HK 预算已用于 Path1/2/3；上一轮 v27 quality momentum 2026 仍负，最终 focus 转为 `liquidity_momentum`。下一轮第一条命令建议回到短窗流动性动量但加低回撤风险约束：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v28_liquidity_momentum_risk_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：本轮未新增回测，coverage 仍 complete；上一轮 v22 pullback definition 收益偏弱且 2026 明显转负，最终 focus 转为 `retest_confirmation`。下一轮只允许一次更严格低换手 retest 确认，否则暂停 Path5 同形扩展：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn`；若未注册，先注册。
- Path6 大市值高流动核心：本轮未新增回测，coverage 仍 complete；上一轮 v27 已恢复有效持仓但 2017 回撤深、2026 未转正，最终 focus 转为 `lowvol_liquid_core`。下一轮第一条命令建议回到低波/流动性双周核心，观察能否修复 2026 同时不牺牲 2023/2025：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v29_lowvol_liquid_core`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测，coverage 仍 complete；上一轮 v27 维持 2026 正收益但换手高于 v26，最终 focus 转为 `biweekly_barbell`。下一轮第一条命令建议回到双周杠铃并强化核心袖质量：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v29_biweekly_barbell`；若未注册，先注册。

本轮未跑 Path4-7 的原因是总新增确认量已达到 A股 7 个 base ids、HK 主线 3 个 strategy ids，并额外完成 Path5 事件探针；下一轮若 coverage 仍 pass，应优先执行 Path4 与 Path5 两条，避免扩展线连续只同步不产生新比较信息。

## 2026-06-22 05:23 CST 扩展复核结果

本轮 HK 新增预算投给 Path4-7 各一条五窗口确认；命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v27_quality_momentum_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v22_pullback_definition_repair,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v27_activity_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair`。最终 guard 为 `pass`，HK 总候选 `411/411 complete`，扩展覆盖为 Path4 `30/30`、Path5 `22/22`、Path6 `28/28`、Path7 `27/27`。

- Path4 多因子质量/流动性动量：新增 `hkconnect_path4_quality_momentum_monthly_ytd_positive_v27_quality_momentum_repair`，五窗口 CAGR `11.06% / 10.67% / 11.79% / 24.05% / -4.28%`，最大回撤 `-22.24% / -16.67% / -11.99% / -10.59% / -9.21%`，换手 `1.94x / 1.81x / 2.08x / 2.77x / 3.17x`。结论：长中窗可比但 2026 仍负，不替换 robust/tracked。最终 focus `liquidity_momentum`，下一轮第一条命令建议回到短窗流动性动量但加风险约束：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v28_liquidity_momentum_risk_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：新增 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v22_pullback_definition_repair`，五窗口 CAGR `9.21% / 7.75% / 9.23% / 18.30% / -15.62%`，最大回撤 `-23.16% / -21.83% / -13.21% / -12.16% / -12.02%`，换手 `2.25x / 2.08x / 2.49x / 3.16x / 3.39x`。结论：pullback definition 降低换手但收益偏弱且 2026 明显转负，不替换 robust/tracked。最终 focus `retest_confirmation`；下一轮只允许一次更严格低换手 retest 确认，否则暂停 Path5 同形扩展：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v23_retest_confirmation_lowturn`；若未注册，先注册。
- Path6 大市值高流动核心：新增 `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v27_activity_repair`，五窗口 CAGR `8.31% / 8.75% / 13.29% / 26.90% / -0.92%`，最大回撤 `-25.16% / -15.93% / -10.26% / -5.40% / -6.05%`，换手 `1.43x / 1.28x / 1.34x / 1.65x / 2.26x`。结论：相对 v26 无交易问题已恢复有效持仓，2023/2025 风险收益改善，但 2017 回撤仍深、2026 未转正，不替换 tracked。最终 focus `capacity_cost`，下一轮第一条命令建议继续保持活跃度并加 YTD 正收益修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v28_ytd_positive_repair`；若未注册，先注册。
- Path7 杠铃组合：新增 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair`，五窗口 CAGR `8.93% / 8.14% / 11.80% / 22.44% / 1.65%`，最大回撤 `-20.42% / -14.04% / -12.73% / -5.86% / -4.32%`，换手 `4.03x / 3.86x / 4.11x / 5.61x / 5.38x`。结论：2026 维持正收益，但中长窗仍弱于既有 robust，且换手高于 v26，不替换 tracked。最终 focus `turnover_control`，下一轮第一条命令建议修核心袖换手并保留 2026 正收益：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v28_ytd_guard`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；本轮扩展线没有 evict，也没有 HK 主 window winner、robust candidate 或 live/public 主 tracks 切换。

## 2026-06-21 17:29 CST 扩展复核结果

本轮 HK 新增预算投给 Path4/5 各一条五窗口确认；命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v21_retest_confirmation`。执行时港股 trade calendar 更新失败并回退本地缓存，退出码为 `0`。最终 guard 为 `pass`，HK 总候选 `411/411 complete`，扩展覆盖为 Path4 `30/30`、Path5 `22/22`、Path6 `28/28`、Path7 `27/27`。

- Path4 多因子质量/流动性动量：新增 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair`，五窗口 CAGR `12.53% / 11.58% / 11.77% / 44.70% / 7.71%`，最大回撤 `-34.28% / -34.27% / -24.49% / -12.84% / -6.77%`，换手 `4.95x / 4.90x / 5.39x / 7.12x / 6.70x`。结论：2025 弹性可用，但长窗回撤偏深，不替换 Path4 robust/tracked；Path4 rotation 重置为 `continue`。下一轮 focus `quality_momentum`，第一条命令建议回到质量动量 YTD 修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v27_quality_momentum_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：新增 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v21_retest_confirmation`，五窗口 CAGR `9.17% / 7.39% / 9.54% / 30.88% / -10.44%`，最大回撤 `-27.73% / -27.73% / -21.32% / -11.07% / -8.65%`，换手 `8.43x / 8.21x / 9.53x / 13.76x / 12.46x`。结论：2025 有反弹但 2026 转负且换手过高，不替换 robust/tracked；Path5 rotation 重置为 `continue`。下一轮 focus `pullback_definition`，第一条命令应暂停 breakout retest 同形，回到 pullback definition 重写：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v22_pullback_definition_repair`；若未注册，先注册。
- Path6 大市值高流动核心：本轮未新增回测，原因是新增预算已投给 HK Path4/5；coverage 仍 complete，无 evict，不改变 robust/tracked。最终 focus `large_liquid_core`，下一轮第一条命令仍应放松入场并保留容量成本控制：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v27_activity_repair`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测，原因同上；coverage 仍 complete，无 evict，不改变 robust/tracked。最终 focus `barbell_sleeve_structure`，下一轮第一条命令建议继续修核心袖/成长袖结构并提高中长窗收益：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；本轮扩展线没有 evict，也没有 HK 主 window winner、robust candidate 或 live/public 主 tracks 切换。

## 2026-06-21 05:27 CST 扩展复核结果

本轮 HK 新增预算投给 Path6/7 各一条五窗口确认；命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair`。执行时港股 trade calendar 更新失败并回退本地缓存，退出码为 `0`。最终 guard 为 `pass`，HK 总候选 `409/409 complete`，扩展覆盖为 Path4 `29/29`、Path5 `21/21`、Path6 `28/28`、Path7 `27/27`。

- Path4 多因子质量/流动性动量：本轮未新增回测，原因是新增 HK 扩展预算投给 Path6/7；coverage 仍 complete，无 evict，不改变 robust/tracked。最终 focus `liquidity_momentum`，下一轮第一条命令建议回到短窗流动性动量但加低回撤约束：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：本轮未新增回测，原因同上；coverage 仍 complete，无 evict，不改变 robust/tracked。最终 focus `retest_confirmation`，下一轮只允许一次更严格 retest 复核，若仍不达标应回到 pullback definition 重写：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v21_retest_confirmation`；若未注册，先注册。
- Path6 大市值高流动核心：新增 `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair`，五窗口 CAGR 全为 `0.00%`、最大回撤 `0.00%`、Sharpe 为空、换手 `0.00x`，说明参数过度防守导致无有效持仓/无交易；不替换 Path6 robust/tracked。该候选使 Path6 rotation 重置为 `continue`。下一轮 focus `large_liquid_core`，第一条命令应放松入场并保留容量成本控制：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v27_activity_repair`；若未注册，先注册。
- Path7 杠铃组合：新增 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair`，五窗口 CAGR `8.80% / 7.47% / 11.73% / 21.58% / 2.04%`，最大回撤 `-15.08% / -12.38% / -12.14% / -5.35% / -3.90%`，换手 `3.42x / 3.34x / 3.66x / 5.11x / 4.75x`。结论：保住 2026 正收益且回撤浅，但中长窗仍弱于既有 `core_sleeve_v3` robust，不替换 tracked；Path7 rotation 重置为 `continue`。下一轮 focus `barbell_sleeve_structure`，第一条命令建议继续修核心袖/成长袖结构并提高中长窗收益：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v27_structure_repair`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；本轮扩展线没有 evict，也没有 HK 主 window winner、robust candidate 或 live/public 主 tracks 切换。

## 2026-06-20 17:27 CST 扩展复核结果

本轮 HK 新增预算投给 Path4/5 各一条五窗口确认；命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v26_ytd_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair`。执行时港股 trade calendar 更新失败并回退本地缓存，退出码为 `0`。最终 guard 为 `pass`，HK 总候选 `407/407 complete`，扩展覆盖为 Path4 `29/29`、Path5 `21/21`、Path6 `27/27`、Path7 `26/26`。

- Path4 多因子质量/流动性动量：新增 `hkconnect_path4_quality_momentum_monthly_ytd_positive_v26_ytd_guard`，五窗口 CAGR `12.24% / 12.12% / 13.59% / 27.56% / -5.31%`，最大回撤 `-22.10% / -16.58% / -11.02% / -10.79% / -9.67%`，换手 `2.01x / 1.89x / 2.17x / 2.85x / 3.15x`。结论：长中窗可比但 2026 仍为负，不替换主 tracks winner；已进入 HK `strategies` 明细，Path4 rotation 重置为 `continue`。下一轮 focus `quality_momentum`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v27_quality_momentum_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：新增 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair`，五窗口 CAGR `8.83% / 8.48% / 8.81% / 20.12% / -13.81%`，最大回撤 `-25.24% / -20.22% / -11.62% / -11.59% / -11.64%`，换手 `2.41x / 2.24x / 2.57x / 3.24x / 3.42x`。结论：定义修复降低换手但收益偏弱、2026 更差，不替换 robust/tracked；已进入 HK `strategies` 明细，Path5 rotation 重置为 `continue`。下一轮 focus `pullback_definition`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v21_definition_repair`；若未注册，先注册。
- Path6 大市值高流动核心：本轮未新增回测，原因是新增预算已用于 A股 Path2/3/4 与 HK Path4/5；coverage 仍 complete，无 evict。最终 focus `large_liquid_core`，下一轮第一条命令仍为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测，原因同上；coverage 仍 complete，无 evict。最终 focus `barbell_sleeve_structure`，下一轮第一条命令建议先修核心袖结构，而不是继续只控换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；本轮扩展线没有 evict，也没有 HK 主 window winner、robust candidate 或 live/public 主 tracks 切换。

## 2026-06-20 05:28 CST 扩展复核结果

本轮 HK 新增预算投给 Path1/2/3 三条五窗口确认；HK Path4-7 扩展线完成 guard 巡检、tracked/artifact 同步和下一轮候选设计，但没有新增 Path4-7 `--only-strategy-ids` 回测。最终 guard 为 `pass`，HK 总候选 `405/405 complete`，扩展覆盖为 Path4 `28/28`、Path5 `20/20`、Path6 `27/27`、Path7 `26/26`。`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；扩展线无 evict，也没有 robust/tracked 切换。

- Path4 多因子质量/流动性动量：本轮未新增回测；上一轮 `v25_ytd_guard` 仍未修复 2026。最终 focus 为 `ytd_guard`，下一轮第一条命令建议继续测试质量动量 + YTD 正收益守门：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v26_ytd_guard`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：本轮未新增回测；上一轮 `v19_definition_lowturn` 收益偏弱且 2026 仍负。最终 focus 为 `pause_or_redesign`，下一轮第一动作应暂停 retest 同形，重写回踩定义并压换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair`；若未注册，先注册。
- Path6 大市值高流动核心：本轮未新增回测；上一轮 `v25_ytd_repair` 回撤浅但收益低、2026 仍负。最终 focus 为 `capacity_cost`，下一轮第一条命令建议做月频大市值核心容量成本修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测；上一轮 `v25_ytd_guard` 只让 2026 小幅转正，中长窗仍弱于 robust。最终 focus 为 `turnover_control`，下一轮第一条命令建议降低杠铃袖换手并保留成长袖：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v26_ytd_guard`；若未注册，先注册。

本轮扩展线未跑原因是新增/确认预算已用于 A股 Path1/2/3/4 共 7 个 base ids、HK Path1/2/3 共 3 个 strategy ids，并额外完成 Path5 事件对照。下一轮若 coverage 仍 pass，应优先执行 HK Path4 与 Path5 两条，避免扩展线连续只同步不产出新比较信息。

## 2026-06-19 17:29 CST 扩展复核结果

本轮 HK 新增预算投给 Path4-7 各一条五窗口确认；命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v25_ytd_guard,hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v25_ytd_guard`。港股 trade calendar 更新失败并回退本地缓存，退出码为 `0`。最终 guard 为 `pass`，HK 总候选 `402/402 complete`，扩展覆盖为 Path4 `28/28`、Path5 `20/20`、Path6 `27/27`、Path7 `26/26`。

- Path4 多因子质量/流动性动量：新增 `hkconnect_path4_quality_momentum_monthly_ytd_positive_v25_ytd_guard`，五窗口 CAGR `13.15% / 13.76% / 14.15% / 29.58% / -2.61%`，最大回撤 `-21.70% / -11.27% / -10.70% / -9.83% / -9.13%`。结论：相对 v24 2026 亏损收窄但仍未转正，不替换 robust/tracked。下一轮 focus `quality_momentum`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v26_quality_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：新增 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn`，五窗口 CAGR `9.55% / 9.18% / 9.02% / 19.82% / -14.90%`，最大回撤 `-25.22% / -18.60% / -11.60% / -11.45% / -12.10%`。结论：低换手重定义未修复 2026，且收益继续偏弱，不替换 robust/tracked。下一轮 focus `pullback_definition`，第一条命令应继续重写定义而不是复跑 retest：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_definition_repair`；若未注册，先注册。
- Path6 大市值高流动核心：新增 `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair`，五窗口 CAGR `6.80% / 7.03% / 10.74% / 19.22% / -3.91%`，最大回撤 `-16.29% / -9.09% / -5.87% / -4.43% / -4.66%`。结论：容量成本线回撤浅但收益低，2026 仍负，不替换 robust/tracked。下一轮 focus `large_liquid_core`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_quality_liquidity_v26_large_core_repair`；若未注册，先注册。
- Path7 杠铃组合：新增 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v25_ytd_guard`，五窗口 CAGR `8.55% / 7.99% / 10.36% / 20.05% / 0.86%`，最大回撤 `-14.47% / -10.93% / -10.62% / -4.75% / -3.68%`。结论：恢复有效交易且 2026 小幅转正，但中长窗仍弱于既有 robust，不替换 tracked。下一轮 focus `barbell_sleeve_structure`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v26_structure_repair`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；HK Path4-7 rotation 因新增候选重置为 `continue`，但没有 HK window winner、robust candidate 或 tracked/live/public payload 切换。本轮无 HK evict。

## 2026-06-19 05:26 CST 扩展复核结果

本轮 HK 新增预算投给 Path1/2/3 三条五窗口确认；HK Path4-7 扩展线完成 guard 巡检、tracked/artifact 同步和下一轮候选设计，但没有新增 Path4-7 `--only-strategy-ids` 回测。最终 guard 为 `pass`，HK 总候选 `398/398 complete`，扩展覆盖为 Path4 `27/27`、Path5 `19/19`、Path6 `26/26`、Path7 `25/25`。`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；扩展线无 evict，也没有 robust/tracked 切换。

- Path4 多因子质量/流动性动量：本轮未新增回测；上一轮 `v24_lowdraw_repair` 仍未修复 2026。最终 focus 为 `ytd_guard`，下一轮第一条命令建议先测试质量动量 + YTD 正收益守门：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v25_ytd_guard`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：本轮未新增回测；上一轮 `v18_event_anchored_redefinition` 仍为 2026 负收益。最终 focus 为 `pause_or_redesign`，下一轮第一动作应暂停 retest 同形，重写回踩定义并压换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_definition_lowturn`；若未注册，先注册。
- Path6 大市值高流动核心：本轮未新增回测；上一轮低波质量线控制回撤但收益不够。最终 focus 为 `capacity_cost`，下一轮第一条命令建议做月频大市值核心容量成本修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v25_ytd_repair`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测；上一轮 `v24_structure_repair` 过度防守导致无有效交易。最终 focus 为 `turnover_control`，下一轮第一条命令建议放松入场后控制袖内换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v25_ytd_guard`；若未注册，先注册。

本轮扩展线未跑原因是新增/确认预算已用于 A股 Path1/2/3/4 共 7 个 base ids 与 HK Path1/2/3 共 3 个 strategy ids，并额外完成 Path5 事件对照；下一轮若 coverage 仍 pass，应优先执行上述 Path4 与 Path5 两条，避免扩展线连续只同步不产出新比较信息。

## 2026-06-18 17:16 CST 扩展复核结果

本轮 HK 新增预算投给 Path4-7 各一条五窗口确认；命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v24_lowdraw_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition,hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v24_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v24_structure_repair`。港股 trade calendar 更新失败并回退本地缓存，退出码为 `0`，没有跑 HK 全量。最终 guard 为 `pass`，HK 总候选 `395/395 complete`，扩展覆盖为 Path4 `27/27`、Path5 `19/19`、Path6 `26/26`、Path7 `25/25`。

- Path4 多因子质量/流动性动量：新增 `hkconnect_path4_quality_momentum_monthly_ytd_positive_v24_lowdraw_repair`，五窗口 CAGR `13.24% / 13.71% / 14.34% / 27.19% / -4.50%`，最大回撤 `-20.74% / -11.44% / -10.08% / -10.14% / -9.49%`。结论：质量月频降低长窗回撤但 2026 转负，不替换 robust/tracked。下一轮 focus 为 `quality_momentum`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v25_ytd_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：新增 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition`，五窗口 CAGR `10.77% / 10.99% / 10.75% / 19.63% / -13.19%`，最大回撤 `-25.51% / -18.26% / -11.89% / -11.23% / -12.05%`。结论：事件锚定回踩定义未修复 2026，且 2017 回撤偏深，不替换 robust/tracked。下一轮 focus `pullback_definition`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v19_ytd_repair`；若未注册，先注册。
- Path6 大市值高流动核心：新增 `hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v24_ytd_repair`，五窗口 CAGR `7.57% / 7.35% / 11.16% / 21.65% / -4.17%`，最大回撤 `-15.75% / -11.68% / -7.08% / -4.97% / -4.92%`。结论：低波月频控制回撤但收益和 2026 都不够，不替换 robust/tracked。下一轮 focus `large_liquid_core`，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v25_ytd_repair`；若未注册，先注册。
- Path7 杠铃组合：新增 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v24_structure_repair`，五窗口均为 `0.00%` CAGR、`0.00%` MaxDD，Sharpe 为空，说明参数过度防守导致无有效持仓/无交易，不替换 robust/tracked。下一轮 focus `barbell_sleeve_structure`，第一条命令应放松入场和仓位：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v25_activity_repair`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；本轮扩展线没有 evict，HK Path4-7 rotation 因新增可比候选重置为 `continue`，但没有 HK window winner、robust candidate 或 tracked/live/public payload 切换。

## 2026-06-18 05:21 CST 扩展复核结果

本轮 HK 新增预算投给 Path4-7 扩展线五窗口确认；最终 guard 为 `pass`，HK 总候选 `391/391 complete`，扩展覆盖为 Path4 `26/26`、Path5 `18/18`、Path6 `25/25`、Path7 `24/24`。实际命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v23_liquidity_momentum_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v17_retest_confirmation,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v23,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v23_biweekly_barbell`。执行时港股 trade calendar 更新失败并回退本地缓存，退出码为 `0`，没有跑 HK 全量。

- Path4 多因子质量/流动性动量：`v23_liquidity_momentum_repair` 五窗口 CAGR `12.05% / 10.48% / 9.53% / 42.46% / 6.46%`，最大回撤 `-38.88% / -38.88% / -25.82% / -13.15% / -7.50%`。它把 2026 转正但长窗回撤继续恶化，不替换 Path4 window winner、robust 或 tracked；有效信息是流动性动量修复只适合短窗，下一步应回到 quality momentum 低回撤。下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v24_lowdraw_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：`v17_retest_confirmation` 五窗口 CAGR `11.08% / 8.71% / 9.35% / 31.22% / -6.42%`，最大回撤 `-26.04% / -26.04% / -21.06% / -11.68% / -7.69%`。它仍未修复 2026，也没有改善 2023，retest_confirmation 支线继续失败，不替换 robust/tracked。下一轮 focus 为 `pullback_definition`，第一条命令建议暂停 retest 同形，重写 pullback definition：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v18_event_anchored_redefinition`；若未注册，先注册。
- Path6 大市值高流动核心：`v23` 五窗口 CAGR `7.85% / 6.94% / 10.77% / 21.16% / -10.02%`，最大回撤 `-21.70% / -13.86% / -10.97% / -6.18% / -6.62%`。它维持较浅回撤但 2026 继续为负，收益弱于既有 lowvol/liquid robust，不替换 tracked。下一轮 focus 为 `large_liquid_core`，第一条命令建议转回月频大市值核心 + 低波质量：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v24_ytd_repair`；若未注册，先注册。
- Path7 杠铃组合：`v23_biweekly_barbell` 五窗口 CAGR `8.55% / 7.99% / 10.36% / 20.05% / 0.86%`，最大回撤 `-14.47% / -10.93% / -10.62% / -4.75% / -3.68%`。它保持 2026 小幅正且回撤浅，但中长窗收益弱于 `core_sleeve_v3` robust，不替换 tracked。下一轮 focus 为 `barbell_sleeve_structure`，第一条命令建议继续核心袖/成长袖结构修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-17 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v24_structure_repair`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；本轮扩展线没有 evict，HK Path4-7 rotation 因新增可比候选重置为 `continue`，但没有新的 window winner、robust candidate 或 tracked/live/public payload 切换。

## 2026-06-17 18:02 CST 扩展复核结果

本轮 HK 新增预算投给 Path1/2/3 三个五窗口确认；HK Path4-7 扩展线完成 guard 巡检、tracked/artifact 同步和下一轮候选设计，但没有新增 Path4-7 `--only-strategy-ids` 回测。最终 guard 为 `pass`，HK 总候选 `387/387 complete`，扩展覆盖为 Path4 `25/25`、Path5 `17/17`、Path6 `24/24`、Path7 `23/23`。`scripts/update_hkconnect_artifacts.py` 已刷新 tracked 与 Path1-3 图表；扩展线无 evict，也没有 robust/tracked 切换。

- Path4 多因子质量/流动性动量：本轮未新增回测；上一轮 `v22_liquidity_repair` 把 2026 拉正但长窗回撤仍深。最终 focus 为 `liquidity_momentum`，下一轮第一条命令建议继续流动性动量但强化低回撤：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-16 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v23_liquidity_momentum_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：本轮未新增回测；上一轮 `v16_lowturn_retest` 仍未修复 2026。最终 focus 为 `retest_confirmation`，下一轮第一条命令建议只做一次更严格低换手 retest 确认：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-16 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v17_retest_confirmation`；若未注册，先注册；若仍不达标，转回 pullback definition 重写。
- Path6 大市值高流动核心：本轮未新增回测；上一轮 `v22` 低换手但 2026 更弱。最终 focus 为 `lowvol_liquid_core`，下一轮第一条命令建议回低波流动性双周防守：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-16 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v23`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测；上一轮 `v22_structure_repair` 保住 2026 正收益但长中窗不足。最终 focus 为 `biweekly_barbell`，下一轮第一条命令建议回双周杠铃并强化核心袖质量：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-16 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v23_biweekly_barbell`；若未注册，先注册。

本轮扩展线未跑原因是新增预算已用于 A股 Path2/3/4 共 6 个 base ids 与 HK Path1/2/3 共 3 个 strategy ids；下一轮若 coverage 仍 pass，应优先执行上述 Path4-7 四条命令中的 Path4 与 Path5，避免扩展线只同步不产出新比较信息。

## 2026-06-17 05:20 CST 扩展复核结果

本轮 HK 新增预算投给 Path4-7 扩展线五窗口确认；最终 guard 为 `pass`，HK 总候选 `384/384 complete`，扩展覆盖为 Path4 `25/25`、Path5 `17/17`、Path6 `24/24`、Path7 `23/23`。实际命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-16 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v22_liquidity_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v16_lowturn_retest,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v22,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v22_structure_repair`。执行时港股 trade calendar 更新失败并回退本地缓存，退出码为 `0`，没有跑 HK 全量。

- Path4 多因子质量/流动性动量：`v22_liquidity_repair` 五窗口 CAGR `13.01% / 11.74% / 9.37% / 39.79% / 0.58%`，最大回撤 `-34.39% / -34.39% / -26.18% / -13.20% / -8.44%`，换手 `5.44x / 5.37x / 5.90x / 7.50x / 6.87x`。它把 2026 拉正但长窗回撤仍深、换手偏高，不替换 Path4 window winner 或 robust；最终 focus 为 `quality_momentum`，下一轮第一条命令建议转回月频质量动量低回撤修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-16 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v23_lowdraw_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：`v16_lowturn_retest` 五窗口 CAGR `11.45% / 9.08% / 10.30% / 32.69% / -6.13%`，最大回撤 `-26.44% / -26.44% / -21.05% / -11.30% / -7.87%`，换手 `9.98x / 9.74x / 10.90x / 14.64x / 13.14x`。低换手 retest 仍未修复 2026，也不替换 robust；最终 focus 为 `pullback_definition`，下一轮第一条命令建议重写 pullback definition：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-16 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v17_event_anchored_redefinition`；若未注册，先注册。
- Path6 大市值高流动核心：`v22` 五窗口 CAGR `8.65% / 7.91% / 11.65% / 21.67% / -10.71%`，最大回撤 `-23.47% / -13.93% / -11.14% / -6.62% / -7.12%`，换手 `2.27x / 2.15x / 2.13x / 2.79x / 3.28x`。它维持低换手但 2026 更弱，不替换 robust；最终 focus 为 `large_liquid_core`，下一轮第一条命令建议月频大市值核心 + 低波质量修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-16 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v23_ytd_repair`；若未注册，先注册。
- Path7 杠铃组合：`v22_structure_repair` 五窗口 CAGR `8.80% / 7.47% / 11.73% / 21.58% / 2.04%`，最大回撤 `-15.08% / -12.38% / -12.14% / -5.35% / -3.90%`，换手 `3.42x / 3.34x / 3.66x / 5.11x / 4.75x`。它保住 2026 正收益并改善回撤，但长中窗弱于 `core_sleeve_v3` robust，不替换 tracked；最终 focus 为 `barbell_sleeve_structure`，下一轮第一条命令建议继续核心袖/成长袖结构修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-16 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v23_structure_repair`；若未注册，先注册。

本轮扩展线没有 evict；`scripts/update_hkconnect_artifacts.py` 刷新 tracked 与图表后，HK Path4-7 rotation 因新增候选重置为 `continue`，但 window winner、robust candidate、tracked/live/public payload 均未被 v22 替换。

## 2026-06-16 17:36 CST 扩展复核结果

本轮 HK 新增预算投给 Path1/2/3 五窗口确认；HK Path4-7 扩展线完成 guard 巡检、tracked 同步和下一轮候选设计，但没有新增 Path4-7 `--only-strategy-ids` 回测。最终 guard 为 `pass`，HK 总候选 `380/380 complete`，扩展覆盖为 Path4 `24/24`、Path5 `16/16`、Path6 `23/23`、Path7 `22/22`。`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；扩展线无 evict，也没有 robust/tracked 切换。

- Path4 多因子质量/流动性动量：本轮未新增回测；上一轮 `v21_liquidity_repair` 没有修复长窗回撤和 2026 负收益。最终 focus 为 `liquidity_momentum`，下一轮第一条命令建议继续流动性动量但加低回撤约束：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-15 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v22_liquidity_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：本轮未新增回测；上一轮 `v15_retest_confirmation` 仍未修复 2023 与 2026。最终 focus 为 `retest_confirmation`，下一轮第一条命令建议只做一次低换手 retest 确认：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-15 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v16_lowturn_retest`；若未注册，先注册；若仍不达标，暂停 retest 同形。
- Path6 大市值高流动核心：本轮未新增回测；上一轮 `v21` 保持低换手但 2026 更弱。最终 focus 为 `lowvol_liquid_core`，下一轮第一条命令建议回低波流动性双周防守：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-15 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v22`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测；上一轮 `v21_ytd_guard` 证明 2026 可正收益但长中窗不足。最终 focus 为 `biweekly_barbell`，下一轮第一条命令建议继续双周杠铃但强化核心袖结构：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-15 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v22_structure_repair`；若未注册，先注册。

本轮扩展线未跑原因是 10 个新增/确认预算已用于 A股 7 个 base ids 与 HK Path1/2/3 3 个 strategy ids；下一轮若 coverage 仍 pass，应优先执行上述 Path4-7 四条命令中的前两条，至少覆盖 Path4 与 Path5。

## 2026-06-16 05:21 CST 扩展复核结果

本轮 HK 新增预算用于 Path4-7 扩展线五窗口确认；最终 guard 为 `pass`，HK 总候选 `377/377 complete`，扩展覆盖为 Path4 `24/24`、Path5 `16/16`、Path6 `23/23`、Path7 `22/22`。实际命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v21_liquidity_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v15_retest_confirmation,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v21,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard`。执行时港股 trade calendar 更新失败并回退本地缓存，但退出码为 `0`，没有跑 HK 全量。

- Path4 多因子质量/流动性动量：`v21_liquidity_repair` 五窗口 CAGR `12.64% / 10.94% / 7.35% / 36.63% / -2.99%`，最大回撤 `-36.44% / -36.44% / -27.53% / -13.65% / -9.56%`，换手 `5.63x / 5.56x / 6.08x / 7.52x / 6.72x`。它没有修复长窗回撤和 2026 负收益，不替换 robust/tracked。最终 focus 为 `quality_momentum`，下一轮第一条命令建议回到质量动量月频低回撤修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v22_lowdraw_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：`v15_retest_confirmation` 五窗口 CAGR `11.30% / 8.86% / 9.11% / 31.08% / -7.02%`，最大回撤 `-26.01% / -26.01% / -21.44% / -11.48% / -8.36%`，换手 `10.46x / 10.17x / 11.32x / 14.99x / 13.48x`。突破回踩质量确认仍无法修复 2023 和 2026，不替换 robust/tracked。最终 focus 为 `pullback_definition`，下一轮第一条命令建议重写回踩定义而不是继续 retest 同形：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v16_event_anchored_redefinition`；若未注册，先注册。
- Path6 大市值高流动核心：`v21` 五窗口 CAGR `10.34% / 9.25% / 14.18% / 24.68% / -10.22%`，最大回撤 `-20.91% / -14.80% / -11.69% / -6.63% / -7.25%`，换手 `2.28x / 2.15x / 2.19x / 2.84x / 3.64x`。它保持低换手但 2026 更弱，中长窗收益不足，不替换 robust/tracked。最终 focus 为 `large_liquid_core`，下一轮第一条命令建议月频大市值核心 + 低波质量修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v22_ytd_repair`；若未注册，先注册。
- Path7 杠铃组合：`v21_ytd_guard` 五窗口 CAGR `8.83% / 7.49% / 11.43% / 22.44% / 1.65%`，最大回撤 `-17.37% / -13.39% / -11.84% / -5.86% / -4.32%`，换手 `3.89x / 3.73x / 4.03x / 5.61x / 5.38x`。它保持 2026 正收益和浅回撤，但长中窗弱于 `core_sleeve_v3` robust，不替换 tracked；有效增量是 Path7 结构可作为下一轮防守袖对照。最终 focus 为 `barbell_sleeve_structure`，下一轮第一条命令建议继续修正核心袖/成长袖结构：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v22_structure_repair`；若未注册，先注册。

本轮扩展线没有 evict；有效增量是 HK Path4-7 rotation 全部因新增可比候选重置为 `continue`，但没有新的 window winner、robust candidate 或 tracked payload 切换。

## 2026-06-15 17:18 CST 扩展复核结果

本轮 HK 新增预算投给 Path1/2/3 五窗口确认；HK Path4-7 扩展线完成 guard 巡检、tracked 同步和下一轮候选设计，但没有新增 Path4-7 `--only-strategy-ids` 回测。最终 guard 为 `pass`，HK 总候选 `373/373 complete`，扩展覆盖为 Path4 `23/23`、Path5 `15/15`、Path6 `22/22`、Path7 `21/21`。`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；扩展线无 evict，也没有 robust/tracked 切换。

- Path4 多因子质量/流动性动量：本轮未新增回测，coverage 仍 complete，tracked robust 未切换。最终 focus 为 `liquidity_momentum`，下一轮第一条命令建议回到流动性动量双周质量修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v21_liquidity_repair`；若未注册，先注册。
- Path5 回踩续涨/突破回踩：本轮未新增回测，`v14_definition_lowturn` 仍没有修复 2026。最终 focus 为 `retest_confirmation`，下一轮第一条命令建议测试 breakout retest 的质量确认，而不是复跑 pullback 同形：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v15_retest_confirmation`；若未注册，先注册。
- Path6 大市值高流动核心：本轮未新增回测，低换手核心线仍弱于 robust。最终 focus 为 `lowvol_liquid_core`，下一轮第一条命令建议低波流动性核心的 2026 修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v21`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测，`core_sleeve_v3` robust 未被替换。最终 focus 为 `biweekly_barbell`，下一轮第一条命令建议强化双周杠铃核心袖防守并保留成长袖：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard`；若未注册，先注册。

## 2026-06-15 05:39 CST 扩展复核结果

本轮 HK 新增预算用于 Path4-7 扩展线五窗口确认；最终 guard 为 `pass`，HK 总候选 `370/370 complete`，扩展覆盖为 Path4 `23/23`、Path5 `15/15`、Path6 `22/22`、Path7 `21/21`。实际命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v20_signal_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v14_definition_lowturn,hkconnect_path6_large_liquid_core_monthly_capacity_cost_v20_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v20_ytd_guard`。执行时港股 trade calendar 更新失败并回退本地缓存，但退出码为 `0`，没有跑 HK 全量。

- Path4 多因子质量/流动性动量：`v20_signal_repair` 五窗口 CAGR `13.88% / 14.90% / 15.80% / 27.11% / -6.09%`，最大回撤 `-19.77% / -9.92% / -9.61% / -10.07% / -9.27%`。它降低回撤但 2026 仍为负，长中窗弱于现有 robust；tracked payload 刷新但未替换。下一轮 focus 为 `quality_momentum`，第一条命令建议不要继续单纯 ytd positive，改测质量动量叠加更强 2026 修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v21_lowvol_repair`；若未注册，先注册。
- Path5 回踩续涨：`v14_definition_lowturn` 五窗口 CAGR `11.54% / 11.88% / 11.61% / 21.64% / -10.41%`，最大回撤 `-24.30% / -17.27% / -11.91% / -11.30% / -11.89%`。定义重写和低换手没有修复 2026，也未超过 Path5 robust；tracked payload 未替换。下一轮 focus 为 `pullback_definition`，第一条动作应继续重写定义而不是复跑 retest 同形：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v15_event_anchored_redefinition`；若未注册，先注册。
- Path6 大市值高流动核心：`v20_ytd_repair` 五窗口 CAGR `9.28% / 9.44% / 15.05% / 29.60% / -0.11%`，最大回撤 `-23.30% / -15.57% / -10.24% / -5.07% / -5.96%`。它把 2026 拉到接近持平且回撤较浅，但长中窗收益不足，不替换 robust/tracked。下一轮 focus 为 `large_liquid_core`，第一条命令建议测试大市值核心 + 低波质量修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v21_ytd_repair`；若未注册，先注册。
- Path7 杠铃组合：`v20_ytd_guard` 五窗口 CAGR `10.26% / 9.33% / 14.35% / 25.94% / -1.41%`，最大回撤 `-19.38% / -14.76% / -12.82% / -6.14% / -4.60%`。它改善 2026 回撤但收益仍为负，中长窗低于 `core_sleeve_v3` robust；tracked payload 未替换。下一轮 focus 为 `barbell_sleeve_structure`，第一条命令建议强化核心袖防守并保留成长袖：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v21_ytd_guard`；若未注册，先注册。

本轮扩展线没有 evict；有效增量是 HK Path4-7 rotation 全部因新增可比候选重置到 `continue`，但没有新的 window winner、robust candidate 或 tracked payload 切换。

## 2026-06-14 17:25 CST 扩展复核结果

本轮 HK 新增预算用于 Path1/2/3 的五窗口确认；HK Path4-7 扩展线完成 guard 巡检、tracked 同步和下一轮候选设计，但没有新增 Path4-7 `--only-strategy-ids` 回测。`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；扩展线无 evict，也没有 robust/tracked 切换。

- Path4 多因子质量/流动性动量：本轮未新增回测，coverage 仍 complete，tracked robust 未切换。最终 guard focus 为 `ytd_guard`，下一轮第一条命令建议先跑质量动量 + 2026 ytd 正收益修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v20_signal_repair`；若未注册，先注册。
- Path5 回踩续涨：本轮未新增回测，上一轮 `v13_ytd_guard` 仍未修复 2023/2026。最终 guard focus 为 `pause_or_redesign`，下一轮第一条动作应暂停同形 retest 复跑，先重写回踩定义并压换手：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v14_definition_lowturn`；若未注册，先注册。
- Path6 大市值高流动核心：本轮未新增回测，低换手核心线仍弱于 robust。最终 guard focus 为 `capacity_cost`，下一轮第一条命令建议转向月频大市值核心容量成本修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v20_ytd_repair`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测，`core_sleeve_v3` robust 未被替换。最终 guard focus 为 `turnover_control`，下一轮第一条命令建议降低杠铃袖换手并保留成长袖：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v20_ytd_guard`；若未注册，先注册。

## 2026-06-14 05:29 CST 扩展复核结果

本轮扩展线执行 HK Path5 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v13_ytd_guard`、HK Path6 `hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v19`、HK Path7 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_ytd_guard_v19` 的五窗口确认；HK Path4 只做巡检和下一轮第一条命令记录。实际 HK 命令与 Path1 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_lowvol_risk_overlay_cost_v37_2026_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v13_ytd_guard,hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v19,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_ytd_guard_v19`。命令执行时港股 trade calendar 更新失败并回退本地缓存，但退出码为 0，结果已写入 comparison。

- Path4 多因子质量/流动性动量：本轮未新增回测；最终 guard 显示 `hkconnect_path4_expansion 22/22 complete`，focus 为 `quality_momentum`，tracked robust 未切换。下一轮第一条命令建议先跑质量动量 + 2026 ytd 正收益修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v20_signal_repair`；若未注册，先注册。
- Path5 回踩续涨：`v13_ytd_guard` 五窗口 CAGR `11.35% / 8.75% / 8.68% / 31.48% / -5.07%`，最大回撤仍约 `-25%` 级别，换手 `10.87x-15.46x`。它没有修复 2023 与 2026，也未超过 Path5 robust；最终 focus 为 `pullback_definition`，下一轮应重写回踩定义并压换手，而不是继续 v13 同形：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v14_definition_lowturn`；若未注册，先注册。
- Path6 大市值高流动核心：`v19` 五窗口 CAGR `10.51% / 9.51% / 12.29% / 25.70% / -9.85%`，最大回撤约 `-23% / -16% / -12% / -7% / -6%`，换手 `2.19x-3.69x`。它保持低换手但 2026 更弱、长中窗弱于 robust，不替换 tracked。下一轮 focus 为 `large_liquid_core`，命令建议转回月频大市值核心 + 低波质量修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_lowvol_quality_v20_ytd_repair`；若未注册，先注册。
- Path7 杠铃组合：`v19` 五窗口 CAGR `10.69% / 9.67% / 15.43% / 26.92% / -5.09%`，最大回撤约 `-20% / -15% / -13% / -7% / -6%`，换手 `4.50x-6.63x`。它是本轮扩展组均衡性相对最好的一条，但 2026 仍为负且中长窗低于 `core_sleeve_v3` robust，不替换 tracked。下一轮 focus 为 `barbell_sleeve_structure`，第一条命令建议强化核心袖防守并保留成长袖：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_defensive_v20_ytd_guard`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；本轮扩展线没有 evict，也没有 Path4-7 robust/tracked 切换。有效增量是 Path5/6/7 从上一轮预留命令变成五窗口实测，并把 Path5/6/7 的 rotation 从长期停滞推进到 `continue` 状态。

## 2026-06-13 17:30 CST 扩展复核结果

本轮扩展线实际执行 HK Path4 `hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair` 的五窗口确认；Path5/6/7 由于本轮新增预算已投给 A股 Path2/3/4、Path5 事件篮子与 HK Path1-4，只做巡检和下一轮第一条命令记录。实际 HK 命令与 Path1/2/3 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_quality_cost_guard_exit32_v36_2026_repair,hkconnect_path2_equal_elastic_monthly_cost_guard_v33_elasticity_cost_repair,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff34_turnover1_exit44_v11_defensive_repair,hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair`。

- Path4 多因子质量/流动性动量：`v19_signal_quality_repair` 五窗口 CAGR `13.90% / 15.31% / 15.85% / 24.20% / -4.72%`，最大回撤 `-20.64% / -10.52% / -9.49% / -9.74% / -9.09%`，换手 `2.20x / 2.09x / 2.25x / 2.87x / 3.16x`。该候选低换手、回撤浅，但收益明显弱于现有 quality/liquidity momentum robust；`research_iteration_guard.py` 标记 HK Path4 signature changed、rotation reset 为 `continue`，但 tracked robust 未切换。下一轮 focus 继续 `quality_momentum`，第一条命令建议不要继续单纯降换手，改测质量动量 + 2026 ytd 正收益修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v20_signal_repair`；若未注册，先注册。
- Path5 回踩续涨：本轮未新增回测；上一轮 `v12_definition_guard` 降低换手但 2026 更弱。最终 focus 为 `retest_confirmation`，下一轮第一条命令仍是已设计的 breakout retest ytd 守门：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v13_ytd_guard`；若未注册，先注册。
- Path6 大市值高流动核心：本轮未新增回测；最终 focus 为 `lowvol_liquid_core`。下一轮命令建议回到低波流动性双周防守：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v19`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测；最终 focus 为 `biweekly_barbell`。下一轮命令建议在核心袖保留低换手同时加 ytd 守门：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_ytd_guard_v19`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；本轮扩展线没有 evict，也没有 Path5/6/7 新回测。有效增量是确认 Path4 v19 的低换手形态不能替换 robust，并把下一轮扩展预算优先级固定为 Path5 v13、Path6 v19、Path7 v19。

## 2026-06-13 05:09 CST 扩展复核结果

本轮扩展线执行 HK Path5 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v12_definition_guard`、HK Path6 `hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v18_ytd_repair`、HK Path7 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v18_sleeve_balance` 的五窗口确认；HK Path4 下一候选 `hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair` 尚未注册，本轮只做巡检和下一轮首条命令记录。实际 HK 命令与 Path1/2/3 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_quality_momentum_equal_buffered_v35_risk_overlay_cost,hkconnect_path2_theme_biweekly_cost_guard_v32_breakout_repair,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover1_exit42_v10_ytd_repair,hkconnect_path5_pullback_continuation_monthly_quality_retest_v12_definition_guard,hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v18_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v18_sleeve_balance`。

- Path4 多因子质量/流动性动量：本轮未新增回测；tracked 仍由 `quality_momentum_monthly_ytd_guard` 占 2017/2020/2023，`liquidity_momentum_biweekly_smoke` 占 2025/2026，robust 为 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair`。下一轮 focus 为 `quality_momentum`，第一条命令先注册并确认：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair`。
- Path5 回踩续涨：`v12_definition_guard` 五窗口 CAGR `12.77% / 13.51% / 12.85% / 27.38% / -10.26%`，最大回撤 `-23.12% / -16.28% / -13.27% / -11.64% / -12.80%`，换手 `2.93x / 2.80x / 3.01x / 3.80x / 4.00x`。它降低了换手但 2026 更弱，未替换 Path5 robust 或 window winners。下一轮先停止 pullback 同形定义微调，转向 breakout retest 的低换手 ytd 守门：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v13_ytd_guard`；若未注册，先注册。
- Path6 大市值高流动核心：`v18_ytd_repair` 五窗口 CAGR `9.41% / 10.51% / 14.53% / 30.50% / -2.03%`，最大回撤 `-22.74% / -13.84% / -10.76% / -5.39% / -5.90%`，换手 `1.29x / 1.21x / 1.24x / 1.66x / 2.43x`。它保持低换手但 2017/2020/2023 弱于 `large_liquid_core_monthly_smoke`，2026 未修复，不替换 robust。下一轮命令建议回到低波流动性双周防守：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v19`；若未注册，先注册。
- Path7 杠铃组合：`v18_sleeve_balance` 五窗口 CAGR `10.97% / 9.83% / 15.71% / 28.02% / -3.26%`，最大回撤 `-19.85% / -14.99% / -13.48% / -6.19% / -5.64%`，换手 `4.56x / 4.35x / 4.50x / 6.30x / 6.15x`。它换手低但 2026 转负且中长窗弱于 `core_sleeve_v3` robust，不替换 tracked。下一轮 focus 为 `barbell_sleeve_structure`，第一条命令建议在核心袖保留低换手同时加 ytd 守门：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-12 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_ytd_guard_v19`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；本轮扩展线未触发 evict，也没有新的 robust/tracked 切换。有效增量是确认 Path5/6/7 当前 v12/v18/v18 都未修复 2026，下一轮应优先 Path4 v19 注册和 Path5 定义换族。

## 2026-06-12 05:28 CST 扩展复核结果

本轮扩展线五窗口确认 HK Path4 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v18_liquidity_repair`、HK Path5 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation`、HK Path6 `hkconnect_path6_lowvol_liquid_core_biweekly_quality_lowturn_v17_ytd_repair`、HK Path7 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v17_biweekly_balance`。实际 HK 命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_biweekly_quality_momentum_equal_buffered_v34_lowvol_ytd_repair,hkconnect_path2_equal_elastic_monthly_cost_guard_v21_terminal_check,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover2_exit40_v9_cost_stress,hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v18_liquidity_repair,hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation,hkconnect_path6_lowvol_liquid_core_biweekly_quality_lowturn_v17_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v17_biweekly_balance`。最终 guard 为 `pass`，HK Path4/5/6/7 扩展分别为 `21/21`、`12/12`、`19/19`、`18/18` complete。

- Path4 多因子质量/流动性动量：`v18_liquidity_repair` 五窗口 CAGR `11.90% / 11.40% / 8.22% / 40.71% / 5.21%`，最大回撤 `-36.49% / -36.49% / -28.20% / -14.26% / -9.38%`，换手 `5.89x / 5.79x / 6.34x / 7.89x / 7.09x`。它没有修复长中窗回撤，也未超过 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair` robust。下一轮 focus 为 `quality_momentum`，第一条命令建议转回质量动量信号质量修复：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v19_signal_quality_repair`；若未注册，先注册。
- Path5 回踩续涨：`v11_retest_confirmation` 五窗口 CAGR `12.23% / 9.51% / 10.36% / 36.09% / 1.22%`，最大回撤 `-25.53% / -25.53% / -21.61% / -12.19% / -6.36%`，换手 `11.26x / 10.93x / 12.17x / 15.95x / 14.44x`。它仍不是强 robust，但相对弱窗口可比较，已切换为 HK Path5 robust candidate，并成为 `since_2025_01`、`since_2026_01` window winner。下一轮 focus 为 `pullback_definition`，第一条命令建议先改定义再跑：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v12_definition_guard`；若未注册，先注册。
- Path6 大市值高流动核心：`v17_ytd_repair` 五窗口 CAGR `10.92% / 9.81% / 13.05% / 29.34% / -6.82%`，最大回撤 `-23.71% / -15.97% / -12.79% / -6.76% / -5.08%`，换手 `2.28x / 2.18x / 2.16x / 2.65x / 4.02x`。它没有修复 2026，收益低于 `lowvol_liquid_biweekly_smoke`，不替换 robust。下一轮 focus 为 `large_liquid_core`，命令建议：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v18_ytd_repair`；若未注册，先注册。
- Path7 杠铃组合：`v17_biweekly_balance` 五窗口 CAGR `11.26% / 10.43% / 17.55% / 31.52% / 2.00%`，最大回撤 `-21.29% / -14.64% / -12.64% / -6.30% / -4.86%`，换手 `4.59x / 4.37x / 4.45x / 6.17x / 6.25x`。它换手低且 2026 为正，但 2017/2020/2023 弱于 `core_sleeve_v3` robust，不替换 tracked robust。下一轮 focus 为 `barbell_sleeve_structure`，命令建议：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-11 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v18_sleeve_balance`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；本轮扩展线未触发 evict。有效 tracked 变化集中在 HK Path5，Path4/6/7 只新增可比候选和下一轮设计。

## 2026-06-07 16:06 CST 扩展复核结果

本轮扩展线五窗口确认 HK Path4 `hkconnect_path4_quality_liquidity_momentum_monthly_v9`、HK Path6 `hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9`、HK Path7 `hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`，HK Path5 只做定义巡检和下一轮候选设计。实际 HK 命令为：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover4_exit40_v4,hkconnect_path4_quality_liquidity_momentum_monthly_v9,hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9,hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`。最终 guard 为 `pass`，HK 总候选 `278/278 complete`，Path4/5/6/7 扩展分别为 `12/12`、`4/4`、`11/11`、`10/10` complete。

- Path4 多因子质量/流动性动量：`hkconnect_path4_quality_liquidity_momentum_monthly_v9` 五窗口 CAGR `16.68% / 19.78% / 23.58% / 29.24% / -7.71%`，最大回撤 `-23.19% / -10.74% / -10.74% / -11.43% / -10.34%`，Sharpe `1.07 / 1.18 / 1.34 / 1.36 / -0.17`，换手 `2.74x / 2.56x / 2.61x / 3.31x / 4.11x`。它仍未修复 2026，长中窗弱于 `quality_momentum_monthly_ytd_guard`，不替换 Path4 robust；robust 仍为 `hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`。下一轮 focus 为 `quality_momentum`，第一条命令建议转回双周流动性动量的质量过滤/低回撤确认：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10`；若未注册，先注册。
- Path5 回踩续涨：本轮未新增回测；`pullback_continuation` 与 `breakout_retest` 仍存在 2026/2023 或高换手断层。最终 focus 为 `retest_confirmation`，下一轮第一动作仍是重写回踩/突破回踩定义，候选草案保留 `hkconnect_path5_retest_breakout_monthly_trend_reconfirm_v4`，通过定义复核后再跑五窗口。
- Path6 大市值高流动核心：`hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9` 五窗口 CAGR `13.48% / 13.00% / 19.57% / 33.85% / 8.09%`，最大回撤 `-22.68% / -16.06% / -12.06% / -8.22% / -2.53%`，Sharpe `0.89 / 0.84 / 1.13 / 2.06 / 1.01`，换手 `2.14x / 2.08x / 1.88x / 2.09x / 3.80x`。它保留低回撤和正 2026，但长中窗弱于 `large_liquid_core_monthly_smoke`，不替换 robust。下一轮 focus 为 `large_liquid_core`，命令建议：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v10`；若未注册，先注册。
- Path7 杠铃组合：`hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9` 五窗口 CAGR `15.16% / 14.25% / 22.10% / 31.45% / 11.68%`，最大回撤 `-21.35% / -15.41% / -10.85% / -7.15% / -2.39%`，Sharpe `0.95 / 0.89 / 1.23 / 1.88 / 1.37`，换手 `5.18x / 5.01x / 4.86x / 6.08x / 6.77x`。它改善 2026 与低换手，但 2017/2020/2023 仍低于既有 barbell smoke，不替换 robust；tracked robust 仍为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。下一轮 focus 为 `barbell_sleeve_structure`，命令建议：`.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；扩展线未触发 evict。本轮 HK Path4/6/7 rotation 因新增可比候选重置为 `changed/continue`，但 tracked robust 未切换。

## 2026-06-07 04:26 CST 扩展复核结果

本轮扩展线五窗口确认 HK Path4 `hkconnect_path4_quality_momentum_monthly_2026_repair_v8`；HK Path5/6/7 只做定义巡检和下一轮候选设计。实际 HK 命令与 Path1/2 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_cost_guard_exit34_v25_2026_repair,hkconnect_path2_theme_monthly_reconfirm_high_return_cost_control_v23_2023_restore,hkconnect_path4_quality_momentum_monthly_2026_repair_v8`。最终 guard 为 `pass`，HK 总候选 `274/274 complete`，Path4/5/6/7 扩展分别为 `11/11`、`4/4`、`10/10`、`9/9` complete。

- Path4 多因子质量/流动性动量：`hkconnect_path4_quality_momentum_monthly_2026_repair_v8` 五窗口 CAGR `17.65% / 20.29% / 23.54% / 28.54% / -8.96%`，最大回撤 `-21.73% / -10.86% / -10.86% / -11.59% / -10.25%`，Sharpe `1.12 / 1.20 / 1.34 / 1.33 / -0.22`，换手 `2.74x / 2.58x / 2.60x / 3.28x / 3.95x`。它仍未修复 2026，长中窗弱于 `quality_momentum_monthly_ytd_guard`，不替换 Path4 window winner 或 robust；robust 仍为 `hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`。下一轮 focus 为 `quality_momentum`，第一条命令建议不要继续月频 2026 修复同形，转向质量动量 + 流动性确认：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_liquidity_momentum_monthly_v9`；若未注册，先注册。
- Path5 回踩续涨：本轮未新增回测；`pullback_continuation` 与 `breakout_retest` 仍存在 2026/2023 或高换手断层。最终 focus 为 `pullback_definition`，下一轮第一动作仍是重写回踩/突破回踩定义，候选草案保留 `hkconnect_path5_retest_breakout_monthly_trend_reconfirm_v4`，通过定义复核后再跑五窗口。
- Path6 大市值高流动核心：本轮未新增回测，tracked 仍为 2017/2020/2023 `large_liquid_core_monthly_smoke`、短窗和 robust 由低波/流动性双周线支撑。最终 focus 为 `capacity_cost`，下一轮第一条命令建议确认低容量/低成本的大市值流动核心：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测，tracked 仍由 biweekly/monthly smoke 与 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3` 占据。最终 focus 为 `turnover_control`，下一轮第一条命令建议回到低换手双袖结构：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_lowturn_dual_sleeve_v9`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；`scripts/export_live_platform_data.py` 与 `scripts/generate_public_snapshot.py` 已同步 live/public。扩展线未触发 evict；本轮 HK Path4 rotation 因新增可比候选重置为 changed/continue，但 tracked robust 未切换。

## 2026-06-06 16:17 CST 扩展复核结果

本轮扩展线五窗口确认 HK Path4 `hkconnect_path4_quality_momentum_monthly_cashguard_drawdown_v7`、HK Path6 `hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`、HK Path7 `hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v8`，HK Path5 只做定义巡检和下一轮候选设计。实际命令与 HK Path2/3 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_equal_elastic_monthly_cost_guard_v18_terminal,hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff36_turnover4_exit40_v3,hkconnect_path4_quality_momentum_monthly_cashguard_drawdown_v7,hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8,hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v8`。最终 guard 为 `pass`，HK 总候选 `271/271 complete`，Path4/5/6/7 扩展分别为 `10/10`、`4/4`、`10/10`、`9/9` complete。

- Path4 多因子质量/流动性动量：`hkconnect_path4_quality_momentum_monthly_cashguard_drawdown_v7` 五窗口 CAGR `16.47% / 19.26% / 21.70% / 26.84% / -14.35%`，最大回撤 `-22.71% / -11.06% / -11.06% / -10.71% / -10.17%`，Sharpe `1.06 / 1.15 / 1.27 / 1.30 / -0.48`，换手 `2.82x / 2.70x / 2.65x / 3.30x / 3.95x`。它没有修复 2026，且长中窗弱于旧质量动量；最终 guard 标记 Path4 changed/continue，但 tracked robust 仍应保留前序流动性/质量线。下一轮 focus 为 `quality_momentum`，第一条命令建议做月频质量动量的 2026 修复而不是继续现金守门：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_2026_repair_v8`；若未注册，先注册。
- Path5 回踩续涨：本轮未新增回测；`pullback_continuation` 与 `breakout_retest` 仍存在 2026/2023 或高换手断层。最终 focus 为 `retest_confirmation`，下一轮第一动作仍是重写回踩/突破回踩定义；候选草案保留 `hkconnect_path5_retest_breakout_monthly_trend_reconfirm_v4`，通过定义复核后再跑五窗口。
- Path6 大市值高流动核心：`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8` 五窗口 CAGR `12.95% / 12.13% / 19.99% / 31.90% / 11.57%`，最大回撤 `-22.55% / -16.00% / -12.02% / -8.19% / -2.00%`，Sharpe `0.85 / 0.79 / 1.15 / 1.97 / 1.45`，换手 `2.18x / 2.13x / 1.88x / 2.15x / 3.96x`。它保留低回撤和 2026 正收益，但长中窗仍弱于 `large_liquid_core_monthly_smoke`，不替换 robust。下一轮 focus 为 `large_liquid_core`，命令建议：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v9`；若未注册，先注册。
- Path7 杠铃组合：`hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v8` 五窗口 CAGR `16.11% / 15.01% / 20.11% / 26.60% / 0.22%`，最大回撤 `-18.30% / -14.78% / -11.19% / -9.96% / -5.32%`，Sharpe `0.97 / 0.90 / 1.13 / 1.40 / 0.07`，换手 `8.48x / 8.26x / 8.54x / 11.60x / 10.27x`。它没有替换既有 barbell smoke 或 robust，且 2026 仅小幅正；下一轮 focus 为 `barbell_sleeve_structure`，命令建议改成更低换手的防守双袖：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_dual_sleeve_v9`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；扩展线没有 evict。本轮 HK Path4/6/7 因新增比较重置为 `continue`，但未形成需要改写 README/HISTORY 的新 robust 结论。

## 2026-06-06 10:28 CST 扩展复核结果

本轮扩展线五窗口确认 HK Path4 `hkconnect_path4_quality_momentum_monthly_quality_lowturn_v6`、HK Path6 `hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7`、HK Path7 `hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`，Path5 只巡检和定义重写设计。实际命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_quality_lowturn_v6,hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7,hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`。最终 guard 为 `pass`，HK 总候选 `266/266 complete`，Path4/5/6/7 扩展分别为 `9/9`、`4/4`、`9/9`、`8/8` complete。

- Path4 多因子质量/流动性动量：`hkconnect_path4_quality_momentum_monthly_quality_lowturn_v6` 五窗口 CAGR `18.11% / 21.78% / 26.21% / 31.55% / -9.77%`，最大回撤 `-21.16% / -9.28% / -8.97% / -9.66% / -9.25%`，换手 `2.81x / 2.63x / 2.61x / 3.27x / 4.17x`。它没有修复 2026，也未替换 Path4 window winner 或 robust；tracked robust 仍为 `hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`。最终 focus 为 `quality_momentum`，下一轮第一条命令建议做月频质量动量的现金/回撤修复，而不是继续 lowturn：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_cashguard_drawdown_v7`；若未注册，先注册。
- Path5 回踩续涨：本轮未新增回测；`pullback_continuation` 与 `breakout_retest` 仍存在 2026/2023 或高换手断层。最终 focus 为 `pullback_definition`，下一轮第一动作仍是重写回踩/突破回踩定义；候选草案保留 `hkconnect_path5_retest_breakout_monthly_trend_reconfirm_v4`，通过定义复核后再跑五窗口。
- Path6 大市值高流动核心：`hkconnect_path6_large_liquid_core_biweekly_lowvol_liquidity_mix_v7` 五窗口 CAGR `13.82% / 13.26% / 19.99% / 33.48% / 9.80%`，最大回撤 `-22.29% / -16.72% / -12.14% / -8.11% / -2.19%`，换手 `2.07x / 2.03x / 1.83x / 2.06x / 3.80x`。它切换 HK Path6 `since_2025_01` window winner，但长中窗仍弱于 `large_liquid_core_monthly_smoke`，robust 仍为 `hkconnect_path6_lowvol_liquid_biweekly_smoke`。下一轮 focus 为 `large_liquid_core`，命令建议：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_mix_v8`；若未注册，先注册。
- Path7 杠铃组合：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7` 五窗口 CAGR `15.93% / 15.01% / 23.38% / 33.94% / 11.79%`，最大回撤 `-19.65% / -14.95% / -10.76% / -6.69% / -2.49%`，换手 `5.22x / 5.02x / 4.70x / 5.80x / 7.09x`。它保留低换手和 2026 正收益，但 2017/2020/2023 仍低于既有 barbell smoke，不替换 window winner 或 robust；tracked robust 仍为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。下一轮 focus 为 `barbell_sleeve_structure`，命令建议：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v8`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；扩展线未触发 evict。本轮有 tracked payload 变化的是 HK Path6 `since_2025_01` window winner，HK Path4/7 只新增可比候选不替换 robust。

## 2026-06-06 04:23 CST 扩展复核结果

本轮扩展线五窗口确认 HK Path4 `hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5`、HK Path6 `hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6`、HK Path7 `hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6`，Path5 只巡检和暂停/重写设计。实际命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5,hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6,hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6`。最终 guard 为 `pass`，HK 总候选 `263/263 complete`，Path4/5/6/7 扩展分别为 `8/8`、`4/4`、`8/8`、`7/7` complete。

- Path4 多因子质量/流动性动量：`hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v5` 五窗口 CAGR `14.23% / 12.96% / 8.45% / 48.94% / 18.86%`，最大回撤 `-34.86% / -34.86% / -27.19% / -14.35% / -6.46%`，换手 `7.96x / 7.76x / 8.03x / 9.27x / 8.32x`。它修复 2026 为正且以更好的最差 CAGR 切换为 HK Path4 robust candidate；各窗口 winner 仍由 `quality_momentum_monthly_ytd_guard` 与 `liquidity_momentum_biweekly_ytd_guard_v2` 占据。最终 focus 为 `quality_momentum`，下一轮第一条命令建议回到月频质量动量而不是继续流动性双周：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_cashguard_drawdown_v6`；若未注册，先注册。
- Path5 回踩续涨：本轮未新增回测；`pullback_continuation` 与 `breakout_retest` 仍显示 2026/2023 或高换手断层。最终 focus 为 `pause_or_redesign`，下一轮第一动作不是同形 v4，而是重写回踩/突破回踩定义；候选池仅保留设计草案 `hkconnect_path5_retest_breakout_monthly_trend_reconfirm_v4`，通过定义复核后再跑五窗口。
- Path6 大市值高流动核心：`hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6` 五窗口 CAGR `12.46% / 14.18% / 20.36% / 30.03% / 1.70%`，最大回撤 `-18.89% / -15.28% / -6.92% / -3.52% / -4.33%`，换手 `1.20x / 1.25x / 1.12x / 1.63x / 2.61x`。它继续证明低回撤低换手价值，但收益弱于 large-liquid smoke，不替换 winner/robust；下一轮 focus 为 `large_liquid_core`，命令建议：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_quality_liquidity_mix_v7`；若未注册，先注册。
- Path7 杠铃组合：`hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6` 五窗口 CAGR `16.12% / 14.85% / 20.73% / 26.40% / 1.52%`，最大回撤 `-18.42% / -15.11% / -11.13% / -10.25% / -4.85%`，换手 `8.87x / 8.66x / 8.92x / 11.99x / 10.87x`。它让 2026 转正但长中窗仍低于既有 barbell smoke，不替换 robust；下一轮 focus 为 `barbell_sleeve_structure`，命令建议：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v7`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；`scripts/export_live_platform_data.py` 与 `scripts/generate_public_snapshot.py` 已同步 live/public。扩展线未触发 evict；本轮 HK Path4 robust candidate 切到 v5，HK Path6/7 未切换 winner/robust，Path4/6/7 因新增比较重置为 `continue`。

## 2026-06-05 22:21 CST 扩展复核结果

本轮扩展线五窗口确认 HK Path4 `hkconnect_path4_quality_momentum_monthly_lowvol_drawdown_v4`、HK Path5 `hkconnect_path5_breakout_retest_biweekly_volume_confirm_v3`、HK Path6 `hkconnect_path6_lowvol_liquid_monthly_lowturn_v5`，Path7 只巡检和下一轮设计。实际命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowvol_drawdown_v4,hkconnect_path5_breakout_retest_biweekly_volume_confirm_v3,hkconnect_path6_lowvol_liquid_monthly_lowturn_v5`。最终 guard 为 `pass`，HK 总候选 `260/260 complete`，Path4/5/6/7 扩展分别为 `7/7`、`4/4`、`7/7`、`6/6` complete。

- Path4 多因子质量/流动性动量：`hkconnect_path4_quality_momentum_monthly_lowvol_drawdown_v4` 五窗口 CAGR `18.86% / 22.79% / 27.50% / 31.28% / -12.06%`，最大回撤 `-19.46% / -10.66% / -10.66% / -11.40% / -10.95%`，换手 `2.89x / 2.75x / 2.69x / 3.39x / 4.21x`。低波 drawdown 版没有修复 2026，长中窗也低于 `quality_momentum_monthly_ytd_guard`；tracked robust 仍为 `hkconnect_path4_liquidity_momentum_biweekly_ytd_guard_v2`。下一轮 focus 仍是 `quality_momentum`，第一条命令建议转向更直接的 2026 drawdown 修复而不是再降低波：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_cashguard_drawdown_v5`；若未注册，先注册。
- Path5 回踩续涨：`hkconnect_path5_breakout_retest_biweekly_volume_confirm_v3` 五窗口 CAGR `14.27% / 10.44% / 12.66% / 30.25% / -3.36%`，最大回撤 `-25.52% / -25.52% / -18.14% / -14.34% / -6.59%`，换手 `14.64x / 14.30x / 14.94x / 18.19x / 16.42x`。它没有修复 2023 和高换手，但相对旧 retest smoke 把 2026 亏损收窄；`tracked_winners_hkconnect.json` 已把 Path5 `since_2026_01` window winner 与 robust candidate 切到本轮 v3。下一轮 focus 为 `pullback_definition`，第一条动作不是继续同形 v4，而是重写买入定义；若仍要复核，候选应先加入趋势再确认或降低换手。
- Path6 大市值高流动核心：`hkconnect_path6_lowvol_liquid_monthly_lowturn_v5` 五窗口 CAGR `12.10% / 13.89% / 19.48% / 30.60% / 0.02%`，最大回撤 `-20.57% / -14.14% / -7.01% / -3.95% / -4.73%`，换手 `1.20x / 1.26x / 1.13x / 1.65x / 2.54x`。低换手和回撤有效，但收益弱于 `large_liquid_core_monthly_smoke` 与 `lowvol_liquid_biweekly_smoke`，不替换 Path6 winner 或 robust。下一轮 focus 为 `large_liquid_core`，第一条命令建议做大市值核心 + 低波流动性混合权重，而不是继续单纯降换手：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_lowvol_liquidity_mix_v6`；若未注册，先注册。
- Path7 杠铃组合：本轮未新增回测，原因是 10 个 strategy/base id 预算已用于 A股 7 个与 HK Path4/5/6 三个候选。tracked 仍由 biweekly/monthly smoke 与 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3` 占据，最终 rotation focus 为 `turnover_control`。下一轮第一条命令建议先确认低换手双袖结构：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6`；若未注册，先注册。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；`scripts/export_live_platform_data.py` 与 `scripts/generate_public_snapshot.py` 已同步 live/public。扩展线未触发 evict；本轮有 tracked payload 变化的是 HK Path5 v3。

## 2026-06-05 10:22 CST 扩展复核结果

本轮扩展线五窗口确认 HK Path4 `hkconnect_path4_quality_momentum_monthly_ytd_guard_v3` 与 HK Path7 `hkconnect_path7_barbell_quality_growth_biweekly_defensive_sleeve_v5`，Path5/6 只注册/设计下一轮候选。实际命令与 HK Path3 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_theme_fast_weekly_defensive_exit60_turnover2_cost_guard_v2,hkconnect_path4_quality_momentum_monthly_ytd_guard_v3,hkconnect_path7_barbell_quality_growth_biweekly_defensive_sleeve_v5`。

- Path4 多因子质量/流动性动量：`hkconnect_path4_quality_momentum_monthly_ytd_guard_v3` 五窗口 CAGR `20.24% / 24.58% / 29.41% / 33.25% / -6.11%`，最大回撤 `-18.16% / -10.33% / -10.33% / -10.89% / -10.11%`，换手 `2.96x / 2.84x / 2.78x / 3.49x / 3.99x`。它接近旧 `quality_momentum_monthly_ytd_guard` 的长中窗质量，但 2026 仍为负，没有替换 window winner 或 robust；robust 仍为 `hkconnect_path4_liquidity_momentum_biweekly_ytd_guard_v2`。最新 focus 为 `quality_momentum`，下一轮第一条命令建议不要继续同形 ytd guard，改测质量动量 + 轻低波/2026 drawdown repair：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowvol_drawdown_v4`。
- Path5 回踩续涨：本轮未新增回测，只注册/设计 `hkconnect_path5_breakout_retest_biweekly_volume_confirm_v3` 作为下一轮候选。原因是既有 pullback/retest 支线仍存在 2026 或 2023 断层，本轮预算优先给 Path4/7；最终 guard focus 为 `pullback_definition`，下一轮应先确认成交量再确认是否真能修复回踩定义，第一条命令为：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_volume_confirm_v3`。若仍无法修复 2026，应暂停同形回踩线并重写买入定义。
- Path6 大市值高流动核心：本轮未新增回测，只注册/设计 `hkconnect_path6_lowvol_liquid_monthly_lowturn_v5`。当前 tracked 仍由 old smoke 与 `lowvol_liquid_biweekly_smoke` 承担，Path6 下一轮 focus 为 `lowvol_liquid_core`；第一条命令为：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_monthly_lowturn_v5`，验收重点是保留低回撤低换手，同时不能继续牺牲 2017/2020 收益。
- Path7 杠铃组合：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_sleeve_v5` 五窗口 CAGR `15.86% / 14.76% / 20.82% / 25.73% / 3.82%`，最大回撤 `-20.52% / -14.70% / -10.96% / -10.78% / -4.88%`，换手 `9.10x / 8.84x / 9.00x / 12.26x / 11.17x`。它改善防守袖形态但收益低于既有 biweekly smoke 与 `core_sleeve_v3`，不替换 window winner 或 robust。最新 focus 为 `barbell_sleeve_structure`；下一轮第一条命令建议做更明确的核心袖/成长袖动态权重，而不是继续降防守：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_growth_dynamic_v6`。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；本轮 HK Path4/7 rotation 因新增比较重置，但 tracked payload 未切换到新 v3/v5。扩展线未触发 evict。

## 2026-06-05 04:11 CST 扩展复核结果

本轮扩展线新增并五窗口确认 HK Path4 `hkconnect_path4_liquidity_momentum_biweekly_ytd_guard_v2` 与 HK Path6 `hkconnect_path6_large_liquid_core_monthly_lowturn_v4`，Path5/7 仅巡检和下一轮设计。实际命令与 HK Path3 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path3_stable_weekly_equal_buffered_soft_riskoff38_turnover4_exit42_v2,hkconnect_path4_liquidity_momentum_biweekly_ytd_guard_v2,hkconnect_path6_large_liquid_core_monthly_lowturn_v4`。

- Path4 多因子质量/流动性动量：`hkconnect_path4_liquidity_momentum_biweekly_ytd_guard_v2` 五窗口 CAGR `15.26% / 14.07% / 6.76% / 54.89% / 26.77%`，最大回撤 `-34.49% / -34.49% / -32.74% / -15.97% / -6.64%`，换手 `8.75x / 8.62x / 9.10x / 10.68x / 9.98x`。它切换 Path4 `since_2025_01`、`since_2026_01` window winner，并成为 Path4 robust candidate，但 2020/2023 断层和长窗回撤仍深。最新 focus 为 `quality_momentum`；下一轮第一条命令应回到质量动量月频修复：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_guard_v3`。
- Path5 回踩续涨：本轮未新增回测；`pullback_continuation` 与 `breakout_retest` 仍显示 2026/2023 断层。最新 focus 为 `retest_confirmation`，下一轮只能先改回踩/突破回踩定义，候选建议 `hkconnect_path5_breakout_retest_biweekly_volume_confirm_v3`，若未注册先注册后再五窗口确认；若仍无法修复 2026，则暂停同形回踩线。
- Path6 大市值高流动核心：`hkconnect_path6_large_liquid_core_monthly_lowturn_v4` 五窗口 CAGR `12.52% / 14.35% / 20.48% / 30.03% / 1.69%`，最大回撤 `-18.73% / -15.35% / -6.92% / -3.52% / -4.33%`，换手 `1.19x / 1.24x / 1.12x / 1.63x / 2.61x`。它保留低回撤低换手，但收益弱于现有 large-liquid smoke，不替换 winner 或 robust。最新 focus 为 `large_liquid_core`；下一轮第一条命令建议测试低波+流动性权重而不是继续单纯降换手：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_monthly_lowturn_v5`。
- Path7 杠铃组合：本轮未新增回测；tracked 仍由 biweekly/monthly smoke 与 `core_sleeve_v3` 占据。最新 focus 为 `biweekly_barbell`，下一轮第一条命令建议做更清晰的双袖结构：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_sleeve_v5`。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；Path4 因 v2 切换 robust/tracked payload，是本轮 HK 扩展线主要增量。本轮扩展线未触发 evict。

## 2026-06-04 16:16 CST 扩展复核结果

本轮扩展线新增并五窗口确认 HK Path5 `hkconnect_path5_pullback_continuation_monthly_ytd_repair_v2`，Path4/6/7 仅巡检和下一轮设计。实际回测命令与 HK Path1/2/3 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_riskoff26_exit38_v23_cost_repair,hkconnect_path2_equal_elastic_monthly_cost_guard_v17_repair,hkconnect_path3_stable_weekly_equal_buffered_cost_guard_turnover6_exit42_coststress_2026_repair,hkconnect_path5_pullback_continuation_monthly_ytd_repair_v2`。

- Path4 多因子质量动量：本轮未新增回测；`quality_momentum_monthly_ytd_guard` 仍占 2017/2020/2023，`liquidity_momentum_biweekly_smoke` 仍占 2025/2026 与 robust。最终 guard 将下一轮 focus 轮到 `liquidity_momentum`；第一条命令改为确认 `hkconnect_path4_liquidity_momentum_biweekly_ytd_guard_v2`，目标是在保留 2025/2026 的同时提升 2020/2023。
- Path5 回踩续涨：`hkconnect_path5_pullback_continuation_monthly_ytd_repair_v2` 五窗口 CAGR `20.35% / 22.03% / 17.38% / 28.01% / -16.61%`，最大回撤 `-22.57% / -12.38% / -12.38% / -12.32% / -12.46%`，换手 `4.08x / 3.97x / 4.20x / 5.28x / 5.12x`。它切换 HK Path5 的 2017/2020 window winner，但 2026 仍深负，robust 仍为 `hkconnect_path5_breakout_retest_biweekly_smoke`。
- Path6 大市值高流动核心：本轮未新增回测；tracked 仍为 2017/2020/2023 `large_liquid_core_monthly_smoke`、2025 `large_liquid_core_biweekly_liquidity_mix_v3`、2026/robust `lowvol_liquid_biweekly_smoke`。下一轮可做低换手 monthly liquidity mix，而不是继续提高短窗弹性。
- Path7 杠铃组合：本轮未新增回测；tracked 仍由首批 biweekly/monthly smoke 与 v3 2026 sleeve 共同占据。下一轮 focus 为 `barbell_sleeve_structure`，优先做更清晰的防守袖/成长袖权重拆分，而不是继续单一 hybrid 权重。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；Path4-7 仍缺独立图表。本轮扩展线未触发 evict。下一轮扩展第一优先级是 Path4 `liquidity_momentum_biweekly_ytd_guard_v2`，第二优先级是 Path5 回踩定义重写后的成交质量确认；若 Path5 仍无法修复 2026，则暂停同形回踩线。

## 2026-06-04 10:16 CST 扩展复核结果

本轮按 HK 扩展线新增 Path6 与 Path7 各 1 个候选，Path4/Path5 仅做巡检和下一轮设计。实际回测命令与 HK Path1/2 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_riskoff26_exit38_v23_cost_repair,hkconnect_path2_equal_elastic_monthly_cost_guard_v17_repair,hkconnect_path6_large_liquid_core_biweekly_liquidity_mix_v3,hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4`。

- Path4 多因子质量动量：本轮未新增回测；上一轮 v2 仍未修复 2026，下一轮候选设计为 `hkconnect_path4_quality_momentum_monthly_ytd_guard_v3`，目标是保留 `quality_momentum_monthly_ytd_guard` 的 2020/2023 稳定性并降低 2026 负收益。第一条命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_guard_v3`。
- Path5 回踩续涨：本轮仍不跑同形回踩线。原因是 smoke 的 `pullback_continuation` 与 `breakout_retest` 已显示 2026/2023 断层；下一步必须先改 `pullback_definition`，加入成交质量或趋势再确认，不能直接注册第三个同形 id。
- Path6 大市值高流动核心：`hkconnect_path6_large_liquid_core_biweekly_liquidity_mix_v3` 五窗口 CAGR `12.86% / 13.23% / 22.05% / 32.33% / 12.78%`，最大回撤 `-21.65% / -16.03% / -10.96% / -7.77% / -2.55%`。它把 2026 转正并被 `tracked_winners_hkconnect.json` 记录为 HK Path6 的窗口 winner，但长窗收益弱于首批 monthly smoke，robust 未切换。
- Path7 杠铃组合：`hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4` 五窗口 CAGR `16.12% / 14.56% / 22.77% / 28.66% / 8.73%`，最大回撤 `-19.20% / -14.96% / -10.75% / -10.57% / -5.01%`。它比 v3 更接近“双袖”结构且 2026 为正，但 2017/2020/2023 弱于 Path7 既有 biweekly smoke，不替换 robust。

`scripts/update_hkconnect_artifacts.py` 已刷新 HK tracked 与 Path1-3 图表；Path4-7 仍缺独立图表。本轮扩展线未触发 evict。下一轮第一优先级：先跑 Path4 `ytd_guard_v3`，第二优先级继续 Path6 防守核心的低换手版本；Path5 只做定义重写，不回测。

## 2026-06-04 04:18 CST 扩展复核结果

本轮按 HK Path4/6/7 扩展 focus 各新增 1 个候选，Path5 继续暂停同形回踩线。实际回测命令与 HK Path1 合并执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_riskoff28_exit36_v22_drawdown_repair,hkconnect_path4_quality_momentum_monthly_2026_repair_v2,hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。

- Path4 多因子质量动量：`hkconnect_path4_quality_momentum_monthly_2026_repair_v2` 五窗口 CAGR `20.34% / 24.14% / 28.80% / 31.84% / -9.40%`，最大回撤 `-16.05% / -10.79% / -10.79% / -11.64% / -10.59%`，换手 `2.98x / 2.85x / 2.76x / 3.47x / 4.20x`。它弱于现有 `quality_momentum_monthly_ytd_guard`，没有替换 Path4 robust。
- Path5 回踩续涨：本轮未跑新增 id。原因是当前 `pullback_continuation` 和 `breakout_retest` 两个 smoke 已显示 2026/2023 断层，最终 guard focus 为 `pullback_definition`；下一轮必须先重写回踩定义或加入成交/趋势再确认，不能继续注册同形 smoke。
- Path6 大市值高流动核心：`hkconnect_path6_large_liquid_core_monthly_liquidity_mix_v2` 五窗口 CAGR `12.90% / 14.60% / 22.41% / 30.79% / 1.82%`，最大回撤 `-17.85% / -14.82% / -6.18% / -2.73% / -3.83%`，换手 `1.23x / 1.26x / 1.11x / 1.70x / 2.67x`。本轮有效变化是 HK Path6 `since_2025_01` winner 切到该 v2；robust 仍是首批 `large_liquid_core_monthly_smoke`。
- Path7 杠铃组合：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3` 五窗口 CAGR `14.81% / 13.68% / 21.25% / 30.08% / 21.16%`，最大回撤 `-22.53% / -14.44% / -11.03% / -6.69% / -3.00%`，换手 `5.20x / 4.99x / 4.55x / 5.28x / 6.44x`。它显著改善 2026 与换手，但中长窗弱于现有 barbell smoke，未替换 robust；说明“核心袖”需要更明确的双 sleeve，而不是只靠 hybrid 权重。

最终 guard 为 `pass`，HK Path4 `4/4`、Path5 `2/2`、Path6 `4/4`、Path7 `4/4` complete；Path4/6/7 因新增 tracked 信号均为 `changed=true` 后下一次 guard 记录为 `stagnation_runs=1`。下一轮第一条扩展命令建议优先 Path7 真双 sleeve 结构：`.venv/bin/python backtest_hkconnect.py --end-date 2026-06-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_dual_sleeve_v4`；Path4 下一候选为 `quality_momentum_monthly_ytd_guard_v3`，Path6 下一候选为 `large_liquid_core_biweekly_liquidity_mix_v3`，Path5 只做 pullback definition redesign 记录。

## 2026-06-03 22:20 CST 扩展复核结果

本轮在 Path4-7 扩展线只新增/确认 3 个 smoke 后续候选，Path5 暂停同形回踩线，避免继续复跑弱定义：

- Path4 多因子质量动量：`hkconnect_path4_quality_momentum_monthly_ytd_guard` 五窗口 CAGR `20.87% / 25.92% / 30.81% / 33.19% / -6.68%`，最大回撤 `-15.16% / -11.46% / -9.80% / -10.16% / -9.16%`，换手 `3.03x / 2.92x / 2.81x / 3.65x / 4.14x`。相对首批 monthly smoke，长中窗和 2026 均有改善，是本轮扩展线最有增量的候选；但 2026 仍负，不能直接切 robust。
- Path5 回踩续涨：本轮未跑新增 id。原因是首批 pullback/retest 两个 smoke 都显示 2026 或 2023 断层，继续同形只会扩充弱候选池；下一轮必须先修改回踩定义或加入再确认条件，再注册新 id。
- Path6 大市值高流动核心：`hkconnect_path6_large_liquid_core_monthly_ytd_guard` 五窗口 CAGR `14.17% / 16.15% / 25.33% / 29.20% / 9.28%`，最大回撤 `-17.17% / -14.33% / -5.35% / -2.68% / -2.64%`，换手 `1.24x / 1.25x / 1.15x / 1.50x / 2.60x`。它保留低回撤和正 2026，但长窗收益弱于首批 large-liquid smoke，适合作防守基线而不是收益 winner。
- Path7 杠铃组合：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2` 五窗口 CAGR `18.39% / 17.54% / 26.42% / 33.29% / 7.11%`，最大回撤 `-20.17% / -13.70% / -10.81% / -11.15% / -5.66%`，换手 `10.40x / 10.10x / 9.97x / 13.00x / 11.63x`。相对首批 biweekly smoke 收益略弱但 2026 正，说明当前单信号近似还不够，需要真正双 sleeve。

`scripts/update_hkconnect_artifacts.py` 已刷新 Path1-3 tracked 与图表；Path4-7 仍只进入 tracked/public/live payload，尚无独立图表。最终 guard 为 `pass`，HK Path4-7 各 `2/2 complete`。下一轮第一条扩展命令建议优先 Path4 ytd guard 的 2026 转正修复，其次 Path6 市值/流动性混合权重；Path5 必须先重定义，不直接新增同形回踩。

## 2026-06-03 smoke 结果

本轮已把扩展计划中的 Path 4-7 先落成 8 个可跑 smoke 候选，并完成五窗口回测：

- Path 4 多因子质量动量：
  - `hkconnect_path4_quality_momentum_monthly_smoke`：CAGR `19.77% / 23.65% / 29.36% / 30.85% / -7.49%`，最大回撤 `-12.26% / -12.26% / -12.26% / -12.26% / -10.22%`，换手 `3.16x / 3.10x / 3.02x / 3.91x / 4.08x`。结论：长中窗稳、回撤浅，2026 观察窗转负，需要做年内保护。
  - `hkconnect_path4_liquidity_momentum_biweekly_smoke`：CAGR `16.83% / 16.03% / 6.40% / 54.48% / 20.13%`，最大回撤 `-33.29% / -33.29% / -33.07% / -15.47% / -7.09%`，换手约 `10x-12x`。结论：短窗强但 2023 断层和回撤过深，不宜作为下一批主线。
- Path 5 回踩续涨：
  - `hkconnect_path5_pullback_continuation_monthly_smoke`：CAGR `20.01% / 20.14% / 19.15% / 23.80% / -17.27%`，最大回撤 `-21.90% / -14.54% / -14.54% / -14.43% / -14.52%`。
  - `hkconnect_path5_breakout_retest_biweekly_smoke`：CAGR `14.23% / 10.67% / 11.01% / 33.82% / -3.74%`，换手约 `16x-19x`。
  - 结论：回踩线首批没有显示增量优势，下一批不继续简单回踩/突破回踩，除非先改掉买入端必须 `recent_1m > 0` 的约束或增加更明确的再确认条件。
- Path 6 大市值高流动性稳健线：
  - `hkconnect_path6_large_liquid_core_monthly_smoke`：CAGR `15.15% / 17.90% / 25.99% / 30.50% / 8.21%`，最大回撤 `-16.62% / -13.54% / -5.32% / -2.97% / -2.49%`，换手 `1.16x / 1.23x / 1.07x / 1.45x / 2.53x`。
  - `hkconnect_path6_lowvol_liquid_biweekly_smoke`：CAGR `14.58% / 14.99% / 23.53% / 29.77% / 20.89%`，最大回撤 `-19.99% / -15.91% / -10.54% / -8.16% / -2.39%`，换手 `2.09x / 2.03x / 1.78x / 2.06x / 4.07x`。
  - 结论：收益不是最强，但回撤、换手、2026 观察窗都明显有防守价值，是下一批最值得扩的方向。
- Path 7 杠铃组合线：
  - `hkconnect_path7_barbell_quality_growth_monthly_smoke`：CAGR `16.68% / 21.15% / 26.07% / 18.11% / -11.76%`，最大回撤 `-18.55% / -15.34% / -10.37% / -10.36% / -10.41%`。
  - `hkconnect_path7_barbell_quality_growth_biweekly_smoke`：CAGR `19.36% / 18.17% / 28.71% / 34.24% / 8.30%`，最大回撤 `-17.64% / -13.24% / -10.79% / -11.16% / -6.08%`，换手约 `11x-14x`。
  - 结论：双周杠铃比月度更有观察价值，但当前实现只是单组合信号近似，还不是严格核心/卫星双 sleeve。

本轮同步后，HK coverage 从 `229/229` 更新为 `237/237`，最终 guard 为 `pass / blocking_missing=0 / warning_missing=0`。`tracked_winners_hkconnect.json` 已包含 Path 4-7 的 strategies payload；现有 `update_hkconnect_artifacts.py` 图表仍只画 Path 1-3，下一步如果扩展线继续推进，需要补 Path 4-7 的独立图表与 track 摘要。

下一批建议：

1. 优先扩 Path 6：`large_liquid_core` 增加 signal weight、市值/流动性混合权重、月度/双周各 2-3 个。
2. 次优扩 Path 4：保留 `quality_momentum_monthly`，做 2026 guard 和轻微容量约束。
3. Path 7 只扩双周版本，并尽快实现真正的核心/卫星双 sleeve；当前单信号近似只能当 smoke。
4. Path 5 暂停同形回踩线，先调整回踩定义或新增再确认规则。
5. Path 8 仍是第二阶段，等南向/AH/股息/估值数据合同确定后再跑。

## 背景

当前沪港通策略探索明显少于 A 股：

- 沪港通对比表约 226 个 `strategy_id`，A 股对比表约 2563 个基础策略。
- 沪港通现有路径分布相对均衡但偏少：Path 1 约 72 个、Path 2 约 77 个、Path 3 约 77 个。
- 现有沪港通信号家族主要集中在 `path1_moderate`、`path1_lowvol`、`path2_breakout`、`path2_theme`、`path2_elastic`。
- 权重方法高度集中在 `equal_weight`，市值、低波、流动性、信号强度类权重还没有形成足够宽的对照组。

这份计划的目标不是继续微调少数参数，而是先扩大沪港通的正交探索空间，让策略候选数、信号家族和权重结构接近 A 股研究平台的广度。

## 原则

1. 第一阶段只用现有沪港通数据字段，不引入新的外部数据依赖。
2. 新路径先作为 tracked-only 实验，不直接进入正式 winner。
3. 每个候选都在 `since_2017_01`、`since_2020_01`、`since_2023_01`、`since_2025_01`、`since_2026_01` 五个窗口观察。
4. 新路径要和现有 Path 1/2/3 保持职责分离，避免只是换名字的参数组合。
5. 每批新增先做小规模 smoke 组，确认结果分布后再批量扩容。

## 现有可复用因子

第一阶段可以优先复用这些已在沪港通回测中可得的字段和衍生分数：

- 趋势：`momentum_12_1`、`momentum_6_1`、`momentum_3_1`、`recent_1m_return`。
- 放量与突破：`amount_surge_ratio`、`breakout_signal`。
- 质量与交易可行性：`liquidity_quality_scores`、成交额、停牌/缺失过滤。
- 防守：`low_vol_scores`、回撤控制、risk-off overlay。
- 规模：`total_mv`、`small_cap_scores`。

这些字段足够先形成 4 到 5 条新的沪港通研究线，不需要等待新增数据源。

## 新路径候选

### Path 4：多因子质量动量线

目标：把“趋势强”从单一动量扩展为趋势、流动性、低波、规模的组合评分。

候选信号家族：

- `hk_quality_momentum`：中期动量 + 流动性质量 + 低波过滤。
- `hk_liquidity_momentum`：动量强度 + 成交活跃度，偏向可交易的大中盘。
- `hk_defensive_momentum`：动量不弱 + 低波 + 风险控制，服务回撤更小的组合。
- `hk_signal_blend`：对 12-1、6-1、3-1 动量和突破做 rank blend。

第一批规模：40 到 60 个候选。

### Path 5：回踩续涨线

目标：寻找中期趋势仍在、短期回踩后有继续上涨可能的港股标的，补足现有突破策略对“回踩买点”的覆盖。

候选信号家族：

- `hk_pullback_continuation`：6-1 或 12-1 动量较强，但 1 个月收益回落。
- `hk_retest_breakout`：前期突破后短期未破坏趋势。
- `hk_volume_confirmed_pullback`：回踩过程中成交质量不恶化。

第一批规模：30 到 45 个候选。

### Path 6：大市值高流动性稳健线

目标：修正现有沪港通组合中过度依赖等权的结构，专门建立大市值、强流动性、低波动的基线。

候选权重和信号：

- `hk_large_liquid_core`：市值和成交额双过滤。
- `hk_lowvol_liquid_core`：低波 + 流动性。
- `hk_hybrid_mv_signal`：市值权重和信号强度权重混合。
- `hk_liquidity_weight`：按流动性质量分配权重，设置单票上限。

第一批规模：30 到 45 个候选。

### Path 7：杠铃组合线

目标：把防守核心和弹性卫星放在同一个组合结构里评估，而不是只比较单一信号。

组合结构：

- 核心仓：低波、高流动性、大市值标的。
- 卫星仓：突破、主题或高成长动量标的。
- 配比组：`70/30`、`60/40`、`50/50`。
- 再平衡：月度为主，双周作为对照。

第一批规模：20 到 30 个候选。

### Path 8：港股专属数据线（第二阶段）

目标：引入真正能体现港股差异的数据，但放在第二阶段，避免第一轮探索被数据接入拖慢。

潜在数据：

- 南向资金持股或成交变化。
- AH 溢价、A+H 映射关系。
- 股息率、估值、盈利修正。
- 行业龙头与港股稀缺资产标签。

进入条件：先定义稳定的数据合同和缺失处理规则，再纳入回测。

## 第一阶段候选预算

建议先新增 120 到 180 个候选，而不是一次性扩到 500 个以上。

| 新路径 | 初始候选数 | 主要作用 |
| --- | ---: | --- |
| Path 4 多因子质量动量 | 40-60 | 扩展信号组合空间 |
| Path 5 回踩续涨 | 30-45 | 补足非突破买点 |
| Path 6 大市值高流动性 | 30-45 | 建立稳健权重基线 |
| Path 7 杠铃组合 | 20-30 | 评估组合结构 |

第一批可以先注册 20 到 30 个 smoke 候选，跑完五个窗口后再继续扩容。

## 代码接入建议

后续如果开始实现，建议按这个顺序推进：

1. 在 `build_hk_signal_scores` 中增加新信号家族，先复用现有字段。
2. 在 `build_hk_base_weights` 中增加 `liquidity_weight`、`low_vol_inverse`、`signal_score_weight`、`hybrid_mv_signal` 等权重方法。
3. 增加 `HK_PATH4_VARIANTS`、`HK_PATH5_VARIANTS`、`HK_PATH6_VARIANTS`、`HK_PATH7_VARIANTS`，或抽一个简单 helper 生成候选。
4. 新路径稳定后再同步更新 `scripts/update_hkconnect_artifacts.py`、`scripts/export_live_platform_data.py`、`scripts/generate_public_snapshot.py`。
5. 在研究 guard 中增加每条新路径的候选上限，避免单一路径快速膨胀。

## 判断标准

保留一条新路径需要满足至少一个条件：

- 在某个关键窗口明显优于现有沪港通 winner。
- 虽然收益不是最强，但回撤、换手、稳定性明显更好。
- 与现有 Path 1/2/3 的持仓重合度低，提供新的组合角色。

如果连续三批候选都没有改善，也没有独特组合价值，就归档该路径，避免长期占用迭代预算。

## 本轮执行计划（2026-06-08 06:05 CST）

- 上一轮候选/结果摘要：上一轮 HK Path4/6/7 扩展线仍有同步空间，Path5 继续处于暂停/重设计；本轮按配额新增或确认 Path4、Path6、Path7 各 1 个候选，Path5 只巡检不追加参数。
- HK Path4 本轮候选：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10`。命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10`。五窗口 CAGR `12.56% / 11.92% / 8.49% / 51.63% / 12.75%`，最大回撤最差 `-38.05%`；最终 guard 标记 `hkconnect_path4 changed=true`，robust candidate 切到该 v10，但它仍是高回撤/中等收益的 tracked-only 扩展线。
- HK Path5 本轮候选：无新增；`hkconnect_path5_breakout_retest_biweekly_volume_confirm_v3` 仍为 robust 观察，`since_2026_01` 为负。未回测原因：guard focus 为 `pause_or_redesign`，Path5 需要重设回踩/突破确认结构，不继续堆参数。下一轮先设计 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v4`，再决定是否执行。
- HK Path6 本轮候选：`hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v10`。五窗口 CAGR `11.41% / 13.06% / 18.43% / 32.09% / 0.98%`，最大回撤 `-21.65% / -12.60% / -6.43% / -4.18% / -4.75%`，换手 `1.28x-2.52x`；最终 guard 标记 `hkconnect_path6 changed=true`，但 robust candidate 仍由低波/流动性双周 smoke 线占据，v10 作为低换手月频对照保留。
- HK Path7 本轮候选：`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_lowturn_v10`。五窗口 CAGR `14.18% / 13.02% / 19.99% / 30.80% / 9.57%`，最差回撤 `-21.53%`，换手 `4.78x-6.53x`；最终 guard 标记 `hkconnect_path7 changed=true`，但 robust candidate 仍为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`，v10 只作为低换手防守杠铃对照。
- HK 扩展线收尾：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --family-scope tracked_active --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01` 已同步 285 个 HK candidates，最终 guard 为 `pass`，Path4/5/6/7 coverage 分别为 `13/13`、`4/4`、`12/12`、`11/11`。
- 下一轮 focus：Path4 `quality_momentum` 第一命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowvol_drawdown_v11`；Path5 最终 guard 已转为 `pullback_definition`，先重设计 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v4`；Path6 第一命令为 `--only-strategy-ids hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11`；Path7 第一命令为 `--only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_dynamic_v11`。

## 本轮执行计划（2026-06-08 12:13 CST）

- 上一轮候选/结果摘要：上一轮 HK Path4/6/7 留下 v11 首命令，Path5 留下 `pullback_continuation_monthly_quality_retest_v4` 重设计；本轮按扩展线配额确认 Path5/6/7，Path4 只巡检并保留下一轮候选。
- HK Path4 本轮：未新增回测。最终 guard 给出 `hkconnect_path4 -> liquidity_momentum`，当前 robust 仍为 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v10`；未回测原因是本轮 HK 预算优先给 Path1/2/3/5/6/7 六个新增策略。下一轮首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- HK Path5 本轮候选：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v4`，五窗口 CAGR `17.80% / 19.27% / 16.65% / 28.65% / -10.51%`，最大回撤 `-22.80% / -11.80% / -11.80% / -12.08% / -12.10%`，换手 `3.83x / 3.71x / 3.87x / 4.89x / 4.81x`。未改写 robust，下一轮继续重设回踩定义。
- HK Path6 本轮候选：`hkconnect_path6_large_liquid_core_biweekly_quality_liquidity_lowturn_v11`，五窗口 CAGR `13.50% / 12.99% / 19.51% / 32.55% / 8.03%`，最大回撤 `-22.52% / -15.90% / -12.38% / -8.01% / -2.60%`，换手 `2.14x / 2.08x / 1.85x / 2.07x / 3.66x`。它改善短窗和低换手属性，但 robust 仍为旧 lowvol/liquid smoke 线。
- HK Path7 本轮候选：`hkconnect_path7_barbell_quality_growth_biweekly_core_defensive_dynamic_v11`，五窗口 CAGR `13.58% / 12.37% / 18.90% / 29.59% / 6.35%`，最大回撤 `-21.92% / -15.94% / -11.24% / -7.41% / -3.38%`，换手 `4.99x / 4.82x / 4.63x / 6.00x / 6.63x`。未改写 robust，但作为防守杠铃对照保留。
- HK 扩展线收尾：本轮未跑 HK `tracked_active`，因为 A股 `refresh_active` 同步耗时显著超预期；已运行 `scripts/update_hkconnect_artifacts.py` 同步 comparison 和图表。下一轮第一条同步命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --family-scope tracked_active --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`。

## 本轮执行计划（2026-06-08 17:37 CST）

- 上一轮候选/结果摘要：上一轮 HK Path4 留下 `liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`，Path5/6/7 继续要求重设回踩、低波流动核心和双周杠铃结构。
- HK Path4 本轮候选：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。五窗口 CAGR `13.15% / 12.81% / 10.19% / 47.28% / 10.64%`，最差回撤 `-37.63%`，换手 `6.44x-8.28x`；未优于 v10 robust。
- HK Path5 本轮：无新增回测；最终 focus 为 `pause_or_redesign`。下一步先暂停 `pullback_continuation` 小参数堆叠，改设计 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v5`，要求先重定义突破后回踩确认再回测。
- HK Path6 本轮：无新增回测；最终 focus 为 `capacity_cost`。下一候选设计 `hkconnect_path6_lowvol_liquid_core_monthly_quality_lowturn_v12_cost_cap`，用于检查低波流动核心在容量/成本约束下是否仍能改善 2026。
- HK Path7 本轮：无新增回测；最终 focus 为 `turnover_control`。下一候选设计 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v12`，目标是压低 v11 防守杠铃换手。
- HK Path4 下一轮 focus：最终 guard 给出 `quality_momentum` 且状态为 `continue`。下一候选建议 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter`，用于检查 v11 的低回撤修复是否能转为 robust 改善。
- HK 扩展线收尾：已运行 `scripts/update_hkconnect_artifacts.py`；HK `tracked_active` 五窗口同步虽耗时较长但最终完成，覆盖当前活跃 HK 观察集合。下一轮优先按最终 guard focus 推进 Path4/5/6/7 新候选，若 comparison 再漂移再补 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --family-scope tracked_active --end-date 2026-06-04 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`。

## 本轮执行计划（2026-06-08 23:27 CST）

- 上一轮候选/结果摘要：上一轮 Path4 v11 未优于 v10，Path5/6/7 留下重设候选；本轮执行 Path5 v5，Path4/6/7 做巡检和下一轮设计。
- HK Path4 本轮：未新增回测。最终 guard 给出 `hkconnect_path4 -> liquidity_momentum`，当前 robust 仍为旧 liquidity/quality lowdraw 线；下一候选设计 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter`，首条命令为 `.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter`。
- HK Path5 本轮候选：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v5`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v5`。五窗口 CAGR `14.64% / 11.57% / 14.41% / 33.22% / -7.26%`，最差回撤 `-23.30%`，换手 `13.47x-17.88x`；未改写 robust。
- HK Path6 本轮：未新增回测。最终 guard 给出 `hkconnect_path6 -> lowvol_liquid_core`，下一候选设计 `hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v12_cost_cap`，首条命令为 `.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v12_cost_cap`。
- HK Path7 本轮：未新增回测。最终 guard 给出 `hkconnect_path7 -> biweekly_barbell`，下一候选设计 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v12`，首条命令为 `.venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v12`。
- HK 扩展线收尾：已运行 `scripts/update_hkconnect_artifacts.py`，但本轮没有额外跑 HK `tracked_active`，原因是 A股 `refresh_active` 全五窗口同步耗时显著超预期；下一轮若 comparison 漂移，先补 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`。

## 本轮执行计划（2026-06-09 04:20 CST）

- 上一轮候选/结果摘要：上一轮 Path4/6/7 留下 v12 设计，Path5 v5 未改写 robust；本轮执行 Path4、Path6、Path7 各 1 个候选，Path5 做巡检和下一轮设计。HK 新增命令与 Path1/2/3 合并为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids <six_hk_new_ids>`。
- HK Path4 本轮候选：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v12_quality_filter`。五窗口 CAGR `12.95% / 12.80% / 9.35% / 44.84% / 11.65%`，最大回撤最差 `-36.26%`，换手 `6.37x-8.25x`；未优于当前 Path4 robust `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`，最终 guard 状态因 HK 扩展签名同步转为 `changed=true / continue`，下一轮 focus 为 `quality_momentum`。
- HK Path5 本轮：无新增回测；上一轮 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v5` 仍未改写 robust，最终 focus 为 `retest_confirmation`。下一候选设计 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v6_retest_width`，先调整回踩宽度和确认周期，不继续无约束提高突破强度。
- HK Path6 本轮候选：`hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v12_cost_cap`。五窗口 CAGR `11.05% / 12.78% / 17.88% / 31.53% / 0.63%`，最大回撤 `-22.25% / -11.39% / -6.81% / -4.65% / -5.32%`，换手 `1.29x-2.45x`；低换手核心属性成立，但未改写 robust。最终 guard 状态为 `changed=true / continue`，下一轮 focus 为 `large_liquid_core`。
- HK Path7 本轮候选：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v12`。五窗口 CAGR `13.42% / 12.15% / 18.84% / 30.15% / 2.46%`，最大回撤 `-21.07% / -15.99% / -11.26% / -7.61% / -4.30%`，换手 `4.62x-6.59x`；未改写 robust，但继续作为低换手杠铃对照。最终 guard 状态为 `changed=true / continue`，下一轮 focus 为 `barbell_sleeve_structure`。
- HK 扩展线收尾：本轮补跑 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`，随后运行 `scripts/update_hkconnect_artifacts.py`。最终 guard 显示 HK 全候选 `297/297 complete`，Path4/5/6/7 coverage 分别为 `14/14`、`6/6`、`13/13`、`12/12`。
- 下一轮 focus：Path4 `quality_momentum` 第一命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v13_reconfirm`；Path5 `retest_confirmation` 首命令为 `--only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v6_retest_width`；Path6 `large_liquid_core` 首命令为 `--only-strategy-ids hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v13_core_reconfirm`；Path7 `barbell_sleeve_structure` 首命令为 `--only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance`。

## 本轮执行计划（2026-06-09 20:05 CST）

- 上一轮候选/结果摘要：上一轮 Path4/5/6/7 分别留下 v13/v6/v13/v13 首命令。本轮实际新增执行 Path4 与 Path5 各 1 个策略；Path6/7 完成巡检和下一轮设计，未新增回测，原因是本轮新增/确认总量已达到 6 个 A股 base ids + 5 个 HK strategy ids。
- HK Path4 本轮候选：`hkconnect_path4_quality_momentum_monthly_lowdraw_v13_reconfirm`。五窗口 CAGR `15.67% / 18.31% / 18.90% / 26.34% / -11.16%`，最大回撤 `-21.71% / -10.92% / -10.92% / -11.42% / -10.34%`，换手 `2.46x-3.67x`。最终 guard 标记 Path4 `changed=true / continue`，但 robust candidate 仍为 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- HK Path5 本轮候选：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v6_retest_width`。五窗口 CAGR `13.86% / 11.29% / 13.52% / 30.87% / -7.75%`，最大回撤 `-20.16% / -20.16% / -19.04% / -13.59% / -7.85%`，换手 `12.94x-17.42x`。最终 guard 标记 Path5 `changed=true / continue`，但 robust 仍为旧 breakout retest smoke，且 2026 仍为负。
- HK Path6 本轮：未新增回测；巡检后当前 winners/robust 仍由 `large_liquid_core_monthly_smoke`、`large_liquid_core_biweekly_capacity_cost_v9` 与 `lowvol_liquid_biweekly_smoke` 组成。未跑原因：本轮 HK 新增预算优先给 Path1/2/3/4/5；下一轮继续执行 `hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v13_core_reconfirm`。
- HK Path7 本轮：未新增回测；巡检后 robust 仍为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。未跑原因同 Path6；下一轮继续执行 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance`。
- HK 扩展线收尾：已运行 `.venv/bin/python scripts/update_hkconnect_artifacts.py`；最终 guard 为 `pass`，HK coverage 为 `308/308 complete`，Path4/5/6/7 coverage 分别为 `16/16`、`7/7`、`14/14`、`13/13`。
- 下一轮 focus：Path4 `quality_momentum` 继续，第一命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v14_ytd_repair`；Path5 `pullback_definition` 第一命令为 `--only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v7_definition_repair`；Path6 `large_liquid_core` 第一命令为 `--only-strategy-ids hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v13_core_reconfirm`；Path7 `barbell_sleeve_structure` 第一命令为 `--only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance`。

## 本轮执行计划（2026-06-09 22:26 CST）

- 上一轮候选/结果摘要：上一轮 Path4/5 已各跑一个扩展候选，Path6/7 留下 v13 首命令。本轮新增/确认预算优先给 HK Path1/2/3 三条主线；Path4-7 完成巡检和下一轮设计，未新增扩展回测。
- HK Path4 本轮：未新增回测。巡检后 robust 仍为 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`，最终 guard focus 转为 `liquidity_momentum`，coverage `16/16 complete`。未跑原因：本轮 HK 新增策略预算已给 Path1 v30、Path2 v29、Path3 v14。
- HK Path5 本轮：未新增回测。巡检后 robust 仍为 `hkconnect_path5_breakout_retest_biweekly_smoke`，最终 focus 为 `retest_confirmation`，coverage `7/7 complete`。当前回踩/复测定义仍未修复 2026。
- HK Path6 本轮：未新增回测。巡检后 robust 仍为 `hkconnect_path6_lowvol_liquid_biweekly_smoke`，coverage `14/14 complete`；下一轮继续执行低波高流动核心确认。
- HK Path7 本轮：未新增回测。巡检后 robust 仍为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`，coverage `13/13 complete`；下一轮继续执行杠铃 sleeve rebalance。
- HK 扩展线收尾：运行 `.venv/bin/python scripts/update_hkconnect_artifacts.py` 并最终 guard pass，HK 全候选 coverage 为 `311/311 complete`。本轮未触发 HK Path4-7 evict。
- 下一轮 focus：Path4 `liquidity_momentum` 第一命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair`；Path5 `retest_confirmation` 第一命令为 `--only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v7_retest_confirmation`；Path6 `lowvol_liquid_core` 第一命令为 `--only-strategy-ids hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v13_core_reconfirm`；Path7 `biweekly_barbell` 第一命令为 `--only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance`。

## 本轮执行计划（2026-06-10 04:41 CST）

- 上一轮候选/结果摘要：上一轮 HK Path4-7 已留下 v14/v7/v13/v13 首命令；本轮在 7 个 HK strategy 预算内全部执行，补齐扩展线 smoke，而不是只巡检。
- HK Path4 本轮候选：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v14_ytd_repair`。五窗口 CAGR `12.65% / 12.70% / 9.76% / 41.57% / 10.12%`，最大回撤 `-35.02% / -35.02% / -27.55% / -14.89% / -8.06%`，换手 `6.14x / 5.98x / 6.49x / 8.04x / 7.14x`。结论：2026 为正但长窗回撤太深，robust 不变。
- HK Path5 本轮候选：`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v7_retest_confirmation`。五窗口 CAGR `13.71% / 10.96% / 12.40% / 31.26% / -2.89%`，最大回撤 `-20.50% / -20.50% / -20.36% / -13.81% / -7.67%`，换手 `12.77x / 12.39x / 13.40x / 17.05x / 15.46x`。结论：复测确认仍未修复 2026，但在当前 HK Path5 池内切换为 `since_2026_01` window winner 与 robust candidate；这只是弱势窗口下的相对同步，不代表该路径已达正收益。
- HK Path6 本轮候选：`hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v13_core_reconfirm`。五窗口 CAGR `10.78% / 12.65% / 17.94% / 32.35% / -1.81%`，最大回撤 `-22.81% / -11.87% / -7.73% / -5.12% / -5.61%`，换手 `1.32x / 1.30x / 1.24x / 1.60x / 2.42x`。结论：低换手核心容量角色成立，但 2026 负值，robust 不变。
- HK Path7 本轮候选：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v13_sleeve_rebalance`。五窗口 CAGR `12.83% / 11.52% / 17.69% / 30.25% / 1.50%`，最大回撤 `-20.83% / -15.73% / -11.65% / -7.33% / -4.80%`，换手 `5.06x / 4.92x / 4.78x / 6.21x / 6.52x`。结论：防守 sleeve 有效但收益未超过 robust，不改 tracked。
- HK 扩展线收尾：已运行 `.venv/bin/python scripts/update_hkconnect_artifacts.py`；HK comparison 与 tracked artifact 同步。Path4/6/7 window winner、robust candidate 与 tracked payload 未改变；Path5 的 `since_2026_01` window winner 与 robust candidate 切换到 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v7_retest_confirmation`。Path4-7 本轮无 evict。
- 下一轮 focus：最终 guard 给出 Path4 `quality_momentum`、Path5 `pullback_definition`、Path6 `large_liquid_core`、Path7 `barbell_sleeve_structure`。Path4 第一命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-05 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v15_ytd_repair`；Path5 第一命令为 `--only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v8_definition_repair`；Path6 第一命令为 `--only-strategy-ids hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v14_core_reconfirm`；Path7 第一命令为 `--only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v14_sleeve_rebalance`。

## 本轮执行计划（2026-06-10 10:40 CST）

- 上一轮候选/结果摘要：上一轮 Path4/5/6/7 分别留下 v15/v8/v14/v14；本轮在同一 HK 七策略增量命令中全部执行并完成五窗口覆盖，最终 guard 显示 HK 全候选 `325/325 complete`，Path4/5/6/7 coverage 分别为 `18/18`、`9/9`、`16/16`、`15/15`。
- HK Path4 本轮候选：`hkconnect_path4_quality_momentum_monthly_lowdraw_v15_ytd_repair`。五窗口 CAGR `15.08% / 17.43% / 17.55% / 26.24% / -10.84%`，最大回撤 `-21.72% / -10.37% / -10.37% / -11.04% / -10.29%`，换手 `2.40x / 2.29x / 2.43x / 3.18x / 3.46x`。结论：质量月频风险调整稳，但 2026 仍负，Path4 window winner/robust 未改变。
- HK Path5 本轮候选：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v8_definition_repair`。五窗口 CAGR `14.38% / 15.09% / 13.67% / 27.31% / -2.40%`，最大回撤 `-19.38% / -12.12% / -11.28% / -11.14% / -11.32%`，换手 `3.37x / 3.24x / 3.45x / 4.33x / 4.36x`。结论：仍未转正，但在当前 Path5 弱势池内切换为 `since_2026_01` window winner 与 robust candidate；这是相对同步，不代表路径已达正收益。
- HK Path6 本轮候选：`hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v14_core_reconfirm`。五窗口 CAGR `10.70% / 12.58% / 18.26% / 31.25% / -0.72%`，最大回撤 `-22.97% / -12.85% / -8.01% / -5.86% / -5.96%`，换手 `1.34x / 1.32x / 1.28x / 1.64x / 2.48x`。结论：低换手核心容量角色成立，但 2026 未修复，robust 不变。
- HK Path7 本轮候选：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v14_sleeve_rebalance`。五窗口 CAGR `12.12% / 10.95% / 17.30% / 29.82% / 1.35%`，最大回撤 `-21.74% / -15.15% / -12.08% / -7.27% / -5.00%`，换手 `4.80x / 4.63x / 4.56x / 6.09x / 6.57x`。结论：防守 sleeve 保持 2026 正收益，但未超过现有 robust，tracked 不变。
- HK 扩展线收尾：已运行 `.venv/bin/python scripts/update_hkconnect_artifacts.py`；comparison、tracked artifact 和 HK path charts 已同步。Path4/6/7 window winner、robust candidate 与 tracked payload 未改变；Path5 的 `since_2026_01` window winner 与 robust candidate 切到 v8。本轮没有 HK Path4-7 evict。
- 下一轮 focus：最终 guard 给出 Path4 `quality_momentum`、Path5 `pullback_definition`、Path6 `large_liquid_core`、Path7 `barbell_sleeve_structure`。Path4 第一命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v16_ytd_repair`；Path5 第一命令为 `--only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v9_definition_repair`；Path6 第一命令为 `--only-strategy-ids hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v15_core_reconfirm`；Path7 第一命令为 `--only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v15_sleeve_rebalance`。

## 本轮执行计划（2026-06-10 16:31 CST）

- 上一轮候选/结果摘要：上一轮 Path4/5/6/7 留下 v16/v9/v15/v15；本轮在 HK 七策略增量命令中全部执行并完成五窗口覆盖。最终 guard 显示 HK 全候选 complete，Path4/5/6/7 签名均 changed，但 tracked robust 只保持既有路径结构。
- HK Path4 本轮候选：`hkconnect_path4_quality_momentum_monthly_lowdraw_v16_ytd_repair`。五窗口 CAGR `14.80% / 16.73% / 16.83% / 25.07% / -9.32%`，最大回撤最差 `-21.30%`，换手 `2.34x / 2.22x / 2.37x / 3.03x / 3.26x`。结论：质量月频低回撤属性延续，但 2026 仍负，Path4 window winner/robust 未改变。
- HK Path5 本轮候选：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v9_definition_repair`。五窗口 CAGR `13.97% / 14.68% / 13.27% / 25.70% / -5.58%`，最大回撤最差 `-20.53%`，换手 `3.22x / 3.10x / 3.32x / 4.10x / 4.20x`。结论：不如上一轮 v8，Path5 robust 仍为 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v8_definition_repair`。
- HK Path6 本轮候选：`hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v15_core_reconfirm`。五窗口 CAGR `10.13% / 11.89% / 16.75% / 30.86% / -1.54%`，最大回撤 `-23.52% / -12.58% / -8.76% / -5.69% / -5.87%`，换手 `1.31x / 1.28x / 1.28x / 1.69x / 2.30x`。结论：低换手核心容量角色成立，但 2026 未修复，robust 不变。
- HK Path7 本轮候选：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v15_sleeve_rebalance`。五窗口 CAGR `12.31% / 11.05% / 17.51% / 30.43% / 1.96%`，最大回撤最差 `-20.44%`，换手 `4.67x / 4.47x / 4.44x / 6.03x / 6.31x`。结论：防守 sleeve 保持 2026 正收益，但未超过现有 robust，tracked 不变。
- HK 扩展线收尾：已运行 `.venv/bin/python scripts/update_hkconnect_artifacts.py`、`.venv/bin/python scripts/export_live_platform_data.py` 与 `.venv/bin/python scripts/generate_public_snapshot.py`。本轮没有 HK Path4-7 evict。
- 下一轮 focus：最终 guard 给出 Path4 `quality_momentum`、Path5 `pullback_definition`、Path6 `large_liquid_core`、Path7 `barbell_sleeve_structure`。Path4 第一命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v17_ytd_repair`；Path5 第一命令为 `--only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair`；Path6 第一命令为 `--only-strategy-ids hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v16_core_reconfirm`；Path7 第一命令为 `--only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v16_sleeve_rebalance`。

## 本轮执行计划（2026-06-11 05:45 CST）

- 上一轮候选/结果摘要：上一轮 HK Path4/5/6/7 留下 v17/v10/v16/v16；本轮在 HK 七策略增量命令中全部执行并完成五窗口覆盖。最终 guard 显示 HK 全候选 `339/339 complete`，Path4/5/6/7 coverage 分别为 `20/20`、`11/11`、`18/18`、`17/17`。
- HK Path4 本轮候选：`hkconnect_path4_quality_momentum_monthly_lowdraw_v17_ytd_repair`。五窗口 CAGR `14.47% / 16.30% / 17.24% / 25.80% / -3.42%`，最大回撤 `-21.32% / -10.05% / -8.82% / -8.95% / -8.73%`，换手 `2.27x / 2.15x / 2.31x / 2.92x / 3.13x`。结论：2026 仍负，但较 v16 有修复；robust 仍为 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。
- HK Path5 本轮候选：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v10_definition_repair`。五窗口 CAGR `12.93% / 13.52% / 13.05% / 27.36% / -5.85%`，最大回撤 `-21.90% / -16.96% / -12.24% / -11.36% / -12.57%`，换手 `3.10x / 2.98x / 3.21x / 3.99x / 4.31x`。结论：不如当前 Path5 robust `hkconnect_path5_pullback_continuation_monthly_quality_retest_v8_definition_repair`，未改 tracked。
- HK Path6 本轮候选：`hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v16_core_reconfirm`。五窗口 CAGR `9.47% / 10.65% / 15.33% / 32.18% / -1.03%`，最大回撤 `-22.79% / -11.69% / -9.74% / -5.41% / -5.37%`，换手 `1.26x / 1.20x / 1.20x / 1.62x / 2.39x`。结论：低换手核心容量角色成立，但 2026 未转正，robust 仍为 `hkconnect_path6_lowvol_liquid_biweekly_smoke`。
- HK Path7 本轮候选：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v16_sleeve_rebalance`。五窗口 CAGR `11.42% / 10.44% / 17.33% / 30.27% / 2.98%`，最大回撤 `-21.14% / -14.37% / -13.01% / -6.78% / -4.53%`，换手 `4.60x / 4.39x / 4.42x / 6.10x / 6.07x`。结论：防守 sleeve 保持 2026 正收益，但未超过现有 robust `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。
- HK 扩展线收尾：已运行 `.venv/bin/python scripts/update_hkconnect_artifacts.py`、`.venv/bin/python scripts/export_live_platform_data.py` 与 `.venv/bin/python scripts/generate_public_snapshot.py`。本轮 HK Path4-7 没有 evict；signature 在同步后进入 `stagnation_runs=1`，不是 robust/tracked 新晋级。
- 下一轮 focus：最终 guard 给出 Path4 `quality_momentum`、Path5 `pullback_definition`、Path6 `large_liquid_core`、Path7 `barbell_sleeve_structure`。Path4 第一命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v18_signal_quality_repair`；Path5 第一命令为 `--only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v11_definition_guard`；Path6 第一命令为 `--only-strategy-ids hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v17_ytd_repair`；Path7 第一命令为 `--only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v17_sleeve_balance`。

## 本轮执行计划（2026-06-11 16:10 CST）

- 上一轮候选/结果摘要：上一轮 HK Path4/5/6/7 留下 v18/v11/v17/v17 设计；本轮新增 HK 预算只执行 Path1/2/3 三条主线，Path4-7 完成巡检、候选设计和下一轮命令记录。未回测原因：本轮 10 个新增/确认 ID 预算优先投给 A股 Path1/2/3/4 与 HK Path1/2/3，HK 扩展线 coverage 已完整。
- HK Path4 本轮：未新增回测。最终 guard 给出 `hkconnect_path4 -> liquidity_momentum / rotate`，coverage `20/20 complete`，当前 robust 仍为 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v11_turnover_repair`。下一候选设计 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v18_liquidity_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v18_liquidity_repair`。
- HK Path5 本轮：未新增回测。最终 guard 给出 `hkconnect_path5 -> retest_confirmation / rotate`，coverage `11/11 complete`，当前 robust 仍为 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v8_definition_repair`。下一候选设计 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation`。
- HK Path6 本轮：未新增回测。最终 guard 给出 `hkconnect_path6 -> lowvol_liquid_core / rotate`，coverage `18/18 complete`，当前 robust 仍为 `hkconnect_path6_lowvol_liquid_biweekly_smoke`。下一候选设计 `hkconnect_path6_lowvol_liquid_core_biweekly_quality_lowturn_v17_ytd_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_core_biweekly_quality_lowturn_v17_ytd_repair`。
- HK Path7 本轮：未新增回测。最终 guard 给出 `hkconnect_path7 -> biweekly_barbell / rotate`，coverage `17/17 complete`，当前 robust 仍为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。下一候选设计 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v17_biweekly_balance`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-09 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_lowturn_v17_biweekly_balance`。
- HK 扩展线收尾：已运行 `.venv/bin/python scripts/update_hkconnect_artifacts.py`、`.venv/bin/python scripts/export_live_platform_data.py` 与 `.venv/bin/python scripts/generate_public_snapshot.py`。最终 guard 显示 HK 全候选 `342/342 complete`，Path4/5/6/7 无 blocking 缺口，本轮没有 HK Path4-7 evict。

## 本轮执行计划（2026-06-25 21:16 CST）

- 上一轮候选/结果摘要：本轮 HK Path4-7 继续纳入巡检。新增回测预算只投给 Path7，一方面检查 barbell sleeve 的 YTD 修复，另一方面保留 Path4/5/6 的下一轮首命令；HK 扩展线不并入 A股 winner 结论。
- HK Path4 本轮：未新增回测；执行 tracked_active 与 `.venv/bin/python scripts/update_hkconnect_artifacts.py` 后 window winner、robust candidate、tracked payload 未改变。最终 guard 给出 `hkconnect_path4 -> rotate / liquidity_momentum`，下一候选 `hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v35_liquidity_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v35_liquidity_repair`。
- HK Path5 本轮：未新增回测；最终 guard 给出 `hkconnect_path5 -> rotate / retest_confirmation`，comparison 与 tracked payload 未改变。下一候选 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v18_retest_confirmation`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v18_retest_confirmation`。
- HK Path6 本轮：未新增回测；最终 guard 给出 `hkconnect_path6 -> rotate / lowvol_liquid_core`，comparison 与 tracked payload 未改变。下一候选 `hkconnect_path6_lowvol_liquid_biweekly_quality_core_v17_lowvol_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_core_v17_lowvol_repair`。
- HK Path7 本轮候选：新增 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v31_ytd_repair`；实际命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v43_lowdraw_retest,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v31_ytd_repair`。
- HK Path7 五窗口结果：CAGR `8.83% / 7.68% / 11.83% / 22.09% / 1.99%`，最大回撤 `-15.57% / -12.57% / -11.38% / -5.28% / -3.82%`，换手 `3.48x / 3.39x / 3.74x / 5.16x / 4.94x`。结论：v31 降回撤但收益不够，未改变 robust/tracked；最终 guard 对 Path7 为 `continue / barbell_sleeve_structure`、`stagnation_runs=0`。
- HK 扩展线收尾：已运行 `.venv/bin/python scripts/update_hkconnect_artifacts.py`、`.venv/bin/python scripts/export_live_platform_data.py` 与 `.venv/bin/python scripts/generate_public_snapshot.py`。本轮 HK Path4/5/6/7 没有 evict；下一轮 Path7 第一候选建议 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v32_barbell_sleeve_structure`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-18 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v32_barbell_sleeve_structure`。

## 本轮执行计划（2026-06-26 09:46 CST）

- 上一轮候选/结果摘要：上一轮 HK Path4/5/6 未新增回测，Path7 v31 未改 robust；本轮因主线预算投给 HK Path1/2/3，Path4-7 完成 smoke 巡检、tracked active 刷新和下一轮候选设计，未新增扩展策略回测。
- HK Path4 本轮：未新增回测；`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01` 与 `scripts/update_hkconnect_artifacts.py` 后 window winner、robust candidate、tracked payload 未改变。最终 guard 给出 `hkconnect_path4 -> ytd_guard`，下一候选 `hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v35_ytd_guard`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_filter_v35_ytd_guard`。
- HK Path5 本轮：未新增回测；comparison 与 tracked payload 未改变，robust 仍为 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v8_definition_repair`。最终 guard 给出 `hkconnect_path5 -> pause_or_redesign`，下一轮不建议继续小步扩旧 retest；若必须 smoke，只做重定义候选 `hkconnect_path5_retest_redesign_monthly_quality_confirm_v19_pause_or_redesign_probe`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_retest_redesign_monthly_quality_confirm_v19_pause_or_redesign_probe`。
- HK Path6 本轮：未新增回测；robust 仍为 `hkconnect_path6_lowvol_liquid_biweekly_smoke`。最终 guard 给出 `hkconnect_path6 -> capacity_cost`，下一候选 `hkconnect_path6_lowvol_liquid_biweekly_quality_core_v17_capacity_cost`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_core_v17_capacity_cost`。
- HK Path7 本轮：未新增回测；robust 仍为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。最终 guard 给出 `hkconnect_path7 -> biweekly_barbell`，下一候选 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v32_biweekly_barbell`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v32_biweekly_barbell`。
- HK 扩展线收尾：HK 全候选最终 guard 为 `436/436 complete`，`scripts/update_hkconnect_artifacts.py`、`scripts/export_live_platform_data.py` 与 `scripts/generate_public_snapshot.py` 均已重新通过；本轮没有 HK Path4-7 evict。

## 本轮执行计划（2026-06-26 20:46 CST）

- 上一轮候选/结果摘要：上一轮 HK Path4-7 只做 smoke 巡检和下一轮设计；本轮主线新增预算投给 HK Path1/2/3，扩展线完成巡检、`tracked_active` 刷新、artifact 同步和下一轮候选设计，未注册新扩展 strategy id。
- HK Path4 本轮：未新增回测；`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01` 与 `scripts/update_hkconnect_artifacts.py` 后 window winner、robust candidate、tracked payload 未改变。最终 guard 给出 `hkconnect_path4 -> quality_momentum`，下一候选 `hkconnect_path4_quality_momentum_monthly_lowdraw_v36_quality_momentum`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v36_quality_momentum`。
- HK Path5 本轮：未新增回测；comparison 与 tracked payload 未改变，robust 仍为 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v8_definition_repair`。最终 guard 给出 `hkconnect_path5 -> pullback_definition`，下一候选 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_pullback_definition`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_pullback_definition`。
- HK Path6 本轮：未新增回测；robust 仍为 `hkconnect_path6_lowvol_liquid_biweekly_smoke`。最终 guard 给出 `hkconnect_path6 -> large_liquid_core`，下一候选 `hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v18_large_liquid_core`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v18_large_liquid_core`。
- HK Path7 本轮：未新增回测；robust 仍为 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v3`。最终 guard 给出 `hkconnect_path7 -> barbell_sleeve_structure`，下一候选 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-25 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure`。
- HK 扩展线收尾：最终 guard 显示 HK candidate_count `439`，Path4/5/6/7 counts 为 `34/25/32/31`，`scripts/update_hkconnect_artifacts.py`、`scripts/export_live_platform_data.py` 与 `scripts/generate_public_snapshot.py` 均已通过。本轮没有 HK Path4-7 evict；未回测原因是本轮 9 个新增/确认 ID 已用于 A股 Path2/3/4 与 HK Path1/2/3，扩展线只保留下一轮首命令。

## 本轮执行计划（2026-06-27 07:44 CST）

- 上一轮候选/结果摘要：上一轮 HK Path4/5/6/7 留下 v36/v20/v18/v33 首命令；本轮执行 Path4、Path6、Path7 各 1 个扩展候选，Path5 完成巡检和下一轮命令记录，未并入 A股 winner 结论。
- HK Path4 本轮候选：`hkconnect_path4_quality_momentum_monthly_lowdraw_v36_quality_momentum`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path2_theme_biweekly_quality_liquidity_breakout_v46_lowturn_confirmation,hkconnect_path4_quality_momentum_monthly_lowdraw_v36_quality_momentum,hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v18_ytd_repair,hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure`。五窗口 CAGR `13.88% / 14.90% / 15.80% / 27.11% / -6.09%`，最大回撤 `-19.77% / -9.92% / -9.61% / -10.07% / -9.27%`；质量月频稳但 2026 仍负，最终 guard 对 Path4 为 `changed=true / continue`。
- HK Path5 本轮：未新增回测；巡检后继续以 pullback_definition 为 focus，comparison/tracked 同步不代表新实验。未跑原因：新增策略预算给了 HK Path2/4/6/7 与 A股 Path2/3/4，且 Path5 需要先重定义回踩入口。下一候选仍为 `hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_pullback_definition`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v20_pullback_definition`。
- HK Path6 本轮候选：`hkconnect_path6_large_liquid_core_monthly_quality_liquidity_lowturn_v18_ytd_repair`。五窗口 CAGR `9.41% / 10.51% / 14.53% / 30.50% / -2.03%`，最大回撤 `-22.74% / -13.84% / -10.76% / -5.39% / -5.90%`；低换手核心角色成立，但 2026 未转正，window winner/robust/tracked 未明确改善。最终 focus 转为 `capacity_cost`。
- HK Path7 本轮候选：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v33_barbell_sleeve_structure`。五窗口 CAGR `8.11% / 7.38% / 8.67% / 15.95% / -7.69%`，最大回撤 `-14.42% / -10.93% / -10.76% / -6.57% / -6.27%`；回撤低但收益不足且 2026 为负，最终 guard 对 Path7 为 `changed=true / continue`，不视为 robust 晋级。
- HK 扩展线收尾：已运行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`、`.venv/bin/python scripts/update_hkconnect_artifacts.py`、`.venv/bin/python scripts/export_live_platform_data.py` 与 `.venv/bin/python scripts/generate_public_snapshot.py`；最终 guard 为 pass，HK Path4/5/6/7 无 blocking 缺口。本轮没有 HK Path4-7 evict。
- 下一轮 focus：Path4 `quality_momentum` 第一命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-26 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_lowdraw_v37_quality_momentum_ytd_guard`；Path5 `pullback_definition` 第一命令见上；Path6 `capacity_cost` 第一命令为 `--only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_core_v18_capacity_cost`；Path7 `barbell_sleeve_structure` 第一命令为 `--only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v34_barbell_sleeve_structure`。

## 本轮执行计划（2026-07-02 07:00 CST）

- 上一轮候选/结果摘要：上一轮 HK Path4/5/6/7 分别留下 quality momentum、pullback definition、capacity cost、barbell sleeve 命令；本轮新增/确认预算投给 HK Path2/3 与 A股 Path1/2/4，扩展线完成 tracked_active、artifact、public/live 同步和下一轮候选设计，未新增扩展 strategy id。
- HK Path4 本轮：未新增回测；最终 guard 给出 `hkconnect_path4 -> liquidity_momentum / rotate`，coverage `39/39 pass`。当前 window winners 为 `hkconnect_path4_quality_momentum_monthly_ytd_guard`（2017/2020/2023）和 `hkconnect_path4_liquidity_momentum_biweekly_ytd_guard_v2`（2025/2026），robust 为 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v27_liquidity_momentum_repair`，mean CAGR `19.19%`、min CAGR `11.72%`。下一候选 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair`。
- HK Path5 本轮：未新增回测；最终 guard 给出 `hkconnect_path5 -> retest_confirmation / rotate`，coverage `28/28 pass`。当前 window winners 仍由 `hkconnect_path5_pullback_continuation_monthly_ytd_repair_v2`、`hkconnect_path5_pullback_continuation_monthly_smoke` 与 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v30_retest_confirmation_ytd_guard` 分担，robust 为 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v11_retest_confirmation`，mean CAGR `8.73%`、min CAGR `-12.46%`，路径仍弱。下一候选 `hkconnect_path5_breakout_retest_biweekly_quality_confirm_v31_retest_confirmation_lowturn`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v31_retest_confirmation_lowturn`；若继续为负，暂停旧 retest 定义。
- HK Path6 本轮：未新增回测；最终 guard 给出 `hkconnect_path6 -> large_liquid_core / continue`，coverage `35/35 pass`。当前 window winners 以 `hkconnect_path6_large_liquid_core_monthly_smoke`、`hkconnect_path6_large_liquid_core_biweekly_capacity_cost_v9` 和 `hkconnect_path6_large_liquid_core_monthly_capacity_cost_v26_ytd_repair` 组成；robust payload 当前指向 `v26_ytd_repair`，但五窗口均为 `0`，应在下一轮先修复该 zero-return robust 污染。下一候选 `hkconnect_path6_lowvol_liquid_biweekly_quality_core_v19_capacity_cost_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_core_v19_capacity_cost_repair`。
- HK Path7 本轮：未新增回测；最终 guard 给出 `hkconnect_path7 -> biweekly_barbell / rotate`，coverage `34/34 pass`。当前 window winners 仍由 `hkconnect_path7_barbell_quality_growth_biweekly_smoke`、`hkconnect_path7_barbell_quality_growth_monthly_smoke`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2` 与 `v24_structure_repair` 组成；robust payload 当前指向 `v24_structure_repair` 但五窗口均为 `0`，下一轮需先复核 zero-return 来源。下一候选 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-06-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair`。
- HK 扩展线收尾：本轮执行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`、`.venv/bin/python scripts/update_hkconnect_artifacts.py`、`.venv/bin/python scripts/export_live_platform_data.py` 与 `.venv/bin/python scripts/generate_public_snapshot.py`；最终 guard 为 pass，HK candidate_count `469`。本轮没有 HK Path4-7 evict；未回测原因是新增策略预算优先用于 HK Path2/3 与 A股 Path1/2/4，扩展线保留下一轮首命令。

## 本轮执行计划（2026-07-03 07:23 CST）

- 上一轮候选/结果摘要：上一轮 HK Path4/5/6/7 留下 v40/v31/v19/v35 首命令；本轮执行 Path4、Path6、Path7 各 1 个扩展候选，Path5 因候选未注册只记录下一轮首命令。扩展线继续不并入 A股 winner 结论。
- HK Path4 本轮候选：`hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v40_liquidity_momentum_repair`。五窗口 CAGR `10.94% / 9.66% / 10.31% / 42.80% / 6.39%`，最大回撤 `-36.76% / -36.76% / -25.14% / -13.24% / -7.27%`，Sharpe `0.6144 / 0.5278 / 0.5269 / 1.6415 / 0.5224`。短窗有弹性但长中窗回撤仍深，未改写 robust。
- HK Path5 本轮：未新增回测。`hkconnect_path5_breakout_retest_biweekly_quality_confirm_v31_retest_confirmation_lowturn` 当前未在可执行集合注册；路径仍弱，下一轮先注册该 id 再跑，若继续为负则暂停旧 retest 定义。
- HK Path6 本轮候选：`hkconnect_path6_lowvol_liquid_biweekly_quality_core_v19_capacity_cost_repair`。五窗口 CAGR `9.27% / 7.41% / 8.95% / 17.09% / -23.17%`，最大回撤 `-21.92% / -15.36% / -14.19% / -14.12% / -14.01%`，Sharpe `0.6580 / 0.5319 / 0.5812 / 1.0936 / -1.8551`。2026 明显失败，不能修复 large/liquid robust 污染。
- HK Path7 本轮候选：`hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_v35_biweekly_barbell_repair`。五窗口 CAGR `6.72% / 5.88% / 7.64% / 12.87% / -7.66%`，最大回撤 `-13.99% / -10.67% / -9.73% / -6.30% / -5.71%`，Sharpe `0.6612 / 0.5602 / 0.6714 / 1.2634 / -0.9893`。回撤低但收益不足且 2026 负，不作为 robust 晋级。
- HK 扩展线收尾：执行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-07-02 --family-scope tracked_active --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01`、`.venv/bin/python scripts/update_hkconnect_artifacts.py`、`.venv/bin/python scripts/export_live_platform_data.py` 与 `.venv/bin/python scripts/generate_public_snapshot.py`；live 导出 `39` 条策略，public snapshot 导出 `35` 条 HK entries。本轮没有 HK Path4-7 evict。
- 下一轮 focus：Path4 若继续 `liquidity_momentum`，先注册/确认 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v41_liquidity_momentum_drawdown_repair`；Path5 首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-07-02 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v31_retest_confirmation_lowturn`；Path6 下一轮先修复 zero/negative robust 污染，不继续 v19；Path7 下一轮先复核 v24/v35 zero-return 来源，再考虑新的低回撤杠铃。
- Final guard 修正：最终轮换为 Path4 `quality_momentum / continue`、Path5 `pause_or_redesign / rotate`、Path6 `large_liquid_core / continue`、Path7 `barbell_sleeve_structure / continue`。下一轮 Path4 第一命令改为 `hkconnect_path4_quality_momentum_monthly_lowdraw_v41_quality_momentum_ytd_guard`；Path5 不继续旧 retest 小修，先设计 pause/redesign probe；Path6/7 先核对 zero-return robust 污染来源，再跑新的 large-liquid/barbell 候选。

## 本轮执行计划（2026-07-07 05:01 CST）

- 上一轮候选/结果摘要：上一轮 HK Path4/6/7 新候选均未晋级，Path5 仍需重定义；本轮扩展线无 blocking，预算优先给 A股新增/补缺口与 Path5 事件入口，因此 HK Path4-7 只做巡检、focus 映射和下一轮命令记录。
- HK Path4 本轮：未新增回测。最终 guard 给出 `hkconnect_path4 -> liquidity_momentum / rotate / stagnation_runs=4`，当前 robust 仍偏向 liquidity momentum 线；下一候选使用已注册 `hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`，首条命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_quality_lowdraw_v43_liquidity_momentum_ytd_repair`。
- HK Path5 本轮：未新增回测。最终 guard 给出 `hkconnect_path5 -> retest_confirmation / rotate / stagnation_runs=4`；旧 pullback definition 仍弱，下一轮只做一次已注册 retest confirmation 复核：`.venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_breakout_retest_biweekly_quality_confirm_v33_retest_confirmation_ytd_guard`。
- HK Path6 本轮：未新增回测。最终 guard 给出 `hkconnect_path6 -> lowvol_liquid_core / rotate / stagnation_runs=4`；下一轮先避免 v19 的 2026 大幅负值，复核低波高流动线 `hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v37_lowvol_liquid_core_repair`，命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_liquid_biweekly_quality_ytd_guard_v37_lowvol_liquid_core_repair`。
- HK Path7 本轮：未新增回测。最终 guard 给出 `hkconnect_path7 -> biweekly_barbell / rotate / stagnation_runs=4`；下一轮复核低回撤杠铃 sleeve 的质量版 `hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`，命令为 `.venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_quality_v36_biweekly_barbell`。
- HK 扩展线收尾：本轮没有 HK Path4-7 evict；未回测原因是本轮已消耗 A股 7 个新增/确认 base ids，并额外执行 Path5 事件入口。下一轮若 HK 无 blocking，应至少执行 Path4/5/6/7 中停滞最久的一到两条 smoke，而不是继续只记录计划。
- Final guard 修正：最终 guard 轮换为 Path4 `ytd_guard / rotate / stagnation_runs=6`、Path5 `pause_or_redesign / rotate / stagnation_runs=6`、Path6 `capacity_cost / rotate / stagnation_runs=6`、Path7 `turnover_control / rotate / stagnation_runs=6`。下一轮扩展线首命令改为：Path4 `.venv/bin/python backtest_hkconnect.py --end-date 2026-07-03 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_quality_momentum_monthly_ytd_positive_v34_ytd_guard`；Path5 `--only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v31_pause_redesign_probe`；Path6 `--only-strategy-ids hkconnect_path6_large_liquid_core_monthly_capacity_cost_v39_capacity_cost_repair`；Path7 `--only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_core_sleeve_turnover_control_v34_turnover_control`。若预算不足，优先 Path5 pause/redesign 与 Path6 capacity_cost。
## HK Path8 短窗收益竞争（2026-07-22）

### 上一轮候选与结果摘要

- 新增独立 `path8` / `path8_short_window_momentum` 信号线，目标是最大化 `since_2025_01` / `since_2026_01` CAGR；不改写 HK Path4-7 的 winner/robust 定义。
- 6 个候选均已回测到 `2026-07-21`。路径内两窗 winner 均为 `hkconnect_path8_short_window_momentum_monthly_top6_risk15_v5`：2025/2026 CAGR `46.99% / 31.54%`、Sharpe `1.4478 / 0.7817`、MaxDD 均为 `-12.84%`、年换手 `964.59% / 962.12%`。
- 同截止日现有 HK 短窗冠军 `hkconnect_path2_breakout_concentrated_monthly` 的 2025/2026 CAGR 为 `77.65% / 67.08%`、MaxDD 均为 `-23.73%`。`v5` 回撤改善 `10.89` 个百分点，但 CAGR 分别落后 `30.65 / 35.53` 个百分点，判定 `keep_watch`，不是 promote，也不是强稳定 winner。
- `hkconnect_path8_short_window_momentum_monthly_top10_fullrisk_v6` 的 2025/2026 CAGR 为 `35.87% / -5.57%`，判定 `keep_watch`；周频 `v1/v2` 与双周 `v3/v4` 的 2026 CAGR 均为负且换手较高，全部 `reject`。无 evict 历史快照。
- 完整 scorecard 见 `results/research/hkconnect/path8_short_window_scorecard.json`。

### 本轮候选 ID 与命令

- 实验假设：比 HK Path4-7 更偏向 3-1、近 1 月收益、突破和成交放量，并用集中仓位争取两个短窗同时正收益。实际支持月频 `v5`，不支持周频/双周高换手形态。
- 实际命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-07-21 --sample-tags since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1,hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2,hkconnect_path8_short_window_momentum_biweekly_top10_risk15_v3,hkconnect_path8_short_window_momentum_biweekly_top6_cashoff_v4,hkconnect_path8_short_window_momentum_monthly_top6_risk15_v5,hkconnect_path8_short_window_momentum_monthly_top10_fullrisk_v6`。

### 下一轮 focus 提示

- 主 focus 是月频 `v5` 的收益恢复：在 MaxDD 不差于 `-18%`的前提下，先把 2026 CAGR 提高到 `45%+`，再挑战 Path2 短窗冠军。
- 下轮第一条可执行确认命令：`.venv/bin/python backtest_hkconnect.py --end-date 2026-07-21 --sample-tags since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path8_short_window_momentum_monthly_top6_risk15_v5,hkconnect_path8_short_window_momentum_monthly_top10_fullrisk_v6`。
- 待注册候选：`hkconnect_path8_short_window_momentum_monthly_top4_risk20_v7`、`hkconnect_path8_short_window_momentum_monthly_top8_risk25_v8`、`hkconnect_path8_short_window_momentum_monthly_top6_breakout_tilt_v9`、`hkconnect_path8_short_window_momentum_monthly_top6_turnover_guard_v10`。

### Focus 候选池

- `short_window_momentum`：`hkconnect_path8_short_window_momentum_monthly_top4_risk20_v7`、`hkconnect_path8_short_window_momentum_monthly_top8_risk25_v8`。
- `weekly_concentration`：`hkconnect_path8_short_window_momentum_weekly_top10_risk25_v11`、`hkconnect_path8_short_window_momentum_weekly_top12_risk30_v12`。
- `biweekly_breakout`：`hkconnect_path8_short_window_momentum_biweekly_top8_breakout_v13`、`hkconnect_path8_short_window_momentum_biweekly_top12_breakout_v14`。
- `turnover_cost`：`hkconnect_path8_short_window_momentum_monthly_top6_turnover_guard_v10`、`hkconnect_path8_short_window_momentum_monthly_top8_cost_guard_v15`。

## 2026-12-29 本轮记录 · hkconnect_path4

### 上一轮候选与结果摘要

最近可确认研究日期来自历史报告；表内日期为证据下界，非日更同步日期。 NOT RUN：本轮优先完成三线预登记机制验证；未分配本路径回测预算。同步/覆盖完整不算实跑。
评分卡：`results/research/iteration_20261229_01/scorecard.json`；逐线记录：`path_inventory.json`。未运行路径不得复用其他路径结果。

### 本轮候选 ID 与命令

冻结诊断候选：`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_smoke`。

```sh
NOT RUN；恢复命令（仅在有新证据/新增端点时执行）：
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_quality_momentum_monthly_smoke
```

### 下一轮 focus 提示

`quality_momentum`：停止新增相邻参数，改为固定候选的风险阶段、持仓、费用或容量诊断；无新结构证据不重复回测。 预期只在同截止、同窗口、同成本下产生新解释；若优势仅单股/单阶段或仍触发3pp/5pp/0.3护栏，停止该机制。未实现项先实现并验收，不将回放当新增实验。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_quality_momentum_monthly_smoke
```

### Focus 候选池

以下是已有ID的诊断对照池，不是允许复活reject或相邻扩参；各focus在固定股票/权重/阶段/成本维度取相应审计，新增结构先写假设。
- `quality_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_smoke`。
- `liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_smoke`。
- `ytd_guard`：`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_smoke`。

explore universe保留定义与历史；本轮不扩active池。HK entry10归档1条，其它无新evict；Path7旧计划中的未实现质量防御腿需先实现与验收，不能当作已注册命令。

## 2026-12-29 本轮记录 · hkconnect_path5

### 上一轮候选与结果摘要

最近可确认研究日期来自历史报告；表内日期为证据下界，非日更同步日期。 NOT RUN：本轮优先完成三线预登记机制验证；未分配本路径回测预算。同步/覆盖完整不算实跑。
评分卡：`results/research/iteration_20261229_01/scorecard.json`；逐线记录：`path_inventory.json`。未运行路径不得复用其他路径结果。

### 本轮候选 ID 与命令

冻结诊断候选：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`。

```sh
NOT RUN；恢复命令（仅在有新证据/新增端点时执行）：
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path5_pullback_continuation_monthly_smoke
```

### 下一轮 focus 提示

`pullback_definition`：停止新增相邻参数，改为固定候选的风险阶段、持仓、费用或容量诊断；无新结构证据不重复回测。 预期只在同截止、同窗口、同成本下产生新解释；若优势仅单股/单阶段或仍触发3pp/5pp/0.3护栏，停止该机制。未实现项先实现并验收，不将回放当新增实验。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path5_pullback_continuation_monthly_smoke
```

### Focus 候选池

以下是已有ID的诊断对照池，不是允许复活reject或相邻扩参；各focus在固定股票/权重/阶段/成本维度取相应审计，新增结构先写假设。
- `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`。
- `retest_confirmation`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`。
- `pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`。

explore universe保留定义与历史；本轮不扩active池。HK entry10归档1条，其它无新evict；Path7旧计划中的未实现质量防御腿需先实现与验收，不能当作已注册命令。

## 2026-12-29 本轮记录 · hkconnect_path6

### 上一轮候选与结果摘要

最近可确认研究日期来自历史报告；表内日期为证据下界，非日更同步日期。 NOT RUN：本轮优先完成三线预登记机制验证；未分配本路径回测预算。同步/覆盖完整不算实跑。
评分卡：`results/research/iteration_20261229_01/scorecard.json`；逐线记录：`path_inventory.json`。未运行路径不得复用其他路径结果。

### 本轮候选 ID 与命令

冻结诊断候选：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_smoke`。

```sh
NOT RUN；恢复命令（仅在有新证据/新增端点时执行）：
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_hold18_20261008,hkconnect_path6_large_liquid_core_monthly_smoke
```

### 下一轮 focus 提示

`large_liquid_core`：停止新增相邻参数，改为固定候选的风险阶段、持仓、费用或容量诊断；无新结构证据不重复回测。 预期只在同截止、同窗口、同成本下产生新解释；若优势仅单股/单阶段或仍触发3pp/5pp/0.3护栏，停止该机制。未实现项先实现并验收，不将回放当新增实验。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_hold18_20261008,hkconnect_path6_large_liquid_core_monthly_smoke
```

### Focus 候选池

以下是已有ID的诊断对照池，不是允许复活reject或相邻扩参；各focus在固定股票/权重/阶段/成本维度取相应审计，新增结构先写假设。
- `large_liquid_core`：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_smoke`。
- `lowvol_liquid_core`：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_smoke`。
- `capacity_cost`：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_smoke`。

explore universe保留定义与历史；本轮不扩active池。HK entry10归档1条，其它无新evict；Path7旧计划中的未实现质量防御腿需先实现与验收，不能当作已注册命令。

## 2026-12-29 本轮记录 · hkconnect_path7

### 上一轮候选与结果摘要

最近可确认研究日期来自历史报告；表内日期为证据下界，非日更同步日期。 NOT RUN：本轮优先完成三线预登记机制验证；未分配本路径回测预算。同步/覆盖完整不算实跑。
评分卡：`results/research/iteration_20261229_01/scorecard.json`；逐线记录：`path_inventory.json`。未运行路径不得复用其他路径结果。

### 本轮候选 ID 与命令

冻结诊断候选：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_monthly_smoke`。

```sh
NOT RUN；恢复命令（仅在有新证据/新增端点时执行）：
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_monthly_smoke
```

### 下一轮 focus 提示

`barbell_sleeve_structure`：停止新增相邻参数，改为固定候选的风险阶段、持仓、费用或容量诊断；无新结构证据不重复回测。 预期只在同截止、同窗口、同成本下产生新解释；若优势仅单股/单阶段或仍触发3pp/5pp/0.3护栏，停止该机制。未实现项先实现并验收，不将回放当新增实验。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_monthly_smoke
```

### Focus 候选池

以下是已有ID的诊断对照池，不是允许复活reject或相邻扩参；各focus在固定股票/权重/阶段/成本维度取相应审计，新增结构先写假设。
- `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_monthly_smoke`。
- `biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_monthly_smoke`。
- `turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_monthly_smoke`。

explore universe保留定义与历史；本轮不扩active池。HK entry10归档1条，其它无新evict；Path7旧计划中的未实现质量防御腿需先实现与验收，不能当作已注册命令。

## 2026-12-29 本轮记录 · hkconnect_path8

### 上一轮候选与结果摘要

最近可确认研究日期来自历史报告；表内日期为证据下界，非日更同步日期。 NOT RUN：本轮优先完成三线预登记机制验证；未分配本路径回测预算。同步/覆盖完整不算实跑。
评分卡：`results/research/iteration_20261229_01/scorecard.json`；逐线记录：`path_inventory.json`。未运行路径不得复用其他路径结果。

### 本轮候选 ID 与命令

冻结诊断候选：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`。

```sh
NOT RUN；恢复命令（仅在有新证据/新增端点时执行）：
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2,hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1
```

### 下一轮 focus 提示

`short_window_momentum`：停止新增相邻参数，改为固定候选的风险阶段、持仓、费用或容量诊断；无新结构证据不重复回测。 预期只在同截止、同窗口、同成本下产生新解释；若优势仅单股/单阶段或仍触发3pp/5pp/0.3护栏，停止该机制。未实现项先实现并验收，不将回放当新增实验。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2,hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1
```

### Focus 候选池

以下是已有ID的诊断对照池，不是允许复活reject或相邻扩参；各focus在固定股票/权重/阶段/成本维度取相应审计，新增结构先写假设。
- `short_window_momentum`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`。
- `weekly_concentration`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`。
- `biweekly_breakout`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`。
- `turnover_cost`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`。

explore universe保留定义与历史；本轮不扩active池。HK entry10归档1条，其它无新evict；Path7旧计划中的未实现质量防御腿需先实现与验收，不能当作已注册命令。

## 2026-12-30 本轮记录 · hkconnect_path4

### 上一轮候选与结果摘要

NOT RUN：三线新假设、A1估值缺陷修复与最久未跑Path7/HK7优先，未分配本路径新增订单实验；禁止以覆盖/同步充数。 上轮承诺落实及相对上轮变化：下一轮质量月频对流动性双周，做相同股票集合下信号/流动性贡献拆分并剔除最大贡献股完整重选，不把弱路径内部排序称强winner。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_smoke`。

```sh
# NOT RUN；以下只作精确恢复/补缺，不计新增实验。
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_quality_momentum_monthly_smoke
```

### 下一轮 focus 提示

`quality_momentum`：下一轮质量月频对流动性双周，做相同股票集合下信号/流动性贡献拆分并剔除最大贡献股完整重选，不把弱路径内部排序称强winner。 相同截止/窗口/成本比较；涉及未实现结构先写实现与验收，不把当前恢复命令冒充新实验。支持/否定：中窗CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即不得晋级；若仅个股/单阶段贡献支持，保留观察，重复无改善停止。下一步诊断输入的恢复命令：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_quality_momentum_monthly_smoke
```

### Focus 候选池

本轮不扩active；以下既有候选按focus执行对应信号/风险/成本诊断。规划中的质量防守腿/冻结订单约束尚未实现，不能直接调用不存在ID。
- `quality_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_smoke`；验证任务：下一轮质量月频对流动性双周，做相同股票集合下信号/流动性贡献拆分并剔除最大贡献股完整重选，不把弱路径内部排序称强winner。
- `liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_smoke`；验证任务：下一轮质量月频对流动性双周，做相同股票集合下信号/流动性贡献拆分并剔除最大贡献股完整重选，不把弱路径内部排序称强winner。
- `ytd_guard`：`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_smoke`；验证任务：下一轮质量月频对流动性双周，做相同股票集合下信号/流动性贡献拆分并剔除最大贡献股完整重选，不把弱路径内部排序称强winner。

没有新active/evict；reject停止同形扩参并保留历史；HK entry10和A3 hold0仍archive。正式window winner/robust/tracked角色不变。

## 2026-12-30 本轮记录 · hkconnect_path5

### 上一轮候选与结果摘要

NOT RUN：三线新假设、A1估值缺陷修复与最久未跑Path7/HK7优先，未分配本路径新增订单实验；禁止以覆盖/同步充数。 上轮承诺落实及相对上轮变化：下一轮回踩确认对原smoke冻结池，先按入场日期联接失败突破与实际退出，验证确认条件是否仅延迟收益；不继续retest邻值。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`。

```sh
# NOT RUN；以下只作精确恢复/补缺，不计新增实验。
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path5_pullback_continuation_monthly_smoke
```

### 下一轮 focus 提示

`pullback_definition`：下一轮回踩确认对原smoke冻结池，先按入场日期联接失败突破与实际退出，验证确认条件是否仅延迟收益；不继续retest邻值。 相同截止/窗口/成本比较；涉及未实现结构先写实现与验收，不把当前恢复命令冒充新实验。支持/否定：中窗CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即不得晋级；若仅个股/单阶段贡献支持，保留观察，重复无改善停止。下一步诊断输入的恢复命令：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path5_pullback_continuation_monthly_smoke
```

### Focus 候选池

本轮不扩active；以下既有候选按focus执行对应信号/风险/成本诊断。规划中的质量防守腿/冻结订单约束尚未实现，不能直接调用不存在ID。
- `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`；验证任务：下一轮回踩确认对原smoke冻结池，先按入场日期联接失败突破与实际退出，验证确认条件是否仅延迟收益；不继续retest邻值。
- `retest_confirmation`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`；验证任务：下一轮回踩确认对原smoke冻结池，先按入场日期联接失败突破与实际退出，验证确认条件是否仅延迟收益；不继续retest邻值。
- `pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`；验证任务：下一轮回踩确认对原smoke冻结池，先按入场日期联接失败突破与实际退出，验证确认条件是否仅延迟收益；不继续retest邻值。

没有新active/evict；reject停止同形扩参并保留历史；HK entry10和A3 hold0仍archive。正式window winner/robust/tracked角色不变。

## 2026-12-30 本轮记录 · hkconnect_path6

### 上一轮候选与结果摘要

NOT RUN：三线新假设、A1估值缺陷修复与最久未跑Path7/HK7优先，未分配本路径新增订单实验；禁止以覆盖/同步充数。 上轮承诺落实及相对上轮变化：下一轮低波hold18对large_liquid_core冻结参照，做低波/大市值各自独立贡献及容量诊断，区分持有期与股票选择，不调hold邻值。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_smoke`。

```sh
# NOT RUN；以下只作精确恢复/补缺，不计新增实验。
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_hold18_20261008,hkconnect_path6_large_liquid_core_monthly_smoke
```

### 下一轮 focus 提示

`large_liquid_core`：下一轮低波hold18对large_liquid_core冻结参照，做低波/大市值各自独立贡献及容量诊断，区分持有期与股票选择，不调hold邻值。 相同截止/窗口/成本比较；涉及未实现结构先写实现与验收，不把当前恢复命令冒充新实验。支持/否定：中窗CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即不得晋级；若仅个股/单阶段贡献支持，保留观察，重复无改善停止。下一步诊断输入的恢复命令：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_hold18_20261008,hkconnect_path6_large_liquid_core_monthly_smoke
```

### Focus 候选池

本轮不扩active；以下既有候选按focus执行对应信号/风险/成本诊断。规划中的质量防守腿/冻结订单约束尚未实现，不能直接调用不存在ID。
- `large_liquid_core`：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_smoke`；验证任务：下一轮低波hold18对large_liquid_core冻结参照，做低波/大市值各自独立贡献及容量诊断，区分持有期与股票选择，不调hold邻值。
- `lowvol_liquid_core`：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_smoke`；验证任务：下一轮低波hold18对large_liquid_core冻结参照，做低波/大市值各自独立贡献及容量诊断，区分持有期与股票选择，不调hold邻值。
- `capacity_cost`：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_smoke`；验证任务：下一轮低波hold18对large_liquid_core冻结参照，做低波/大市值各自独立贡献及容量诊断，区分持有期与股票选择，不调hold邻值。

没有新active/evict；reject停止同形扩参并保留历史；HK entry10和A3 hold0仍archive。正式window winner/robust/tracked角色不变。

## 2026-12-30 本轮记录 · hkconnect_path7

### 上一轮候选与结果摘要

`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`：**keep_watch**；完整同窗指标/差值在本轮scorecard。 上轮承诺落实及相对上轮变化：v7/v2五窗及净NAV确认完成，v7中窗收益代价-0.17/-1.46pp，2023 DD反而恶化0.84pp、2026改善3.74pp。keep_watch，不能泛化为各阶段均占优。下一轮先按年度/风险状态联接实际股票贡献，判断近窗低回撤是否仅特定资产驱动，不扫core比例。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-24 --output-dir results/research/iteration_20261230_01/hk7_reproduction
```

### 下一轮 focus 提示

`barbell_sleeve_structure`：v7/v2五窗及净NAV确认完成，v7中窗收益代价-0.17/-1.46pp，2023 DD反而恶化0.84pp、2026改善3.74pp。keep_watch，不能泛化为各阶段均占优。下一轮先按年度/风险状态联接实际股票贡献，判断近窗低回撤是否仅特定资产驱动，不扫core比例。 相同截止/窗口/成本比较；涉及未实现结构先写实现与验收，不把当前恢复命令冒充新实验。支持/否定：中窗CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即不得晋级；若仅个股/单阶段贡献支持，保留观察，重复无改善停止。下一步诊断输入的恢复命令：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-24 --output-dir results/research/iteration_20261230_01/hk7_reproduction
```

### Focus 候选池

本轮不扩active；以下既有候选按focus执行对应信号/风险/成本诊断。规划中的质量防守腿/冻结订单约束尚未实现，不能直接调用不存在ID。
- `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`；验证任务：v7/v2五窗及净NAV确认完成，v7中窗收益代价-0.17/-1.46pp，2023 DD反而恶化0.84pp、2026改善3.74pp。keep_watch，不能泛化为各阶段均占优。下一轮先按年度/风险状态联接实际股票贡献，判断近窗低回撤是否仅特定资产驱动，不扫core比例。
- `biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`；验证任务：v7/v2五窗及净NAV确认完成，v7中窗收益代价-0.17/-1.46pp，2023 DD反而恶化0.84pp、2026改善3.74pp。keep_watch，不能泛化为各阶段均占优。下一轮先按年度/风险状态联接实际股票贡献，判断近窗低回撤是否仅特定资产驱动，不扫core比例。
- `turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`；验证任务：v7/v2五窗及净NAV确认完成，v7中窗收益代价-0.17/-1.46pp，2023 DD反而恶化0.84pp、2026改善3.74pp。keep_watch，不能泛化为各阶段均占优。下一轮先按年度/风险状态联接实际股票贡献，判断近窗低回撤是否仅特定资产驱动，不扫core比例。

没有新active/evict；reject停止同形扩参并保留历史；HK entry10和A3 hold0仍archive。正式window winner/robust/tracked角色不变。

## 2026-12-30 本轮记录 · hkconnect_path8

### 上一轮候选与结果摘要

NOT RUN：三线新假设、A1估值缺陷修复与最久未跑Path7/HK7优先，未分配本路径新增订单实验；禁止以覆盖/同步充数。 上轮承诺落实及相对上轮变化：只竞争2025/2026；下一轮固定top5现金关闭与top8防守，核验修复复权后真实收益和费用；数据修复同步不计探索，未做长窗不得进跨窗正式winner。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`。

```sh
# NOT RUN；以下只作精确恢复/补缺，不计新增实验。
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2,hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1
```

### 下一轮 focus 提示

`short_window_momentum`：只竞争2025/2026；下一轮固定top5现金关闭与top8防守，核验修复复权后真实收益和费用；数据修复同步不计探索，未做长窗不得进跨窗正式winner。 相同截止/窗口/成本比较；涉及未实现结构先写实现与验收，不把当前恢复命令冒充新实验。支持/否定：中窗CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即不得晋级；若仅个股/单阶段贡献支持，保留观察，重复无改善停止。下一步诊断输入的恢复命令：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-24 --sample-tags since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2,hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1
```

### Focus 候选池

本轮不扩active；以下既有候选按focus执行对应信号/风险/成本诊断。规划中的质量防守腿/冻结订单约束尚未实现，不能直接调用不存在ID。
- `short_window_momentum`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；验证任务：只竞争2025/2026；下一轮固定top5现金关闭与top8防守，核验修复复权后真实收益和费用；数据修复同步不计探索，未做长窗不得进跨窗正式winner。
- `weekly_concentration`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；验证任务：只竞争2025/2026；下一轮固定top5现金关闭与top8防守，核验修复复权后真实收益和费用；数据修复同步不计探索，未做长窗不得进跨窗正式winner。
- `biweekly_breakout`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；验证任务：只竞争2025/2026；下一轮固定top5现金关闭与top8防守，核验修复复权后真实收益和费用；数据修复同步不计探索，未做长窗不得进跨窗正式winner。
- `turnover_cost`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；验证任务：只竞争2025/2026；下一轮固定top5现金关闭与top8防守，核验修复复权后真实收益和费用；数据修复同步不计探索，未做长窗不得进跨窗正式winner。

没有新active/evict；reject停止同形扩参并保留历史；HK entry10和A3 hold0仍archive。正式window winner/robust/tracked角色不变。

## 2026-12-31 本轮记录 · hkconnect_path4

### 上一轮候选与结果摘要

**NOT RUN**；本轮保留三线探索与最久未跑Path4/HK1/3，未为本路径分配新增机制订单；A1 cohort/Path2补缺不计探索。 本轮兑现/调整：下一轮质量月频对流动性双周，做相同股票集合下信号/流动性贡献拆分并剔除最大贡献股完整重选，不把弱路径内部排序称强winner。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_smoke`。以下为恢复/诊断命令，不计新增实验；复现前改用新唯一output-dir，保留本轮快照。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path4_liquidity_momentum_biweekly_smoke,hkconnect_path4_quality_momentum_monthly_smoke
```

### 下一轮 focus 提示

`quality_momentum`：下一轮质量月频对流动性双周，做相同股票集合下信号/流动性贡献拆分并剔除最大贡献股完整重选，不把弱路径内部排序称强winner。 先固定截止/窗口/成本/可见性，再验证；CAGR损失>3pp、DD恶化>5pp或Sharpe下降>0.3不得晋级。未实现机制先实现PIT/同目标集合/资金/NAV验收，不创建虚构可执行ID。无独立OOS/成本/容量证据最多keep_watch；连续三轮无信息增量停止邻值扩参。

### Focus 候选池

- `quality_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_smoke`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `liquidity_momentum`：`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_smoke`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `ytd_guard`：`hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path4_quality_momentum_monthly_smoke`；固定此二者做该focus的机制诊断，非新增相邻参数授权。

完整证据：`results/research/iteration_20261231_01/scorecard.json`、`path_inventory.json`。无新增active/evict/archive；reject停止同形搜索并保留历史定义。

## 2026-12-31 本轮记录 · hkconnect_path5

### 上一轮候选与结果摘要

**NOT RUN**；本轮保留三线探索与最久未跑Path4/HK1/3，未为本路径分配新增机制订单；A1 cohort/Path2补缺不计探索。 本轮兑现/调整：下一轮回踩确认对原smoke冻结池，先按入场日期联接失败突破与实际退出，验证确认条件是否仅延迟收益；不继续retest邻值。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`。以下为恢复/诊断命令，不计新增实验；复现前改用新唯一output-dir，保留本轮快照。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path5_pullback_continuation_monthly_smoke
```

### 下一轮 focus 提示

`pullback_definition`：下一轮回踩确认对原smoke冻结池，先按入场日期联接失败突破与实际退出，验证确认条件是否仅延迟收益；不继续retest邻值。 先固定截止/窗口/成本/可见性，再验证；CAGR损失>3pp、DD恶化>5pp或Sharpe下降>0.3不得晋级。未实现机制先实现PIT/同目标集合/资金/NAV验收，不创建虚构可执行ID。无独立OOS/成本/容量证据最多keep_watch；连续三轮无信息增量停止邻值扩参。

### Focus 候选池

- `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `retest_confirmation`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`；固定此二者做该focus的机制诊断，非新增相邻参数授权。

完整证据：`results/research/iteration_20261231_01/scorecard.json`、`path_inventory.json`。无新增active/evict/archive；reject停止同形搜索并保留历史定义。

## 2026-12-31 本轮记录 · hkconnect_path6

### 上一轮候选与结果摘要

**NOT RUN**；本轮保留三线探索与最久未跑Path4/HK1/3，未为本路径分配新增机制订单；A1 cohort/Path2补缺不计探索。 本轮兑现/调整：下一轮低波hold18对large_liquid_core冻结参照，做低波/大市值各自独立贡献及容量诊断，区分持有期与股票选择，不调hold邻值。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_smoke`。以下为恢复/诊断命令，不计新增实验；复现前改用新唯一output-dir，保留本轮快照。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-30 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path6_lowvol_hold18_20261008,hkconnect_path6_large_liquid_core_monthly_smoke
```

### 下一轮 focus 提示

`large_liquid_core`：下一轮低波hold18对large_liquid_core冻结参照，做低波/大市值各自独立贡献及容量诊断，区分持有期与股票选择，不调hold邻值。 先固定截止/窗口/成本/可见性，再验证；CAGR损失>3pp、DD恶化>5pp或Sharpe下降>0.3不得晋级。未实现机制先实现PIT/同目标集合/资金/NAV验收，不创建虚构可执行ID。无独立OOS/成本/容量证据最多keep_watch；连续三轮无信息增量停止邻值扩参。

### Focus 候选池

- `large_liquid_core`：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_smoke`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `lowvol_liquid_core`：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_smoke`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `capacity_cost`：`hkconnect_path6_lowvol_hold18_20261008`、`hkconnect_path6_large_liquid_core_monthly_smoke`；固定此二者做该focus的机制诊断，非新增相邻参数授权。

完整证据：`results/research/iteration_20261231_01/scorecard.json`、`path_inventory.json`。无新增active/evict/archive；reject停止同形搜索并保留历史定义。

## 2026-12-31 本轮记录 · hkconnect_path7

### 上一轮候选与结果摘要

**NOT RUN**；本轮保留三线探索与最久未跑Path4/HK1/3，未为本路径分配新增机制订单；A1 cohort/Path2补缺不计探索。 本轮兑现/调整：v7/v2五窗及净NAV确认完成，v7中窗收益代价-0.17/-1.46pp，2023 DD反而恶化0.84pp、2026改善3.74pp。keep_watch，不能泛化为各阶段均占优。下一轮先按年度/风险状态联接实际股票贡献，判断近窗低回撤是否仅特定资产驱动，不扫core比例。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`。以下为恢复/诊断命令，不计新增实验；复现前改用新唯一output-dir，保留本轮快照。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-30 --output-dir results/research/iteration_20261230_01/hk7_reproduction
```

### 下一轮 focus 提示

`barbell_sleeve_structure`：v7/v2五窗及净NAV确认完成，v7中窗收益代价-0.17/-1.46pp，2023 DD反而恶化0.84pp、2026改善3.74pp。keep_watch，不能泛化为各阶段均占优。下一轮先按年度/风险状态联接实际股票贡献，判断近窗低回撤是否仅特定资产驱动，不扫core比例。 先固定截止/窗口/成本/可见性，再验证；CAGR损失>3pp、DD恶化>5pp或Sharpe下降>0.3不得晋级。未实现机制先实现PIT/同目标集合/资金/NAV验收，不创建虚构可执行ID。无独立OOS/成本/容量证据最多keep_watch；连续三轮无信息增量停止邻值扩参。

### Focus 候选池

- `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`；固定此二者做该focus的机制诊断，非新增相邻参数授权。

完整证据：`results/research/iteration_20261231_01/scorecard.json`、`path_inventory.json`。无新增active/evict/archive；reject停止同形搜索并保留历史定义。

## 2026-12-31 本轮记录 · hkconnect_path8

### 上一轮候选与结果摘要

**NOT RUN**；本轮保留三线探索与最久未跑Path4/HK1/3，未为本路径分配新增机制订单；A1 cohort/Path2补缺不计探索。 本轮兑现/调整：只竞争2025/2026；下一轮固定top5现金关闭与top8防守，核验修复复权后真实收益和费用；数据修复同步不计探索，未做长窗不得进跨窗正式winner。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`。以下为恢复/诊断命令，不计新增实验；复现前改用新唯一output-dir，保留本轮快照。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-30 --sample-tags since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2,hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1
```

### 下一轮 focus 提示

`short_window_momentum`：只竞争2025/2026；下一轮固定top5现金关闭与top8防守，核验修复复权后真实收益和费用；数据修复同步不计探索，未做长窗不得进跨窗正式winner。 先固定截止/窗口/成本/可见性，再验证；CAGR损失>3pp、DD恶化>5pp或Sharpe下降>0.3不得晋级。未实现机制先实现PIT/同目标集合/资金/NAV验收，不创建虚构可执行ID。无独立OOS/成本/容量证据最多keep_watch；连续三轮无信息增量停止邻值扩参。

### Focus 候选池

- `short_window_momentum`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `weekly_concentration`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `biweekly_breakout`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `turnover_cost`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；固定此二者做该focus的机制诊断，非新增相邻参数授权。

完整证据：`results/research/iteration_20261231_01/scorecard.json`、`path_inventory.json`。无新增active/evict/archive；reject停止同形搜索并保留历史定义。

## 2027-01-01 本轮记录 · hkconnect_path4 · 20270101_01

### 上一轮候选与结果摘要

上轮状态NOT RUN，最后有效实跑2026-10-08。 上轮候选/参照`hkconnect_path4_liquidity_momentum_biweekly_smoke` / `hkconnect_path4_quality_momentum_monthly_smoke`，判定`NOT RUN`；关键证据与原待办：下一轮质量月频对流动性双周，做相同股票集合下信号/流动性贡献拆分并剔除最大贡献股完整重选，不把弱路径内部排序称强winner。 本轮 **RUN / keep_watch**。中窗CAGR仅小幅提升、2023 DD略恶化，未达到预登记防守支持；2026有收益改善，保留一次前向观察，不扫混合配权比例。 原始数据、scorecard及相对上轮调整见本轮报告；历史定义不删除。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path4_fixedset_equal_20270101`、`hkconnect_path4_liquidity_momentum_biweekly_smoke`。本轮真实隔离实跑。复现前复制本轮脚本及冻结配置至新的唯一运行目录并调整输出路径，不覆盖冻结证据。HK新ID仅在隔离runner内存注册，不能直接传正式backtest入口。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270101_01/hk_fixedset.py original
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270101_01/hk_fixedset.py double
```

### 下一轮 focus 提示

`liquidity_momentum`：固定集合等权中窗CAGR仅+0.131/+0.110pp，2023 DD恶化1.032pp；2026+4.379pp仅keep_watch，未支持2pp防守门槛。不扫配权混合比例。 未实现候选先完成实现和验收，candidate_id=null，不编造命令。2020/2023 CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即禁止晋级；新机制的预登记支持条件未达到也不算支持。缺独立OOS/完整费用/容量最多观察，连续3轮无实质改善停止相邻扩参。

### Focus 候选池

- `quality_momentum`：`hkconnect_path4_fixedset_equal_20270101`、`hkconnect_path4_liquidity_momentum_biweekly_smoke`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `liquidity_momentum`：`hkconnect_path4_fixedset_equal_20270101`、`hkconnect_path4_liquidity_momentum_biweekly_smoke`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `ytd_guard`：`hkconnect_path4_fixedset_equal_20270101`、`hkconnect_path4_liquidity_momentum_biweekly_smoke`；以此二者做明确机制诊断/参照，不授权邻值扫参。

证据：`results/research/iteration_20270101_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270101.md`。正式active/evict/archive新增均0；HK5无效干预仅归档本轮研究定义，不改正式弱观察位。

## 2027-01-01 本轮记录 · hkconnect_path5 · 20270101_01

### 上一轮候选与结果摘要

上轮状态NOT RUN，最后有效实跑2026-10-08。 上轮候选/参照`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair` / `hkconnect_path5_pullback_continuation_monthly_smoke`，判定`NOT RUN`；关键证据与原待办：下一轮回踩确认对原smoke冻结池，先按入场日期联接失败突破与实际退出，验证确认条件是否仅延迟收益；不继续retest邻值。 本轮 **DIAGNOSTIC_NOOP / archive**。原参照在已选集合内本来已等权，权重最大变化仅浮点噪声，NAV不变；停止该无效消融，不计新增策略探索。正式robust仍近窗负收益，进入观察位，不是强稳定winner。 原始数据、scorecard及相对上轮调整见本轮报告；历史定义不删除。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path5_fixedset_equal_20270101`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。下列为本轮诊断/补缺或未运行的恢复输入命令，不充作探索。复现前复制本轮脚本及冻结配置至新的唯一运行目录并调整输出路径，不覆盖冻结证据。HK新ID仅在隔离runner内存注册，不能直接传正式backtest入口。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270101_01/hk_fixedset.py original
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270101_01/hk_fixedset.py double
```

### 下一轮 focus 提示

`retest_confirmation`：最高优先仍逾期HK5真实失败突破退出联接。冻结当前v35和smoke，先用已有capture-selection把signal分位/entry/exit与随后5/10/20日收益、净股票贡献联接，检验质量确认是否只延迟入场而错过上涨。先实现无未来信号、同执行日期/数据截止/费用、NAV与贡献可加总，再做五窗一次确认；HK2同集合任务继续待办。 未实现候选先完成实现和验收，candidate_id=null，不编造命令。2020/2023 CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即禁止晋级；新机制的预登记支持条件未达到也不算支持。缺独立OOS/完整费用/容量最多观察，连续3轮无实质改善停止相邻扩参。

### Focus 候选池

- `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `retest_confirmation`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path5_pullback_continuation_monthly_smoke`；以此二者做明确机制诊断/参照，不授权邻值扫参。

证据：`results/research/iteration_20270101_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270101.md`。正式active/evict/archive新增均0；HK5无效干预仅归档本轮研究定义，不改正式弱观察位。

## 2027-01-01 本轮记录 · hkconnect_path6 · 20270101_01

### 上一轮候选与结果摘要

上轮状态NOT RUN，最后有效实跑2026-10-08。 上轮候选/参照`hkconnect_path6_lowvol_hold18_20261008` / `hkconnect_path6_large_liquid_core_monthly_smoke`，判定`NOT RUN`；关键证据与原待办：下一轮低波hold18对large_liquid_core冻结参照，做低波/大市值各自独立贡献及容量诊断，区分持有期与股票选择，不调hold邻值。 本轮 **RUN / reject**。中窗DD一好一坏，改善不足2pp，2023与2026收益下降且换手更高；未支持等权防守联合假设，停止该方向扩参。 原始数据、scorecard及相对上轮调整见本轮报告；历史定义不删除。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path6_fixedset_equal_20270101`、`hkconnect_path6_lowvol_hold18_20261008`。本轮真实隔离实跑。复现前复制本轮脚本及冻结配置至新的唯一运行目录并调整输出路径，不覆盖冻结证据。HK新ID仅在隔离runner内存注册，不能直接传正式backtest入口。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270101_01/hk_fixedset.py original
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270101_01/hk_fixedset.py double
```

### 下一轮 focus 提示

`lowvol_liquid_core`：固定集合等权2020 DD改善1.715pp，2023恶化0.649pp，2026收益-1.158pp且换手高，reject；停止等权比例搜索。 未实现候选先完成实现和验收，candidate_id=null，不编造命令。2020/2023 CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即禁止晋级；新机制的预登记支持条件未达到也不算支持。缺独立OOS/完整费用/容量最多观察，连续3轮无实质改善停止相邻扩参。

### Focus 候选池

- `large_liquid_core`：`hkconnect_path6_fixedset_equal_20270101`、`hkconnect_path6_lowvol_hold18_20261008`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `lowvol_liquid_core`：`hkconnect_path6_fixedset_equal_20270101`、`hkconnect_path6_lowvol_hold18_20261008`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `capacity_cost`：`hkconnect_path6_fixedset_equal_20270101`、`hkconnect_path6_lowvol_hold18_20261008`；以此二者做明确机制诊断/参照，不授权邻值扫参。

证据：`results/research/iteration_20270101_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270101.md`。正式active/evict/archive新增均0；HK5无效干预仅归档本轮研究定义，不改正式弱观察位。

## 2027-01-01 本轮记录 · hkconnect_path7 · 20270101_01

### 上一轮候选与结果摘要

上轮状态NOT RUN，最后有效实跑2026-12-30。 上轮候选/参照`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7` / `hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`，判定`NOT RUN`；关键证据与原待办：v7/v2五窗及净NAV确认完成，v7中窗收益代价-0.17/-1.46pp，2023 DD反而恶化0.84pp、2026改善3.74pp。keep_watch，不能泛化为各阶段均占优。下一轮先按年度/风险状态联接实际股票贡献，判断近窗低回撤是否仅特定资产驱动，不扫core比例。 本轮 **NOT RUN / NOT RUN**。本轮预算用于国产AI风险校准、A5事件与HK4/6配权结构，未实现该路径新机制；保留下一实现任务，不以同步充数。 原始数据、scorecard及相对上轮调整见本轮报告；历史定义不删除。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`。下列为本轮诊断/补缺或未运行的恢复输入命令，不充作探索。复现前复制本轮脚本及冻结配置至新的唯一运行目录并调整输出路径，不覆盖冻结证据。HK新ID仅在隔离runner内存注册，不能直接传正式backtest入口。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-31 --output-dir results/research/iteration_20261230_01/hk7_reproduction
```

### 下一轮 focus 提示

`biweekly_barbell`：v7/v2五窗及净NAV确认完成，v7中窗收益代价-0.17/-1.46pp，2023 DD反而恶化0.84pp、2026改善3.74pp。keep_watch，不能泛化为各阶段均占优。下一轮先按年度/风险状态联接实际股票贡献，判断近窗低回撤是否仅特定资产驱动，不扫core比例。 未实现候选先完成实现和验收，candidate_id=null，不编造命令。2020/2023 CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即禁止晋级；新机制的预登记支持条件未达到也不算支持。缺独立OOS/完整费用/容量最多观察，连续3轮无实质改善停止相邻扩参。

### Focus 候选池

- `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`；以此二者做明确机制诊断/参照，不授权邻值扫参。

证据：`results/research/iteration_20270101_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270101.md`。正式active/evict/archive新增均0；HK5无效干预仅归档本轮研究定义，不改正式弱观察位。

## 2027-01-01 本轮记录 · hkconnect_path8 · 20270101_01

### 上一轮候选与结果摘要

上轮状态NOT RUN，最后有效实跑2026-12-28。 上轮候选/参照`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2` / `hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`，判定`NOT RUN`；关键证据与原待办：只竞争2025/2026；下一轮固定top5现金关闭与top8防守，核验修复复权后真实收益和费用；数据修复同步不计探索，未做长窗不得进跨窗正式winner。 本轮 **NOT RUN / NOT RUN**。本轮预算用于国产AI风险校准、A5事件与HK4/6配权结构，未实现该路径新机制；保留下一实现任务，不以同步充数。 原始数据、scorecard及相对上轮调整见本轮报告；历史定义不删除。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`。下列为本轮诊断/补缺或未运行的恢复输入命令，不充作探索。复现前复制本轮脚本及冻结配置至新的唯一运行目录并调整输出路径，不覆盖冻结证据。HK新ID仅在隔离runner内存注册，不能直接传正式backtest入口。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-31 --sample-tags since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2,hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1
```

### 下一轮 focus 提示

`weekly_concentration`：只竞争2025/2026；下一轮固定top5现金关闭与top8防守，核验修复复权后真实收益和费用；数据修复同步不计探索，未做长窗不得进跨窗正式winner。 未实现候选先完成实现和验收，candidate_id=null，不编造命令。2020/2023 CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即禁止晋级；新机制的预登记支持条件未达到也不算支持。缺独立OOS/完整费用/容量最多观察，连续3轮无实质改善停止相邻扩参。

### Focus 候选池

- `short_window_momentum`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `weekly_concentration`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `biweekly_breakout`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `turnover_cost`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；以此二者做明确机制诊断/参照，不授权邻值扫参。

证据：`results/research/iteration_20270101_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270101.md`。正式active/evict/archive新增均0；HK5无效干预仅归档本轮研究定义，不改正式弱观察位。

## 2027-01-02 本轮记录 · hkconnect_path4 · 20270102_01

### 上一轮候选与结果摘要

上轮候选/参照`hkconnect_path4_fixedset_equal_20270101` / `hkconnect_path4_liquidity_momentum_biweekly_smoke`，状态RUN、判定keep_watch，证据`results/research/iteration_20270101_01/scorecard.json`。 本轮**NOT RUN / NOT RUN**。本轮优先三线新假设与逾期A3/HK5联接；未分配新机制回测，既有方向维持停止/待实现，不能用同步/旧窗口充配额。 同截止关键指标与差值见本轮scorecard；未跑不覆盖原结论。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path4_fixedset_equal_20270101`、`hkconnect_path4_liquidity_momentum_biweekly_smoke`。以下仅补缺或NOT RUN的精确恢复输入，不计新实验；复现前复制runner至新唯一目录并调整输出，保留本轮冻结证据；归档ID仅诊断，不恢复active。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270103_01/hk_fixedset.py original
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270103_01/hk_fixedset.py double
```

### 下一轮 focus 提示

`liquidity_momentum`：固定集合等权中窗CAGR仅+0.131/+0.110pp，2023 DD恶化1.032pp；2026+4.379pp仅keep_watch，未支持2pp防守门槛。不扫配权混合比例。 相比上轮：该路径本轮未推进，继续而非假称落实；下一轮按逾期排序。 未实现ID保持null。中窗CAGR下降>3pp、DD恶化>5pp或Sharpe下降>0.3不得promote，独立OOS/费用/容量缺失最多观察。

### Focus 候选池

- `quality_momentum`：`hkconnect_path4_fixedset_equal_20270101`、`hkconnect_path4_liquidity_momentum_biweekly_smoke`；只用于明确机制诊断，不授权邻值扩参。
- `liquidity_momentum`：`hkconnect_path4_fixedset_equal_20270101`、`hkconnect_path4_liquidity_momentum_biweekly_smoke`；只用于明确机制诊断，不授权邻值扩参。
- `ytd_guard`：`hkconnect_path4_fixedset_equal_20270101`、`hkconnect_path4_liquidity_momentum_biweekly_smoke`；只用于明确机制诊断，不授权邻值扩参。

证据：`results/research/iteration_20270102_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270102.md`。新增正式active/evict/archive均0；旧归档状态保持，历史快照保留。

## 2027-01-02 本轮记录 · hkconnect_path5 · 20270102_01

### 上一轮候选与结果摘要

上轮候选/参照`hkconnect_path5_fixedset_equal_20270101` / `hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`，状态DIAGNOSTIC_NOOP、判定archive，证据`results/research/iteration_20270101_01/scorecard.json`。 本轮**RUN / reject**。v35失败入场比例未稳定下降10pp；smoke的中窗DD恶化触护栏。v35更低DD不能证明质量确认有效，两个配置还同时改变敞口、只数、cap和买卖阈值。正式v35仍为观察位，不是强稳定winner。 同截止关键指标与差值见本轮scorecard；未跑不覆盖原结论。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path5_pullback_continuation_monthly_smoke`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`。以下本轮真实新假设/机制诊断实跑；复现前复制runner至新唯一目录并调整输出，保留本轮冻结证据；归档ID仅诊断，不恢复active。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270102_01/exit_diagnostic.py hkconnect
```

### 下一轮 focus 提示

`retest_confirmation`：停止“质量确认已有效”叙述。先实现v35保留全部信号分数/资格池/风险档位/cap/费用，仅取消选股保留状态的结构消融；真实当前持仓仍送交易引擎，不能把组合清空。预跑确认目标确有变化、无未来信息、NAV≤1e-6，再内存注册研究ID做五窗/双成本一次验证。此结构尚未实现，不给虚构ID命令。 相比上轮：兑现已承诺的退出/风险诊断，依据结果停止无效预测或扩参。 未实现ID保持null。中窗CAGR下降>3pp、DD恶化>5pp或Sharpe下降>0.3不得promote，独立OOS/费用/容量缺失最多观察。

### Focus 候选池

- `pullback_definition`：`hkconnect_path5_pullback_continuation_monthly_smoke`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`；只用于明确机制诊断，不授权邻值扩参。
- `retest_confirmation`：`hkconnect_path5_pullback_continuation_monthly_smoke`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`；只用于明确机制诊断，不授权邻值扩参。
- `pause_or_redesign`：`hkconnect_path5_pullback_continuation_monthly_smoke`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`；只用于明确机制诊断，不授权邻值扩参。

证据：`results/research/iteration_20270102_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270102.md`。新增正式active/evict/archive均0；旧归档状态保持，历史快照保留。

## 2027-01-02 本轮记录 · hkconnect_path6 · 20270102_01

### 上一轮候选与结果摘要

上轮候选/参照`hkconnect_path6_fixedset_equal_20270101` / `hkconnect_path6_lowvol_hold18_20261008`，状态RUN、判定reject，证据`results/research/iteration_20270101_01/scorecard.json`。 本轮**NOT RUN / NOT RUN**。本轮优先三线新假设与逾期A3/HK5联接；未分配新机制回测，既有方向维持停止/待实现，不能用同步/旧窗口充配额。 同截止关键指标与差值见本轮scorecard；未跑不覆盖原结论。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path6_fixedset_equal_20270101`、`hkconnect_path6_lowvol_hold18_20261008`。以下仅补缺或NOT RUN的精确恢复输入，不计新实验；复现前复制runner至新唯一目录并调整输出，保留本轮冻结证据；归档ID仅诊断，不恢复active。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270103_01/hk_fixedset.py original
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270103_01/hk_fixedset.py double
```

### 下一轮 focus 提示

`lowvol_liquid_core`：固定集合等权2020 DD改善1.715pp，2023恶化0.649pp，2026收益-1.158pp且换手高，reject；停止等权比例搜索。 相比上轮：该路径本轮未推进，继续而非假称落实；下一轮按逾期排序。 未实现ID保持null。中窗CAGR下降>3pp、DD恶化>5pp或Sharpe下降>0.3不得promote，独立OOS/费用/容量缺失最多观察。

### Focus 候选池

- `large_liquid_core`：`hkconnect_path6_fixedset_equal_20270101`、`hkconnect_path6_lowvol_hold18_20261008`；只用于明确机制诊断，不授权邻值扩参。
- `lowvol_liquid_core`：`hkconnect_path6_fixedset_equal_20270101`、`hkconnect_path6_lowvol_hold18_20261008`；只用于明确机制诊断，不授权邻值扩参。
- `capacity_cost`：`hkconnect_path6_fixedset_equal_20270101`、`hkconnect_path6_lowvol_hold18_20261008`；只用于明确机制诊断，不授权邻值扩参。

证据：`results/research/iteration_20270102_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270102.md`。新增正式active/evict/archive均0；旧归档状态保持，历史快照保留。

## 2027-01-02 本轮记录 · hkconnect_path7 · 20270102_01

### 上一轮候选与结果摘要

上轮候选/参照`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7` / `hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`，状态NOT RUN、判定NOT RUN，证据`results/research/iteration_20270101_01/scorecard.json`。 本轮**NOT RUN / NOT RUN**。本轮优先三线新假设与逾期A3/HK5联接；未分配新机制回测，既有方向维持停止/待实现，不能用同步/旧窗口充配额。 同截止关键指标与差值见本轮scorecard；未跑不覆盖原结论。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`。以下仅补缺或NOT RUN的精确恢复输入，不计新实验；复现前复制runner至新唯一目录并调整输出，保留本轮冻结证据；归档ID仅诊断，不恢复active。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --only-strategy-ids hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7,hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-31 --output-dir results/research/iteration_20261230_01/hk7_reproduction
```

### 下一轮 focus 提示

`biweekly_barbell`：v7/v2五窗及净NAV确认完成，v7中窗收益代价-0.17/-1.46pp，2023 DD反而恶化0.84pp、2026改善3.74pp。keep_watch，不能泛化为各阶段均占优。下一轮先按年度/风险状态联接实际股票贡献，判断近窗低回撤是否仅特定资产驱动，不扫core比例。 相比上轮：该路径本轮未推进，继续而非假称落实；下一轮按逾期排序。 未实现ID保持null。中窗CAGR下降>3pp、DD恶化>5pp或Sharpe下降>0.3不得promote，独立OOS/费用/容量缺失最多观察。

### Focus 候选池

- `barbell_sleeve_structure`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`；只用于明确机制诊断，不授权邻值扩参。
- `biweekly_barbell`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`；只用于明确机制诊断，不授权邻值扩参。
- `turnover_control`：`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`、`hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2`；只用于明确机制诊断，不授权邻值扩参。

证据：`results/research/iteration_20270102_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270102.md`。新增正式active/evict/archive均0；旧归档状态保持，历史快照保留。

## 2027-01-02 本轮记录 · hkconnect_path8 · 20270102_01

### 上一轮候选与结果摘要

上轮候选/参照`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2` / `hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`，状态NOT RUN、判定NOT RUN，证据`results/research/iteration_20270101_01/scorecard.json`。 本轮**NOT RUN / NOT RUN**。本轮优先三线新假设与逾期A3/HK5联接；未分配新机制回测，既有方向维持停止/待实现，不能用同步/旧窗口充配额。 同截止关键指标与差值见本轮scorecard；未跑不覆盖原结论。

### 本轮候选 ID 与命令

候选/参照：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`。以下仅补缺或NOT RUN的精确恢复输入，不计新实验；复现前复制runner至新唯一目录并调整输出，保留本轮冻结证据；归档ID仅诊断，不恢复active。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_hkconnect.py --end-date 2026-12-31 --sample-tags since_2025_01,since_2026_01 --only-strategy-ids hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2,hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1
```

### 下一轮 focus 提示

`weekly_concentration`：只竞争2025/2026；下一轮固定top5现金关闭与top8防守，核验修复复权后真实收益和费用；数据修复同步不计探索，未做长窗不得进跨窗正式winner。 相比上轮：该路径本轮未推进，继续而非假称落实；下一轮按逾期排序。 未实现ID保持null。中窗CAGR下降>3pp、DD恶化>5pp或Sharpe下降>0.3不得promote，独立OOS/费用/容量缺失最多观察。

### Focus 候选池

- `short_window_momentum`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；只用于明确机制诊断，不授权邻值扩参。
- `weekly_concentration`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；只用于明确机制诊断，不授权邻值扩参。
- `biweekly_breakout`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；只用于明确机制诊断，不授权邻值扩参。
- `turnover_cost`：`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`、`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`；只用于明确机制诊断，不授权邻值扩参。

证据：`results/research/iteration_20270102_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270102.md`。新增正式active/evict/archive均0；旧归档状态保持，历史快照保留。
