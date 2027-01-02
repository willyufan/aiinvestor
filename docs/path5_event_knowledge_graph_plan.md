# Path 5 事件知识图谱研究计划

## 2026-10-13T01:29:50.071355+08:00 ashare_path5

### 上一轮候选与结果摘要

上轮记录：[]；最近三轮证据见10/09、10/10、10/12 scorecard。当前参照 `ai_datacenter_power_grid_202607_v0`。

### 本轮候选 ID 与命令

v0冻结来源与成员；v1仅为完成来源、成本统一后的实现任务，未注册不写执行ID。

已实跑冻结篮子20/40/60D成熟度复核，仅keep_watch；不计新增。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_20261013.json
```

### 下一轮 focus 提示

v0冻结来源与成员；v1仅为完成来源、成本统一后的实现任务，未注册不写执行ID。

第一条可执行命令：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_20261013.json
```

### Focus 候选池

explore保留历史，active不扩张；reject/archive只作显式冻结诊断，不因rotation复活常规刷新。

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`, `ai_datacenter_power_grid_202607_v1`；仅在该focus有可证伪新证据时探索。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0`, `ai_datacenter_power_grid_202607_v1`；仅在该focus有可证伪新证据时探索。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0`, `ai_datacenter_power_grid_202607_v1`；仅在该focus有可证伪新证据时探索。
- `path4_comparison`：`ai_datacenter_power_grid_202607_v0`, `ai_datacenter_power_grid_202607_v1`；仅在该focus有可证伪新证据时探索。

证据：`results/research/a_share/research_iteration_scorecard_20261013.json`；未执行回放、历史复核和同步均不冒充新增。


## 2026-10-12T01:22:55.151898+08:00 A股 Path5（event knowledge graph）

### 上一轮候选与结果摘要

`ai_datacenter_power_grid_202607_v0` keep_watch。10/10未实跑的路径仍引用10/09历史证据，不计本轮实验。

### 本轮候选 ID 与命令

未新增/确认回测：60D仍不足且gross/net与Path4比较未统一，无新来源审计，不新增未经审计篮子。

候选设计：v0冻结来源与成员；v1仅为完成来源、成本统一后的实现任务，未注册不写执行ID。

冻结配置条件回放（本轮未执行；Path5为已执行事件成熟度复核）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_20261012.json
```

source_audited冻结六成员篮子：20D+11.70%、40D-0.60%、60D不足；与Path4 overlap/净成本口径不足以晋级，keep_watch。

正式window winner/robust/tracked身份未变；无新active/evict/archive，新HK仅隔离runner进程定义。历史快照保留。

### 下一轮 focus 提示

v0冻结来源与成员；v1仅为完成来源、成本统一后的实现任务，未注册不写执行ID。

下一轮第一条可执行命令（诊断或精确补缺；固定端点无新假设不重复回测）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_20261012.json
```

### Focus 候选池

explore保留历史/诊断定义；active/watchlist不增加。已reject配置仅作冻结归因对照，不能因轮换复活。

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`ai_datacenter_power_grid_202607_v1`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0`、`ai_datacenter_power_grid_202607_v1`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0`、`ai_datacenter_power_grid_202607_v1`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。
- `path4_comparison`：`ai_datacenter_power_grid_202607_v0`、`ai_datacenter_power_grid_202607_v1`；先验该focus的信号、目标或成本来源，只有新证据才确认结构变化。

证据：`results/research/a_share/research_iteration_scorecard_20261012.json`；历史阶段诊断单列，不计新回测。

## 2026-10-10T01:20:51.572988+08:00 A股 Path5（event knowledge graph）

### 上一轮候选与结果摘要

`ai_datacenter_power_grid_202607_v0` keep_watch。按真实scorecard判定；旧plan顶部的手动轮reject标签不覆盖10/09资金修复后结论。

### 本轮候选 ID 与命令

未实跑原因：没有新审计来源；60D仍不足，gross事件收益与Path4 net年化评价未统一，不新增未经审计篮子。 候选设计：v0保持冻结，v1为来源/成本统一后的待实现篮子，不写未注册ID回测命令。

条件确认命令（本轮未执行）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_next.json
```

### 下一轮 focus 提示

guard focus `frozen_candidate_audit`；v0保持冻结，v1为来源/成本统一后的待实现篮子，不写未注册ID回测命令。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_next.json
```

晋级禁止使用未齐窗口；固定端点无新假设不重复回测。无新active/evict/archive。

### Focus 候选池

两层口径：explore保留诊断定义，active/watchlist不增加。下列为具体冻结诊断对照；已reject配置仅作机制归因/成本敏感性基线，不能复活为新候选。未实现候选先做实现验收。

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`ai_datacenter_power_grid_202607_v1`；先验该focus的信号/状态/成本来源。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0`、`ai_datacenter_power_grid_202607_v1`；先验该focus的信号/状态/成本来源。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0`、`ai_datacenter_power_grid_202607_v1`；先验该focus的信号/状态/成本来源。
- `path4_comparison`：`ai_datacenter_power_grid_202607_v0`、`ai_datacenter_power_grid_202607_v1`；先验该focus的信号/状态/成本来源。

`ai_datacenter_power_grid_202607_v1`尚未实现，仅来源/成本统一后的设计；下一轮先审计来源、冻结事件日期和成员，未通过不执行v1。

## 2026-10-09 资金修复后机制确认 2026-10-09T02:49:05.774972+08:00

### 上一轮候选与结果摘要

- 冻结电力篮子20D+11.70%、40D-0.60%、60D不足，keep_watch；停止无新数据的重复复核。

### 本轮候选 ID 与命令

- 已审计v0仅成熟度复核，未新增篮子，不计新增；gross/net成本未统一，不晋级。
```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_20261009.json
```

### 下一轮 focus 提示与第一条命令

- ashare_path5 focus `frozen_candidate_audit`：60D未成熟、无新审计来源，因此无新篮子。仅在可用交易日达到60日时执行成熟度首命令；先实现gross/net统一费用、冻结v1来源和成员，验收后才创建新篮子。 当前正式身份保持；指标/详情更新；无新增active或evict。
```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_20261009.json
```

### Focus 候选池

旧扩参池保留为历史；本轮把各focus映射为两个具体冻结配置的机制/成本诊断对照，非继续相邻扩参。轮换时须先完成该focus的诊断验收；有新可证伪依据才设计下一项，不能为了配额复活reject。

- ashare_path5 `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`ai_datacenter_power_grid_202607_v1`；v1仅设计、待来源审计/冻结/成本验收，未实现，禁止写成执行ID。
- ashare_path5 `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0`、`ai_datacenter_power_grid_202607_v1`；v1仅设计、待来源审计/冻结/成本验收，未实现，禁止写成执行ID。
- ashare_path5 `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0`、`ai_datacenter_power_grid_202607_v1`；v1仅设计、待来源审计/冻结/成本验收，未实现，禁止写成执行ID。
- ashare_path5 `path4_comparison`：`ai_datacenter_power_grid_202607_v0`、`ai_datacenter_power_grid_202607_v1`；v1仅设计、待来源审计/冻结/成本验收，未实现，禁止写成执行ID。

证据与收轮反思见本轮报告和scorecard。

## 2026-10-08 手动反思轮：机制诊断与停止无效扩参

### 上一轮候选与结果摘要

- A股 Path5：冻结事件20D强/40D负/60D不足，停止重复单事件复核作为新实验。旧首命令取消/延后，原因是需要区分机制和执行混杂。

### 本轮候选 ID 与命令

- Path5无新增已审计事件，实跑现有冻结篮子成熟度复核，不计新增；见本轮独立scorecard.event_scorecard。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_20261008_manual.json
```


### 下一轮 focus 提示与第一条命令

- A股 Path5：先执行机制/资金/成本归因，停止无依据的相邻扩参；任何新ID先实现并预登记支持/证伪条件。

```sh
.venv/bin/python -c "import json; d=json.load(open('results/research/a_share/research_iteration_event_20261008_manual.json')); print(d['portfolio_returns']['60']); print(d['notes'])"
```

### Focus 候选池

既有focus池保留；本轮追加的是已实现的诊断对照池，不宣称诊断命令是新增回测。

- event_basket_registry：`ai_datacenter_power_grid_202607_v0`冻结复核；`ai_datacenter_power_grid_202607_v1`待审计/冻结设计，不是可执行回测ID；没有新来源证据前不创建篮子。

反思与证据见 `docs/research_iteration_20261008.md` 手动轮与 `results/research/a_share/research_iteration_scorecard_20261008_manual.json`；新增预算12、coverage另计、正式身份冻结。


## 2026-10-08 迭代：12个真实新参数实验

### 上一轮候选与结果摘要

- ashare_path5：已审计电力篮子20D +11.70%、40D -0.60%、60D不足，keep_watch。上轮完整指标见 research_iteration_scorecard_20261007.json。

### 本轮候选 ID 与命令

- `ai_datacenter_power_grid_202607_v0`，source_audited冻结输入，20/40/60D；40D转负，60D样本不足；单事件缺完整CAGR/Sharpe/MaxDD/换手口径，不能晋级。

- 假设：20D强势延续到40/60D，40D转负与60D不足未支持假设；keep_watch。未新建事件篮子：无新增已审计事件，不能把待审计设计作为有效实验。

```sh

AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_20261008.json

```

- 当前registry active 1、pending audit 0；原事件来源与成分冻结。kb-web复用9/16 earnings快照30记录，哈希/PIT通过，0新MCP/0新credits；没有新可证伪数据假设，不调用叙述工具填造因子。

- Path2 blocking 592/832需优先精确增量修复，故预算按规则回落到12（A股5/HK7），未达常规24–36；补缺20-ID与既有事件复核另计。全部12目标path都有review/设计/首命令，Path5只复核已审计篮子。

- explore保留历史定义；A股active不扩张，HK新增前按五窗最差minCAGR各淘汰1个；本轮reject退出刷新、历史不删。

### 下一轮 focus 与第一条命令

- event_basket_registry优先审计v1设计；在来源冻结前只执行现有篮子命令：

```sh

AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_next.json

```

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0 --horizons 20,40,60`、`ai_datacenter_power_grid_202607_v0 --horizons 5,10,20`，均须保持已审计冻结输入。
- `path4_comparison`：`ai_datacenter_power_grid_202607_v0__compare_path4_robust`、`ai_datacenter_power_grid_202607_v0__compare_path4_2023_winner`；两项比较设计分别以当前robust `core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn` 与2023窗口winner `core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn` 为参照，复核overlap及同事件收益，不新建未经审计篮子。

- 同事件日起止日比较：20D/40D见scorecard；事件篮子是未扣成本收益、Path4是净收益，不能据此promote。

## 2026-10-07 迭代：12个新参数与15个首次形态确认

### 上一轮候选与结果摘要

- ashare_path5 上轮：事件电力篮子20D +11.70%、40D -0.60%、60D不足，keep_watch。上一轮细项见 research_iteration_scorecard_20261006.json。

### 本轮候选 ID 与命令

- 已审计冻结 `ai_datacenter_power_grid_202607_v0`（source_audited），horizons 20/40/60；20D +11.70%、40D -0.60%、60D仍不足，keep_watch。单事件缺完整策略指标，事件gross与Path4 net不等成本口径，不做promote。

- 已执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_20261007.json`。

- 假设：20D强势延续至40/60D；40D转负与60D不足不支持持续性。kb-web无新可证伪数据假设，复用9月16日快照30条记录、0新增调用/credits。

- 因Path2覆盖阻断618/832，将本轮竞争预算收缩至12个新参数+15个首次形态确认+1历史复核（A股14/HK14）；20补缺IDs、参照与事件复核另计。新参数与既有探索形态分开计数，补缺/历史复核不计有效新增；判定和身份变化以本轮scorecard为准。

- explore universe保留定义和历史；active/watch按本轮判定管理，reject/归档记录详见本轮scorecard；保留定义与历史，不扩大active池。

- 正式身份变化：[]；其余window winner/robust/tracked身份未变。

### 下一轮 focus 与第一条命令

- Path5 等待60D成熟、冻结来源不变；首命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_datacenter_power_grid_202607_v0 --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_next.json`。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0 --horizons 20,40,60`、`ai_datacenter_power_grid_202607_v0 --horizons 5,10,20`，均须保持已审计冻结输入。
- `path4_comparison`：`ai_datacenter_power_grid_202607_v0__compare_path4_robust`、`ai_datacenter_power_grid_202607_v0__compare_path4_2023_winner`；两项比较设计分别以当前robust `core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn` 与2023窗口winner `core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn` 为参照，复核overlap及同事件收益，不新建未经审计篮子。

- 同事件日起止日比较：20D/40D见scorecard；事件篮子是未扣成本收益、Path4是净收益，不能据此promote。

## 2026-10-06 迭代：2个新参数与18个形态确认

### 上一轮候选与结果摘要

- ashare_path5 上轮：事件电力篮子20D +11.70%、40D -0.60%、60D不足，keep_watch。上一轮细项见 research_iteration_scorecard_20261005.json。

### 本轮候选 ID 与命令

- 已审计冻结 `ai_datacenter_power_grid_202607_v0`（source_audited），horizons 20/40/60；20D +11.70%、40D -0.60%、60D仍不足，keep_watch。单事件缺完整策略指标，事件gross与Path4 net不等成本口径，不做promote。

- 已执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_20261006.json`。

- 假设：20D强势延续至40/60D；40D转负与60D不足不支持持续性。kb-web无新可证伪数据假设，复用9/16快照、0新增调用/credits。

- 因Path2覆盖阻断642/832，将本轮竞争预算收缩至2个新参数+18个确认（A股10/HK10，其中4已有近期scorecard）；20补缺IDs、参照与事件复核另计。新参数与既有探索形态分开计数，补缺/历史复核不计有效新增；判定和身份变化以本轮scorecard为准。

- explore universe保留定义和历史；active/watch按本轮判定管理，reject/归档记录详见本轮scorecard；保留定义与历史，不扩大active池。

- 正式身份变化：[]；其余window winner/robust/tracked身份未变。

### 下一轮 focus 与第一条命令

- Path5 等待60D成熟、冻结来源不变；首命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_datacenter_power_grid_202607_v0 --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_next.json`。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0 --horizons 20,40,60`、`ai_datacenter_power_grid_202607_v0 --horizons 5,10,20`，均须保持已审计冻结输入。
- `path4_comparison`：`ai_datacenter_power_grid_202607_v0__compare_path4_robust`、`ai_datacenter_power_grid_202607_v0__compare_path4_2023_winner`；两项比较设计分别以当前robust `core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn` 与2023窗口winner `core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn` 为参照，复核overlap及同事件收益，不新建未经审计篮子。

- 同事件日起止日比较：20D/40D见scorecard；事件篮子是未扣成本收益、Path4是净收益，不能据此promote。

## 2026-10-05 迭代：12个单参数挑战与18个历史确认

### 上一轮候选与结果摘要

- ashare_path5 上轮：事件电力篮子20D +11.70%、40D -0.60%、60D不足，keep_watch。上一轮细项见 research_iteration_scorecard_20261004.json。

### 本轮候选 ID 与命令

- 已审计冻结 `ai_datacenter_power_grid_202607_v0`（source_audited），horizons 20/40/60；20D +11.70%、40D -0.60%、60D仍不足，keep_watch。单事件缺完整策略指标，事件gross与Path4 net不等成本口径，不做promote。

- 已执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_20261005.json`。

- 假设：20D强势延续至40/60D；40D转负与60D不足不支持持续性。kb-web无新可证伪数据假设，复用9/16快照、0新增调用/credits。

- 因667个coverage缺口将新增预算收缩为12个strategy/base IDs；另18个历史确认、20个补缺IDs和事件复核均不计有效新增。reject停止同形扩参；新HK reject移出active保留历史；HK Path2 entry09通过相邻验证，正式接替robust及2026观察窗口；其它新形态未晋级。

- explore universe保留定义和历史；active/watch按本轮判定管理，18个reject IDs退出刷新，未新增archive判定。

- 正式身份变化：[]；其余window winner/robust/tracked身份未变。

### 下一轮 focus 与第一条命令

- Path5 等待60D成熟、冻结来源不变；首命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_datacenter_power_grid_202607_v0 --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_next.json`。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0 --horizons 20,40,60`、`ai_datacenter_power_grid_202607_v0 --horizons 5,10,20`，均须保持已审计冻结输入。
- `path4_comparison`：`ai_datacenter_power_grid_202607_v0__compare_path4_robust`、`ai_datacenter_power_grid_202607_v0__compare_path4_2023_winner`；两项比较设计分别以当前robust `core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn` 与2023窗口winner `core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn` 为参照，复核overlap及同事件收益，不新建未经审计篮子。

- 同事件日起止日比较：20D/40D见scorecard；事件篮子是未扣成本收益、Path4是净收益，不能据此promote。

## 2026-10-04 迭代：12个单参数挑战与16个历史确认

### 上一轮候选与结果摘要

- ashare_path5 上轮：事件电力篮子20D +11.70%、40D -0.60%、60D不足，keep_watch。上一轮细项见 research_iteration_scorecard_20261003.json。

### 本轮候选 ID 与命令

- 已审计冻结 `ai_datacenter_power_grid_202607_v0`（source_audited），horizons 20/40/60；20D +11.70%、40D -0.60%、60D仍不足，keep_watch。单事件缺完整策略指标，事件gross与Path4 net不等成本口径，不做promote。

- 已执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_20261004.json`。

- 假设：20D强势延续至40/60D；40D转负与60D不足不支持持续性。kb-web无新可证伪数据假设，复用9/16快照、0新增调用/credits。

- 新增预算收缩为12个strategy/base IDs；另16个历史确认、20个补缺IDs和事件复核均不计有效新增。reject停止同形扩参；新HK reject移出active保留历史；无正式晋级。

### 下一轮 focus 与第一条命令

- Path5 等待60D成熟、冻结来源不变；首命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_datacenter_power_grid_202607_v0 --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_next.json`。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0 --horizons 20,40,60`、`ai_datacenter_power_grid_202607_v0 --horizons 5,10,20`，均须保持已审计冻结输入。
- `path4_comparison`：该篮子对 Path4 `capacity_v2`、对 `risk_control_v5` 的持仓 overlap 与同期收益比较。

- 同事件日起止日比较：20D/40D见scorecard；事件篮子是未扣成本收益、Path4是净收益，不能据此promote。

## 2026-10-03 迭代：12个新参数与12个历史复核五窗竞争与精确补缺

### 上一轮候选与结果摘要

- ashare_path5 上次实跑 `ai_datacenter_power_grid_202607_v0` 判 `keep_watch`；逐窗指标见 `research_iteration_scorecard_20260929.json`。

### 本轮候选 ID 与命令

- 已执行冻结 `ai_datacenter_power_grid_202607_v0`，审计 `source_audited`，20/40/60D、五sample tags；输出 `results/research/a_share/research_iteration_event_20261003.json`。20D +11.70%、40D -0.60%、60D仅51交易日，keep_watch。

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/research_iteration_event_20261003.json`。

- 假设：事件强势能否持续40/60D并超过Path4同期；40D转负、60D不足，不支持持续性。单事件缺完整CAGR/Sharpe/MaxDD/换手策略口径；scorecard只报可核实同horizon收益与差值，绝不猜指标。

- 本轮只确认现有explore候选，新增12个参数变体；先移出弱候选、结果拒绝后移出新增变体，历史快照保留。HK归档3个旧候选，A股另归档1个逾30交易日未刷新的弱候选。判定全集见 `results/research/a_share/research_iteration_scorecard_20261003.json`。

### 下一轮 focus 与第一条命令

- 继续按 guard recommended_focus 与下列候选池取样；五窗同端点比较 CAGR、Sharpe、MaxDD、换手和成本。未实跑原因已记于本轮候选段。
- path5_event_knowledge_graph 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260930.json`。

- ashare_path5 下一轮focus：`event_basket_registry`，按下面双候选池取用；优先未拒绝候选。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0 --horizons 20,40,60`、`ai_datacenter_power_grid_202607_v0 --horizons 5,10,20`，均须保持已审计冻结输入。
- `path4_comparison`：该篮子对 Path4 `capacity_v2`、对 `risk_control_v5` 的持仓 overlap 与同期收益比较。

- 同事件日起止日比较：20D/40D见scorecard；事件篮子是未扣成本收益、Path4是净收益，不能据此promote。

## 2026-10-02 迭代：2026-09-30 同端点竞争与覆盖

### 上一轮候选与结果摘要

- 上轮冻结电力事件篮子 20D +11.70%、40D -0.60%、60D 样本不足，keep_watch。本轮 registry/candidates 巡检仍以已审计冻结篮子为入口；Path2 覆盖补缺占主要预算，未把事件线索误作有效策略。

### 本轮候选 ID 与命令

- 本轮未实跑：60D 尚未成熟、Path2 阻断补缺占预算；下轮按已冻结篮子 20/40/60D 对 Path4 参考策略复核，不改审计状态。

### 下一轮 focus 与第一条命令

- 继续按 guard recommended_focus 与下列候选池取样；五窗同端点比较 CAGR、Sharpe、MaxDD、换手和成本。未实跑原因已记于本轮候选段。
- path5_event_knowledge_graph 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260930.json`。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0` 的 20/40/60D、同篮子的 5/10/20D，均须保持已审计冻结输入。
- `path4_comparison`：该篮子对 Path4 `capacity_v2`、对 `risk_control_v5` 的持仓 overlap 与同期收益比较。

## 2026-10-01 迭代：2026-09-30 同端点竞争与覆盖

### 上一轮候选与结果摘要

- 已审计冻结电力事件篮子上轮 20D +11.70%、40D -0.60%，60D 仅49个可用交易日；keep_watch，未达到同 horizon 晋级条件。
- 本轮检查 registry/candidates：5个篮子、1个 active、34个候选、10个 frozen、pending_audit_count=0。既有冻结篮子因60D尚不成熟且 Path2 补缺占主要预算未复跑，保持 `keep_watch`。kb-web MCP 未暴露，隔离 pilot 阻断，不导入未经审计的自然语言证据。

### 本轮候选 ID 与命令

- 本轮未实跑原因：Path2 blocking 首批20-ID四窗补缺占主要预算；保留以下具体候选，不把巡检计为竞争。

### 下一轮 focus 与第一条命令

- 按 guard recommended_focus 选取下列候选，同端点五窗口比较 CAGR、Sharpe、MaxDD、换手与成本。
- path5_event_knowledge_graph 第一条完整增量命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260930.json`。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0` 的 20/40/60D、同篮子的 5/10/20D，均须保持已审计冻结输入。
- `path4_comparison`：该篮子对 Path4 `capacity_v2`、对 `risk_control_v5` 的持仓 overlap 与同期收益比较。

## 2026-09-29 迭代：同端点补缺与跨市场确认

### 上一轮候选与结果摘要

- ashare_path5 上轮已审计冻结篮子 20D +11.70%、40D -0.60%、60D不足，`keep_watch`。
- 本轮冻结篮子复核：20D +11.70%、40D -0.60%、60D仍不足；与当前Path4 robust事件前持仓重合0/6，`keep_watch`；事件篮子不混入五窗口 winner。

### 本轮候选 ID 与命令

- Path4参考仅有月度权益点；事件20/40D与Path4同周期收益暂无法精确比较，保留缺口，不将持仓重合0/6解释为收益优势。
- 本轮实际复核命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_robust_20260929.json`。
- ashare_path5 已确认 `ai_datacenter_power_grid_202607_v0`；审计 `source_audited`，horizon 20/40/60D；命令按下方同篮子增量复核，结果 `results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_robust_20260929.json`。

### 下一轮 focus 与第一条命令

- 下一轮第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260930.json`。
  候选 `ai_datacenter_power_grid_202607_v0`；预期检验轮换 focus 对中窗收益、回撤与换手的改善。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0` 的 20/40/60D、同篮子的 5/10/20D，均须保持已审计冻结输入。
- `path4_comparison`：该篮子对 Path4 `capacity_v2`、对 `risk_control_v5` 的持仓 overlap 与同期收益比较。


## 2026-09-28 迭代：Path2 补缺与五窗口候选确认

### 上一轮候选与结果摘要

- ashare_path5：上一轮 `ai_datacenter_power_grid_202607_v0` 对 `core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2` 判 `keep_watch`；2020/2023 CAGR 差 缺口/缺口，MaxDD 差 缺口/缺口。
- 本轮未实跑：事件篮子及行情端点未增加、60D 仍不成熟；优先完成 Path2 blocking 补缺；沿上一轮 focus 池保留具体候选，不以旧窗口结果晋级。

### 本轮候选 ID 与命令

- ashare_path5 待跑候选 `ai_datacenter_power_grid_202607_v0`（已审计冻结篮子，20/40/60D）；本轮未实跑原因见上一节，下一节保留完整增量命令。

### 下一轮 focus 与第一条命令

- ashare_path5 `event_basket_registry` 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260927.json`。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0` 的 20/40/60D、同篮子的 5/10/20D，均须保持已审计冻结输入。
- `path4_comparison`：该篮子对 Path4 `capacity_v2`、对 `risk_control_v5` 的持仓 overlap 与同期收益比较。


## 2026-09-27 迭代：12 条路径覆盖及增量竞争

### 上一轮候选与结果摘要

- 上一轮结果见 `results/research/a_share/research_iteration_scorecard_20260926.json`；本轮五窗口竞争卡见 `results/research/a_share/research_iteration_scorecard_20260927.json`。
- 冻结电力事件篮子沿用上一轮 20D +11.70%、40D -0.60%、60D 尚未成熟的观察结论；本轮未取得新事件终点。

### 本轮候选 ID 与命令

- 本轮已复核：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260927.json`。冻结来源已审计；只作事件窗口复核，不计新增策略实验。

### 下一轮 focus 与第一条命令

- 第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260927.json`。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0` 的 20/40/60D、同篮子的 5/10/20D，均须保持已审计冻结输入。
- `path4_comparison`：该篮子对 Path4 `capacity_v2`、对 `risk_control_v5` 的持仓 overlap 与同期收益比较。

## 2026-09-26 迭代：A股2026-09-24／沪港通2026-09-25端点的策略竞争与覆盖

### 上一轮候选与结果摘要

- 上一轮结果参见 `results/research/a_share/research_iteration_scorecard_20260925.json`；本轮按同窗口参照复核。
- 本轮完整 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260926.json`；无 evict/archive，reject 变体停止同形扩参。
- 冻结篮子来源已审计；60日样本未成熟，不与 Path1-4 winner 混排。
- 与 Path4 `capacity_v2` 在事件日前的持仓重合为 0/6；20 日正收益不能归因为 Path4 同期选股重合。
- `ai_datacenter_power_grid_202607_v0` 对 `core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2`：`keep_watch`；20日等权+11.70%、40日等权-0.60%、60日未成熟。20日等权+11.70%、40日等权-0.60%，60日样本不足；五窗口年化指标不适用于单次事件篮子。

### 本轮候选 ID 与命令

- 本轮已审计冻结篮子实跑：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260926.json`。

### 下一轮 focus 与第一条命令

- `event_basket_registry`：等待60日窗口成熟后确认，下一篮子需先审计来源；第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260927.json`。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0` 的 20/40/60D、同篮子的 5/10/20D，均须保持已审计冻结输入。
- `path4_comparison`：该篮子对 Path4 `capacity_v2`、对 `risk_control_v5` 的持仓 overlap 与同期收益比较。

## 2026-09-25 迭代：2026-09-24 端点的策略竞争与覆盖

### 上一轮候选与结果摘要

- 上一轮已审计冻结电力篮子 20D +11.70%、40D -0.60%、60D 不足，keep_watch。
- `ai_datacenter_power_grid_202607_v0`：`keep_watch`；20D +11.70%、40D -0.60%、60D 仅48个交易日，Path4 overlap 0/6。事件 horizon 不产生五窗口 CAGR/Sharpe/MaxDD/换手，待成熟后复核。
- 仅 1 个 active、5 个总篮子，pending audit=0；已审计冻结 6 只成分未改动，未把 pending 线索用于交易。
- 本轮各新增/确认候选的完整五窗口 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260925.json`；无 evict/archive，未以单一短窗 CAGR 晋级。

### 本轮候选 ID 与命令

- 本轮执行：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260925.json`。

### 下一轮 focus 与第一条命令

- `event_basket_registry`：第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_next.json`。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0` 的 20/40/60D、同篮子的 5/10/20D，均须保持已审计冻结输入。
- `path4_comparison`：该篮子对 Path4 `capacity_v2`、对 `risk_control_v5` 的持仓 overlap 与同期收益比较。


## 2026-09-24 迭代：2026-09-23 端点的覆盖与候选竞争

### 上一轮候选与结果摘要

- 电力篮子上轮 20D +11.70%、40D -0.60%、60D 不足，keep_watch。
- 已审计冻结篮子 `ai_datacenter_power_grid_202607_v0`（`source_audited`）复跑 20/40/60D：等权 +11.70%/-0.60%/insufficient，60D 仅 47 个交易日；Path4 overlap 0/6，`keep_watch`。事件 horizon 不等同五窗口 CAGR/Sharpe，未作 promote，无新篮子。

### 本轮候选 ID 与命令

- 已复跑：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260924.json`。
- 输出仅为事件 horizon 复核，不把待审计线索纳入回测，也不与 Path1–4 winner 混算。

### 下一轮 focus 与第一条命令

- `path4_comparison`：待 60D 数据成熟后第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_next.json`；先核验可用交易日。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0` 的 20/40/60D、同篮子的 5/10/20D，均须保持已审计冻结输入。
- `path4_comparison`：该篮子对 Path4 `capacity_v2`、对 `risk_control_v5` 的持仓 overlap 与同期收益比较。


## 2026-09-21 迭代：已审计篮子等待 60D 成熟

### 上一轮候选与结果摘要

- 上轮 `ai_datacenter_power_grid_202607_v0`（`source_audited`、冻结）20D 等权/seed 为 +11.70%/+11.67%，40D 为 -0.60%/-0.53%，60D 样本不足，与 Path4 capacity-v2 overlap 0/6，`keep_watch`。本轮交易端点仍为 2026-09-18，重复运行不会增加 horizon，故只巡检 registry：5 篮子中 1 个 active、4 个 archive、pending audit=0；不把事件短窗结果混算为正式 CAGR，无 winner/tracked 变化。

### 本轮候选 ID 与命令

- 本轮设计仍为已审计冻结篮子对 Path4 capacity-v2 的 20/40/60D 检验；因无新交易数据未重跑。下次数据增长后的完整命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260922.json`。新来源线索先做来源审计并冻结 event date/members，不能直接进入交易入口。

### 下一轮 focus 与第一条命令

- `path4_comparison`：新交易端点可用时先执行上面命令；60D 未成熟前继续 `keep_watch`，若仍不足则记录交易日数与 Path4 持仓 overlap。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v1`、`high_speed_pcb_copper_clad_server_20260624_v1`（均为待审计设计 ID，不能回测）。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0` 现有成分与权重复核、`high_speed_pcb_copper_clad_server_20260624_v0` 历史来源复核（后者 archive_only）。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0` 的 20/40/60D、同篮子的 5/10/20D，均须保持已审计冻结输入。
- `path4_comparison`：该篮子对 Path4 `capacity_v2`、对 `risk_control_v5` 的持仓 overlap 与同期收益比较。

## 2026-09-20 迭代：冻结电力篮子仍未成熟

### 上一轮候选与结果摘要

- 上轮 20D 等权/seed 为 +11.70%/+11.67%、40D 为 -0.60%/-0.53%，60D 不足。本轮对已审计冻结篮子 `ai_datacenter_power_grid_202607_v0` 复核，数值未变，60D 仍 insufficient_data；与 Path4 capacity-v2 overlap 0/6，keep_watch，不是跨窗口 winner。pending audit=0，无新增事件篮子和 evict。

### 本轮候选 ID 与命令

- `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260920.json`。审计状态 approved/source_audited；比较仅事件收益与持仓 overlap，不混算年化 scorecard。

### 下一轮 focus 与第一条命令

- `path4_comparison`：等待 60D 满足样本；首命令同上并把 `--output-json` 改为 `..._20260921.json`，仅在新交易数据可用后执行。kb-web 因本次无扣费元数据暂停追加调用，当前响应不作为事件前信号。

### Focus 候选池

- `path4_comparison`：该篮子对 capacity-v2、对 risk-control-v5；`event_backtest_entry`：该篮子 20/40/60D、5/10/20D；`frozen_candidate_audit`：6只成分来源、冻结权重。

## 2026-09-19 迭代：数据中心电力篮子 60D 仍未成熟（端点 2026-09-18）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `ai_datacenter_power_grid_202607_v0` 的 20D 等权/seed 为 `+11.70%/+11.67%`，40D 为 `-0.60%/-0.53%`，60D 仍 `insufficient_data`；与 Path4 capacity-v2 overlap `0/6`，判 `keep_watch`。

### 本轮候选 ID 与命令

- `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260919.json`。

### 下一轮 focus 与第一条命令

- `path4_comparison` 继续等待 60D 成熟；下一轮以新端点重复同一命令并写独立输出，成熟前不新增同主题篮子、不 promote。

### Focus 候选池

- `path4_comparison`：数据中心电力篮子 vs capacity-v2、vs risk-control-v5；`event_backtest_entry`：同篮子 20/40/60、5/10/20；`frozen_candidate_audit`：当前 6 票来源与权重复核。

## 2026-09-18 迭代：数据中心电力篮子 40D 回落（端点 2026-09-17）

### 上一轮候选与结果摘要

- `ai_datacenter_power_grid_202607_v0` 的 20D 等权/seed 为 `+11.70%/+11.67%`，40D 为 `-0.60%/-0.53%`，60D 尚未成熟；与 Path4 capacity-v2 持仓重叠 `0/6`，判 `keep_watch`。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_datacenter_power_grid_202607_v0 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260918.json`。

### 下一轮 focus 与第一条命令

- 按 `path4_comparison` 等待 60D 成熟；在成熟前不新增同主题篮子。
- 第一条命令同上，端点推进后重跑并保留独立输出文件。

### Focus 候选池

- `path4_comparison`：数据中心电力/储能篮子对 capacity-v2；仅在 60D 成熟后决定归档或继续观察。

## 2026-09-17 手动追加：20日强、40日回吐，60日仍未成熟（端点 2026-09-16）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `ai_datacenter_power_grid_202607_v0` 的20日等权/seed收益为 `+11.70%/+11.67%`，40日为 `-0.60%/-0.53%`，60日仅42个交易日；与 Path4 capacity-v2 重叠 `0%`。独立性成立但持续性未确认，判 `keep_watch`，不进入 Path1-4 winner 体系。

### 本轮候选 ID 与命令

- 审计状态 `approved/source_audited`；horizon `20/40/60`；Path4 参照 `core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260917_manual.json`。

### 下一轮 focus 与第一条命令

- `event_backtest_entry` 等满60个交易日后复跑同一冻结篮子；成熟前不新增同主题篮子、不 promote。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `event_backtest_entry`：同篮子20/40/60复核、5/10/20诊断；`path4_comparison`：capacity-v2 overlap、current winner overlap。
- `frozen_candidate_audit`：6票来源复核、权重审计；`event_basket_registry`：当前 active basket、审计候选备用篮子。pending audit 为0。

## 2026-09-17 迭代：60D 仍未成熟，40D 持续为负（端点 2026-09-16）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `ai_datacenter_power_grid_202607_v0` 的 20D 等权/seed 收益仍为 `11.70%/11.67%`，40D 为 `-0.60%/-0.53%`，60D 只有 42 个可用交易日；与 Path4 capacity-v2 overlap `0/6`。
- 持续性假设仍未获支持，判 `keep_watch`；事件日、成分和来源继续冻结，60D 未成熟前不 promote，也暂不 archive。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260917.json`。

### 下一轮 focus 与第一条命令

- guard focus 为 `event_backtest_entry`；继续等待 60D 成熟。若 60D 仍非正，则 archive 该 active basket，不以 20D 爆发延长生命周期。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `event_backtest_entry`：power-grid 20/40/60D、5/10/20D；`frozen_candidate_audit`：power-grid 六股冻结篮子、四只 coverage-watch。
- `path4_comparison`：capacity-v2、signal-quality-v4；`event_basket_registry`：power-grid active、AI 眼镜 archive 历史。

## 2026-09-16 迭代：40D 仍转负，60D 差 19 个交易日（端点 2026-09-15）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `ai_datacenter_power_grid_202607_v0` 的 20D 等权/seed 收益为 `11.70%/11.67%`，40D 为 `-0.60%/-0.53%`，60D 只有 41 个可用交易日；与 Path4 capacity-v2 overlap `0/6`。
- 持续性假设尚未获支持，继续 `keep_watch`；事件日、成分和来源保持冻结，不改 winner/robust/tracked，暂不 archive。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260916.json`。

### 下一轮 focus 与第一条命令

- guard focus 为 `event_backtest_entry`；继续等待 60D 成熟。若 60D 仍非正，则 archive 该 active basket，不用 20D 爆发延长生命周期。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `event_backtest_entry`：power-grid 20/40/60D、5/10/20D；`frozen_candidate_audit`：power-grid 六股冻结篮子、四只 coverage-watch。
- `path4_comparison`：capacity-v2、signal-quality-v4；`event_basket_registry`：power-grid active、AI 眼镜 archive 历史。

## 2026-09-15 迭代：电力篮子 40D 首次成熟后回落（端点 2026-09-14）

### 上一轮候选与结果摘要

- 上轮 40D 仅差一日。本轮已审计冻结篮子 `ai_datacenter_power_grid_202607_v0` 首次形成成熟 40D：20D 等权/seed 收益仍为 `11.70%/11.67%`，40D 回落至 `-0.60%/-0.53%`，60D 尚未成熟；与 Path4 capacity-v2 overlap `0/6`。
- 连续 CAGR/Sharpe/MaxDD/turnover 不适用，成熟 40D 未支持持续性假设，暂判 `keep_watch`；等 60D 后做最终去留，不改变 winner/robust/tracked。

### 本轮候选 ID 与命令

- 篮子 ID `ai_datacenter_power_grid_202607_v0`；参照 `core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260915.json`。

### 下一轮 focus 与第一条命令

- guard focus 为 `event_backtest_entry`；保持事件日和成分冻结，等待 60D 成熟。若 60D 仍非正，则 archive 此 active basket，不以 20D 爆发继续留存。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `event_backtest_entry`：power-grid 20/40/60D、5/10/20D；`frozen_candidate_audit`：power-grid 六股冻结篮子、四只 coverage-watch。
- `path4_comparison`：capacity-v2、signal-quality-v4；`event_basket_registry`：power-grid active、AI眼镜 archive 历史。

## 2026-09-14 迭代：AI 数据中心电力篮子20日转正，长 horizon 未成熟（端点 2026-09-11）

### 上一轮候选与结果摘要

- 上轮 AI 电源与液冷篮子继续观察。本轮改用已审计并冻结的 `ai_datacenter_power_grid_202607_v0`：20D 等权/seed 收益 `11.70%/11.67%`；40D/60D 仍只有 39 个交易日，数据不足。
- 与 Path4 capacity-v2 的事件日前持仓 overlap 为 `0/6`；因成熟窗口不足判 `keep_watch`，不变更任何 winner/robust/tracked 身份。

### 本轮候选 ID 与命令

- 篮子 ID `ai_datacenter_power_grid_202607_v0`，参照 `core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260914.json`。

### 下一轮 focus 与第一条命令

- guard focus 为 `frozen_candidate_audit`；等新交易日数据后复跑同一冻结篮子，重点判断 40D 是否成熟，不改篮子成分或事件日。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`；`path4_overlap`：capacity-v2、risk-control-v5。
- `source_audit`：AI 数据中心电力事件篮子、AI 电源与液冷事件篮子；均只使用已审计来源与冻结成分。

## 2026-09-13 迭代：周末端点使 40D 仍未成熟（端点 2026-09-11）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `ai_datacenter_power_grid_202607_v0` 再确认：20D 等权/seed 收益 `11.70%/11.67%`，40/60D 仍 `insufficient_data`，只有 39 个后续交易日；与 Path4 capacity-v2 overlap `0/6`。
- event runner 不产出连续 CAGR、Sharpe、MaxDD、turnover，且周末没有新增交易日，判 `keep_watch`，不能 promote。active basket 1、pending audit 0，无 evict/archive。

### 本轮候选 ID 与命令

- basket `ai_datacenter_power_grid_202607_v0`，状态 `source_audited + frozen`，horizon `20/40/60`，输出 `results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260913.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260913.json`。

### 下一轮 focus 提示

- guard focus `frozen_candidate_audit`。下一交易日达到第40个交易日后优先复跑同一冻结篮子，不提前扩篮子。
- 第一条命令沿用本轮参数，仅把输出改为 `...path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `frozen_candidate_audit`：active power-grid 六股篮子、四只 source-audited coverage-watch；`event_backtest_entry`：20/40/60D、5/10/20D。
- `path4_comparison`：capacity-v2、risk-control-v5；`event_basket_registry`：power-grid active、AI眼镜 archive 历史。

## 2026-09-12 迭代：电网事件篮子仅差一日达到40D（端点 2026-09-11）

### 上一轮/本轮结果摘要

- 已审计冻结篮子 `ai_datacenter_power_grid_202607_v0` 继续复核：20D等权/seed收益 `11.70%/11.67%`，40/60D仍为 `insufficient_data`，当前只有39个后续交易日；与 Path4 capacity-v2 overlap `0/6`。连续 CAGR/Sharpe/MaxDD/turnover 缺失，判 `keep_watch`，不能 promote。active basket 1、pending audit 0，无 evict/archive。

### 本轮候选 ID 与命令

- basket `ai_datacenter_power_grid_202607_v0`，状态 `source_audited + frozen`，horizon `20/40/60`，输出 `results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260912.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260912.json`。

### 下一轮 focus 与第一条命令

- guard focus `frozen_candidate_audit`。下一交易日优先复跑同一篮子，验证40D首次成熟结果，不提前扩篮子。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `frozen_candidate_audit`：active power-grid六股篮子、四只source-audited coverage-watch；`event_backtest_entry`：20/40/60D、5/10/20D。
- `path4_comparison`：capacity-v2、risk-control-v5；`event_basket_registry`：power-grid active、AI眼镜 archive历史。

## 2026-09-11 迭代：电网事件篮子 40/60D 仍未成熟（端点 2026-09-10）

### 上一轮/本轮结果摘要

- 上一轮 `ai_datacenter_power_grid_202607_v0` 20D 等权/seed 收益 `11.70%/11.67%`，40/60D 不足。本轮保持 `source_audited + frozen` 输入复核，仍只有 38 个后续交易日；20D 收益不变，40/60D `insufficient_data`，与 Path4 capacity-v2 overlap `0/6`，判为 `keep_watch`。
- 事件 runner 不提供连续组合 CAGR、Sharpe、MaxDD、turnover，不能 promote；未改变 A股 Path1-4 winner/robust/tracked。active basket 仍为 1，pending audit 为 0，无 evict/archive。

### 本轮候选 ID 与命令

- basket `ai_datacenter_power_grid_202607_v0`；审计状态 `source_audited`，horizon `20/40/60`，Path4 参考 `...exit72_capacity_v2`，输出 `results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260911.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260911.json`。

### 下一轮 focus 与第一条命令

- guard focus `frozen_candidate_audit`。pending audit 已为 0，下一轮等第 40 个交易日后复跑 mature horizon；未提前扩篮子，避免未成熟样本驱动选择。
- 第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `frozen_candidate_audit`：active `ai_datacenter_power_grid_202607_v0` 六只可回测样本、四只 source-audited coverage-watch 样本。
- `event_backtest_entry` / `path4_comparison`：power-grid 20/40/60D、同篮子 5/10/20D；Path4 capacity-v2、risk-control-v5。
- `event_basket_registry`：power-grid active basket；AI眼镜 archived history，仅作历史对照不再 active 刷新。

## 2026-09-10 迭代：电力篮子短窗稳定，40/60D 仍未成熟（端点 2026-09-09）

### 上一轮/本轮结果摘要

- 已审计冻结篮子 `ai_datacenter_power_grid_202607_v0` 继续 `keep_watch`：20D equal/seed 收益 `11.70%/11.67%`，40/60D 仍 `insufficient_data`；与 Path4 capacity-v2 overlap `0/6`。不进入 Path1-4 winner/tracked，无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260910.json`。

### 下一轮 focus 与第一条命令

- guard focus：`event_basket_registry`。等待 40D 样本成熟后复跑同一冻结篮子；单一 20D 正收益不足以证明事件持续性。
- 第一条命令沿用本轮完整命令，仅把输出改为 `...path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `event_basket_registry` / `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0 / horizons=20,40,60`；同篮子 `5,10,20` 短窗对照。
- `path4_comparison`：power-grid 对 capacity-v2；power-grid 对 risk-control-v5。

## 2026-09-09 迭代：电力篮子 20D 为正，40/60D 仍未成熟（端点 2026-09-08）

### 上一轮/本轮结果摘要

- 已审计冻结篮子 `ai_datacenter_power_grid_202607_v0` 继续 `keep_watch`：20D equal/seed 收益 `11.70%/11.67%`，40/60D 仍 `insufficient_data`；与 Path4 capacity-v2 overlap `0/6`。不进入 Path1-4 winner/tracked，无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260909_mature.json`。

### 下一轮 focus 与第一条命令

- guard focus：`event_basket_registry`。等 40D 样本成熟后复跑同一冻结篮子；原因是单一 20D 正收益不足以证明事件持续性。
- 第一条命令沿用本轮参数，仅把输出改为 `...path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `event_basket_registry` / `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0 / horizons=20,40,60`；同篮子 `horizons=5,10,20` 短窗对照。
- `path4_comparison`：power-grid 对 capacity-v2；power-grid 对 risk-control-v5。

## 2026-09-08 迭代：电力篮子 40/60D 仍未成熟（端点 2026-09-07）

### 上一轮候选与结果摘要

- 上轮 AI 眼镜篮子 60D 毛收益接近零且回吐明显，已 `archive`；active 仅保留已审计冻结的 `ai_datacenter_power_grid_202607_v0`。

### 本轮候选 ID 与命令

- `ai_datacenter_power_grid_202607_v0`：`keep_watch`。source_audited、frozen、6只；20D equal/seed 收益 `11.70%/11.67%`，40/60D 仅有 35 个交易日而 insufficient；与 Path4 冻结持仓 overlap `0/6`。假设尚未由成熟窗支持，不进入 Path1-4 winner/tracked。
- 实跑命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260908_mature.json`。

### 下一轮 focus 提示

- guard focus：`event_basket_registry`。待后续交易日达到 40D 后复跑同篮子；本轮已实跑，不能用 20D 单窗爆发晋级。
- 第一条命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `event_basket_registry` / `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0 / horizons=20,40,60`；同 basket 的 `horizons=5,10,20` 短窗对照。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0`；已归档的 `ai_glasses_edge_terminal_20260424_v0` 仅作历史审计对照。
- `path4_comparison`：power-grid 对 capacity-v2 冻结持仓；power-grid 对 risk-control-v5 冻结持仓。

## 2026-09-07 迭代：新参数竞争与弱候选退出（端点2026-09-04）

### 上一轮候选与结果摘要

- `ai_datacenter_power_grid_202607_v0`：`keep_watch`。20日收益保持正值，但40/60日仍不足且缺连续风险指标，不能进入Path1-4 winner/robust。

### 本轮候选 ID 与命令

- 候选 `ai_glasses_edge_terminal_20260424_v0`：`archive`。假设：检验AI眼镜冻结篮子的20/40日超额收益能否延续到60日；同时与事件日前冻结Path4持仓做相同窗口/成本比较。。20/40/60D毛收益21.80%/26.82%/0.11%；60D扣交易费后约0%、最大回撤23.54%，40日收益大幅回吐，成熟窗未验证持续性。停止active刷新，保留审计与历史结果。
  - 五窗口同指标详情：`results/research/a_share/research_iteration_scorecard_20260907.json`；window winner/robust变化：False，tracked身份变化：False。
- 实跑事件命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260907_mature.json`。审计 source_audited、冻结；20/40/60D完整。连续五窗风险指标不适用，另提供同日、同成本的冻结Path4持仓对照；不是动态Path4实盘收益。
- 本路径没有额外 evict；本轮拒绝候选停止同形扩参，保留历史结果。
- AI眼镜篮子以 registry archive_only=True 退出active；power-grid继续保留，40/60D尚待成熟。

### 下一轮 focus 提示

- guard focus：`event_basket_registry`。下一轮第一条可执行命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_next_mature.json`。
- 本轮此路径已经实跑；没有把同步、coverage或candidate-pass算作新增实验。其余候选未跑原因：Path2阻塞场景将证券新参数预算降至14个，优先满足12条path的竞争动作；下一轮端点推进或上述观察条件满足后继续。
- 未回测新40/60D power-grid长窗原因：本端点仍只有34个后续交易日；不刷新已归档AI眼镜。继续比较同一事件假设的成熟窗与5/10/20D风险。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0 / horizons=20,40,60`；`ai_datacenter_power_grid_202607_v0 / horizons=5,10,20`。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0 / horizons=20,40,60`；`ai_datacenter_power_grid_202607_v0 / horizons=5,10,20`。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0 / horizons=20,40,60`；`ai_datacenter_power_grid_202607_v0 / horizons=5,10,20`。
- `path4_comparison`：`ai_datacenter_power_grid_202607_v0 / horizons=20,40,60`；`ai_datacenter_power_grid_202607_v0 / horizons=5,10,20`。


## 2026-09-06 迭代：电力篮子20日保持正收益，40/60日仍未成熟（端点 2026-09-04）

### 上一轮候选与结果摘要

- 上轮 `ai_datacenter_power_grid_202607_v0` 的20日等权/seed收益为 `11.70%/11.67%`、与Path4零重合，40/60日数据不足；候选已 `source_audited`、冻结且 pending audit 为0。

### 本轮候选 ID 与命令

- 再跑同一事件篮子的20/40/60D：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260906_mature.json`。
- 6只样本的20日等权/seed-weight收益仍为 `11.70%/11.67%`，与Path4 overlap `0/6`；40/60D仅34个交易日、仍 `insufficient_data`，且缺连续 CAGR/Sharpe/MaxDD/turnover/成本，判 `keep_watch`。不改Path1-4 winner/robust，无 evict/archive。

### 下一轮 focus 提示

- `path4_comparison` 等满40个交易日后优先复跑同一篮子；上方完整命令即下一轮第一条可执行命令，未提前切换是为了保持同一事件假设的成熟窗连续性。

### Focus 候选池

- `path4_comparison`：`ai_datacenter_power_grid_202607_v0`、`ai_glasses_edge_terminal_20260424_v0`；`event_basket_registry`：上述两个 source-audited 冻结篮子；`frozen_candidate_audit`：power-grid enabled六只、coverage-watch四只；`event_backtest_entry`：power-grid 20/40/60D、AI眼镜20/40/60D。

## 2026-09-05 迭代：电力篮子 20 日保持 11.70%，成熟窗仍待齐（端点 2026-09-04）

### 上一轮候选与结果摘要

- 上轮 `ai_datacenter_power_grid_202607_v0` 的等权20日收益 `11.70%`、与Path4零重合，40/60日未成熟；候选已 `source_audited`、冻结且 pending audit 为0。

### 本轮候选 ID 与命令

- 对同一冻结篮子再跑20/40/60D：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260905_mature.json`。
- 6只有效样本的20日等权/seed-weight收益为 `11.70%/11.67%`，与Path4持仓重合 `0/6`；40/60D仍为 `insufficient_data`，且事件入口不生成连续 CAGR/Sharpe/MaxDD/turnover/成本，判 `keep_watch`。Path5独立跟踪，不改A股Path1-4 winner/robust；无 evict/archive。

### 下一轮 focus 提示

- `path4_comparison` 等满40个交易日后优先复跑同一篮子，上述完整命令即第一条可执行命令；未提前切换原因是保持同一事件假设的成熟窗连续性。

### Focus 候选池

- `path4_comparison`：`ai_datacenter_power_grid_202607_v0`、`ai_glasses_edge_terminal_20260424_v0`；`event_basket_registry`：上述两个 source-audited 冻结篮子；`source_audit`：power-grid 六只 enabled 与四只 coverage-watch；`horizon_design`：power-grid 20/40/60D、AI眼镜 20/40/60D。

## 2026-09-04 迭代：电力篮子 20 日收益保持，40/60 日仍未成熟（端点 2026-09-03）

### 上一轮候选与结果摘要

- 上轮 `ai_datacenter_power_grid_202607_v0` 的等权20日收益 `11.70%`、与 Path4 零重合，40/60日数据不足，保持 `keep_watch`；pending audit 为 0。

### 本轮候选 ID 与命令

- 对 `source_audited`、冻结且 active 的同一篮子再跑 20/40/60D；命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260904_mature.json`。
- 等权20日收益仍为 `11.70%`，6只全部有效，Path4 overlap `0/6`；40/60D仅有33个交易日，且入口不生成连续 CAGR/Sharpe/MaxDD/turnover，判 `keep_watch`。winner/robust/tracked 不变，无 evict/archive。

### 下一轮 focus 提示

- `path4_comparison` 在满40日后复跑；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260905_mature.json`。未提前改跑其它篮子原因：当前篮子的40D尚未成熟，需保持同一事件假设连续观测。

### Focus 候选池

- `event_backtest_entry`：ai-datacenter-power-grid、ai-glasses-edge-terminal；`event_basket_registry`：两条 active 冻结篮子；`source_audit`：power-grid来源复核、AI-glasses来源复核；`path4_comparison`：signal29-risk06、signal28-risk08。

## 2026-09-03 迭代：AI 数据中心电力篮子成熟窗首次确认（端点 2026-09-02）

### 上一轮候选与结果摘要

- 上轮 `ai_glasses_edge_terminal_20260424_v0` 的 5/10/20 日等权收益为 `2.67%/15.79%/21.80%`，因连续风险指标缺失仅 `keep_watch`；registry pending audit 为 0。

### 本轮候选 ID 与命令

- 已审计、冻结且 active 的 `ai_datacenter_power_grid_202607_v0` 使用 20/40/60 日入口，Path4 参考为 signal29-risk06；命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260903_mature.json`。
- 等权20日收益 `11.70%`，6只全部有效，与 Path4 参考持仓重合 `0/6`；40/60日因仅32个交易日数据不足，且 runner 不产连续 CAGR/Sharpe/MaxDD/turnover，判 `keep_watch`。无 evict/archive。

### 下一轮 focus 提示

- `event_backtest_entry` 待满40日后优先复跑当前篮子；首条命令沿用上述 20/40/60 日完整命令。若仍未满40日，则先复跑 `ai_glasses_edge_terminal_20260424_v0` 的 20/40/60 日并保持独立 Path5 判定。

### Focus 候选池

- `event_backtest_entry`：ai-datacenter-power-grid、ai-glasses-edge-terminal；`event_basket_registry`：ai-datacenter-power-grid、ai-glasses-edge-terminal；`source_audit`：active 两篮子的新增来源复核、coverage-watch 4只复核；`path4_overlap`：signal29-risk06、signal28-risk08。


## 2026-09-02 迭代：AI眼镜短窗收益与 capacity-v2 零重合复核（端点 2026-09-01）

### 上一轮候选与结果摘要

- 上轮同一 `source_audited`、`frozen=true` 篮子的 20/40/60D 等权收益为 `21.80%/26.82%/0.11%`，成熟期只有20/40D支持、60D优势接近归零，保持 `keep_watch`。

### 本轮候选 ID 与命令

- basket `ai_glasses_edge_terminal_20260424_v0`，horizons `5/10/20`，Path4 reference 为 `capacity_v2`；命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260902_short.json`。
- 等权 5/10/20D 收益 `2.67%/15.79%/21.80%`，与 Path4 overlap `0/6`；短窗集中度仍为 6 只且 runner 不产连续 CAGR/Sharpe/MaxDD/turnover，判 `keep_watch`，不进入 Path1-4 winner/robust/tracked，无 evict/archive。

### 下一轮 focus 提示

- `event_backtest_entry` 转回数据中心电力篮子的成熟期，检查 40/60D 是否已具足样本；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260903_mature.json`。

### Focus 候选池

- `event_backtest_entry`：power-grid 20/40/60D、AI-glasses 5/10/20D；`frozen_candidate_audit`：AI眼镜端侧、数据中心电力；`event_source_quality`：advanced-packaging、AI-infrastructure-cooling；`path4_comparison`：capacity-v2、signal29-risk06。

## 2026-09-01 迭代：AI眼镜冻结篮子成熟期复核（端点 2026-08-31）

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 保持 `source_audited`、`frozen=true`；20/40/60D 等权收益为 `21.80%/26.82%/0.11%`，与 Path4 signal-quality-v4 overlap 为 `0/6`。假设“成熟期持续正收益且独立于 Path4”仅获20/40D支持，60D优势接近归零；runner缺连续 CAGR/Sharpe/MaxDD/turnover，判 `keep_watch`，不进入 Path1-4 winner/robust/tracked。无 evict/archive。

### 本轮候选 ID 与命令

- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal28_leader80_coverage_penalty_risk06_cap04_exit74_signal_quality_v4 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal_quality_v4_20260901_mature.json`。

### 下一轮 focus 提示

- `event_backtest_entry` 用同一冻结篮子补短窗集中度并改以 capacity-v2 对照；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260902_short.json`。

### Focus 候选池

- `event_backtest_entry`：AI-glasses 5/10/20D、power-grid 20/40/60D；`frozen_candidate_audit`：AI眼镜端侧、数据中心电力；`event_source_quality`：advanced-packaging、AI-infrastructure-cooling；`path4_comparison`：capacity-v2、signal-quality-v4。

## 2026-08-31 迭代：冻结电力篮子对 risk-control-v5 的成熟期复核（端点 2026-08-28）

### 上一轮候选与结果摘要

- `ai_datacenter_power_grid_202607_v0` 保持 `source_audited`、`frozen=true`；相对 Path4 `risk_control_v5`，20D 等权/seed-weight 收益 `11.70%/11.67%`、overlap `0/6`，40/60D 仍为 `insufficient_data`。
- 假设“冻结事件篮子相对 risk-control-v5 保持独立正收益并在成熟期延续”仅获20D支持；runner 不产连续 CAGR/Sharpe/MaxDD/turnover，判 `keep_watch`，不进入 Path1-4 winner/robust/tracked。registry 仍为5个篮子、2个 active、pending audit `0`，无 evict/archive；完整卡见 `results/research/a_share/research_iteration_scorecard_20260831.json`。

### 本轮候选 ID 与命令

- 实跑 basket：`ai_datacenter_power_grid_202607_v0`；审计状态 `source_audited`，horizons `20,40,60`，Path4 reference 为 `risk_control_v5`，输出 `results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_risk_control_v5_20260831_mature.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal28_leader78_coverage_penalty_risk06_cap04_exit72_risk_control_v5 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_risk_control_v5_20260831_mature.json`。

### 下一轮 focus 提示

- `frozen_candidate_audit`：用另一条 active、source-audited 冻结篮子 `ai_glasses_edge_terminal_20260424_v0` 对 signal-quality-v4 做成熟期交叉复核；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal28_leader80_coverage_penalty_risk06_cap04_exit74_signal_quality_v4 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal_quality_v4_20260901_mature.json`。

### Focus 候选池

- `frozen_candidate_audit`：AI数据中心电力、AI眼镜端侧；`event_source_quality`：advanced-packaging、AI-infrastructure-cooling；`event_backtest_entry`：power-grid 20/40/60D、AI-glasses 20/40/60D；`path4_comparison`：risk-control-v5、signal-quality-v4。

## 2026-08-30 迭代：电力篮子对 signal29-risk06 的成熟期复核（端点 2026-08-28）

### 上一轮候选与结果摘要

- `ai_datacenter_power_grid_202607_v0` 为 `source_audited` 且 `frozen=true`；相对 Path4 signal29-risk06，20D 等权/seed-weight 收益 `11.70%/11.67%`，overlap `0/6`，40/60D 仍 `insufficient_data`。
- 假设“冻结事件篮子在成熟期保持正收益且与 Path4 低重合”仅获 20D 支持；runner 仍不产连续 CAGR/Sharpe/MaxDD/turnover，判 `keep_watch`，不进入 Path1-4 winner/robust/tracked。registry 5 个篮子、2 个 active、pending audit `0`，无 evict/archive；输出为 `results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260830_mature.json`。

### 本轮候选 ID 与命令

- 实跑 basket：`ai_datacenter_power_grid_202607_v0`；审计状态 `source_audited`，horizons `20,40,60`，Path4 reference 为 signal29-risk06。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260830_mature.json`。

### 下一轮 focus 提示

- `frozen_candidate_audit`：保持同一冻结篮子，改用 Path4 `risk_control_v5` 做 overlap/20D 对照；只有 40/60D 成熟且连续风险指标可补齐后才讨论晋级。第一条命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal28_leader78_coverage_penalty_risk06_cap04_exit72_risk_control_v5 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_risk_control_v5_20260831_mature.json`。

### Focus 候选池

- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0`、`robotics_supply_chain_202607_v0`。
- `event_source_quality`：`advanced_packaging_interconnect_202607_v0`、`ai_infrastructure_cooling_202607_v0`。
- `path4_overlap_control`：`ai_datacenter_power_grid_202607_v0 × risk_control_v5`、`robotics_supply_chain_202607_v0 × signal29-risk06`。

## 2026-08-29 迭代：数据中心电力篮子与 capacity-v2 成熟期复核（端点 2026-08-28）

### 上一轮候选与结果摘要

- `ai_datacenter_power_grid_202607_v0` 保持 `source_audited`、`frozen=true`；20D 等权/seed-weight 收益为 `11.70%/11.67%`，与 Path4 `capacity_v2` overlap `0/6`。40/60D 仍为 `insufficient_data`。
- 假设“事件篮子相对 capacity-v2 仍保持独立正收益并在成熟期延续”仅获20D支持；runner 不产连续 CAGR/Sharpe/MaxDD/turnover，判 `keep_watch`，不进入 Path1-4 winner/robust/tracked。registry 为5个篮子、2个 active、pending audit `0`，无 evict/archive。

### 本轮候选 ID 与命令

- basket ID：`ai_datacenter_power_grid_202607_v0`；horizons `20,40,60`；Path4参考 `capacity_v2`；输出 `results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260829_mature.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260829_mature.json`。

### 下一轮 focus 提示

- `frozen_candidate_audit` 继续等待40/60D自然成熟，并回到90/10 `signal29-risk06` 对照；下一轮第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_next_mature.json`；40/60D未成熟时只记缺口，不晋级。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`frozen_candidate_audit`：power-grid coverage-watch、advanced-packaging source audit；`event_backtest_entry`：power-grid 20/40/60D、AI-glasses 20/40/60D；`path4_comparison`：capacity-v2、signal29-risk06。

## 2026-08-28 迭代：数据中心电力篮子成熟期复核（端点 2026-08-27）

### 上一轮候选与结果摘要

- `ai_datacenter_power_grid_202607_v0` 保持 `source_audited`、`frozen=true`；20D 等权/seed-weight 收益为 `11.70%/11.67%`，与 Path4 `risk_control_v5` overlap `0/6`。40/60D 仍为 `insufficient_data`。
- 假设“事件篮子对第二个80/20 Path4参考仍保持独立正收益”仅获20D支持；runner 不产连续 CAGR/Sharpe/MaxDD/turnover，判 `keep_watch`。registry 仍为5个篮子、2个 active、pending audit `0`；无 evict/archive。

### 本轮候选 ID 与命令

- basket ID：`ai_datacenter_power_grid_202607_v0`；horizons `20,40,60`；Path4参考 `risk_control_v5`；输出 `results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_risk_control_v5_20260828_mature.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal28_leader78_coverage_penalty_risk06_cap04_exit72_risk_control_v5 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_risk_control_v5_20260828_mature.json`。

### 下一轮 focus 提示

- `frozen_candidate_audit` 继续等待40/60D自然成熟，并改与 capacity-v2 对照；下一轮第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_next_mature.json`；40/60D未成熟时只记缺口，不晋级。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`frozen_candidate_audit`：power-grid coverage-watch、advanced-packaging source audit；`event_backtest_entry`：power-grid 20/40/60D、AI-glasses 20/40/60D；`path4_comparison`：capacity-v2、signal29-risk06。

## 2026-08-27 迭代：数据中心电力篮子成熟期与第二 Path4 对照（端点 2026-08-26）

### 上一轮候选与结果摘要

- `ai_datacenter_power_grid_202607_v0` 保持 `source_audited`、`frozen=true`；20D 等权/seed-weight 收益为 `11.70%/11.67%`，与 Path4 `signal28-risk08` overlap `0/6`。40/60D 仍为 `insufficient_data`。
- 假设“切换第二个 Path4 参考后成熟期仍保持独立正收益”仅获20D支持；runner 不产连续 CAGR/Sharpe/MaxDD/turnover，判 `keep_watch`，不进入 Path1-4 winner/robust/tracked。registry 为5个篮子、2个 active、pending audit `0`，无 evict/archive。

### 本轮候选 ID 与命令

- basket ID：`ai_datacenter_power_grid_202607_v0`；horizons `20,40,60`；Path4 参考 `signal28-risk08`；输出 `results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal28_risk08_20260827_mature.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk08_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal28_risk08_20260827_mature.json`。

### 下一轮 focus 提示

- `frozen_candidate_audit` 继续等待40/60D自然成熟，并把 `advanced_packaging_interconnect_202607_v0` 保持在 source-audit 草案位；下一轮第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal28_leader78_coverage_penalty_risk06_cap04_exit72_risk_control_v5 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_risk_control_v5_next_mature.json`；40/60D未成熟时只记缺口，不晋级。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`frozen_candidate_audit`：power-grid coverage-watch、advanced-packaging source audit；`event_backtest_entry`：power-grid 20/40/60D、AI-glasses 20/40/60D；`path4_comparison`：risk-control-v5、signal29-risk06。

## 2026-08-26 迭代：数据中心电力篮子成熟期继续等待（端点 2026-08-25）

### 上一轮候选与结果摘要

- `ai_datacenter_power_grid_202607_v0` 保持 `source_audited`、`frozen=true`、6只 active/4只 coverage watch；20D 等权/seed-weight 收益仍为 `11.70/11.67%`，与 Path4 `signal29-risk06` overlap `0/6`。40/60D 仍因事件后交易日不足而 `insufficient_data`。
- 假设“政策触发的数据中心电力链能在成熟期保持独立正收益”仅获20D支持；runner不产连续 CAGR/Sharpe/MaxDD/turnover，判 `keep_watch`，不进入 Path1-4 winner/robust/tracked。registry 仍为5个篮子、2个 active、pending audit `0`，无 evict/archive。完整卡见 `results/research/a_share/research_iteration_scorecard_20260826.json`。

### 本轮候选 ID 与命令

- basket ID：`ai_datacenter_power_grid_202607_v0`；horizons `20,40,60`；Path4 参考 `signal29-risk06`；输出 `results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260826_mature.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260826_mature.json`。

### 下一轮 focus 提示

- `event_basket_registry` 继续等待40/60D自然成熟，并保持 `advanced_packaging_interconnect_202607_v0` 在 source-audit 草案位；下一轮第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk08_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal28_risk08_next_mature.json`；40/60D未成熟时只记缺口，不晋级。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`frozen_candidate_audit`：power-grid coverage-watch、advanced-packaging source audit；`event_backtest_entry`：power-grid 20/40/60D、AI-glasses 20/40/60D；`path4_comparison`：signal28-risk08、signal29-risk06。

## 2026-08-25 迭代：数据中心电力篮子成熟期继续等待（端点 2026-08-24）

### 上一轮候选与结果摘要

- `ai_datacenter_power_grid_202607_v0` 保持 `source_audited`、`frozen=true`、6只 active/4只 coverage watch；20D 等权/seed-weight 收益为 `11.70/11.67%`，与 Path4 `signal29-risk06` overlap `0/6`。40/60D 仍因事件后交易日不足而 `insufficient_data`。
- 假设“政策触发的数据中心电力链能在成熟期保持独立正收益”仅获20D支持；runner不产连续 CAGR/Sharpe/MaxDD/turnover，判 `keep_watch`，不进入 Path1-4 winner/robust/tracked。registry 为5个篮子、2个 active、pending audit `0`，无 evict/archive。完整卡见 `results/research/a_share/research_iteration_scorecard_20260825.json`。

### 本轮候选 ID 与命令

- basket ID：`ai_datacenter_power_grid_202607_v0`；horizons `20,40,60`；Path4 参考 `signal29-risk06`；输出 `results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260825_mature.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260825_mature.json`。

### 下一轮 focus 提示

- `event_basket_registry` 继续等待40/60D自然成熟，同时审计 `advanced_packaging_interconnect_202607_v0` 草案；下一轮第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal28_leader78_coverage_penalty_risk06_cap04_exit72_risk_control_v5 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_risk_control_v5_next_mature.json`；40/60D未成熟时只记缺口，不晋级。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`frozen_candidate_audit`：power-grid coverage-watch、advanced-packaging source audit；`event_backtest_entry`：power-grid 20/40/60D、AI-glasses 20/40/60D；`path4_comparison`：risk-control-v5、signal29-risk06。

## 2026-08-24 迭代：数据中心电力篮子成熟期首个窗口确认（端点 2026-08-21）

### 上一轮候选与结果摘要

- `ai_datacenter_power_grid_202607_v0` 保持 `source_audited`、`frozen=true`、6只 active/4只 coverage watch；20D 等权/seed-weight 收益为 `11.70/11.67%`，与 Path4 `capacity_v2` overlap `0/6`。40/60D 因事件后交易日不足而 `insufficient_data`。
- 实验假设是政策触发的电力链能在成熟期保持独立正收益；20D支持，40/60D尚不能验证，且 event runner 不产连续 CAGR/Sharpe/MaxDD/turnover，判 `keep_watch`，不进入 Path1-4 winner/robust/tracked。registry 仍为5个篮子、2个 active、pending audit `0`，无 evict/archive。完整卡见 `results/research/a_share/research_iteration_scorecard_20260824.json`。

### 本轮候选 ID 与命令

- basket ID：`ai_datacenter_power_grid_202607_v0`；horizons `20,40,60`；Path4 参考 `capacity_v2`；输出 `results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260824_mature.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260824_mature.json`。

### 下一轮 focus 提示

- `event_basket_registry` 继续等待40/60D自然成熟，同时先审计 `advanced_packaging_interconnect_202607_v0` 草案；下一轮第一条可执行命令仍为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_next_mature.json`；40/60D未成熟时只记缺口，不晋级。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`frozen_candidate_audit`：power-grid coverage-watch、advanced-packaging source audit；`event_backtest_entry`：power-grid 20/40/60D、AI-glasses 20/40/60D；`path4_comparison`：capacity-v2、signal29-risk06。

## 2026-08-23 迭代：第五个数据中心电力事件篮子启动（端点 2026-08-21）

### 上一轮候选与结果摘要

- 新增并冻结 `ai_datacenter_power_grid_202607_v0`：10 条候选均完成来源审计，6 条纳入回测、4 条列入 coverage watch；6/6 可交易候选的 5/10/20D 等权收益为 `5.90/-2.57/11.70%`，与 Path4 `signal29-risk06-cap05` overlap 为 `0/6`。
- 实验假设是政策触发的数据中心电力链能形成独立短窗收益；5D/20D支持、10D不支持，且 event runner 不产连续 CAGR/Sharpe/MaxDD/turnover，因此判 `keep_watch`，不 promote。registry 增至 5 个篮子、pending audit `0`，无 evict/archive。

### 本轮候选 ID 与命令

- basket ID：`ai_datacenter_power_grid_202607_v0`；审计状态 `source_audited`、`frozen=true`，horizons `5,10,20`，输出 `results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260823_short.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_signal29_risk06_20260823_short.json`。

### 下一轮 focus 提示

- `event_basket_registry` 进入成熟期验证，第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_datacenter_power_grid_202607_v0_path4_capacity_v2_20260824_mature.json`；40/60D 尚未成熟时只记缺口，不晋级。

### Focus 候选池

- `event_basket_registry`：ai-datacenter-power-grid、advanced-packaging；`source_audit`：company-disclosure-recheck、policy-trigger-recheck；`path4_comparison`：signal29-risk06、capacity-v2；`horizon_validation`：5/10/20D、20/40/60D。

## 2026-08-22 迭代：AI 眼镜短窗启动与 Path4 overlap 复核（端点 2026-08-21）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `ai_glasses_edge_terminal_20260424_v0` 的 5/10/20D 等权收益为 `2.67/15.79/21.80%`，seed-weight 为 `2.63/15.94/21.99%`，与 Path4 `signal28/risk08` overlap 为 `0/6`；短窗独立收益假设继续获支持。
- event runner 仍不生成连续组合 CAGR、Sharpe、MaxDD、turnover，因此判 `keep_watch`，不能 promote。registry 仍为 4 个篮子、1 个 active、6 个 frozen、pending audit `0`；连续 12 轮停滞，下一轮必须优先设计第五个来源可审计篮子，无 evict/archive。

### 本轮候选 ID 与命令

- basket ID：`ai_glasses_edge_terminal_20260424_v0`；审计状态 `source_audited`，horizons `5,10,20`，输出 `results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal28_risk08_20260822_short.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk08_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal28_risk08_20260822_short.json`。

### 下一轮 focus 提示

- `event_basket_registry` 第一优先级是建立第五个 `pending_source_audit` 事件篮子并完成来源审计；在新篮子可运行前，第一条可执行复核命令仍为 AI 眼镜成熟期：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk06_20260823_mature.json`。

### Focus 候选池

- `event_backtest_entry`：AI眼镜5/10/20D、AI眼镜20/40/60D；`path4_comparison`：signal28-risk08、signal29-risk06；`event_basket_registry`：第五篮子 pending-source-audit、AI眼镜；`frozen_candidate_audit`：第五篮子候选池、AI眼镜6只。

## 2026-08-21 迭代：AI 眼镜与 signal28/risk08 对照（端点 2026-08-20）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `ai_glasses_edge_terminal_20260424_v0` 对照 Path4 `signal28/risk08` 后，20/40/60D 等权收益为 `21.80%/26.82%/0.11%`，seed-weight 为 `21.99%/26.93%/0.38%`，overlap `0/6`。20/40D 独立收益假设继续获支持，但 60D 几乎完全回吐。
- event runner 仍不生成连续组合 CAGR、Sharpe、MaxDD、turnover，因此判 `keep_watch`，不能 promote；registry active basket `1`、frozen candidates `6`、pending audit `0`，无 evict/archive。

### 本轮候选 ID 与命令

- basket ID：`ai_glasses_edge_terminal_20260424_v0`；审计状态 `source_audited`，horizons `20,40,60`，输出 `results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal28_risk08_20260821_mature.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk08_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal28_risk08_20260821_mature.json`。

### 下一轮 focus 提示

- `path4_comparison` 切回 5/10/20D，检验短窗启动速度与 signal28/risk08 overlap；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk08_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal28_risk08_20260822_short.json`。

### Focus 候选池

- `event_backtest_entry`：AI眼镜5/10/20D、AI眼镜20/40/60D；`path4_comparison`：signal28-risk08、prom20-signal28；`event_basket_registry`：AI眼镜、AI电力液冷历史篮子；`frozen_candidate_audit`：AI眼镜6只、AI电力液冷6只。

## 2026-08-20 迭代：AI 眼镜成熟期 Path4 对照（端点 2026-08-19）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `ai_glasses_edge_terminal_20260424_v0` 对照 Path4 `prom20/signal28/risk12` 后，20/40/60D 等权收益为 `21.80%/26.82%/0.11%`，seed-weight 为 `21.99%/26.93%/0.38%`，overlap `0/6`。20/40D 独立收益假设获支持，但 60D 几乎完全回吐；event runner 仍不生成连续组合 CAGR、Sharpe、MaxDD、turnover，判 `keep_watch`，不能 promote。registry active basket `1`、frozen candidates `6`、pending audit `0`，无 evict/archive。

### 本轮候选 ID 与命令

- basket ID：`ai_glasses_edge_terminal_20260424_v0`；审计状态 `source_audited`，horizons `20,40,60`，输出 `results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_prom20_signal28_20260820_mature.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_prom20_signal28_20260820_mature.json`。

### 下一轮 focus 提示

- `path4_comparison` 改用当前 Path4 2017/2020 window winner `signal28/risk08`，仍跑 20/40/60D 检查 overlap 是否稳定；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk08_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal28_risk08_20260821_mature.json`。

### Focus 候选池

- `event_backtest_entry`：AI眼镜5/10/20D、AI眼镜20/40/60D；`path4_comparison`：prom20-signal28-reference、signal28-risk08-reference；`event_basket_registry`：AI眼镜、AI电力液冷历史篮子；`frozen_candidate_audit`：AI眼镜6只、AI电力液冷6只。

## 2026-08-19 迭代：AI 眼镜短窗与 Path4 overlap 复核（端点 2026-08-18）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `ai_glasses_edge_terminal_20260424_v0` 的 5/10/20D 等权收益为 `2.67%/15.79%/21.80%`，seed-weight 为 `2.72%/15.89%/21.99%`，与 Path4 signal29 overlap `0/6`。短窗独立收益假设获支持；但 event runner 仍不生成连续组合 CAGR、Sharpe、MaxDD、turnover，判 `keep_watch`，不能 promote。registry active basket `1`、frozen candidates `6`、pending audit `0`，无 evict/archive。

### 本轮候选 ID 与命令

- basket ID：`ai_glasses_edge_terminal_20260424_v0`；审计状态 `source_audited`，horizons `5,10,20`，输出 `results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260819_short.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260819_short.json`。

### 下一轮 focus 提示

- `path4_comparison` 改用新 2017 window winner prom20/signal28/risk12，并切回 20/40/60D 检查成熟期 overlap；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_prom20_signal28_20260820_mature.json`。

### Focus 候选池

- `event_backtest_entry`：AI眼镜5/10/20D、AI眼镜20/40/60D；`path4_comparison`：prom20-signal28-reference、signal29-reference；`event_basket_registry`：AI眼镜、AI电力液冷历史篮子；`frozen_candidate_audit`：AI眼镜6只、AI电力液冷6只。

## 2026-08-18 迭代：AI 眼镜成熟窗口复核（端点 2026-08-18）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `ai_glasses_edge_terminal_20260424_v0` 的 20/40/60D 等权收益为 `21.80%/26.82%/0.11%`、seed-weight 为 `21.99%/26.93%/0.38%`，与 Path4 robust `signal29` overlap `0/6`。20/40D 独立收益假设获支持，但 60D 几乎完全回吐；runner 仍不生成连续组合 CAGR、Sharpe、MaxDD、turnover，判定 `keep_watch`，不能 promote。registry active basket `1`、frozen candidates `6`、pending audit `0`；无 evict/archive。

### 本轮候选 ID 与命令

- basket ID：`ai_glasses_edge_terminal_20260424_v0`；审计状态 `source_audited`，horizons `20,40,60`，输出 `results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260818_mature.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260818_mature.json`。

### 下一轮 focus 提示

- `event_backtest_entry` 切回 5/10/20D，并保持 signal29 对照，验证短窗收益是否延续；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260819_short.json`。

### Focus 候选池

- `event_backtest_entry`：AI眼镜5/10/20D、AI眼镜20/40/60D；`path4_comparison`：signal28-reference、signal29-reference；`event_basket_registry`：AI眼镜、AI电力液冷历史篮子；`frozen_candidate_audit`：AI眼镜6只、AI电力液冷6只。

## 2026-08-16 迭代：AI 眼镜短窗事件入口复核（端点 2026-08-14）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `ai_glasses_edge_terminal_20260424_v0` 的 5/10/20D 等权收益为 `2.67%/15.79%/21.80%`、seed-weight 为 `2.63%/15.94%/21.99%`，与 Path4 robust `signal29` overlap `0/6`。短窗独立收益假设获支持，但 runner 不生成连续组合 CAGR、Sharpe、MaxDD、turnover，因此仅 `keep_watch`、不能 promote。registry active basket `1`、frozen candidates `6`、pending audit `0`；无 evict/archive。

### 本轮候选 ID 与命令

- basket ID：`ai_glasses_edge_terminal_20260424_v0`；审计状态 `source_audited`，horizons `5,10,20`，输出 `results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260816_short.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260816_short.json`。

### 下一轮 focus 提示

- `event_backtest_entry` 下一轮切回 20/40/60D，继续对照 signal29 检查 60D 是否仍回吐；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260817_mature.json`。

### Focus 候选池

- `event_backtest_entry`：AI眼镜5/10/20D、AI眼镜20/40/60D；`path4_comparison`：signal28-reference、signal29-reference；`event_basket_registry`：AI眼镜、AI电力液冷历史篮子；`frozen_candidate_audit`：AI眼镜6只、AI电力液冷6只。

## 2026-08-15 迭代：AI 眼镜成熟窗口与 signal28 对照（端点 2026-08-14）

### 上一轮候选与结果摘要

- 已审计并冻结的 `ai_glasses_edge_terminal_20260424_v0` 以 20/40/60D 成熟窗口复跑，等权收益 `21.80%/26.82%/0.11%`、seed-weight `21.99%/26.93%/0.38%`，与 Path4 `signal28` overlap `0/6`。20/40D 独立收益假设获支持，但 60D 接近零，判定 `keep_watch`。
- event runner 不生成连续组合 CAGR、Sharpe、MaxDD、turnover，scorecard 对五个证券窗口均显式记录 gap，不能 promote；registry 当前 active basket `1`、frozen candidates `6`、pending audit `0`，无 evict/archive。输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal28_20260815_mature.json`。

### 本轮候选 ID 与命令

- basket ID：`ai_glasses_edge_terminal_20260424_v0`；审计状态 `source_audited`，冻结候选 6 只，horizons `20,40,60`，Path4 reference 为 `core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk08_cap05_exit68_lowturn`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk08_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal28_20260815_mature.json`。

### 下一轮 focus 提示

- `event_backtest_entry` 下一轮用同一冻结篮子切回 5/10/20D，并改用 Path4 robust `signal29` 复核短窗独立性；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260816_short.json`。

### Focus 候选池

- `event_backtest_entry`：AI眼镜5/10/20D、AI眼镜20/40/60D；`path4_comparison`：signal28-reference、signal29-reference；`event_basket_registry`：AI眼镜、AI电力液冷历史篮子；`frozen_candidate_audit`：AI眼镜6只、AI电力液冷6只。

## 2026-08-14 迭代：AI 眼镜短窗事件入口复核（端点 2026-08-13）

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 保持 `source_audited`、frozen/backtest-ready；5/10/20D 等权收益为 `2.67%/15.79%/21.80%`，seed-weight 为 `2.63%/15.94%/21.99%`，与 Path4 signal29 参考 overlap `0/6`。短窗独立收益假设获支持，但 runner 不生成连续 CAGR、Sharpe、MaxDD、turnover，因此判定 `keep_watch`，不能 promote。
- active basket `1`、frozen candidate `6`、pending audit `0`；本轮无 evict/archive。scorecard：`results/research/a_share/research_iteration_scorecard_20260814.json`。

### 本轮候选 ID 与命令

- basket：`ai_glasses_edge_terminal_20260424_v0`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260814_short.json`。
- 命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260814_short.json`。

### 下一轮 focus 提示

- `event_backtest_entry` 下一轮切回成熟 20/40/60D，并用 Path4 signal28 作为第二参考，检查短窗收益是否能延续。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk08_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal28_20260815_mature.json`。

### Focus 候选池

- `event_basket_registry`：AI眼镜、AI电力液冷；`frozen_candidate_audit`：AI眼镜6只、AI电力液冷6只；`event_backtest_entry`：AI眼镜20/40/60D、AI电力液冷20/40/60D；`path4_comparison`：signal28-reference、signal29-reference。

## 2026-08-13 二次迭代：已审计事件篮子成熟窗口确认（端点 2026-08-12）

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 保持 `source_audited + frozen`；20/40/60D 等权收益为 `21.80%/26.82%/0.11%`，seed-weight 为 `21.99%/26.93%/0.38%`，与 Path4 signal29/risk06 overlap `0/6`。中段独立收益假设获支持，但 60D 几乎归零，且 runner 不生成连续 CAGR/Sharpe/MaxDD/turnover，判定 `keep_watch`，不能 promote。
- Path5 独立跟踪；registry 4 篮子、active 1、pending audit `0`，无 evict/archive。scorecard：`results/research/a_share/research_iteration_scorecard_20260813_iter2.json`。

### 本轮候选 ID 与命令

- basket ID：`ai_glasses_edge_terminal_20260424_v0`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260813_mature.json`。
- 命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260813_mature.json`。

### 下一轮 focus 提示

- `event_backtest_entry` 下一轮回到 5/10/20D 确认端点漂移，并继续对照 Path4；第一条命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_next_short.json`。

### Focus 候选池

- `event_backtest_entry`：AI眼镜 5/10/20D、20/40/60D；`path4_comparison`：signal29-risk06、capacity-v2；`event_basket_registry`：AI眼镜 active、PCB archived 对照；`frozen_candidate_audit`：AI眼镜来源复核、候选权重敏感性。

## 2026-08-13 迭代：已审计事件入口短窗复核（端点 2026-08-12）

### 上一轮候选与结果摘要

- 实跑 `ai_glasses_edge_terminal_20260424_v0`，状态保持 `source_audited + frozen`；5/10/20D 等权收益为 `2.67%/15.79%/21.80%`，seed-weight 为 `2.63%/15.94%/21.99%`，与 Path4 signal29/risk06 事件日前持仓 overlap `0/6`。短窗独立性假设获支持，但 runner 不产出连续 CAGR/Sharpe/MaxDD/turnover，判定 `keep_watch`，不能 promote。
- Path5 独立跟踪，不与 Path1-4 混算 winner；registry 4 篮子、active 1、pending audit `0`，无 evict/archive。scorecard：`results/research/a_share/research_iteration_scorecard_20260813.json`。

### 本轮候选 ID 与命令

- basket ID：`ai_glasses_edge_terminal_20260424_v0`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260813_short.json`。
- 命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260813_short.json`。

### 下一轮 focus 提示

- `event_backtest_entry` 下一轮切换 20/40/60D 成熟复核，并继续用 Path4 signal29/risk06 对照。第一条命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260814_mature.json`。

### Focus 候选池

- `event_backtest_entry`：ai-glasses-short-5/10/20、ai-glasses-mature-20/40/60；`path4_comparison`：signal29-risk06-overlap、capacity-v2-overlap。
- `event_basket_registry`：ai-glasses-active、next-source-audited-basket；`frozen_candidate_audit`：ai-glasses-six-stock-audit、archived-basket-source-drift-audit。

## 2026-08-12 四次迭代：预算约束巡检（端点 2026-08-11）

### 上一轮候选与结果摘要

- review `ai_glasses_edge_terminal_20260424_v0`：保持 `source_audited + frozen`，20/40/60D 等权收益 `21.80%/26.82%/0.11%`，判定仍为 `keep_watch`；不因 20/40D 单窗强而 promote，且不与 Path1-4 混算 winner。
- 本轮未新增实跑：A/HK 共 51 个 ID 已超 48 软上限，继续事件篮子会挤占日更收尾窗口。registry/candidates 完整、pending audit 为 `0`，不是 coverage blocker；未改变 winner/robust/tracked，无 evict/archive。

### 本轮候选 ID 与命令

- 本轮设计 basket：`ai_glasses_edge_terminal_20260424_v0`，短窗 5/10/20D，Path4 reference 为 signal-quality-v3；因预算未执行。
- 完整待跑命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader80_coverage_penalty_risk04_cap04_exit72_signal_quality_v3 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal_quality_v3_20260813_short.json`。

### 下一轮 focus 提示

- 第一优先执行上述 5/10/20D 命令，检查收益节奏、单票集中度及与 Path4 overlap；只有来源审计、冻结池与风险指标齐备后才可晋级。

### Focus 候选池

- `event_basket_registry`：ai-glasses、high-speed-PCB；`frozen_candidate_audit`：ai-glasses-short、ai-glasses-mature；`event_backtest_entry`：ai-glasses-5/10/20、high-speed-PCB-5/10/20；`path4_comparison`：signal-quality-v3、capacity-v2。

## 2026-08-12 三次迭代：成熟事件收益复核（端点 2026-08-11）

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 保持 `source_audited + frozen`，20/40/60D 等权收益 `21.80%/26.82%/0.11%`、seed-weight `21.99%/26.93%/0.38%`；与 Path4 capacity-v2 overlap `0/6`。
- 20/40D 独立线索有效，但 60D 收益消失且主要收益集中于单一成分，判定 `keep_watch`，不进入 winner/robust/tracked；无 evict/archive。

### 本轮候选 ID 与命令

- basket：`ai_glasses_edge_terminal_20260424_v0`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260812_iter3_mature.json`。
- 命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260812_iter3_mature.json`。

### 下一轮 focus 提示

- 优先查 5/10/20D 收益节奏与单票集中度；第一条命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader80_coverage_penalty_risk04_cap04_exit72_signal_quality_v3 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal_quality_v3_20260813_short.json`。

### Focus 候选池

- `event_basket_registry`：ai-glasses、high-speed-PCB；`frozen_candidate_audit`：ai-glasses-short、ai-glasses-mature；`event_backtest_entry`：ai-glasses-5/10/20、high-speed-PCB-5/10/20；`path4_comparison`：signal-quality-v3、capacity-v2。

## 2026-08-12 二次迭代记录（端点 2026-08-11）

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 保持 `source_audited + frozen`，以 capacity-v2 为 Path4 reference 复核 20/40/60D：等权收益 `21.80%/26.82%/0.11%`，Path4 overlap `0/6`。事件独立性仍获支持，但 60D 接近零且 runner 不生成连续 CAGR/Sharpe/MaxDD/turnover，判定 `keep_watch`，不能 promote。
- registry 保持 4 个篮子、1 个 active basket、24 个 backtest-ready、6 个 frozen、pending audit `0`；正式 A股 winner/tracked 不受 Path5 影响，无 evict/archive。scorecard：`results/research/a_share/research_iteration_scorecard_20260812_iter2.json`。

### 本轮候选 ID 与命令

- basket：`ai_glasses_edge_terminal_20260424_v0`；reference：`core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260812_iter2_mature.json`。
- 命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260812_iter2_mature.json`。

### 下一轮 focus 提示

- `frozen_candidate_audit` 继续用同一已审计篮子做 5/10/20D 短窗复核，并切换到 signal-quality-v3 reference，检查收益节奏与独立性是否一致。第一条命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader80_coverage_penalty_risk04_cap04_exit72_signal_quality_v3 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal_quality_v3_20260813_short.json`。

### Focus 候选池

- `event_basket_registry`：ai-glasses、high-speed-PCB；`frozen_candidate_audit`：ai-glasses-5/10/20、ai-glasses-20/40/60；`event_backtest_entry`：high-speed-PCB-short、ai-glasses-short；`path4_comparison`：signal-quality-v3、capacity-v2。

## 2026-08-12 迭代记录（端点 2026-08-11）

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 保持 `source_audited + frozen`，改用相邻 Path4 signal29/risk04 参考复核 5/10/20D；equal-weight 收益 `2.67%/15.79%/21.80%`，Path4 overlap `0/6`，与 risk06 参考结果一致。
- 相邻风险参考下低重叠与短窗收益支持独立事件线索，但 event runner 不生成连续 CAGR/Sharpe/MaxDD/turnover，判定 `keep_watch`，不得 promote；pending audit 为 0，无 evict/archive。

### 本轮候选 ID 与命令

- basket：`ai_glasses_edge_terminal_20260424_v0`；Path4 reference：`core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk04_20260812_short.json`。
- 命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk04_20260812_short.json`。

### 下一轮 focus 提示

- `frozen_candidate_audit` 下一轮换用 capacity-v2 reference 复核 20/40/60D，检查事件独立性与成熟期持续性。第一条命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260813_mature.json`。

### Focus 候选池

- `frozen_candidate_audit`：AI-glasses@5/10/20、AI-glasses@20/40/60；`event_backtest_entry`：AI-glasses@risk04、AI-glasses@capacity-v2；`event_basket_registry`：AI-glasses active、high-speed-PCB archived；`path4_comparison`：signal29/risk04、capacity-v2。

## 2026-08-11 二次迭代记录（约 07:38 CST）

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 保持 `source_audited + frozen`，以本轮 Path4 signal29/risk06 持仓快照复核 20/40/60D；equal-weight 收益为 `21.80%/26.82%/0.11%`，Path4 overlap `0/6`。
- 20/40D 与低重叠支持独立事件线索，但 60D 收益接近零，且 event runner 不生成连续 CAGR/Sharpe/MaxDD/turnover，判定 `keep_watch`，不得 promote；pending audit 为 0，无 evict/archive。

### 本轮候选 ID 与命令

- basket：`ai_glasses_edge_terminal_20260424_v0`；Path4 reference：`core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk06_20260811_mature.json`。
- 命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk06_20260811_mature.json`。

### 下一轮 focus 提示

- `frozen_candidate_audit` 下一轮换用 signal29/risk04 reference 复核 5/10/20D，检查独立性是否对相邻风险参数稳定。第一条命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk04_20260812_short.json`。

### Focus 候选池

- `frozen_candidate_audit`：AI-glasses@5/10/20、AI-glasses@20/40/60；`event_backtest_entry`：AI-glasses@signal29-risk04、AI-glasses@signal29-risk06；`event_basket_registry`：AI-glasses active、high-speed-PCB archived；`path4_comparison`：signal29-risk04、capacity-v2。

## 2026-08-11 迭代记录

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 保持 `source_audited + frozen`，以本轮可用的 Path4 signal30/leader78/risk08 持仓快照复核 5/10/20D；equal-weight 收益为 `2.67%/15.79%/21.80%`，overlap `0/6`。
- 短窗收益与低重叠支持继续观察，但 event runner 不生成连续 CAGR/Sharpe/MaxDD/turnover，判定 `keep_watch`，不得 promote；pending audit 为 0，无 evict/archive。原计划 leader80 reference 无策略快照，未据此形成结论。

### 本轮候选 ID 与命令

- basket：`ai_glasses_edge_terminal_20260424_v0`；Path4 reference：`core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal30_leader78_20260811_short.json`。
- 命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal30_leader78_20260811_short.json`。

### 下一轮 focus 提示

- `frozen_candidate_audit` 下一轮先复核 20/40/60D 成熟期，观察 60D 是否仍接近零；第一条命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal30_leader78_20260812_mature.json`。

### Focus 候选池

- `frozen_candidate_audit`：AI-glasses@5/10/20、AI-glasses@20/40/60；`event_backtest_entry`：AI-glasses@signal30-risk08、AI-glasses@signal29-risk06；`event_basket_registry`：AI-glasses active、high-speed-PCB archived；`path4_comparison`：signal30-risk08、signal29-risk06。

## 2026-08-10 二次迭代记录（约 07:27 CST）

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 保持 `approved + source_audited + frozen`，以 Path4 risk04/exit70 对照复核 20/40/60D；equal-weight 收益为 `21.80%/26.82%/0.11%`，与 Path4 overlap `0/6`。
- 60D 收益几乎归零，且 runner 不生成连续 CAGR / Sharpe / MaxDD / turnover，判定 `keep_watch`，不能 promote；未写入 Path1-4 winner / robust，pending audit 为 0，无 evict/archive。

### 本轮候选 ID 与命令

- basket：`ai_glasses_edge_terminal_20260424_v0`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk04_20260810_iter2_mature.json`。
- 命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn --path4-sample-tag since_2026_01 --output-json <上述输出>`。

### 下一轮 focus 提示

- `event_backtest_entry` 改做 reference sensitivity：以本轮实跑的 Path4 signal30/leader80 对照同一冻结篮子，验证 overlap 是否仍为 0；第一条命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal30_leader80_next_short.json`。

### Focus 候选池

- `frozen_candidate_audit`：AI-glasses@5/10/20、AI-glasses@20/40/60；`event_backtest_entry`：AI-glasses@signal30-leader80、AI-glasses@risk06-reference。
- `event_basket_registry`：AI-glasses active、high-speed-PCB archived reference；`path4_comparison`：signal30-leader80、signal29-risk06。

## 2026-08-10 迭代记录

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 保持 `approved + source_audited + frozen`，以 Path4 risk04/exit70 对照复核 5/10/20D；equal-weight 收益 `2.67%/15.79%/21.80%`，与 Path4 持仓 overlap `0/6`，验证短窗独立性。
- runner 仍不生成连续 CAGR / Sharpe / MaxDD / turnover，因此判 `keep_watch`，不能 promote；未写入 Path1-4 winner / robust，pending audit 为 0，无 evict/archive。

### 本轮候选 ID 与命令

- basket：`ai_glasses_edge_terminal_20260424_v0`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk04_20260810_short.json`。
- 命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn --path4-sample-tag since_2026_01 --output-json <上述输出>`。

### 下一轮 focus 提示

- `frozen_candidate_audit` 已清零，下一轮改跑 20/40/60D 成熟期并继续用 risk04 对照；第一条命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk04_20260811_mature.json`。

### Focus 候选池

- `frozen_candidate_audit`：`ai_glasses_edge_terminal_20260424_v0@5/10/20`、`...@20/40/60`；`event_backtest_entry`：AI-glasses risk04 reference、risk06 reference。
- `event_basket_registry`：`ai_glasses_edge_terminal_20260424_v0`、`high_speed_pcb_copper_clad_server_20260624_v0`；`path4_comparison`：signal29-risk04、signal29-risk06。

## 2026-08-09 二次迭代记录（约 08:00 CST）

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 保持 `approved + source_audited + frozen`，以 5/10/20D 复核；equal-weight 收益 `2.67%/15.79%/21.80%`、seed-weight `2.63%/15.94%/21.99%`，与 Path4 signal29-risk06 overlap `0/6`，支持短窗独立性。
- runner 不生成连续 CAGR / Sharpe / MaxDD / turnover，因此只能 `keep_watch`，不能 promote，也未写入 Path1-4 winner / robust；pending audit 为 0，无 evict/archive。

### 本轮候选 ID 与命令

- basket：`ai_glasses_edge_terminal_20260424_v0`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk06_20260809_iter2_short.json`。
- 命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json <上述输出>`。

### 下一轮 focus 提示

- `frozen_candidate_audit` 已确认短窗，下一轮用 Path4 risk04/exit70 对照复核 overlap 是否仍为 0，并记录同一事件篮子的 reference sensitivity。第一条命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk04_next_short.json`。

### Focus 候选池

- `frozen_candidate_audit`：`ai_glasses_edge_terminal_20260424_v0@5/10/20`、`ai_glasses_edge_terminal_20260424_v0@20/40/60`；`event_backtest_entry`：`ai_glasses...@risk04_reference`、`ai_glasses...@risk06_reference`。
- `event_basket_registry`：`ai_glasses_edge_terminal_20260424_v0`、`high_speed_pcb_copper_clad_server_20260624_v0`；`path4_comparison`：`signal29_risk04_reference`、`signal29_risk06_reference`。

## 2026-08-09 迭代记录

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 已为 `approved + source_audited + frozen`，以 20/40/60 日 horizon 复跑；equal-weight 收益 `21.80%/26.82%/0.11%`，seed-weight `21.99%/26.93%/0.38%`，6 个标的与 Path4 参考持仓重合 `0/6`。
- 事件入口尚无连续 CAGR / Sharpe / MaxDD / turnover，不能晋级，判定 `keep_watch`；未写入 A股 Path1-4 winner / robust。

### 本轮候选 ID 与命令

- basket：`ai_glasses_edge_terminal_20260424_v0`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk06_20260809_mature.json`。
- 命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk06_20260809_mature.json`。

### 下一轮 focus 提示

- `frozen_candidate_audit` 已清零 pending；下一轮做 5/10/20 日短 horizon 检验并继续与 Path4 对照。第一条命令：`.venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk06_20260810_short.json`。

### Focus 候选池

- `frozen_candidate_audit`：`ai_glasses_edge_terminal_20260424_v0@5/10/20`、`ai_glasses_edge_terminal_20260424_v0@20/40/60`。
- `event_horizon_shape`：`ai_glasses_edge_terminal_20260424_v0_equal_weight`、`ai_glasses_edge_terminal_20260424_v0_seed_weight`。
- `path4_overlap_control`：`signal29_risk06_reference`、`signal29_risk04_reference`。

## 2026-08-08 二次迭代记录（约 07:30 CST）

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 保持 `approved + source_audited + frozen`，本轮以 Path4 capacity-v2 对照复跑 5/10/20D。假设是短窗收益连续为正且与强主题涌现低重叠；实际 equal-weight 为 `2.67%/15.79%/21.80%`，overlap `0/6`，支持独立性。
- runner 不产出连续 CAGR/Sharpe/MaxDD/turnover，故判 `keep_watch`，不进入 Path1-4 winner/tracked；`pending_audit_count=0`，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk10_cap05_exit64_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_short_next.json
```

### 下一轮 focus 提示

- 下一轮先补 20/40/60D 成熟期，仍以已审计 frozen basket 为唯一可回测入口；第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk06_20260809_mature.json
```

### Focus 候选池

- `event_basket_registry`：ai-datacenter-power-grid 草案、advanced-packaging-interconnect 草案（须 primary-source audit）；`frozen_candidate_audit`：AI-glasses frozen-6、PCB archive frozen-6；`event_backtest_entry`：AI-glasses 5/10/20、20/40/60；`path4_comparison`：signal29-risk06、capacity-v2。

## 2026-08-08 迭代记录（约 01:30 CST）

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 仍为 `approved + source_audited + frozen`，本轮以 Path4 signal29-risk06 复核 5/10/20D。假设是短窗收益连续为正且与强主题涌现低重叠；实际 equal-weight 为 `2.67%/15.79%/21.80%`、overlap `0/6`，支持独立性与短窗强度。
- 因事件 runner 不生成连续 CAGR/Sharpe/MaxDD/turnover，判 `keep_watch`，不得 promote，也不混入 Path1-4 winner/tracked；`pending_audit_count=0`，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk06_20260808_short.json
```

### 下一轮 focus 提示

- 最终 focus 为 `frozen_candidate_audit`；先继续用 active AI-glasses 的 20/40/60D 成熟期确认，两个草案 `ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0` 仍须 primary-source audit 后才能注册。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk06_20260809_mature.json
```

### Focus 候选池

- `event_basket_registry`：ai-datacenter-power-grid 草案、advanced-packaging-interconnect 草案（均须审计）；`frozen_candidate_audit`：AI-glasses frozen-6、PCB archive frozen-6。
- `event_backtest_entry`：AI-glasses 5/10/20、AI-glasses 20/40/60；`path4_comparison`：signal29-risk06、capacity-v2。

## 2026-08-07 二次迭代记录（约 07:24 CST）

### 上一轮候选与结果摘要

- 唯一 active 篮子 `ai_glasses_edge_terminal_20260424_v0` 继续满足 `approved + source_audited + frozen`，6 个候选均可回测、`pending_audit_count=0`。20/40/60D equal-weight 为 `21.80%/26.82%/0.11%`，seed-weight 为 `21.99%/26.93%/0.38%`。
- 本轮成功读取 Path4 `capacity_v2` reference，overlap 为 `0/6`、Path4 overlap weight 为 `0`。独立性成立，但 60D 优势基本消失，判 `keep_watch`；runner 不生成连续 CAGR/Sharpe/MaxDD/turnover，不能 promote，不混入 Path1-4 winner/tracked，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260807_iter2.json
```

### 下一轮 focus 提示

- 按轮换顺序回到 `event_basket_registry`。`ai_datacenter_power_grid_202607_v0` 与 `advanced_packaging_interconnect_202607_v0` 仍需 primary-source audit，未通过前不得注册；可执行的第一条确认命令先复核 active AI-glasses 的 5/10/20D 与 capacity-v2 overlap：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_short_next.json
```

### Focus 候选池

- `event_basket_registry`：ai-datacenter-power-grid、advanced-packaging-interconnect（均须先审计）；`frozen_candidate_audit`：AI-glasses frozen-6、PCB archive frozen-6。
- `event_backtest_entry`：AI-glasses 5/10/20、20/40/60；`path4_comparison`：capacity-v2、signal29-risk06。

## 2026-08-07 迭代记录

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 仍为 `approved + source_audited + frozen`，6 个候选均可回测，`pending_audit_count=0`。20/40/60D equal-weight 收益为 `21.80%/26.82%/0.11%`，seed-weight 为 `21.99%/26.93%/0.38%`。
- plan 原定 `capacity_v2` reference 但对应 strategy JSON 不存在，事件 runner 返回 `missing_reference_strategy`；本轮不把缺口当结果，补跑已存在且同端点的 Path4 signal29-risk04，overlap 为 `0/6`。独立性成立但 60D 优势消失，判 `keep_watch`；事件 runner 缺连续 CAGR/Sharpe/MaxDD/turnover，不能 promote，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_risk04_20260807.json
```

### 下一轮 focus 提示

- 最终 guard 已轮转为 `path4_comparison`；public 导出已补出 capacity-v2 的可读 strategy JSON，下一轮第一步重试 AI-glasses 对 capacity-v2 的 20/40/60D overlap 对照。两个拟新增篮子在 primary-source audit 完成前不得注册或回测；第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260808.json
```

### Focus 候选池

- `event_basket_registry`：ai-datacenter-power-grid、advanced-packaging-interconnect（均须先审计）；`frozen_candidate_audit`：AI-glasses frozen-6、PCB archive frozen-6。
- `event_backtest_entry`：AI-glasses 5/10/20、AI-glasses 20/40/60；`path4_comparison`：signal29-risk04、signal29-risk06。`capacity_v2` 仅在 strategy JSON 可读取后恢复为 reference。

## 2026-08-06 迭代记录

### 上一轮候选与结果摘要

- `ai_glasses_edge_terminal_20260424_v0` 已复核为 `approved + source_audited + frozen`，6 个候选均有 CNINFO 年报来源、时间戳与审计说明，`pending_audit_count=0`。本轮使用 Path4 signal29-risk06 做 20/40/60D 对照；equal-weight 收益为 `21.80%/26.82%/0.11%`，seed-weight 为 `21.99%/26.93%/0.38%`，overlap `0/6`。
- 低 overlap 证明事件线独立，但 60D 优势几乎消失，判 `keep_watch`，不混入 Path1-4 winner/robust/tracked。事件 runner 不生成连续净值，CAGR/Sharpe/MaxDD/turnover 不适用，不能据此 promote；无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260806.json
```

### 下一轮 focus 提示

- 最终 guard 已轮转到 `event_backtest_entry`；frozen-6 来源复核已完成，下一轮先做 AI-glasses 对 Path4 `capacity_v2` 的独立性复核。两个拟新增篮子 `ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0` 在 primary-source audit 完成前不得注册或回测；第一条可执行命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260807.json
```

### Focus 候选池

- `event_basket_registry`：ai-datacenter-power-grid、advanced-packaging-interconnect（均须先审计）；`frozen_candidate_audit`：AI-glasses frozen-6、PCB archive frozen-6 历史复核。
- `event_backtest_entry`：AI-glasses 20/40/60、AI-glasses 5/10/20；`path4_comparison`：signal29-risk06、capacity-v2。

## 2026-08-05 二次迭代记录（约 07:29 CST）

### 上一轮候选与结果摘要

- 对唯一 active、`approved + source_audited + frozen` 的 `ai_glasses_edge_terminal_20260424_v0` 确认 20/40/60D：equal-weight 为 `21.80%/26.82%/0.11%`，seed-weight 为 `21.99%/26.93%/0.38%`，与 Path4 signal29 robust overlap `0/6`。
- 20/40D 弹性有效，但 60D 优势接近消失，判 `keep_watch`；不并入 Path1-4 winner/robust/tracked。runner 不生成 CAGR/Sharpe/MaxDD/turnover，scorecard 显式记录连续净值指标缺口，因此不能 promote。registry/candidates 完整、pending audit 为 0，本轮无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260805_iter2.json
```

### 下一轮 focus 提示

- 最终 guard 预计转为 `frozen_candidate_audit`。先复核 AI-glasses frozen-6 的来源时间戳；两个拟新增篮子 `ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0` 在 primary-source audit 完成前不得注册或回测。审计未完成时的第一条可执行保底命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260806.json
```

### Focus 候选池

- `event_basket_registry`：ai-datacenter-power-grid、advanced-packaging-interconnect（均须先审计）；`frozen_candidate_audit`：AI-glasses frozen-6、PCB archive frozen-6 历史复核。
- `event_backtest_entry`：AI-glasses 20/40/60、AI-glasses 5/10/20；`path4_comparison`：signal29-risk06、capacity-v2。

## 2026-08-05 迭代记录（约 01:28 CST）

### 上一轮候选与结果摘要

- 对 `source_audited + frozen` 的 `high_speed_pcb_copper_clad_server_20260624_v0` 运行 20/40/60D 入口；20D equal/seed-weight 为 `-20.43%/-20.74%`，40/60D 仅 `29` 个交易日、尚未成熟，与 Path4 signal29 robust overlap `0/6`。
- 该篮子连续多轮 5/10/20D 或 20D 为负，低 overlap 不能抵消收益失败，判 `archive`；registry 已转 `archived + archive_only`，保留历史 snapshot，不进入 Path1-4 winner/robust/tracked。runner 不产 CAGR/Sharpe/MaxDD/turnover，scorecard 以 horizon return、eligible count 与 overlap 替代，不能据此 promote。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_signal29_20260805.json
```

### 下一轮 focus 提示

- 最终 guard 转为 `event_basket_registry`。当前只保留 AI-glasses active basket；下一轮第一动作是对 `ai_datacenter_power_grid_202607_v0` 与 `advanced_packaging_interconnect_202607_v0` 做 primary-source audit，未审计前不注册/回测。若审计仍未完成，第一条可执行保底命令是复核 AI-glasses 20/40/60D：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260806.json
```

### Focus 候选池

- `event_backtest_entry`：AI-glasses 20/40/60、PCB archive snapshot 20/40/60；`path4_comparison`：signal29-risk06、capacity-v2。
- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`（均须先审计）；`frozen_candidate_audit`：AI-glasses frozen-6、第五篮子 primary-source audit。

## 2026-08-04 二次迭代记录（约 07:29 CST）

### 上一轮候选与结果摘要

- 入口、registry 与 candidates 均完整：4 个 basket、2 个 active basket、24 个 backtest-ready candidate、`pending_audit_count=0`。本轮确认 `ai_glasses_edge_terminal_20260424_v0`，审计状态为 approved/source-audited，冻结候选 6 只。
- 等权篮子 20/40/60 日收益为 `21.80%/26.82%/0.11%`，seed-weighted 为 `21.99%/26.93%/0.38%`；与 Path4 signal29 当前参考持仓 overlap 为 `0/6`。中短 horizon 有效、60 日优势消失，判 `keep_watch`，不并入 Path1-4 winner/robust/tracked。
- Path5 runner 输出 horizon 收益、波动与 overlap，不生成 CAGR/Sharpe/MaxDD/turnover；该结构缺口已在事件 scorecard 中显式标记，因此不能据此 `promote`。无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260804_iter2.json
```

事件 scorecard 同样收录于 `results/research/a_share/research_iteration_scorecard_20260804_iter2.json`。

### 下一轮 focus 提示

- 最终 rotation 为 `frozen_candidate_audit`。由于 pending audit 已清零，下一轮应对另一 active basket `high_speed_pcb_copper_clad_server_20260624_v0` 做 20/40/60 日冻结池复核，并检查来源审计时间戳是否仍有效；第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_signal29_20260805_audit.json
```

### Focus 候选池

- `frozen_candidate_audit`：AI-glasses frozen-6、high-speed-PCB frozen-6；`event_backtest_entry`：AI-glasses-20/40/60、high-speed-PCB-20/40/60。
- `event_basket_registry`：AI-glasses active basket、high-speed-PCB active basket；`path4_comparison`：signal29-risk06、signal31-leader80。

## 2026-08-04 迭代记录（约 01:30 CST）

### 上一轮候选与结果摘要

- 对已完成来源审计的 `mrc_uec_ai_network_20260506_v0` 做冻结篮子 20/40/60 日确认：等权收益 `41.75%/30.40%/-10.99%`，seed-weighted 为 `43.85%/32.40%/-10.03%`，与 Path4 参考持仓 overlap `0/6`。短中窗事件弹性存在，但 60 日转负，假设“成熟事件在 60 日仍能延续”不成立，判 `archive`。
- registry 已改为 `archived` + `archive_only`，保留历史 snapshot，不再进入 active；本路径独立于 Path1-4 winner。event runner 不产 CAGR/Sharpe/MaxDD/turnover，scorecard 明确标注指标口径缺口，未据此做 `promote`。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_signal29_20260804.json
```

scorecard：`results/research/a_share/research_iteration_scorecard_20260804.json`。

### 下一轮 focus 提示

- 最终 guard 转到 `event_basket_registry`：先确认 AI 眼镜篮子的 registry/source audit 状态，再做 20/40/60 日衰减确认；审计通过后的第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_signal29_20260804_next.json
```

### Focus 候选池

- `frozen_candidate_audit`：AI-glasses、high-speed-PCB；`event_basket_registry`：AI-datacenter、advanced-packaging（均先审计来源）。
- `event_backtest_entry`：AI-glasses-20/40/60、high-speed-PCB-20/40/60；`path4_comparison`：signal29-risk06、signal30-risk12。

## 2026-08-03 二次迭代记录（07:18 CST）

### 上一轮候选与结果摘要

- 按 `event_basket_registry` 的可执行观察线复跑 `source_audited + frozen` 的 `ai_glasses_edge_terminal_20260424_v0` 20/40/60D。等权收益为 `21.80%/26.82%/0.11%`，seed-weight 为 `21.99%/26.93%/0.38%`，与 Path4 capacity-v2 overlap 为 `0/6`。
- 事件篮子独立性成立，但 60D 收益几乎消失，持续性假设未完全获支持，判定 `keep_watch`；不写入 Path1-4 winner/robust/tracked，无 evict/archive。
- 指标缺口：event runner 只计算离散事件 horizon return、eligible count 与 Path4 overlap，不生成连续组合净值，因此 CAGR、Sharpe、MaxDD、turnover 不适用；scorecard 已显式记录该替代口径。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260803_iter2.json
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260803_iter2.json`。

### 下一轮 focus 提示

- `ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0` 仍需 primary-source audit，审计前不得虚构回测。若下一交易端点到达而审计仍未完成，第一条可执行命令继续确认 AI 眼镜成熟窗：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_next.json
```

### Focus 候选池

- `event_basket_registry`：ai-datacenter-power-grid-v0、advanced-packaging-interconnect-v0（均须 source audit）；`frozen_candidate_audit`：AI 眼镜来源复核、现有非归档 frozen refresh。
- `event_backtest_entry`：AI-glasses 20/40/60、MRC/UEC 历史成熟窗；`path4_comparison`：AI-glasses vs capacity-v2、已归档篮子历史对照。

## 2026-08-03 迭代记录（01:18 CST）

### 上一轮候选与结果摘要

- 按 `path4_comparison` 复跑 `source_audited + frozen` 的 `ai_power_liquid_cooling_20260528_v0` 20/40/60D。20D/40D 等权收益为 `-4.69%/-31.46%`，seed-weight 为 `-3.11%/-30.83%`，60D 仍不足；与 Path4 capacity-v2 overlap 为 `0/6`。
- 独立性成立但成熟收益持续恶化，假设未获支持，判定 `archive`；registry 已将该篮子改为 `status=archived`、`backtest_status=archive_only`，保留历史快照但停止 active refresh。Path5 不改写 Path1-4 winner/robust/tracked。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_next.json
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260803.json`。

### 下一轮 focus 提示

- 转 `event_basket_registry`：第五篮子 `ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0` 仍缺 primary-source audit，不能直接回测。审计等待期间，第一条可执行命令复核仍在观察池的 AI 眼镜篮子：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_next.json
```

### Focus 候选池

- `event_backtest_entry`：AI-glasses 20/40/60、MRC/UEC 历史成熟窗；`path4_comparison`：AI-glasses vs capacity-v2、AI-power archived snapshot vs capacity-v2。
- `event_basket_registry`：ai-datacenter-power-grid-v0、advanced-packaging-interconnect-v0（均须 source audit）；`frozen_candidate_audit`：现有非归档 frozen refresh、AI 眼镜来源复核。

## 2026-08-02 二次迭代记录（08:42 CST）

### 上一轮候选与结果摘要

- 二次核验 registry：4 个 active `source_audited + frozen` basket、24 个 backtest-ready candidate、pending audit 0。PCB/覆铜板/服务器篮子 5/10/20D 等权收益 `-3.78%/-13.64%/-20.43%`，seed-weight `-3.31%/-13.50%/-20.74%`。
- 与 Path4 signal29 overlap 为 `0/6`；独立但三个 horizon 全负，判定 `archive`，停止同形扩参并保留历史快照，不进入 Path1-4 winner/robust/tracked。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_signal29_20260802.json
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260802_iter2.json`。

### 下一轮 focus 提示

- 转 `path4_comparison`，复核已审计 AI 液冷篮子 20/40/60D 与 capacity-v2；第五篮子仍须先完成 primary-source audit。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_next.json
```

### Focus 候选池

- `event_backtest_entry`：AI-power-liquid-cooling 20/40/60、AI-glasses 20/40/60；`path4_comparison`：AI-power vs capacity-v2、AI-glasses vs capacity-v2。
- `event_basket_registry`：ai-datacenter-power-grid-v0、advanced-packaging-interconnect-v0（须 source audit）；`frozen_candidate_audit`：24 条 frozen refresh、AI 眼镜来源复核。

## 2026-08-02 迭代记录（08:12 CST）

### 上一轮候选与结果摘要

- registry 仍为 4 个 active `source_audited + frozen` basket、24 个 backtest-ready candidate、pending audit 0。本轮按 `event_backtest_entry` 复跑 PCB/覆铜板/服务器篮子 5/10/20D，等权收益为 `-3.78%/-13.64%/-20.43%`，seed-weight 为 `-3.31%/-13.50%/-20.74%`。
- 与 Path4 signal29 current robust 的 overlap 为 `0/6`。独立性不是问题，但三个 horizon 全负，实验假设未获支持，判定 `reject` 并 `archive_same_shape`；不写入 Path1-4 winner/robust/tracked。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_signal29_20260802.json
```

完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260802.json`。

### 下一轮 focus 提示

- PCB 同形已归档，下一轮转 `path4_comparison`：复核已审计 AI 液冷篮子的 20/40/60D，并与 capacity-v2 比较持续性；第五篮子仍必须先完成 primary-source audit 才能注册。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_next.json
```

### Focus 候选池

- `event_backtest_entry`：AI-power-liquid-cooling 20/40/60、AI-glasses 20/40/60。
- `path4_comparison`：AI-power vs capacity-v2、AI-glasses vs capacity-v2。
- `event_basket_registry`：ai-datacenter-power-grid-v0、advanced-packaging-interconnect-v0（均须先 source audit）；`frozen_candidate_audit`：现有 24 条 frozen refresh、AI 眼镜来源复核。

## 2026-08-01 二次迭代记录（07:26 CST）

### 上一轮候选与结果摘要

- `frozen_candidate_audit` 巡检确认 registry 仍为 4 个 active `source_audited + frozen` basket、24 个 backtest-ready candidate、pending audit 0；上一轮 AI 眼镜篮子 20/40/60D 等权收益 `21.80%/26.82%/0.11%`，仍为 `keep_watch`。
- 本轮核对第五篮子草案 `ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`，registry 与 candidates 均无匹配。因缺少 primary-source audit 与冻结候选，本轮未实跑 Path5，不能写入 scorecard 或晋级；未跑原因及命令已记录，不影响 A股其它路径的 12 个有效实跑。

### 本轮候选 ID 与命令

```bash
rg -n "ai_datacenter_power_grid_202607_v0|advanced_packaging_interconnect_202607_v0" results/research/a_share/event_theme_registry.json results/research/a_share/event_theme_candidates.jsonl
```

结果为无匹配（exit 1），不是回测失败；完整证券 scorecard 与 not_run 记录：`results/research/a_share/research_iteration_scorecard_20260801_iter2.json`。

### 下一轮 focus 提示

- 最终 guard 已轮换到 focus=`event_backtest_entry / rotate`：第五篮子仍未审计，下一轮先对已审计冻结的 PCB 篮子做 5/10/20D 短窗复核；结果只作为事件路径独立 scorecard，不进入 Path1-4 winner。第一条可执行命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_signal29_20260802.json
```

### Focus 候选池

- `frozen_candidate_audit`：现有 24 条 frozen refresh、AI 眼镜 6 股来源复核。
- `event_basket_registry`：ai-datacenter-power-grid-v0、advanced-packaging-interconnect-v0（均须先 source audit）。
- `event_backtest_entry`：AI-power-liquid-cooling 20/40/60、PCB 5/10/20。
- `path4_comparison`：AI 眼镜 vs capacity-v2、AI power vs capacity-v2。

## 2026-08-01 迭代记录（01:20 CST）

### 上一轮候选与结果摘要

- `event_basket_registry` 巡检仍为 4 个 active basket、24 个 frozen/backtest-ready candidate、pending audit 0。本轮复跑 `source_audited + frozen` 的 `ai_glasses_edge_terminal_20260424_v0`：20/40/60D 等权收益 `21.80%/26.82%/0.11%`，seed-weight `21.99%/26.93%/0.38%`。
- 与 Path4 capacity-v2 的事件日前持仓 overlap 为 `0/6`。独立性假设成立，但成熟 60D 几乎归零，不支持强持续性，判定 `keep_watch`；不写入 Path1-4 winner/robust/tracked，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260801.json
```

### 下一轮 focus 提示

- focus=`event_basket_registry / rotate`：AI 眼镜 60D 已确认衰减，不再同形高频刷新。第五篮子 `ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0` 尚无 source-audited registry/candidate 记录，未跑原因为缺少 primary-source audit；下一轮第一条可执行核对命令：

```bash
rg -n "ai_datacenter_power_grid_202607_v0|advanced_packaging_interconnect_202607_v0" results/research/a_share/event_theme_registry.json results/research/a_share/event_theme_candidates.jsonl
```

### Focus 候选池

- `event_basket_registry`：ai-datacenter-power-grid-v0、advanced-packaging-interconnect-v0（均须先 source audit）。
- `frozen_candidate_audit`：现有 24 个 frozen refresh、AI 眼镜 6 股来源复核。
- `event_backtest_entry`：AI-power-liquid-cooling 20/40/60、PCB 5/10/20；`path4_comparison`：AI 眼镜 vs capacity-v2、AI power vs capacity-v2。

## 2026-07-31 迭代记录（07:55 CST）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `mrc_uec_ai_network_20260506_v0` 完成 20/40/60D：等权收益 `41.75%/30.40%/-10.99%`，seed-weight `43.85%/32.40%/-10.04%`；60D 已成熟，短窗爆发未延续，判定 `reject` 并转 archive，不再高频刷新同篮子。
- 与 Path4 capacity-v2 的 overlap 为 `1/6`，Path4 overlap weight `3.71%`。实验假设“低重叠事件篮子能在中周期持续跑赢强主题涌现”未获支持；不写入 Path1-4 winner/robust/tracked。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_20260731.json
```

### 下一轮 focus 提示

- focus=`path4_comparison`：转向已审计冻结的 `ai_glasses_edge_terminal_20260424_v0`，与 capacity-v2 做同口径 overlap/20-60D 对照。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_next.json
```

### Focus 候选池

- `path4_comparison`：ai-glasses-edge-terminal vs capacity-v2、ai-power-liquid-cooling vs capacity-v2。
- `event_backtest_entry`：ai-glasses-edge-terminal、high-speed-pcb-copper-clad-server。
- `source_audit`：下一条 pending seed、下一条 multi-source seed（当前 pending 为 0 时仅保留队列）。
- `basket_horizon`：20/40/60D mature、5/10/20D short review。

## 2026-07-30 二次迭代记录（07:24 CST）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `mrc_uec_ai_network_20260506_v0` 再跑 20/40/60D。20D/40D 等权收益为 `41.75%/30.40%`，seed-weight 为 `43.85%/32.40%`；60D 仍只有 59 个交易日，未成熟。
- 与 Path4 capacity-v2 的事件日前持仓 overlap 为 `1/6`、Path4 overlap weight `3.71%`。事件假设仅局部支持，判定 `keep_watch`；不伪造 CAGR、Sharpe、MaxDD、turnover，也不进入 Path1-4 winner/robust/tracked。registry 仍为 4 个 active basket、24 个 frozen/backtest-ready、pending audit 0，无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_20260730_iter2.json
```

Scorecard：`results/research/a_share/research_iteration_scorecard_20260730_iter2.json`。

### 下一轮 focus 提示

- 最终 guard 仍为 `event_backtest_entry / rotate`。等待第 60 个交易日后优先复跑同一篮子；若仍未成熟，继续明确记录数据缺口，不以 20/40D 爆发晋级。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_next.json
```

### Focus 候选池

- `event_backtest_entry`：MRC/UEC 20/40/60D、AI 眼镜 20/40/60D；`frozen_candidate_audit`：MRC/UEC、PCB/覆铜板。
- `path4_comparison`：MRC/UEC 对 capacity-v2、AI 眼镜对 capacity-v2；`event_basket_registry`：现有 MRC/UEC、现有 AI 眼镜，新增 seed 必须先完成来源审计。

## 2026-07-30 迭代记录

### 上一轮候选与结果摘要

- `mrc_uec_ai_network_20260506_v0` 保持 `approved + source_audited + frozen`，6 个候选的 20D/40D 等权收益为 `41.75%/30.40%`，60D 仅有 59 个交易日而未成熟；与 Path4 `capacity_v2` 的事件日前持仓 overlap 为 `1/6`、Path4 overlap weight `3.71%`。
- 事件假设仅获局部支持，判定 `keep_watch`；不伪造 CAGR、Sharpe、MaxDD 或 turnover，也不进入 Path1-4 winner/robust/tracked。无新增待审计 seed、无 evict/archive。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_20260730.json
```

Scorecard：`results/research/a_share/research_iteration_scorecard_20260730.json`。

### 下一轮 focus 提示

- 最终 guard 轮换到 `event_backtest_entry`；registry 当前为 24 个 frozen、`pending_audit_count=0`。下一轮待第 60 个交易日成熟后直接复跑同一篮子，并在执行前做轻量来源状态复核。第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_next.json
```

### Focus 候选池

- `frozen_candidate_audit`：`mrc_uec_ai_network_20260506_v0`、`high_speed_pcb_copper_clad_server_20260624_v0`。
- `event_backtest_entry`：MRC/UEC 20/40/60D、PCB 5/10/20D。
- `path4_comparison`：MRC/UEC 对 `capacity_v2`、PCB 对 `capacity_v2`。
- `event_basket_registry`：现有 MRC/UEC 冻结篮子、现有 PCB 冻结篮子；新增 seed 必须先完成来源审计。

## 2026-07-29 二次迭代记录（07:23 CST）

### 上一轮候选与结果摘要

- 已审计冻结篮子 `high_speed_pcb_copper_clad_server_20260624_v0` 完成 20/40/60 日入口复跑；有效样本仅 24 个交易日，20D equal/seed 分别约 `-20.43%/-20.74%`，40D/60D 样本不足。
- 与 Path4 capacity-v2 持仓重叠 `0/6`，但收益假设不成立，判定 `reject`；Path5 继续独立跟踪，不写入 A股 Path1-4 winner。

### 本轮候选 ID 与命令

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_capacity_v2_20260729_iter2_mature.json
```

### 下一轮 focus 提示

- focus：`frozen_candidate_audit`。先复核 registry 现有篮子 `mrc_uec_ai_network_20260506_v0` 的来源、冻结成分与 horizon 可用性，再执行入口回测。
- 第一条命令：

```bash
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_next_audit.json
```

### Focus 候选池

- `frozen_candidate_audit`：`mrc_uec_ai_network_20260506_v0`、`high_speed_pcb_copper_clad_server_20260624_v0`。
- `event_source_audit`：`mrc_uec_ai_network_20260506_v0`、`ai_glasses_edge_terminal_20260424_v0`。
- `short_horizon_recheck`：PCB 篮子 `5/10/20`、MRC/UEC 篮子 `5/10/20`。
- `path4_overlap`：MRC/UEC 对 capacity-v2、机器人供应链对 capacity-v2。

## 2026-07-29 迭代记录

### 上一轮候选与结果摘要

- `event_theme_registry.json` 维持 4 个 active basket、24 个 frozen/backtest-ready candidates，`pending_audit_count=0`。本轮复跑已审计冻结篮子 `ai_glasses_edge_terminal_20260424_v0` 的 20/40/60D：equal-weight 收益为 `21.80%/26.82%/0.11%`，seed-weight 为 `21.99%/26.93%/0.38%`，与 Path4 capacity-v2 事件日前持仓 overlap `0/6`。
- 实验假设“独立事件篮子在长 horizon 保持持续正收益”只获局部支持：20/40D 强、60D 几乎归零，判定 `keep_watch`；不写入 Path1-4 winner/robust/tracked。第五篮子仍缺 primary-source audit，未把计划 seed 当成有效结论；无 evict/archive。

### 本轮候选 ID 与命令

- 候选：`ai_glasses_edge_terminal_20260424_v0__mature_20_40_60`；审计状态 `approved + source_audited + frozen`，Path4 reference 为 `core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2`，输出 `results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260729.json`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260729.json`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260729.json`。

### 下一轮 focus 提示

- guard focus 为 `event_basket_registry`。`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0` 尚无通过审计的 registry/candidate 记录，故本轮不伪造第五篮子；先补 primary-source audit。审计等待期间的第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_next.json`。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`（均需 source audit 后才可 active）；`frozen_candidate_audit`：现有 24 个 frozen refresh、AI 眼镜 6 股来源复核；`event_backtest_entry`：MRC/UEC 20/40/60、AI 眼镜 60D 衰减复核；`path4_comparison`：MRC/UEC 对 capacity-v2、AI 眼镜对 capacity-v2。

## 2026-07-28 二次迭代记录（07:23 CST）

### 上一轮候选与结果摘要

- 对 `approved + source_audited + frozen` 的 `mrc_uec_ai_network_20260506_v0` 六股篮子执行 `20/40/60D` 成熟复核，并与 Path4 capacity-v2 的事件日前持仓比较。20D equal/seed-weight 为 `41.75%/43.85%`，40D 为 `30.40%/32.40%`；60D 仍只有 `56` 个交易日未成熟。与 Path4 overlap `1/6`、参考权重 `3.71%`，独立正收益假设获局部支持，判定 `keep_watch`。
- registry 保持 4 个 audited frozen basket、24 个 backtest-ready candidate、pending audit 0；不进入 Path1-4 winner/robust/tracked，无 evict/archive。

### 本轮候选 ID 与命令

- 候选/篮子：`mrc_uec_ai_network_20260506_v0__mature_20_40_60`；输出：`results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_20260728_iter2_mature.json`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_20260728_iter2_mature.json`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260728_iter2.json`。

### 下一轮 focus 提示

- 当前 focus 为 `path4_comparison`。下一轮复核 AI 眼镜篮子长 horizon 衰减，并继续用 capacity-v2 做 overlap；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `path4_comparison`：AI 眼镜 20/40/60、MRC/UEC 60D 成熟复核；`event_backtest_entry`：AI 眼镜成熟复核、高速 PCB 衰减复核；`event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`frozen_candidate_audit`：现有 24 个 frozen refresh、第五篮子 primary-source audit。

## 2026-07-28 迭代记录

### 上一轮候选与结果摘要

- 对 `approved + source_audited + frozen` 的 `ai_power_liquid_cooling_20260528_v0` 六股篮子执行 `20/40/60D` 复核，并以 Path4 `capacity_v2` 为参考。20D equal/seed-weight 为 `-4.69%/-3.11%`，40D 为 `-31.46%/-30.83%`，60D 仅有 40 个交易日而未成熟；与 Path4 overlap `0/6`。独立性成立但收益假设明显不成立，判定 `reject`，停止同形刷新，不进入 Path1-4 winner/robust/tracked。
- registry 仍为 4 个 audited frozen basket、24 个 backtest-ready candidate、pending audit 0；本轮无第五篮子可晋级、无 evict。

### 本轮候选 ID 与命令

- 候选/篮子：`ai_power_liquid_cooling_20260528_v0__mature_20_40_60`；输出：`results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_20260728_mature.json`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_20260728_mature.json`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260728.json`。

### 下一轮 focus 提示

- 最终 focus 为 `event_backtest_entry`。下一轮第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `event_backtest_entry`：MRC/UEC 60D 成熟复核、AI 眼镜 60D 衰减复核；`event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`frozen_candidate_audit`：现有 24 个 frozen refresh、第五篮子 primary-source audit；`path4_comparison`：capacity-v2、risk-control-v5。

## 2026-07-27 二次迭代记录（07:25 CST）

### 上一轮候选与结果摘要

- 对 `approved + source_audited + frozen` 的 `mrc_uec_ai_network_20260506_v0` 六股篮子执行成熟 `20/40/60D` 复核，并以 Path4 `capacity_v2` 为参考。20D equal/seed-weight 收益为 `41.75%/43.85%`，40D 为 `30.40%/32.40%`；60D 仍只有 `56` 个交易日，未成熟。与 Path4 overlap `1/6`、参考持仓权重 `3.71%`。独立正收益假设获局部支持，判定 `keep_watch`，不进入 Path1-4 winner/robust/tracked；registry 仍为 4 个 audited frozen basket、24 个 backtest-ready candidate、pending audit 0，无 evict。

### 本轮候选 ID 与命令

- 候选/篮子：`mrc_uec_ai_network_20260506_v0__mature_20_40_60`；输出：`results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_20260727_iter2_mature.json`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_20260727_iter2_mature.json`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260727_iter2.json`。

### 下一轮 focus 提示

- 当前 focus 为 `frozen_candidate_audit`，pending audit 已为 0；下一轮先复核 liquid-cooling 六股的 frozen/source 字段，再做成熟 20/40/60D 对照。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `frozen_candidate_audit`：现有 24 个 frozen refresh、第五篮子 primary-source audit；`event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`event_backtest_entry`：liquid-cooling 20/40/60、MRC/UEC 60D 成熟复核；`path4_comparison`：capacity-v2、risk-control-v5。

## 2026-07-27 迭代记录

### 上一轮候选与结果摘要

- 对已 `approved/source_audited/frozen` 的 `ai_glasses_edge_terminal_20260424_v0` 六股篮子执行成熟 `20/40/60D` 复核，并以 Path4 `capacity_v2` 为参考。等权/seed-weighted 收益分别为 `21.80%/21.99%`、`26.82%/26.93%`、`0.11%/0.38%`，与参考持仓重合 `0/6`。假设“事件线可提供独立且跨 horizon 持续的正收益”只在 20/40D 获支持，60D 优势消失，判定 `keep_watch`，不进入 Path1-4 winner/robust/tracked；registry 仍为 4 个 audited frozen basket，pending audit 为 0，无 evict。

### 本轮候选 ID 与命令

- 候选/篮子：`ai_glasses_edge_terminal_20260424_v0__mature_20_40_60`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260727_mature.json`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260727_mature.json`。完整 scorecard：`results/research/a_share/research_iteration_scorecard_20260727.json`。

### 下一轮 focus 提示

- 最终 focus 轮换为 `frozen_candidate_audit`。当前 pending audit 为 0，下一轮先复核 `mrc_uec_ai_network_20260506_v0` 的 frozen/source 字段，确认无漂移后做同口径成熟确认；第一条可执行命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `event_basket_registry`：`mrc_uec_ai_network_20260506_v0`、`ai_power_liquid_cooling_20260528_v0`；`event_backtest_entry`：MRC/UEC 20/40/60、liquid-cooling 20/40/60；`path4_comparison`：Path4 capacity-v2、risk-control-v5；`frozen_candidate_audit`：24 个 frozen candidate refresh、第五篮子 primary-source audit。

## 2026-07-26 二次迭代记录（07:19 CST）

### 上一轮候选与结果摘要

- 按 `path4_comparison` 复跑 `approved + source_audited + frozen` 的 `ai_glasses_edge_terminal_20260424_v0` 20/40/60D。equal-weight 20D/40D 收益为 `21.80%/26.82%`，60D 仅 `0.11%`；seed-weight 为 `21.99%/26.93%/0.38%`。与 Path4 capacity-v2 overlap `0/6`，独立性假设成立，但长 horizon 收益消失，判定 `keep_watch`，不是 promote；Path5 不写入 Path1-4 winner/robust/tracked，无 evict。

### 本轮候选 ID 与命令

- candidate/basket：`ai_glasses_edge_terminal_20260424_v0__mature_20_40_60`；审计状态：`approved + source_audited + frozen`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260726_iter2_mature.json`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260726_iter2_mature.json`。完整事件卡：`results/research/a_share/research_iteration_scorecard_20260726_iter2.json`；事件入口不伪造 CAGR/Sharpe/MaxDD/turnover。

### 下一轮 focus 提示

- 最终 guard 轮换为 `event_basket_registry`。先核对第五篮子候选是否尚未进入 registry/candidates，再做 primary-source audit；AI 眼镜 60D 已确认几乎归零，停止同形刷新。第一条可执行核对命令：`rg -n "ai_datacenter_power_grid_202607_v0|advanced_packaging_interconnect_202607_v0" results/research/a_share/event_theme_registry.json results/research/a_share/event_theme_candidates.jsonl`；审计通过后才注册最小篮子并运行 event entry。

### Focus 候选池

- `path4_comparison`：MRC/UEC vs capacity-v2、AI glasses vs capacity-v2；`event_backtest_entry`：MRC/UEC 60D、AI glasses 已成熟复核；`event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`frozen_candidate_audit`：第五篮子 primary-source audit、现有 24 个 frozen refresh。

## 2026-07-26 迭代记录

### 上一轮候选与结果摘要

- 按 `event_backtest_entry` 复跑 `approved + source_audited + frozen` 的 `mrc_uec_ai_network_20260506_v0` 20/40/60D。20D equal/seed-weight 收益为 `41.75%/43.85%`，40D 为 `30.40%/32.40%`；60D 只有 `56` 个交易日，仍未成熟。与 Path4 capacity-v2 的 overlap 为 `1/6`、Path4 overlap weight `3.71%`。假设获局部支持，判定 `keep_watch`，不是 promote；Path5 不写入 Path1-4 winner/robust/tracked，无 evict。

### 本轮候选 ID 与命令

- candidate/basket：`mrc_uec_ai_network_20260506_v0__mature_20_40_60`；审计状态：`approved + source_audited + frozen`；输出：`results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_20260726_mature.json`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_20260726_mature.json`。完整事件卡：`results/research/a_share/research_iteration_scorecard_20260726.json`；事件入口不伪造 CAGR/Sharpe/MaxDD/turnover。

### 下一轮 focus 提示

- 最终 guard 已轮换到 `path4_comparison`。MRC/UEC 需要至少再积累 4 个交易日后确认 60D；第一条命令沿用同一冻结篮子与 capacity-v2 对照：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_next_60d.json`；未成熟前最多 keep_watch。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`frozen_candidate_audit`：两只第五篮子 primary-source audit、现有 24 个 frozen candidate refresh。
- `event_backtest_entry`：MRC/UEC 60D 成熟确认、AI glasses 20/40/60D；`path4_comparison`：MRC/UEC vs capacity-v2、AI glasses vs capacity-v2。

## 2026-07-25 二次迭代记录（07:25 CST）

### 上一轮候选与结果摘要

- 复跑 `approved + source_audited + frozen` 的 `ai_power_liquid_cooling_20260528_v0` 20/40/60D。20D 等权/seed-weight 为 `-4.69%/-3.11%`，新成熟的 40D 为 `-31.46%/-30.83%`，60D 仍只有 40 个交易日；实验假设明确不成立，判定 `reject` 并停止同形刷新。
- 与 Path4 capacity-v2 的 overlap 仍为 `0/6`；Path5 不写入 Path1-4 winner/robust/tracked，无 evict，pending audit 仍为 0。

### 本轮候选 ID 与命令

- candidate/basket：`ai_power_liquid_cooling_20260528_v0__mature_20_40_60`；输出：`results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_20260725_iter2_mature.json`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_20260725_iter2_mature.json`。完整事件卡：`results/research/a_share/research_iteration_scorecard_20260725_iter2.json`。

### 下一轮 focus 提示

- 转向尚未在近两轮成熟卡中确认的 `mrc_uec_ai_network_20260506_v0`，不再刷新 AI power 同形篮子。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `event_basket_registry/frozen_candidate_audit`：`mrc_uec_ai_network_20260506_v0`、`ai_glasses_edge_terminal_20260424_v0`。
- `event_backtest_entry/path4_comparison`：MRC/UEC `20/40/60D` vs capacity-v2、AI glasses `20/40/60D` vs capacity-v2。

## 2026-07-25 迭代记录

### 上一轮候选与结果摘要

- 复跑已 `source_audited` 且冻结的 `ai_glasses_edge_terminal_20260424_v0`，horizon 为 `20/40/60` 日；equal-weight 收益为 `21.80%/26.82%/0.11%`，seed-weight 为 `21.99%/26.93%/0.38%`。20/40 日假设获支持，但 60 日收益几乎归零，判 `keep_watch`。
- 与 Path4 `capacity_v2` 当前持仓重叠为 `0/6`；这是一条独立事件观察线，不与 Path1-4 混算 winner，不改写 tracked，无 evict。事件入口不伪造 CAGR/Sharpe/MaxDD/turnover。

### 本轮候选 ID 与命令

- candidate/basket：`ai_glasses_edge_terminal_20260424_v0__mature_20_40_60`；输出：`results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260725_mature.json`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_20260725_mature.json`。

### 下一轮 focus 提示

- 最终 guard 为 `frozen_candidate_audit`：先确认 `ai_power_liquid_cooling_20260528_v0` 的冻结与来源审计口径，再做成熟 horizon 复核；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `event_basket_registry`：`ai_power_liquid_cooling_20260528_v0`、`mrc_uec_ai_network_20260506_v0`。
- `frozen_candidate_audit`：`ai_power_liquid_cooling_20260528_v0`、`mrc_uec_ai_network_20260506_v0`。
- `source_audit`：`ai_glasses_edge_terminal_20260424_v0`、`high_speed_pcb_copper_clad_server_20260624_v0`；`horizon_validation`：AI glasses `20/40/60`、AI power cooling `20/40/60`。
- `path4_overlap`：AI glasses vs `capacity_v2`、AI power cooling vs `capacity_v2`。

## 2026-07-24 二次迭代记录（07:25 CST）

### 上一轮候选与结果摘要

- 上一轮 `ai_power_liquid_cooling_20260528_v0` 的 5/10/20D 短窗为 `reject`，成熟窗为 `keep_watch`；本轮按 `path4_comparison` 再跑 20/40/60D，篮子继续为 `approved + source_audited + frozen`，pending audit 为 0。
- 20D 等权/seed-weight 收益为 `-4.69%/-3.11%`，40D/60D 仍只有 39 个可用交易日，无法形成完整窗口；与 Path4 `capacity_v2` 持仓 overlap `0/6`。判定 `keep_watch`，等待自然成熟，不写入 Path1-4 winner/robust/tracked，无 evict。

### 本轮候选 ID 与命令

- 事件篮子：`ai_power_liquid_cooling_20260528_v0`；horizon：`20/40/60`；输出：`results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_20260724_iter2_mature.json`。
- 实跑命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_20260724_iter2_mature.json`。

### 下一轮 focus 提示

- 最终 guard 轮换到 `event_basket_registry`；当前 registry 已有 4 个 source-audited frozen basket，下一轮先实跑尚未进入本轮 scorecard 的 `ai_glasses_edge_terminal_20260424_v0`。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4_capacity_v2_next.json`。

### Focus 候选池

- `event_basket_registry`：`ai_glasses_edge_terminal_20260424_v0`、`high_speed_pcb_copper_clad_server_20260624_v0`。
- `path4_comparison`：`ai_power_liquid_cooling_20260528_v0@20/40/60D`、`ai_glasses_edge_terminal_20260424_v0@20/40/60D`。
- `horizon_maturity`：`ai_power_liquid_cooling_20260528_v0@40D`、同篮子 `@60D`。
- `source_audit`：`ai_glasses_edge_terminal_20260424_v0`、`high_speed_pcb_copper_clad_server_20260624_v0`。
- `event_basket_construction`：当前等权篮子、当前 seed-weight 冻结篮子。

## 2026-07-24 收尾记录

### 上一轮候选与结果摘要

- 已审计冻结篮子 `ai_power_liquid_cooling_20260528_v0` 完成 5/10/20 与 20/40/60 两组入口。5D/10D/20D 等权收益 `-7.60%/-16.04%/-4.69%`，与 Path4 `capacity_v2` overlap `0/6`；短窗判 `reject`。
- 成熟窗目前只有 20D 有效，40D/60D 仅有 39 个交易日，判 `keep_watch` 等待自然成熟，不写入 Path1-4 winner/robust/tracked；pending audit 仍为 0。

### 本轮候选 ID 与命令

- 短窗命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_20260724_short.json`。
- 成熟窗使用同一入口和 `--horizons 20,40,60`，输出 `results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_20260724_mature.json`。

### 下一轮 focus 提示

- 继续 `path4_comparison`，优先成熟审计篮子，不刷新已 reject 的短窗同形；首条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_next_mature.json`。

### Focus 候选池

- `path4_comparison`：`ai_power_liquid_cooling_20260528_v0`、`high_speed_pcb_copper_clad_server_20260624_v0`。
- `event_basket_maturation`：上述两篮子的 `20/40/60` 成熟窗；均保持 `approved + source_audited + frozen` 后才实跑。

## 2026-07-23 收尾记录

### 上一轮候选与结果摘要

- 已审计冻结篮子 `high_speed_pcb_copper_clad_server_20260624_v0` 首次获得完整 20D：等权 `-20.43%`、seed-weight `-20.74%`，且与 Path4 `capacity_v2` overlap 仍为 `0/6`。成熟 20D 明确 `reject`；40D/60D 仍不足，但不再继续同形刷新。
- 5/10/20 与 20/40/60 两组入口均完成；Path5 不写入 A股 Path1-4 winner/robust/tracked，事件入口继续使用 horizon-return 而不伪造 CAGR/Sharpe/MaxDD/turnover。

### 本轮候选 ID 与命令

- 短窗命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_capacity_v2_20260723_short.json`。
- 成熟窗同命令使用 `--horizons 20,40,60`，输出 `results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_capacity_v2_20260723_mature.json`。

### 下一轮 focus 提示

- 当前 PCB 篮子停止刷新；下一轮第一条可执行命令转到另一个已 source-audited basket：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0_path4_capacity_v2_next.json`。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`frozen_candidate_audit`：两个第五篮子 primary-source audit、24 个 frozen refresh；`event_backtest_entry`：`ai_power_liquid_cooling_20260528_v0`、`ai_glasses_edge_terminal_20260424_v0`；`path4_comparison`：capacity_v2、新 2017 winner。scorecard：`results/research/a_share/research_iteration_scorecard_20260723.json`。

## 2026-07-22 收尾记录

- 上一轮候选与结果摘要：上一轮 PCB/覆铜板/服务器篮子 5D/10D 为负、20D 仅 18 个交易日；本轮保持 `source_audited / frozen / backtest_ready` 状态，对照 Path4 `capacity_v2` 复跑短窗与成熟窗。
- 本轮候选 ID 与命令：短窗 `high_speed_pcb_copper_clad_server_20260624_v0__short_5_10_20` 执行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_capacity_v2_20260722_short.json`；成熟窗同命令改为 `--horizons 20,40,60` 与输出 `_20260722_mature.json`。
- Scorecard 与判定：5D/10D 等权收益仍约 `-3.78%/-13.64%`，短窗判 `reject`；20D 只有 `19` 个交易日，40D/60D 仍不足，成熟窗判 `keep_watch`。Path4 overlap 仍为 `0/6`，说明解释层独立但尚无正收益证据；不写入 A股 Path1-4 winner/tracked。
- 下一轮 focus 提示：最终 guard 已转为 `event_basket_registry`；第一动作是给 `ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0` 中至少一个补 primary-source 审计并注册为第五篮子，未注册前不得当策略结论。当前第一条可执行复核命令仍是 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_capacity_v2_next_mature.json`。
- Focus 候选池：`path4_comparison` -> `capacity_v2`、`signal_quality_v4`；`event_backtest_entry` -> PCB 20/40/60、PCB 5/10/20；`event_basket_registry` -> `ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`frozen_candidate_audit` -> 24 个 frozen candidate refresh、第五篮子 primary-source audit。registry 保持 4 个 basket、24 个 audited candidate、pending audit 0。

## 2026-07-21 收尾记录

- 上一轮候选与结果摘要：上一轮已审计冻结篮子 `high_speed_pcb_copper_clad_server_20260624_v0` 的 5D/10D 为负、成熟窗不足；本轮继续使用 `source_audited` 的 6 只冻结候选，并将 Path4 参考统一为 `capacity_v2`，没有把 pending seed 当策略结论。
- 本轮候选 ID 与命令：短窗 `high_speed_pcb_copper_clad_server_20260624_v0__short_5_10_20` 执行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_capacity_v2_20260721_short.json`；成熟窗同命令改为 `--horizons 20,40,60` 与输出 `_20260721_mature.json`。
- Scorecard 与判定：5D/10D 等权收益仍为 `-3.78%/-13.64%`、seed-weight 为 `-3.31%/-13.50%`，Path4 overlap `0/6`；短窗假设不成立，判 `reject`。当前只有 18 个交易日，20/40/60D 均数据不足，判 `keep_watch`，不是 promote；事件入口不产 CAGR/Sharpe/MaxDD/turnover，缺口以 horizon-return 口径记录。
- 下一轮 focus 提示：最终 guard 已轮换到 `path4_comparison`；至少再积累 2 个交易日后先完成 20D，并继续与 `capacity_v2` 同参考比较。第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_capacity_v2_next_mature.json`。
- Focus 候选池：`event_basket_registry` -> `ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`frozen_candidate_audit` -> 两个第五篮子 primary-source audit、24 个 frozen candidate refresh；`event_backtest_entry` -> PCB 5/10/20、PCB 20/40/60；`path4_comparison` -> `capacity_v2`、`risk_control_v5`。
- evict/归档：短窗 timing 结果保留为 reject 历史；成熟窗留 watch，registry 与 24 个 frozen candidates 不物理删除。

## 2026-07-20 收尾记录

- 上一轮候选与结果摘要：上一轮 PCB/覆铜板篮子短窗为负且成熟窗不足；本轮先审计 registry/candidates，确认 `4` 个 basket、`24` 个 candidate 均为 `source_audited`、无缺失 `source_url`，再按最新 Path4 `capacity_v2` 参考复跑短窗与成熟窗。
- 本轮候选 ID 与命令：短窗执行 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_capacity_v2_20260720_short.json`；成熟窗同命令改为 `--horizons 20,40,60` 与 `_mature.json` 输出。
- Scorecard 与判定：5D/10D 等权收益 `-3.78%/-13.64%`、seed-weight `-3.31%/-13.50%`，Path4 overlap `0/6`；短窗 timing 假设未获支持，判定 `reject`。20/40/60D 只有 17 个交易日，判定 `keep_watch`（数据成熟观察），不是 promote；该入口不产 CAGR/Sharpe/MaxDD/turnover，缺口由 horizon-return 口径解释。
- 下一轮 focus 提示：至少再积累 3 个交易日后先复核 20D；第一条命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_capacity_v2_next_mature.json`。
- Focus 候选池：`event_basket_registry` -> `ai_datacenter_power_grid_202607_v0`、`advanced_packaging_interconnect_202607_v0`；`event_backtest_entry` -> PCB 20/40/60、PCB 5/10/20；`path4_comparison` -> Path4 `capacity_v2`、`signal_quality_v4`；`frozen_candidate_audit` -> 24 个 frozen candidate 复审、第五篮子 primary-source audit。
- evict/归档：短窗 timing 失败结果归入历史；registry 与 24 个 frozen candidates 不物理删除，成熟窗继续等待数据。

## 2026-07-19 收尾记录

- 上一轮候选与结果摘要：上一轮高速 PCB/服务器覆铜板篮子 10D 已转负、20D 未成熟；本轮继续使用已 `source_audited` 的冻结篮子 `high_speed_pcb_copper_clad_server_20260624_v0`，分别复跑 `5/10/20` 与 `20/40/60`，并与 Path4 `prom23/signal29/risk04/cap05` 参考持仓比较。
- 本轮候选 ID 与命令：短窗命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_prom23_signal29_risk04_20260719_short.json`；成熟窗同命令改为 `--horizons 20,40,60` 与 `_mature.json` 输出。
- Scorecard 与判定：6 只冻结候选的 5D/10D 等权收益为 `-3.78%/-13.64%`，seed-weight 为 `-3.31%/-13.50%`；20D 只有 17 个交易日，40D/60D 同样未成熟。与 Path4 参考持仓 overlap 为 `0/6`。事件后收益假设不成立，当前事件时点判定 `reject`，不写入 Path1-4 winner、robust 或 tracked；CAGR/Sharpe/MaxDD/turnover 缺口原因是事件入口只计算 horizon return。
- 下一轮 focus 提示：最终 guard 已轮换到 `frozen_candidate_audit`。第一动作先复核 24 个 frozen candidates 的 `source_url`、`audit_status` 与 `include_in_backtest`，并对两个第五篮子草案补 primary-source 审计；至少再积累 3 个交易日后，第一条回测命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2 --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_capacity_v2_next_mature.json`。
- Focus 候选池：`event_basket_registry` -> 第五篮子 `ai_datacenter_power_grid_202607_v0`、第五篮子 `advanced_packaging_interconnect_202607_v0`；`event_backtest_entry` -> PCB 篮子 20/40/60、PCB 篮子 5/10/20；`path4_comparison` -> Path4 `capacity_v2`、旧 `prom23/signal29/cap05`；`frozen_candidate_audit` -> 两个第五篮子草案各自的 primary-source audit。
- evict/归档：registry 仍为 4 个 active baskets、24 个 frozen candidates、pending audit 为 0；当前 PCB event timing 记为失败历史，不物理删除篮子。

## 2026-07-09 收尾记录

- 上一轮候选与结果摘要：上一轮同一高速 PCB/服务器覆铜板事件篮子 10D 已转负、20D/40D 未成熟；本轮继续使用已审计冻结篮子 `high_speed_pcb_copper_clad_server_20260624_v0`，先跑 20/40/60 成熟窗，再补 5/10/20 短窗，与 Path4 `prom23/signal29/risk04` 参考持仓做 overlap，不把事件 seed 写入 Path1-4 winner/tracked。
- 本轮候选 ID 与命令：成熟窗命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_prom23_signal29_risk04_20260709_mature.json`；短窗复核命令同上但 `--horizons 5,10,20`、输出 `results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_prom23_signal29_risk04_20260709_short.json`。
- Scorecard 与判定：候选数 `6`；20/40/60 因事件后仅 10 个可用交易日仍 `insufficient_data`。短窗 5D equal_weight `-3.78%`、seed_weight `-3.31%`，10D equal_weight `-13.64%`、seed_weight `-13.50%`，20D 仍不足；Path4 reference overlap `0/6`、overlap weight `0`。假设“事件篮子可领先 Path4 强主题持仓捕捉短窗收益”未被支持，判定 `reject`，不进入 winner/robust/tracked。
- 下一轮 focus 提示：最终 guard 轮换到 `path4_comparison`。第一条命令继续使用同一冻结篮子做成熟度与 Path4 reference 对照：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_prom23_signal29_risk04_next_mature.json`；若交易日仍不足，只记录成熟度，不晋级，且优先补一个新篮子的 source audit。
- Focus 候选池：`event_backtest_entry` -> `high_speed_pcb_copper_clad_server_20260624_v0` 的 `20/40/60` 成熟窗、同篮子 `5/10/20` 压力复核；`path4_comparison` -> 对 `prom23/signal29/risk04`、对 `prom24/signal29/risk04`；`frozen_candidate_audit` -> 24 个 frozen candidate source 复核、第五事件篮子草案 source audit；`event_basket_registry` -> 既有 4 个 active basket 状态复核、第五事件篮子草案。
- evict/归档：本轮没有新增事件篮子；同一高速 PCB/覆铜板篮子作为短窗交易候选 `reject`，旧未跟踪输出 `...path4winner_prom20signal29_20260703_iter2.json` 继续不纳入本次提交。

## 2026-07-08 收尾记录

- 上一轮候选与结果摘要：上一轮同一高速 PCB/服务器覆铜板事件篮子仍在成熟度跟踪；本轮继续使用已审计冻结篮子 `high_speed_pcb_copper_clad_server_20260624_v0`，与 Path4 `prom22/signal29/risk04` 参考持仓做 overlap，不把事件 seed 写入 Path1-4 winner/tracked。
- 本轮候选 ID 与命令：复跑 `high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 10,20,40 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal29_risk04_20260708_iter2_mature.json`。
- Scorecard 与判定：候选数 `6`；10D equal_weight `-13.64%`、seed_weight `-13.50%`，20D/40D 仍 `insufficient_data`；Path4 reference overlap `0/6`、overlap weight `0`。假设“事件篮子可领先 Path4 强主题持仓”未被支持，判定 `reject`，不进入 winner/robust/tracked。
- 下一轮 focus 提示：最终 guard 给 `event_backtest_entry`。第一条命令等 20D 成熟后复核同篮子：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_prom23_signal29_risk04_next_mature.json`；若交易日仍不足，只记录成熟度，不晋级。
- Focus 候选池：`event_backtest_entry` -> `high_speed_pcb_copper_clad_server_20260624_v0` 的 `20/40/60` 成熟窗、同篮子 `5/10/20` 压力复核；`path4_comparison` -> 对 `prom23/signal29/risk04`、对 `prom22/signal29/risk04`；`frozen_candidate_audit` -> 24 个 frozen candidate source 复核、第五事件篮子草案 source audit；`event_basket_registry` -> 既有 4 个 active basket 状态复核、第五事件篮子草案。
- evict/归档：本轮没有新增事件篮子；旧未跟踪输出 `...path4winner_prom20signal29_20260703_iter2.json` 保持未纳入本次提交。

## 2026-07-08 迭代状态

- 上一轮候选/结果摘要：上一轮 `high_speed_pcb_copper_clad_server_20260624_v0` 5D 为负、10D/20D 不足；本轮先尝试 10/20/40 成熟窗，仍因交易日不足，再改用 5/10/20 复核，不把事件 seed 写入 A股 Path1-4 winner/tracked。
- 本轮候选 ID 与命令：复跑 `high_speed_pcb_copper_clad_server_20260624_v0`；成熟窗命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 10,20,40 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal29_risk06_20260708_iter.json`；短窗复核命令同上但 `--horizons 5,10,20`、输出 `..._20260708_iter_short.json`。
- Scorecard 与判定：候选数 `6`；10/20/40 全部 `insufficient_data`。短窗 5D equal_weight `-3.78%`、seed_weight `-3.31%`，10D/20D 仍不足；Path4 reference 使用 `prom22/signal29/risk06/cap05/exit68`，overlap `0/6`、Path4 overlap weight `0`。判定 `keep_watch`，事件篮子仍是独立线索但未成熟且 5D 负，不晋级。
- 审计状态：registry/candidates 入口完整，`basket_count=4`、`active_basket_count=4`、`pending_audit_count=0`、`backtest_ready_count=24`；本轮没有新增第五篮子，因为没有新的可审计 source seed。
- 下一轮 focus：最终 guard 给 `frozen_candidate_audit`。第一动作先复核 `results/research/a_share/event_theme_registry.json` 与 `results/research/a_share/event_theme_candidates.jsonl` 中 24 个 frozen candidates 的 `source_url/audit_status/include_in_backtest`；若 audit 仍为 0 缺口，再执行成熟窗命令 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 10,20,40 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap05_exit70_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal29_risk04_next_mature.json`。
- Focus 候选池：`frozen_candidate_audit` -> 24 个 frozen candidate source 复核、第五事件篮子草案 source audit；`event_basket_registry` -> 第五事件篮子草案、既有 4 个 active basket 的状态复核；`event_backtest_entry` -> `5/10/20` 短窗复核、`10/20/40` 成熟窗复核；`path4_comparison` -> `high_speed_pcb_copper_clad_server_20260624_v0` 对 `risk04` Path4 robust、同篮子对 `risk06` Path4 robust。

## 2026-07-07 迭代状态

- 上一轮候选/结果摘要：上一轮 `high_speed_pcb_copper_clad_server_20260624_v0` 5D 仍为负、10D/20D 不足；本轮继续复跑同一冻结事件篮子，与 Path4 robust `prom22/signal29/risk06/cap05/exit68` 做成熟度和 overlap 对照，不把事件 seed 写入 winner/tracked。
- 本轮候选 ID 与命令：复跑 `high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal29_risk06_20260707_iter2.json`。
- Scorecard 与判定：候选数 `6`；5D equal_weight `-3.78%`、seed_weight `-3.31%`，10D/20D 仍因 `available_trading_days=9` 为 `insufficient_data`；单票 5D 中深南电路 `+3.73%`、沪电股份 `+1.16%`，其余四只为负。Path4 robust overlap 继续为 `0/6`，说明该事件篮子仍是独立事件线索；判定 `keep_watch`，不进入 winner/robust/tracked。
- 审计状态：registry/candidates 入口完整，当前篮子候选均有 source URL，未新增 pending seed；本轮信息增量是成熟度推进到 5D 有效但 10D/20D 尚不足。
- 下一轮 focus：第一条命令建议等窗口成熟后补 10/20/40 或 20/40/60 horizon：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 10,20,40 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal29_risk06_next_mature.json`；若交易日仍不足，只记录成熟度，不晋级。
- Focus 候选池：`path4_comparison` -> `high_speed_pcb_copper_clad_server_20260624_v0`、下一只已审计强主题 overlap 篮子；`event_basket_registry` -> 第五事件篮子草案、既有 24 个 frozen candidate 的 source audit 复核；`event_backtest_entry` -> `5/10/20` 短窗复核、`10/20/40` 成熟窗复核。

## 2026-07-06 迭代状态

- 上一轮候选/结果摘要：上一轮同一 `high_speed_pcb_copper_clad_server_20260624_v0` 事件篮子已确认 5D 为负且 Path4 robust overlap 为 `0/6`；本轮继续用已有 detail 的 Path4 robust 做成熟度复核，不把事件 seed 写入 winner/tracked。
- 本轮候选 ID 与命令：复跑 `high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal29_risk06_20260706_iter.json`。
- 入口结果：候选数 `6`；5D equal_weight 收益 `-3.78%`、seed_weight 收益 `-3.31%`，10D/20D 仍为 `insufficient_data`。有效 Path4 robust reference overlap 仍为 `0/6`、overlap weight `0`。
- 巡检结论：Path5 registry/candidates 入口完整，当前篮子仍是独立事件线索，但 5D 负样本且 10D/20D 未成熟，不能作为有效事件策略结论，也不进入 winner/robust/tracked。
- 下一轮 focus：最终 guard 给 `event_basket_registry`。下一轮第一动作先巡检 `event_theme_registry.json` 与 `event_theme_candidates.jsonl`，补一个第五事件篮子草案并完成来源审计；若没有足够可审计事件，再保底复跑同篮子成熟度：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal29_risk06_next.json`；若 10D/20D 仍不足，只记录成熟度，不晋级。

## 2026-07-05 迭代状态

- 上一轮候选/结果摘要：上一轮 `high_speed_pcb_copper_clad_server_20260624_v0` 已给出 5D 负收益，但 Path4 reference 缺 detail；本轮改用已有 detail 的 Path4 robust 做有效 overlap，对事件入口与 Path4 强主题涌现关系进行复核。
- 本轮候选 ID 与命令：复跑 `high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal29_risk06_20260705_iter.json`。
- 入口结果：候选数 `6`；5D equal_weight 收益 `-3.78%`、seed_weight 收益 `-3.31%`，10D/20D 仍为 `insufficient_data`。有效 Path4 robust reference overlap 为 `0/6`、overlap ratio `0.0`、overlap weight `0`。
- 巡检结论：Path5 registry/candidates 仍完整，未新增未审计 seed；本轮信息增量是同一 PCB/覆铜板服务器事件篮子与 Path4 robust 近端持仓完全不重叠，说明它仍是独立事件线索，且当前 5D 负样本不能晋级 winner/robust/tracked。
- 下一轮 focus：若最终 guard 仍给 `path4_comparison`，下一轮第一动作应等待更多交易日后继续同篮子 10D/20D 成熟度；首条命令建议 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal29_risk06_next.json`；若 10D/20D 仍不足，只记录成熟度，不晋级。

## 2026-07-04 07:03 CST 状态

- 上一轮候选/结果摘要：上一轮 `high_speed_pcb_copper_clad_server_20260624_v0` 交易日不足；本轮继续复跑同一冻结事件篮子，并尝试与本轮 Path4 `prom24/signal29/risk10/cap05/exit60` 对照，不把事件 seed 写入 winner/tracked。
- 本轮候选 ID 与命令：复跑 `high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom24_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk10_cap05_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_prom24_signal29_risk10_cap05_exit60_20260704_iter.json`。
- 入口结果：候选数 `6`；5D equal_weight 收益 `-3.78%`、seed_weight 收益 `-3.31%`，10D/20D 仍为 `insufficient_data`，单票可用交易日为 `7`。`path4_reference_overlap.status=missing_reference_strategy`，原因是本轮 `prom24/signal29` 没进入 public strategy detail。
- 巡检结论：Path5 registry/candidates 完整，`basket_count=4`、`frozen_candidate_count=24`、`pending_audit_count=0`、`backtest_ready_count=24`；本轮没有新增有效策略结论，也没有新增第五事件篮子。
- 下一轮 focus：最终 guard 给出 `path4_comparison`。下一轮第一动作应改用已存在 detail 的 Path4 tracked-only robust 做有效 overlap：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal29_risk06_20260704_next.json`；若 10D/20D 仍不足，只记录成熟度，不晋级。

## 2026-07-01 20:58 CST 状态

- 上一轮候选/结果摘要：上一轮 `high_speed_pcb_copper_clad_server_20260624_v0` 已有 4 个可用交易日但不足 5D；本轮继续验证事件回测入口与 Path4 robust 对照，不把事件 seed 写入 winner/tracked。
- 本轮候选 ID 与命令：复跑 `high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom20_signal29_risk12_next2.json`。
- 入口结果：候选数 `6`，5/10/20 日 equal_weight 与 seed_weight 仍全部为 `insufficient_data / eligible_count=0`；单票可用交易日仍为 `4`，不足 5D。该结果只证明入口、冻结篮子与输出链路可用，不构成有效事件策略结论。
- 巡检结论：本轮无 pending audit、无新增事件篮子、无 tracked/winner 变化；Path5 与 Path4 比较仍需等事件后交易日成熟，不能用未成熟 seed 解释 Path4 强主题结果。
- 下一轮 focus：最终 guard 给出 `path4_comparison`；下一轮第一动作继续复跑同一篮子成熟度，并与 Path4 当前 robust 对照，输出避免覆盖本轮文件：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk08_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal28_risk08_next3.json`。

## 2026-07-01 05:26 CST 状态

- 上一轮候选/结果摘要：上一轮 `high_speed_pcb_copper_clad_server_20260624_v0` 仍因事件后交易日不足无法形成 5D/10D/20D 组合收益；本轮继续复核入口与 Path4 overlap，不把事件 seed 写入 winner/tracked。
- 本轮候选 ID 与命令：复跑 `high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom20_signal29_risk12_next.json`。
- 入口结果：候选数 `6`，5/10/20 日 equal_weight 与 seed_weight 均为 `insufficient_data / eligible_count=0`；单票可用交易日增加到 `4`，仍不足 5D。有效 Path4 robust overlap 状态为 `ok`，Path4 持仓数 `18`，overlap `0/6`、Path4 overlap weight `0`。
- 巡检结论：最终 guard 为 pass，Path5 当前 `basket_count=4`、`frozen_candidate_count=24`、`pending_audit_count=0`、`backtest_ready_count=24`；本轮没有新增有效策略结论，也没有新增第五事件篮子。
- 下一轮 focus：最终 guard 给出 `event_backtest_entry`。下一轮第一动作继续复跑同一篮子成熟度，若 5D 仍不足只记录 `available_trading_days`；首条命令沿用 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom20_signal29_risk12_next2.json`。

## 2026-06-30 17:26 CST 状态

- 上一轮候选/结果摘要：上一轮 `high_speed_pcb_copper_clad_server_20260624_v0` 仍因事件后交易日不足无法形成 5D/10D/20D 组合收益；本轮继续复核入口与 Path4 overlap，不把事件 seed 写入 winner/tracked。
- 本轮候选 ID 与命令：复跑 `high_speed_pcb_copper_clad_server_20260624_v0` 两次。第一次用本轮 Path4 risk10 对照，输出 `...path4_prom20_signal28_risk10_cap05_exit64.json`，但 reference strategy detail 缺失；第二次改用当前 Path4 robust `core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn`，命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom20_signal29_risk12.json`。
- 入口结果：候选数 `6`，5/10/20 日 equal_weight 与 seed_weight 均为 `insufficient_data / eligible_count=0`；单票可用交易日仍只有 `3`。有效 Path4 robust overlap 状态为 `ok`，Path4 持仓数 `18`，overlap `0/6`、Path4 overlap weight `0`。
- 巡检结论：最终 guard 为 pass，Path5 当前 `basket_count=4`、`frozen_candidate_count=24`、`pending_audit_count=0`、`backtest_ready_count=24`；本轮没有新增有效策略结论。
- 下一轮 focus：最终 guard 给出 `frozen_candidate_audit`。下一轮第一动作应先复核 `results/research/a_share/event_theme_registry.json` 与 `results/research/a_share/event_theme_candidates.jsonl` 中 24 个 frozen candidates 的 `source_url/audit_status/include_in_backtest`，确认 `pending_audit_count=0` 后再复跑本篮子成熟度；复跑命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom20_signal29_risk12_next.json`。

## 2026-06-30 06:12 CST 状态

- 上一轮候选/结果摘要：上一轮 `high_speed_pcb_copper_clad_server_20260624_v0` 仍因事件后交易日不足而无法形成 5D/10D/20D 组合收益；本轮继续验证入口，不把事件 seed 写入 winner/tracked。
- 本轮候选 ID 与命令：复跑 `high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`。
- 入口结果：候选数 `6`，5/10/20 日 equal_weight 与 seed_weight 均为 `insufficient_data / eligible_count=0`；单票可用交易日仍只有 `3`，不足以出 5D 结果。
- 巡检结论：最终 guard 为 pass，Path5 focus 为 `path4_comparison`；本轮没有 pending audit，也没有新增有效策略结论。
- 下一轮 focus：优先把同一篮子与本轮新 Path4 `signal28/risk10/cap05/exit64` 做 overlap/成熟度对照，首条命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk10_cap05_exit64_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_prom20_signal28_risk10_cap05_exit64.json`；若交易日仍不足，只记录 `available_trading_days`，不晋级。

## 2026-06-29 17:30 CST 状态

- 上一轮候选/结果摘要：上一轮 `high_speed_pcb_copper_clad_server_20260624_v0` 因事件日至本地行情太短仍为 `insufficient_data`；本轮继续只验证入口，不把事件 seed 写入 winner/tracked。
- 本轮候选 ID 与命令：复跑 `high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`。
- 入口结果：候选数 `6`，5/10/20 日等权与 seed 权重组合均为 `insufficient_data / eligible_count=0`；Path4 reference overlap 为 `0/6`，`overlap_ratio_of_basket=0.0`。
- 巡检结论：最终 guard 为 pass，Path5 focus 转为 `event_backtest_entry`；本轮没有 pending audit，也没有新增有效策略结论。
- 下一轮 focus：优先等行情窗口补足后继续 event backtest entry；首条命令仍为上述 `event_theme_backtest_entry.py` 复跑。若需要新增信息而非等待行情，先登记第五个事件篮子草案并完成来源审计。

## 2026-06-29 05:25 CST 状态

最终 guard 入口为 `pass`，Path5 当前 `basket_count=4`、`frozen_candidate_count=24`、`pending_audit_count=0`、`backtest_ready_count=24`。本轮没有新增第五篮子，也没有把事件 seed 当成 winner/robust/tracked 策略结论。

本轮复跑最小事件入口：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`。

结果：`high_speed_pcb_copper_clad_server_20260624_v0` 仍为 6 个候选，`002463.SZ 沪电股份`、`300476.SZ 胜宏科技`、`002916.SZ 深南电路`、`603228.SH 景旺电子`、`600183.SH 生益科技`、`688183.SH 生益电子` 均为 `status=ok` 且有 source URL；但事件日 `2026-06-24` 到本地行情 `2026-06-26` 只有 `2` 个可用交易日，5D/10D/20D 组合收益仍为 `insufficient_data`。Path4 reference 为 `2026-05-29` 快照，Path4 持仓数 `18`，overlap 为 `0/6`、Path4 overlap weight `0`。

结论：该篮子继续只证明事件入口、来源审计和 Path4 overlap 对比链路可跑，不能作为成熟收益结论，也不能与 Path4 强主题涌现做 winner 级比较。最终 focus 为 `frozen_candidate_audit`；下一轮第一动作应复核 24 个 frozen candidates 的 source URL 与 `include_in_backtest` 状态，确认 `pending_audit_count` 仍为 `0` 后再复跑同一篮子的 5D/10D/20D：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29_next.json`。

## 2026-06-28 17:40 CST 状态

最终 guard 入口为 `pass`，Path5 当前 `basket_count=4`、`frozen_candidate_count=24`、`pending_audit_count=0`、`backtest_ready_count=24`。本轮没有新增第五篮子，也没有把待审计 seed 当成策略结论。

本轮复跑最小事件入口：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`。

结果：6 个候选均为 `status=ok` 且有 source URL，但事件日 `2026-06-24` 距本地行情 `2026-06-26` 仍只有约 2 个可用交易日，5D/10D/20D 的 equal_weight 与 seed_weight 组合收益均为 `insufficient_data`。Path4 reference 为 `2026-05-29` 快照，Path4 持仓数 `18`，与该 PCB/覆铜板篮子 overlap 为 `0/6`、Path4 overlap weight `0`。

结论：该篮子继续只证明入口、来源与 Path4 overlap 对比链路可跑，不能进入 winner/robust/tracked，也不能与 Path4 强主题收益做成熟比较。最终 focus 为 `path4_comparison`；下一轮第一条命令应等交易日成熟后复跑同一短窗，并同时准备第五事件篮子草案：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`。

## 2026-06-27 19:24 CST 状态

最终 guard 入口为 `pass`，Path5 当前 `basket_count=4`、`frozen_candidate_count=24`、`pending_audit_count=0`，说明 `high_speed_pcb_copper_clad_server_20260624_v0` 已从待审计队列进入可审计/可入口状态；本轮没有新增事件 seed 或第五篮子。

本轮执行最小事件入口：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_prom20_signal29_risk12.json`。

结果：6 个候选均有 source URL 并返回 `status=ok`，但事件日 `2026-06-24` 距 A股本轮行情 as-of `2026-06-26` 只有约 2 个可用交易日，20D/40D/60D 组合收益均为 `insufficient_data`；Path4 reference 事件日前快照为 `2026-05-29`，Path4 持仓数 `18`，与该 PCB/覆铜板篮子 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：该篮子目前只能证明事件入口和来源审计链路可跑，不能作为有效收益结论，也不能进入 winner/robust/tracked。最终 focus 为 `frozen_candidate_audit`；下一轮第一动作应复核 24 个 frozen candidates 的来源仍有效，并在交易日成熟后重跑同一篮子成熟度：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_prom20_signal29_risk12_next.json`。

## 2026-06-25 06:56 CST 状态

开局 guard 显示 Path5 有 `pending_audit_count=6`，本轮读取 `results/research/a_share/event_theme_registry.json` 与 `results/research/a_share/event_theme_candidates.jsonl`，确认事件篮子为 4 个、候选 24 个，其中 18 个 `source_audited/include_in_backtest=true`，新增 `high_speed_pcb_copper_clad_server_20260624_v0` 的 6 个候选仍为 `pending_primary_source_review/include_in_backtest=false`。

本轮没有执行 `scripts/event_theme_backtest_entry.py`，原因是 `high_speed_pcb_copper_clad_server_20260624_v0` 尚未完成一手来源审计；不能把 `002463.SZ 沪电股份`、`300476.SZ 胜宏科技`、`002916.SZ 深南电路`、`603228.SH 景旺电子`、`600183.SH 生益科技`、`688183.SH 生益电子` 当作有效事件策略结论。

最终 guard focus 转为 `event_backtest_entry`，但下一轮第一动作仍必须先完成该篮子的公告/交易所/公司披露来源审计；审计通过后再运行最小事件入口并与 Path4 强主题比较。保底命令草案：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`；仅在 6 个 seed 审计通过后执行。

## 2026-06-24 19:22 CST 状态

开局 guard focus 为 `event_basket_registry`，本轮优先补第四个冻结事件篮子草案，而不是继续只复跑 AI 眼镜篮子。已读取 `results/research/a_share/event_theme_registry.json`、`results/research/a_share/event_theme_candidates.jsonl` 与 `results/research/a_share/event_theme_audit.jsonl`，并把本轮新增 seed 全部标记为待审计，不进入有效策略结论。

本轮新增 basket id：`high_speed_pcb_copper_clad_server_20260624_v0`，主题为 `高速 PCB 与服务器覆铜板`，状态 `source_audit_started`，`frozen=true`，`backtest_status=pending_source_audit`。新增 pending audit candidates 为 `002463.SZ 沪电股份`、`300476.SZ 胜宏科技`、`002916.SZ 深南电路`、`603228.SH 景旺电子`、`600183.SH 生益科技`、`688183.SH 生益电子`；均为 `audit_status=pending_primary_source_review`、`include_in_backtest=false`、`source_type=pending_company_disclosure_review`。

本轮没有执行 `scripts/event_theme_backtest_entry.py`，原因是新增 basket 尚未完成一手来源审计；也没有把这 6 个待审计 seed 作为 backtest-ready 事件篮子或 Path4 overlap 结论。A股 Path5 当前有效推进点是第四篮子入口和审计队列，而不是 winner/robust/tracked 切换。

下一轮第一动作：完成 `high_speed_pcb_copper_clad_server_20260624_v0` 的公告/交易所/公司披露来源审计，通过后才冻结 backtest-ready 候选并运行最小事件入口。保底命令草案：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk10_cap06_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4risk10cap06.json`；仅在审计通过后执行。

## 2026-06-24 06:57 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。上一轮 AI 眼镜篮子 20D 正样本仍缺 40D/60D 成熟度；本轮没有新增事件 seed 或第四篮子，继续做 Path4 comparison。

本轮先用新增 Path4 `signal30/leader78/risk12/cap06` 参考跑事件入口：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4signal30leader78.json`。该输出的 20D 收益有效，但因 signal30 未进入 public strategy detail，`path4_reference_overlap.status=missing_reference_strategy`，不能作为有效 overlap 结论。

随后用最终仍在位的 Path4 winner/robust 主体补跑有效对照：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29_rerun_20260624.json`。

结果：事件日 `2026-04-24` 后 6 个冻结候选 20D 等权收益 `21.80%`、seed weight 收益 `21.99%`；40D/60D 仍为 `insufficient_data`。有效 Path4 reference 事件日前快照为 `2026-03-31`，Path4 持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续提供独立于 Path4 强主题涌现的正 20D 线索，但 40D/60D 未成熟，且 signal30 新候选没有 detail overlap，不能进入 winner/robust/tracked。最终 guard 将下一轮 focus 转到 `event_basket_registry`；第一动作应先补第四个冻结事件篮子草案并完成来源审计，而不是继续只复跑同一 AI 眼镜篮子。保底命令仍可用于成熟度复核：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29_next.json`。

## 2026-06-23 17:21 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。上一轮 AI 眼镜篮子 20D 继续为正但 40D/60D 未成熟；本轮没有新增事件 seed 或第四篮子，继续用当前 Path4 tracked-only 主体做事件入口对照。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`。

结果：事件日 `2026-04-24` 后 6 个冻结候选 20D 等权收益 `21.80%`、seed weight 收益 `21.99%`；40D/60D 仍为 `insufficient_data`。Path4 reference 事件日前快照为 `2026-03-31`，Path4 持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续提供独立于 Path4 强主题涌现的正 20D 线索，但缺少成熟 40D/60D 证据，不能进入 winner/robust/tracked。本轮输出文件为 `results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`；本轮开始前已有未跟踪的 `...path4prom20signal28.json` 仍不纳入提交。最终 focus 为 `path4_comparison`；下一轮第一动作建议用本轮新 Path4 signal31/leader80 对照复跑同篮子 overlap，而不是新增未审计 seed：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal31_leader80_coverage_penalty_risk10_cap05_exit58_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4signal31leader80.json`。

## 2026-06-23 05:27 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。上一轮 AI 眼镜篮子 20D 为正但 40D/60D 仍未成熟；本轮没有新增事件 seed 或第四篮子，继续用当前 Path4 tracked-only 主体做事件入口对照。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`。

结果：事件日 `2026-04-24` 后 6 个冻结候选 20D 等权收益 `21.80%`、seed weight 收益 `21.99%`；40D/60D 仍为 `insufficient_data`。Path4 reference 事件日前快照为 `2026-03-31`，Path4 持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续提供独立于 Path4 强主题涌现的正 20D 线索，但缺少成熟 40D/60D 证据，不能进入 winner/robust/tracked。本轮输出文件为 `results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`；本轮开始前已有未跟踪的 `...path4prom20signal28.json` 仍不纳入提交。最终 focus 为 `event_backtest_entry`；下一轮第一动作继续复跑同一篮子成熟度，若 40D/60D 仍不足，再只更新 `available_trading_days` 与 source audit 状态。

## 2026-06-22 17:34 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。上一轮同一 AI 眼镜篮子 20D 仍为正、40D/60D 未成熟；本轮没有新增事件 seed 或第四篮子，继续用当前 Path4 tracked-only 主体做事件入口对照。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`。

结果：事件日 `2026-04-24` 后 6 个冻结候选 20D 等权收益 `21.80%`、seed weight 收益 `21.99%`；40D/60D 仍为 `insufficient_data`。Path4 reference 事件日前快照为 `2026-03-31`，Path4 持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续提供独立于 Path4 强主题涌现的正 20D 线索，但缺少成熟 40D/60D 证据，不能进入 winner/robust/tracked。本轮输出文件为 `results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`；本轮开始前已有未跟踪的 `...path4prom20signal28.json` 仍不纳入提交。最终 focus 转为 `frozen_candidate_audit`；下一轮第一动作先复核 18 个 frozen candidates 来源仍有效，若 pending audit 仍为 `0`，保底复跑同一篮子成熟度命令。

## 2026-06-22 05:23 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。上一轮候选/结果是 `ai_glasses_edge_terminal_20260424_v0` 继续给出正 20D 但 40D/60D 未成熟；本轮没有新增事件 seed 或第四篮子，继续用当前 Path4 tracked-only 主体 `prom20/signal29` 做事件入口对照。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`。

结果：事件日 `2026-04-24` 后 6 个冻结候选 20D 等权收益 `21.80%`、seed weight 收益 `21.99%`；40D/60D 仍为 `insufficient_data`。Path4 reference 事件日前快照为 `2026-03-31`，Path4 持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续提供独立于 Path4 强主题涌现的正 20D 线索，但 40D/60D 未成熟，不能进入 winner/robust/tracked。本轮输出文件为 `results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`；仓库中已有未跟踪的 `...path4prom20signal28.json` 是本轮开始前存在的旧文件，本轮不纳入提交。最终 focus 转为 `event_basket_registry`；下一轮第一动作先巡检 registry/candidates 是否需要第四事件篮子，若没有新可审计事件，保底继续复跑同一篮子成熟度：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`。

## 2026-06-21 17:29 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。上一轮同篮子 20D 为正但 40D/60D 未成熟；本轮没有新增事件 seed 或第四篮子，继续复跑 `ai_glasses_edge_terminal_20260424_v0` 与当前 Path4 tracked-only 主体的事件入口对照。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`。

结果：事件日 `2026-04-24` 后 6 个冻结候选 20D 等权收益 `21.80%`、seed weight 收益 `21.99%`；40D/60D 仍为 `insufficient_data`，可用交易日为 `36`。Path4 reference 事件日前快照为 `2026-03-31`，Path4 持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续提供独立于 Path4 强主题涌现的正 20D 事件线索，但 40D/60D 仍未成熟，不能进入 winner/robust/tracked。最终 focus 仍为 `event_backtest_entry`；下一轮第一动作继续复跑同一篮子成熟度，若 40D 仍不足，再补第四事件篮子候选池。保底命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`。

## 2026-06-21 05:27 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。本轮没有新增事件 seed 或第四篮子，重点是继续把 `ai_glasses_edge_terminal_20260424_v0` 与当前 Path4 tracked-only 主体做事件入口对照。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`。

结果：事件日 `2026-04-24` 后 6 个冻结候选 20D 等权收益 `21.80%`、seed weight 收益 `21.99%`；40D/60D 仍为 `insufficient_data`。Path4 reference 事件日前快照为 `2026-03-31`，Path4 持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续提供独立于 Path4 强主题涌现的正 20D 事件线索，但 40D/60D 尚未成熟，不能进入 winner/robust/tracked。最终 focus 为 `event_backtest_entry`，下一轮第一动作继续复跑同一篮子的成熟度；若 40D 仍不足，再巡检 registry/candidates 是否需要第四篮子。保底命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`。

## 2026-06-20 17:27 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。本轮没有新增事件 seed 或第四篮子，重点是继续复核 `ai_glasses_edge_terminal_20260424_v0` 与当前 Path4 tracked-only 主体的关系。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`。

结果：事件日 `2026-04-24` 后 6 个冻结候选 20D 等权收益 `21.80%`、seed weight 收益 `21.99%`；40D/60D 仍为 `insufficient_data`。Path4 reference 事件日前快照为 `2026-03-31`，Path4 持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续提供独立于 Path4 强主题涌现的正 20D 事件线索，但 40D/60D 尚未成熟，不能进入 winner/robust/tracked。最终 focus 转回 `event_basket_registry`，下一轮第一动作应先巡检 registry/candidates 是否需要第四篮子；若无新增篮子，保底复跑同一探针并记录可用交易日：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`。

## 2026-06-20 05:28 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。本轮没有新增事件 seed 或第四篮子，重点是把 `ai_glasses_edge_terminal_20260424_v0` 与本轮新 Path4 `prom24/signal30` 以及当前 Path4 tracked-only 主体做对照。

本轮先执行 prom24 对照：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom24_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk10_cap06_exit58_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4prom24signal30.json`。结果为 20D 等权 `21.80%`、seed weight `21.99%`，40D/60D `insufficient_data`；但该新 Path4 candidate 尚无 public strategy detail，overlap 状态为 `missing_reference_strategy`，因此不把它当成有效 Path4 对照结论。

随后用当前 Path4 tracked-only 主体复跑：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`。该对照成功，事件日前参考快照为 `2026-03-31`，Path4 持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续提供独立于 Path4 强主题涌现的正 20D 事件线索，但 40D/60D 未成熟，且新 prom24 reference 缺少 detail，不能进入 winner/robust/tracked。最终 focus 为 `path4_comparison`，下一轮第一动作应先用 current Path4 tracked-only 主体复核同篮子成熟度；若 prom24 detail 已生成，再补 prom24 overlap。保底命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4winner_prom20signal29.json`。

## 2026-06-19 17:29 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。本轮没有新增事件 seed 或第四篮子，重点是巡检 registry/candidates 并复跑 `ai_glasses_edge_terminal_20260424_v0` 与当前 Path4 tracked-only `prom20/signal29` 的事件入口对照。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4prom20signal29.json`。

结果：事件日 `2026-04-24` 后 6 个冻结候选 20D 等权收益 `21.80%`、seed weight 收益 `21.99%`；40D/60D 仍为 `insufficient_data`，可用交易日为 `36`。Path4 reference 在事件日前快照为 `2026-03-31`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续给出独立于 Path4 强主题涌现的正 20D 事件线索，但 40D/60D 未成熟，不能进入 winner/robust/tracked。最终 focus 为 `frozen_candidate_audit`；由于 pending audit 为 `0`，下一轮第一动作应重查 frozen 候选来源是否仍有效，再做同篮子成熟度复核。保底命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4prom20signal29.json`。

## 2026-06-19 05:26 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。本轮没有新增事件 seed 或第四篮子，重点是把 `ai_glasses_edge_terminal_20260424_v0` 与本轮 Path4 prom22 以及当前 Path4 prom20/signal29 tracked-only 主体做对照。

本轮先执行 prom22 对照：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4prom22signal29.json`。结果仍为 20D 等权 `21.80%`、seed weight `21.99%`，40D/60D `insufficient_data`；在 public snapshot 导出 prom22 detail 后重跑 overlap，事件日前参考快照为 `2026-03-31`，Path4 持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

同时用当前 Path4 tracked-only 主体复跑：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4prom20signal29.json`。该对照同样成功，事件日前参考快照为 `2026-03-31`，Path4 持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续提供独立于 Path4 强主题涌现的正 20D 事件线索，但 40D/60D 未成熟，不能进入 winner/robust/tracked。最终 focus 为 `event_basket_registry`，下一轮第一动作应先巡检 registry/candidates 是否需要第四篮子或补充事件来源；若仍无新增篮子，第一条保底命令继续用 `prom20/signal29` 做同篮子 40D/60D 成熟度复核：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4prom20signal29.json`。

## 2026-06-18 17:16 CST 状态

上一轮 Path5 使用 Path4 `prom20/signal28` reference 复核 `ai_glasses_edge_terminal_20260424_v0`，20D 等权约 `21.80%`、seed weight 约 `21.99%`，40D/60D 数据不足且与 Path4 overlap 为 `0/6`。本轮 registry/candidates 巡检维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`，没有新增事件 seed 或第四篮子。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4prom20signal29.json`。

结果：事件日 `2026-04-24` 后 6 个冻结候选 20D 等权收益 `21.80%`、seed weight 收益 `21.99%`；40D/60D 仍为 `insufficient_data`。本轮 Path4 新 `signal29/leader78` reference 的事件日前快照为 `2026-03-31`、持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续提供独立于 Path4 强主题涌现的正 20D 事件线索，但仍缺 40D/60D 完整验证，不能进入 winner/robust/tracked。最终 focus 为 `event_backtest_entry`，下一轮第一条命令建议等交易日成熟后继续复跑同一篮子的 40D/60D，并保留 Path4 `signal29/leader78` reference：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4prom20signal29.json`。

## 2026-06-18 05:21 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。本轮没有新增事件篮子或 seed，按 focus `event_basket_registry` 完成 registry/candidates 巡检，并对第三篮子 `ai_glasses_edge_terminal_20260424_v0` 尝试使用本轮 Path4 新 `prom20/signal28` 候选做 overlap 对照。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4prom20signal28.json`。

结果：事件日 `2026-04-24` 后 6 个候选 20D 等权收益 `21.80%`、seed weight 收益 `21.99%`；40D/60D 仍为 `insufficient_data`。`generate_public_snapshot.py` 补出本轮 Path4 `prom20/signal28` 策略明细后，重跑探针得到 Path4 参考快照 `2026-03-31`、持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续提供独立于 Path4 强主题涌现的正 20D 事件线索，但样本仍未满 40D/60D，不能进入 winner/robust/tracked。下一轮第一条命令建议继续用同一 Path4 `prom20/signal28` reference 复跑 40D/60D 成熟度，而不是新增第四篮子：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4prom20signal28.json`。

## 2026-06-17 18:02 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。本轮没有新增事件篮子或 seed，按 guard focus `event_backtest_entry`/最终 `path4_comparison` 继续复核第三篮子 `ai_glasses_edge_terminal_20260424_v0`。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4robust.json`。

结果：事件日 `2026-04-24` 后 6 个候选 20D 等权收益 `21.80%`、seed weight 收益 `21.99%`；40D/60D 仍为 `insufficient_data`，当前可用交易日 `34`。Path4 robust 参考在事件日前取 `2026-03-31` 快照，持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子继续是独立于 Path4 robust 的正收益事件线索，但 40D/60D 未成熟，不能进入 winner/robust/tracked。本轮未达成更多 Path5 回测预算的原因是事件窗口客观不足。下一轮第一条命令仍应等 40D 成熟后复跑同一探针并与本轮 Path4 新 2017 winner 同口径比较：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom18_emergent_theme_quality_gate_signal28_leader76_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4newwinner.json`。

## 2026-06-17 05:20 CST 状态

最终 guard 入口为 `pass`，Path5 维持 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。本轮读取 registry/candidates 后，没有新增事件篮子或 seed；按上一轮要求对第三篮子 `ai_glasses_edge_terminal_20260424_v0` 使用既有 Path4 robust 做 overlap 对照补探针。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4robust.json`。

结果：事件日 `2026-04-24` 后 6 个候选 20D 等权收益 `21.80%`、seed weight 收益 `21.99%`；40D 仍为 `insufficient_data`，当前可用交易日 `34`。Path4 robust 参考在事件日前取 `2026-03-31` 快照，持仓数 `18`，与 6 个冻结候选 overlap 为 `0/6`、Path4 overlap weight 为 `0`。

结论：AI 眼镜事件篮子是独立于 Path4 robust 的正收益事件线索，但还不满 40D，不能进入 winner/robust/tracked。最终 focus 为 `frozen_candidate_audit`，当前无 pending audit，下一轮第一条命令建议等 40D 补齐后复跑同一探针并记录 `available_trading_days`：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4robust.json`。

## 2026-06-16 17:36 CST 状态

最终 guard 入口为 `pass`，Path5 现在为 `basket_count=3`、`active_basket_count=3`、`frozen_candidate_count=18`、`backtest_ready_count=18`、`pending_audit_count=0`。上一轮要求补第三篮子，本轮已新增并审计冻结 `ai_glasses_edge_terminal_20260424_v0`（AI 眼镜与端侧 AI 终端硬件），6 个候选全部 `source_audited` 且 `include_in_backtest=true`；没有把事件篮子写入 A股 winner/tracked。

本轮 registry/candidates/audit 增量：`002241.SZ`、`002475.SZ`、`300433.SZ`、`002273.SZ`、`002600.SZ`、`603501.SH`。本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20,40 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal30_leader82_coverage_penalty_risk10_cap06_exit58_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0.json`。

结果：事件日 `2026-04-24` 后 6 个候选全部具备 5/10/20D 数据，等权收益 `2.67% / 15.79% / 21.80%`，seed weight 收益 `2.63% / 15.94% / 21.99%`；40D 仍为 `insufficient_data`。Path4 对照为 `missing_reference_strategy`，原因是本轮新 Path4 variant 没有对应 public strategy detail 文件；这不影响事件篮子收益探针，但下一轮需要先用既有 Path4 robust 对照补 overlap。

结论：第三篮子是正收益但尚未满 40D 的可审计样本，作为 Path5 入口有效推进；Path5 rotation signature 已因篮子扩容变化，但不进入 winner/robust。下一轮第一条命令先补对照而不是新增第四篮子：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_glasses_edge_terminal_20260424_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_glasses_edge_terminal_20260424_v0_path4robust.json`；若 40D 仍不足，再记录 `available_trading_days` 并等待下一轮数据。

## 2026-06-16 05:17 CST 状态

最终 guard 入口仍为 `pass`，Path5 维持 `basket_count=2`、`active_basket_count=2`、`frozen_candidate_count=12`、`backtest_ready_count=12`、`pending_audit_count=0`。本轮读取 registry/candidates，并对第二篮子 `ai_power_liquid_cooling_20260528_v0` 用当前 Path4 robust 参考做 5/10/20/40/60D event entry probe；没有把事件篮子写入 A股 winner/tracked。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0.json`。

结果：事件日 `2026-05-28` 后当前只有 `12` 个可用交易日，5D 等权 `-7.60%`、seed weight `-7.31%`；10D 等权 `-16.04%`、seed weight `-15.50%`；20/40/60D 仍为 `insufficient_data`。6 个冻结候选中 5 个有事件后价格，`603063.SH 禾望电气` 暂无事件后价格。Path4 参考快照按事件日前 `2026-04-30` 取数，overlap 为 `0/6`，Path4 重合权重为 `0`。

结论：第二篮子仍是独立于 Path4 的事件层负样本，不能进入 winner/tracked；但它提供了与第一篮子强 20D 正样本相反的可审计对照。最终 focus 转为 `event_basket_registry`，下一轮候选池映射为 `third_event_basket_draft_20260616_v0`：先补第三个事件篮子的 registry/candidates 草案并完成来源审计，再跑 entry probe。若下一轮仍未补第三篮子，第一条保底复核命令为：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0.json`。

## 2026-06-15 17:18 CST 状态

最终 guard 入口仍为 `pass`，Path5 维持 `basket_count=2`、`active_basket_count=2`、`frozen_candidate_count=12`、`backtest_ready_count=12`、`pending_audit_count=0`。本轮读取 registry/candidates，并对第一篮子 `mrc_uec_ai_network_20260506_v0` 用当前 Path4 robust 参考做 20/40/60D event entry probe；没有把事件篮子写入 A股 winner/tracked。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0.json`。

结果：事件日 `2026-05-06` 后 20 个交易日，6 个冻结候选全部具备数据，等权收益 `41.75%`、seed weight 收益 `43.85%`；40/60D 仍为 `insufficient_data`。Path4 参考快照按事件日前 `2026-04-30` 取数，overlap 为 `1/6`，重合标的是 `300394.SZ 天孚通信`，Path4 重合权重 `5.60%`，seed 重合权重 `21.07%`。

结论：第一篮子继续是强 20D 正样本，且与 Path4 强主题涌现只有低重合，说明事件层有增量信息；但样本仍只有 2 个篮子且 40/60D 不足，不进入 winner/tracked。最终 focus 为 `path4_comparison`，下一轮第一条命令建议补第二篮子 20D 成熟度并与第一篮子并列表：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0.json`。

## 2026-06-15 05:39 CST 状态

最终 guard 入口仍为 `pass`，Path5 维持 `basket_count=2`、`active_basket_count=2`、`frozen_candidate_count=12`、`backtest_ready_count=12`、`pending_audit_count=0`。本轮读取 registry/candidates，并对第二篮子 `ai_power_liquid_cooling_20260528_v0` 用当前 Path4 robust 参考做 20/40/60D event entry probe；没有把事件篮子写入 A股 winner/tracked。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0.json`。

结果：事件日 `2026-05-28` 后当前只有 `11` 个可用交易日，20/40/60D 等权与 seed weight 组合收益均为 `insufficient_data`；6 个冻结候选中 5 个有事件后价格，`603063.SH 禾望电气` 暂无事件后价格。Path4 参考快照按事件日前 `2026-04-30` 取数，overlap 为 `0/6`，Path4 重合权重为 `0`。

结论：第二篮子仍只能作为来源审计完整、但收益尚未成熟的事件层独立样本；它与 Path4 强主题涌现没有重合，后续能提供非同形对照。本轮不新增 event winner、不改 tracked/live/public。最终 focus 为 `event_backtest_entry`，下一轮第一条命令建议先把第一篮子与当前 Path4 robust 再做同口径 20/40/60D 复核，并等待第二篮子 20D 成熟：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0.json`。

## 2026-06-14 17:25 CST 状态

最终 guard 入口仍为 `pass`，Path5 维持 `basket_count=2`、`active_basket_count=2`、`frozen_candidate_count=12`、`backtest_ready_count=12`、`pending_audit_count=0`。本轮读取 registry/candidates，并对第一篮子 `mrc_uec_ai_network_20260506_v0` 用当前 Path4 robust 参考重新做 20/40/60D event entry probe；没有把事件篮子写入 A股 winner/tracked。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0.json`。

结果：事件日 `2026-05-06` 后 20 个交易日，6 个冻结候选全部具备数据，等权收益 `41.75%`、seed weight 收益 `43.85%`；40/60D 仍为 `insufficient_data`。Path4 参考快照按事件日前 `2026-04-30` 取数，overlap 为 `1/6`，重合标的是 `300394.SZ 天孚通信`，Path4 重合权重 `5.60%`。

结论：第一篮子继续提供强 20D 正样本，且与 Path4 强主题涌现只有低重合，说明事件层有增量信息；但样本仍只有 2 个篮子且 40/60D 不足，不进入 winner/tracked。中段 guard focus 为 `event_basket_registry`，下一轮第一条命令应回补第二篮子成熟度并并列比较：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0.json`。

## 2026-06-14 05:29 CST 状态

最终 guard 为 `pass`，Path5 入口维持 `basket_count=2`、`active_basket_count=2`、`frozen_candidate_count=12`、`backtest_ready_count=12`、`pending_audit_count=0`。本轮读取 registry/candidates，并对第二篮子 `ai_power_liquid_cooling_20260528_v0` 执行 5/10/20/40/60D event entry probe；未把事件篮子写入 A股 winner/tracked。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0.json`。

结果：该篮子 6 个冻结候选中 5 个有事件后价格数据；5D 等权 `-7.60%`、seed weight `-7.31%`，10D 等权 `-16.04%`、seed weight `-15.50%`，20/40/60D 因当前只有 `11` 个可用交易日仍为 `insufficient_data`；`603063.SH 禾望电气` 暂无事件后价格。Path4 参考快照按事件日前 `2026-04-30` 取数，overlap 为 `0/6`，Path4 重合权重为 `0`。

结论：第二篮子短期为负样本，且与 Path4 强主题涌现没有持仓重合，说明它提供的是独立事件层候选而非行情涌现的同形复述。本轮不新增 event winner、不改 tracked/live/public。最终 focus 为 `path4_comparison`，下一轮第一条动作应先把第一篮子和第二篮子用同一 Path4 参考重新并列表，再等待第二篮子 20D 数据成熟：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0.json`。

## 2026-06-13 17:30 CST 状态

最终 guard 为 `pass`，Path5 入口维持 `basket_count=2`、`active_basket_count=2`、`frozen_candidate_count=12`、`backtest_ready_count=12`、`pending_audit_count=0`。本轮读取 registry/candidates，并执行第二篮子 `ai_power_liquid_cooling_20260528_v0` 的 20/40/60D event entry probe；未把事件篮子写入 A股 winner/tracked。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0.json`。

结果：该篮子 6 个冻结候选中 5 个有事件后价格数据，但事件日 `2026-05-28` 后截至本轮只有 `11` 个可用交易日，因此 20/40/60D 等权与 seed weight 组合收益全部为 `insufficient_data`；`603063.SH 禾望电气` 暂无事件后价格。Path4 参考快照按事件日前 `2026-04-30` 取数，overlap 为 `0/6`，Path4 重合权重为 `0`。

结论：第二篮子目前只能作为冻结候选和来源审计完整性样本，尚不能判定收益；但它与 Path4 强主题涌现没有持仓重合，后续能提供独立事件层对照。本轮不新增 event winner、不改 tracked/live/public。下一轮 focus 为 `event_backtest_entry`，第一条动作建议回补第二篮子 20D/40D/60D 并同时登记第三个候选事件草案：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0.json`。

## 2026-06-13 05:09 CST 状态

最终 guard 为 `pass`，Path5 入口维持 `basket_count=2`、`active_basket_count=2`、`frozen_candidate_count=12`、`backtest_ready_count=12`、`pending_audit_count=0`。本轮读取 registry/candidates，并执行第一篮子与 Path4 同期持仓的事件 entry probe；未把事件篮子写入 A股 winner/tracked。

本轮命令：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0.json`。

结果：事件日 `2026-05-06` 后 20 个交易日，6 个候选全部具备数据，等权收益 `41.75%`、seed weight 收益 `43.85%`；40/60 日因当前只有 27 个可用交易日仍为 `insufficient_data`。Path4 参考快照按事件日前 `2026-04-30` 取数，overlap 为 `1/6`，重合标的是 `300394.SZ 天孚通信`，Path4 重合权重 `5.60%`、seed 重合权重 `21.07%`。

结论：第一篮子继续显示强 20D 事件后收益，且与 Path4 事前持仓低重合，说明 Path5 的可审计事件篮子有增量信息；但样本仍只有 2 个篮子且 40/60D 不足，不进入 winner/tracked。下一轮 focus 为 `event_basket_registry`，第一条命令建议补第二篮子 20/40/60D 并登记第三个候选事件草案：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0.json`。

## 2026-06-12 05:28 CST 状态

最终 guard 为 `pass`，Path5 入口已补齐为 `basket_count=2`、`active_basket_count=2`、`frozen_candidate_count=12`、`backtest_ready_count=12`、`pending_audit_count=0`。本轮读取 `results/research/a_share/event_theme_registry.json`、`results/research/a_share/event_theme_candidates.jsonl` 与已有 entry probe，未把事件篮子结果写入 A股 winner/tracked。

本轮执行第二事件篮子 entry probe：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0.json`。该篮子 6 个候选中 5 个具备事件后价格数据，5 日等权 `-7.60%`、seed weight `-7.31%`，10 日等权 `-16.04%`、seed weight `-15.50%`，20 日仍 `insufficient_data`；与 Path4 参考持仓 overlap `0/6`。

结论：第二篮子短期表现弱且与 Path4 强主题涌现无持仓重合，只作为可审计入口负样本；第一篮子 `mrc_uec_ai_network_20260506_v0` 仍是后续 Path4 同期比较主样本。本轮不新增 event winner、不改 tracked/live/public。最终 guard focus 为 `path4_comparison`。

下一轮第一条命令建议先把第一篮子与当前 Path4 robust 做同口径复核，再补第二篮子 20D：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0.json`。

## 2026-06-07 16:06 CST 状态

最终 guard 为 `pass`，Path5 仍处于事件入口、冻结候选池和来源审计阶段；`candidate_count=6`、`frozen_candidate_count=6`、`pending_audit_count=6`、`backtest_ready_count=0`。本轮读取 `results/research/a_share/event_theme_registry.json`、`results/research/a_share/event_theme_candidates.jsonl` 与 `results/research/a_share/event_theme_audit.jsonl`，没有把待审计 seed 当成有效策略结论，也没有注册真实 event backtest entry。

本轮按 `event_basket_registry` 巡检并追加 6 条 `pending_primary_source_review` 审计记录，覆盖 `300394.SZ / 688498.SH / 300502.SZ / 300308.SZ / 688195.SH / 300408.SZ`；6 条记录均保持 `frozen=true`、`backtest_ready=false`。由于本轮 Path4 signal28/cap10 仍未替换 robust，Path5 下一次比较对象继续包含 Path4 robust `aggr_08_92_prom6_emergent_theme_risk30_cap50`、2020 winner `signal29_leader76_coverage_penalty_risk15_cap12_exit64_lowturn` 与本轮 signal28/cap10 失败对照。

下一轮第一条动作仍不是回测：先补主来源审计并逐条更新为 `source_audit_passed` 或 `source_audit_failed`。只有至少 1 个候选通过审计后，才执行预留入口：`.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01`。若脚本仍不存在，先实现只读取冻结候选池的最小 runner，再与 Path4 robust 和 signal28/cap10 失败对照做 T+20D/T+60D/T+120D 比较。

## 2026-06-07 04:26 CST 状态

最终 guard 为 `pass`，Path5 仍处于事件入口、冻结候选池和来源审计阶段；`candidate_count=6`、`frozen_candidate_count=6`、`pending_audit_count=6`、`backtest_ready_count=0`。本轮读取 `results/research/a_share/event_theme_registry.json`、`results/research/a_share/event_theme_candidates.jsonl` 与 `results/research/a_share/event_theme_audit.jsonl`，没有把待审计 seed 当成有效策略结论，也没有注册真实 event backtest entry。

本轮按 `event_backtest_entry` 巡检并追加 6 条 `pending_primary_source_review` 审计记录，覆盖 `300394.SZ / 688498.SH / 300502.SZ / 300308.SZ / 688195.SH / 300408.SZ`；6 条记录均保持 `frozen=true`、`backtest_ready=false`。最终 guard focus 轮到 `path4_comparison`，但由于 `backtest_ready_count=0`，Path5 仍不能做收益比较；后续比较对象应包含 Path4 robust `aggr_08_92_prom6_emergent_theme_risk30_cap50` 与本轮 signal30 失败对照。

下一轮第一条动作仍不是回测：先补主来源审计并逐条更新为 `source_audit_passed` 或 `source_audit_failed`。只有至少 1 个候选通过审计后，才执行预留入口：`.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01`。若脚本仍不存在，先实现只读取冻结候选池的最小 runner，再与 Path4 robust 和 signal30 失败对照做 T+20D/T+60D/T+120D 比较。

## 2026-06-06 16:17 CST 状态

最终 guard 为 `pass`，Path5 仍处于事件入口、冻结候选池和来源审计阶段；`candidate_count=6`、`frozen_candidate_count=6`、`pending_audit_count=6`、`backtest_ready_count=0`。本轮读取 `results/research/a_share/event_theme_registry.json`、`results/research/a_share/event_theme_candidates.jsonl` 与 `results/research/a_share/event_theme_audit.jsonl`，没有把待审计 seed 当成有效策略结论，也没有注册真实 event backtest entry。

本轮按最终 focus `frozen_candidate_audit` 追加 6 条 `pending_primary_source_review` 审计记录，覆盖 `300394.SZ / 688498.SH / 300502.SZ / 300308.SZ / 688195.SH / 300408.SZ`；6 条记录均保持 `frozen=true`、`backtest_ready=false`。由于本轮 Path4 `risk18/cap14/exit66_lowturn` 没有替换 robust，Path5 下一次比较对象仍应包含 Path4 当前 robust `aggr_08_92_prom6_emergent_theme_risk30_cap50`、上一轮 2020 winner `signal29_leader76_coverage_penalty_risk15_cap12_exit64_lowturn` 与本轮 `risk18/cap14` 失败对照。

下一轮第一条动作仍不是回测：先补主来源审计并逐条更新为 `source_audit_passed` 或 `source_audit_failed`。只有至少 1 个候选通过审计后，才执行预留入口：`.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01`。若脚本仍不存在，先实现只读取冻结候选池的最小 runner，再与 Path4 做 T+20D/T+60D/T+120D 比较。

## 2026-06-06 10:28 CST 状态

最终 guard 为 `pass`，Path5 仍处于事件入口、冻结候选池和来源审计阶段；`candidate_count=6`、`frozen_candidate_count=6`、`pending_audit_count=6`、`backtest_ready_count=0`。本轮读取 `results/research/a_share/event_theme_registry.json`、`results/research/a_share/event_theme_candidates.jsonl` 与 `results/research/a_share/event_theme_audit.jsonl`，没有把待审计 seed 当成有效策略结论，也没有注册真实 event backtest entry。

本轮按最终 focus `event_basket_registry` 追加 6 条 `pending_primary_source_review` 审计记录，覆盖 `300394.SZ / 688498.SH / 300502.SZ / 300308.SZ / 688195.SH / 300408.SZ`；6 条记录均保持 `frozen=true`、`backtest_ready=false`。由于本轮 Path4 出现新的 `since_2020_01` window winner，Path5 下一次比较对象应更新为 Path4 `signal29_leader76_coverage_penalty_risk15_cap12_exit64_lowturn`，但在审计通过前仍不能做收益归因。

下一轮第一条动作仍不是回测：先补主来源审计并逐条更新为 `source_audit_passed` 或 `source_audit_failed`。只有至少 1 个候选通过审计后，才执行预留入口：`.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01`。若脚本仍不存在，先实现只读取冻结候选池的最小 runner，再与 Path4 当前 `signal29...lowturn` 和 robust `aggr_08_92_prom6_emergent_theme_risk30_cap50` 做 T+20D/T+60D/T+120D 比较。

## 2026-06-06 04:23 CST 状态

最终 guard 为 `pass`，Path5 仍处于事件入口、冻结候选池和来源审计阶段；`candidate_count=6`、`frozen_candidate_count=6`、`pending_audit_count=6`、`backtest_ready_count=0`。本轮读取 `results/research/a_share/event_theme_registry.json`、`results/research/a_share/event_theme_candidates.jsonl`、`results/research/a_share/event_theme_audit.jsonl`，没有把待审计 seed 当成有效策略结论，也没有注册真实 event backtest entry。

本轮按 `event_backtest_entry/frozen_candidate_audit` 巡检向 `event_theme_audit.jsonl` 追加 6 条 `pending_primary_source_review` 记录，覆盖 `300394.SZ / 688498.SH / 300502.SZ / 300308.SZ / 688195.SH / 300408.SZ`；6 条记录均保持 `frozen=true`、`backtest_ready=false`。最终 rotation focus 显示为 `path4_comparison`，但由于 `backtest_ready_count=0`，仍不能和 Path4 做收益比较。

下一轮第一条动作仍不是回测：先补主来源审计并逐条更新为 `source_audit_passed` 或 `source_audit_failed`。只有至少 1 个候选通过审计后，才执行预留入口：`.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01`。若脚本仍不存在，先实现只读取冻结候选池的最小 runner，再与 Path4 当前 `coverage_penalty_risk15_cap12_exit66` winner 和本轮 `signal28_leader74_coverage_penalty_risk15_cap12_exit64` 失败对照做 T+20D/T+60D/T+120D 比较。

## 2026-06-05 22:21 CST 状态

最终 guard 为 `pass`，Path5 仍处于事件入口、冻结候选池和来源审计阶段；`candidate_count=6`、`frozen_candidate_count=6`、`pending_audit_count=6`、`backtest_ready_count=0`。本轮读取 `results/research/a_share/event_theme_registry.json`、`results/research/a_share/event_theme_candidates.jsonl`、`results/research/a_share/event_theme_audit.jsonl`，没有把待审计 seed 当成有效策略结论，也没有注册真实 event backtest entry。

本轮按最终 rotation focus `frozen_candidate_audit` 向 `event_theme_audit.jsonl` 追加 6 条带时间戳的 `pending_primary_source_review` 复核记录，覆盖 `300394.SZ / 688498.SH / 300502.SZ / 300308.SZ / 688195.SH / 300408.SZ`；6 条记录均保持 `frozen=true`、`backtest_ready=false`。这说明冻结篮子 `mrc_uec_ai_network_20260506_v0` 仍缺可追溯主来源链路，不能进入事件篮子收益结论。

下一轮第一条动作仍不是回测：先补来源审计并逐条更新为 `source_audit_passed` 或 `source_audit_failed`。建议先运行 `.venv/bin/python scripts/research_iteration_guard.py` 确认 `pending_audit_count`，然后只在至少 1 个候选通过审计后执行预留入口：`.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01`。若脚本仍不存在，先实现只读取冻结候选池的最小 runner，再和 Path4 当前强主题 winner `coverage_penalty_risk15_cap12_exit66` 以及本轮 lowturn 失败对照做 T+20D/T+60D/T+120D 比较。

## 2026-06-05 10:22 CST 状态

最终 guard 为 `pass`，Path5 仍处于事件入口、冻结候选池和来源审计阶段；`candidate_count=6`、`frozen_candidate_count=6`、`pending_audit_count=6`、`backtest_ready_count=0`。本轮读取并维护 `results/research/a_share/event_theme_registry.json`、`results/research/a_share/event_theme_candidates.jsonl`、`results/research/a_share/event_theme_audit.jsonl`，没有把待审计 seed 当成有效策略结论，也没有注册真实 event backtest entry。

本轮把 registry 的 `updated_at` 更新到 `2026-06-05`，并向 `event_theme_audit.jsonl` 追加 6 条 `pending_primary_source_review` 审计记录，覆盖 `300394.SZ / 688498.SH / 300502.SZ / 300308.SZ / 688195.SH / 300408.SZ`；6 条记录均保持 `backtest_ready=false`。这说明冻结篮子 `mrc_uec_ai_network_20260506_v0` 已被本轮显式巡检，但仍缺主来源审计，不能进入收益结论。

最新 rotation focus 为 `path4_comparison`，但由于 `backtest_ready_count=0`，下一轮第一条动作仍必须先补来源审计，而不是直接回测：逐条把 audit 状态更新为 `source_audit_passed` 或 `source_audit_failed`。只有至少 1 个候选通过审计后，才执行预留入口 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01`；若脚本仍不存在，先实现只读取冻结候选池的最小 runner，再和 Path4 当前强主题 winner `coverage_penalty_risk15_cap12_exit66` 以及本轮失败对照 `risk12_cap10_exit64` 做 T+20D/T+60D/T+120D 对比。

## 2026-06-05 04:11 CST 状态

最新 guard 为 `pass`，Path5 仍处于事件入口、冻结候选池和来源审计阶段；`candidate_count=6`、`frozen_candidate_count=6`、`pending_audit_count=6`、`backtest_ready_count=0`。本轮只读取并复核 `results/research/a_share/event_theme_registry.json`、`results/research/a_share/event_theme_candidates.jsonl`、`results/research/a_share/event_theme_audit.jsonl`，没有把待审计 seed 当成有效策略结论，也没有注册 event backtest entry。

冻结篮子仍为 `mrc_uec_ai_network_20260506_v0`，6 个候选是 `300394.SZ / 688498.SH / 300502.SZ / 300308.SZ / 688195.SH / 300408.SZ`。最新 rotation focus 为 `event_backtest_entry`，但由于 `backtest_ready_count=0`，下一轮第一条动作仍必须先补主来源审计，而不是直接回测：逐条把 audit 状态更新为 `source_audit_passed` 或 `source_audit_failed`；只有至少 1 个候选通过审计后，才执行预留入口 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01`。若脚本仍不存在，先实现只读取冻结候选池的最小 runner，再和 Path4 `coverage_penalty_risk15_cap12_exit66` 做 T+20D/T+60D/T+120D 对比。

## 2026-06-04 16:16 CST 状态

本轮 guard 为 `pass`，Path5 继续处在事件入口、冻结候选池和来源审计阶段；没有进入真实回测，也没有把待审计 seed 当成有效策略结论。

本轮巡检对象仍为 `results/research/a_share/event_theme_registry.json`、`results/research/a_share/event_theme_candidates.jsonl` 与 `results/research/a_share/event_theme_audit.jsonl`。冻结篮子 `mrc_uec_ai_network_20260506_v0` 保持 `6` 个候选，`pending_audit_count` 仍大于 0，`backtest_ready_count=0`；因此不注册 event backtest entry。

下一轮第一条动作仍不是回测：先补 `300394.SZ / 688498.SH / 300502.SZ / 300308.SZ / 688195.SH / 300408.SZ` 的主来源审计，并把 audit 状态更新为 `source_audit_passed` 或 `source_audit_failed`。只有通过审计的候选数大于 0 后，才执行预留入口：`.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01`；若脚本仍不存在，先实现最小 runner，再和 Path4 `signal26/28 leader72 cap12` 做 T+20D/T+60D/T+120D 对比。

## 2026-06-04 10:16 CST 状态

本轮 guard 为 `pass`，Path5 仍处于事件入口与来源审计阶段，没有进入真实回测，也没有把待审计 seed 当作有效策略结论。`results/research/a_share/event_theme_registry.json` 与 `results/research/a_share/event_theme_candidates.jsonl` 继续保留冻结篮子 `mrc_uec_ai_network_20260506_v0`，六个候选仍需主来源审计；`backtest_ready=false` 时不注册 event backtest entry。

本轮巡检结论：

1. 事件候选池未扩容，避免在来源未确认时扩大后视风险。
2. Path4 强主题涌现本轮没有新 winner 变化，因此 Path5 下一步仍应先补“可审计来源 + 冻结篮子”而不是直接和 Path4 做收益比较。
3. 下一轮第一条动作不是回测：先读取 `results/research/a_share/event_theme_audit.jsonl`，为 `300394.SZ / 688498.SH / 300502.SZ / 300308.SZ / 688195.SH / 300408.SZ` 逐条补主来源并更新 audit 状态。

下一轮命令提示：`.venv/bin/python scripts/research_iteration_guard.py` 后若 `pending_audit_count > 0`，先补审计 JSONL；只有 `source_audit_passed` 候选数大于 0 后，才注册最小事件篮子回测入口并与 Path4 的 `emergent_theme_discovery` 做 T+20D/T+60D/T+120D 对比。

## 2026-06-03 22:20 CST 状态

这条 A 股路径本轮仍未进入真实回测。当前最小入口已经存在：`results/research/a_share/event_theme_registry.json` 与 `results/research/a_share/event_theme_candidates.jsonl` 记录了首个冻结篮子 `mrc_uec_ai_network_20260506_v0`，候选数 `6`，冻结数 `6`。本轮新增 `results/research/a_share/event_theme_audit.jsonl` 并把 registry 状态改为 `source_audit_started`，但六个候选全部仍是 `pending_primary_source_review`，`backtest_ready=false`。

本轮只维护来源审计状态，不把待审计 seed 当作有效策略结论，也不与 Path 4 强主题结果混写。下一步第一轮应先完成最小可跑版本：

1. 为 `300394.SZ / 688498.SH / 300502.SZ / 300308.SZ / 688195.SH / 300408.SZ` 补公司公告、年报或权威产业来源，逐条把 audit 状态从 `pending_primary_source_review` 改为 `source_audit_passed` 或 `source_audit_failed`。
2. 只有审计通过的候选才能进入事件篮子回测；继续保持冻结候选池，不覆盖原 seed。
3. 增加一个只读取冻结候选池的 A 股事件组合回测入口，先跑等权和流动性约束两个版本。
4. 和 Path 4 的强主题涌现候选对比 T+20D、T+60D、T+120D 以及月度持有表现。

下一轮第一条命令不是回测，而是审计状态补齐：`.venv/bin/python scripts/research_iteration_guard.py` 后优先读取 `results/research/a_share/event_theme_audit.jsonl`，补主来源并只在 `backtest_ready_count > 0` 后再注册 event backtest entry。

## 定位

Path 5 先服务 A 股研究，不直接同步到 H 股。

参考信息平台的价值不在页面形式本身，而在它把一个事件型机会拆成了可审计的研究链条：事件触发、概念定义、产业链拆解、股票映射、催化剂、风险和来源。A 股先验证这条路径是否能产生有效策略，如果有效，再把方法迁移到 H 股或 A+H 映射池。

Path 5 和现有 Path 4 的差异：

- Path 4 更偏价格和主题涌现，用行情行为识别新方向。
- Path 5 从明确事件或产业报告出发，先建立主题篮子，再回测事件后的收益、回撤和持续性。
- Path 5 的核心资产是“可追溯研究报告 + 冻结候选池”，不是单纯的价格信号。

## 参考平台结构

每个事件研究报告都应包含：

1. 触发事件：新闻、产业会议、订单、政策、技术迭代或公司公告。
2. 一句话定义：说明这个主题到底是什么。
3. 核心定位：它属于需求变化、供给变化、技术升级、国产替代还是周期修复。
4. 产业链/BOM：上游、中游、下游、关键零部件和替代关系。
5. 股票映射：标的、角色、暴露度、确定性、流动性、市值约束。
6. 催化剂：未来可能验证或证伪主题的时间点。
7. 风险：技术、订单、估值、政策、竞争格局。
8. 来源和审计清单：方便复盘时判断是否存在事后修正。

## 建议数据产物

后续实现时可以增加以下研究产物：

- `research_notes/a_share/events/<YYYYMMDD>_<slug>.md`：人工或半自动事件研究报告。
- `results/research/a_share/event_theme_registry.json`：主题注册表，记录主题、版本、报告日期和有效期。
- `results/research/a_share/event_theme_candidates.jsonl`：冻结后的股票候选池。
- `results/research/a_share/event_theme_audit.jsonl`：回测、修订和剔除原因审计。

第一阶段可以先不做复杂数据库，只用 Markdown + JSON/JSONL，保持轻量。

## 报告模板

```markdown
# <主题名>_<YYYYMMDD>

## 元数据

- report_date:
- event_time:
- theme_tags:
- source_links:
- affected_industries:

## 一句话定义

## 产业链拆解

| 环节 | 说明 | 关键指标 |
| --- | --- | --- |

## 股票映射

| 代码 | 名称 | 角色 | 暴露度 | 确定性 | 纳入理由 | 风险 |
| --- | --- | --- | ---: | ---: | --- | --- |

## 催化剂

| 时间 | 催化剂 | 验证方式 |
| --- | --- | --- |

## 风险地图

## 审计清单

- 是否记录原始来源：
- 是否冻结候选池：
- 是否避免使用报告日之后的信息：
- 是否记录剔除理由：
```

## 研究流程

1. 创建事件报告，记录来源和报告日期。
2. 从报告中提取股票候选池，统一成 A 股代码。
3. 在报告日期冻结候选池，后续修订必须生成新版本。
4. 回测事件窗口：T+1、5D、20D、60D、120D，以及月度持有版本。
5. 构建组合规则：等权、暴露度权重、流动性约束、龙头-卫星结构。
6. 和 Path 4 主题涌现、Path 1/2 常规策略做横向比较。
7. 保留来源、候选池和回测结果，方便未来判断是否是事后归因。

## 第一批 A 股主题方向

优先选产业链清晰、A 股标的充足、催化剂可验证的方向：

- MRC/UEC/800G-1.6T AI 网络升级。
- AI 光模块、PCB、铜连接。
- 国产半导体设备和材料。
- AI 电力、液冷、数据中心基础设施。
- 机器人和具身智能供应链。

这些主题既能复用参考平台的报告结构，也能和现有 A 股策略结果做对照。

## 策略家族候选

- `event_theme_equal_weight`：冻结候选池后等权持有。
- `event_theme_leader_satellite`：产业链龙头为核心，高暴露度弹性标的为卫星。
- `event_theme_liquidity_capped`：按暴露度排序，但用流动性和单票上限控制交易风险。
- `event_theme_catalyst_decay`：事件后权重随时间衰减，适合短催化主题。
- `event_theme_reconfirm_momentum`：只有候选池内标的出现价格确认时才进入组合。

## 防过拟合约束

1. 原始候选池一旦冻结，不允许直接覆盖。
2. 任何新增或删除标的都必须形成新版本，并记录原因。
3. 先做 tracked-only，不进入正式 winner。
4. 至少积累 20 个事件样本或主题实例后，再判断这条路径是否稳定有效。
5. 不能只看单一热门主题，必须覆盖技术、政策、订单、周期修复等不同事件类型。

## 有效性判断

Path 5 成立需要满足至少一个条件：

- 在事件早期发现能力上优于 Path 4。
- 收益不一定最高，但回撤、换手或持仓解释性更好。
- 能在价格信号出现前提供候选池，并在后续价格确认时提高命中率。
- 和现有策略持仓重合度低，对组合有增量价值。

如果 A 股验证有效，再进入 H 股同步阶段：把主题篮子映射到沪港通、A+H 公司和港股同产业链标的，并重新评估港股流动性和交易约束。

## 本轮执行计划（2026-06-04 04:18 CST）

- 上一轮候选/结果摘要：上一轮已创建最小事件篮子 `mrc_uec_ai_network_20260506_v0`，registry 状态为 `source_audit_started`，6 个冻结候选均为 `pending_source_review`，`include_in_backtest=false`。本轮继续先维护入口和审计状态，不把 Path 4 观察 seed 当成有效策略结论。
- 本轮巡检对象：`results/research/a_share/event_theme_registry.json`、`results/research/a_share/event_theme_candidates.jsonl`、`results/research/a_share/event_theme_audit.jsonl`。最终 guard 显示 `candidate_count=6 / frozen_candidate_count=6 / pending_audit_count=6 / backtest_ready_count=0`，最小 basket entry 已存在但下一步仍是 `source_audit_then_event_backtest_entry`。
- 本轮候选池：`300394.SZ 天孚通信`、`688498.SH 源杰科技`、`300502.SZ 新易盛`、`300308.SZ 中际旭创`、`688195.SH 腾景科技`、`300408.SZ 三环集团`。本轮仅追加审计记录为 `pending_primary_source_review`，没有把任何候选改为 `backtest_ready=true`。
- 未回测原因：Path 5 还缺公司公告、交易所披露或权威产业来源审计；在来源未通过前，不运行事件篮子回测，也不与 Path 4 强主题涌现做收益比较。当前命令状态为“不执行回测”，而不是缺口补跑。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> path4_comparison`。下一轮第一步仍不是回测，而是完成来源审计；建议先对 6 个冻结候选逐条补来源链接并更新 audit JSONL。若至少 4 个候选通过审计，首条回测入口命令预留为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01`；若脚本仍不存在，则先实现最小 runner，再与 Path 4 `risk15/cap12` 和 coverage_penalty 做横向比较。

## 本轮执行计划（2026-06-08 06:05 CST）

- 上一轮候选/结果摘要：上一轮 Path 5 仍停在最小事件篮子入口阶段，6 个冻结候选均未通过来源审计；本轮继续只维护审计状态，不把 Path 4 强主题观察 seed 当成有效策略结论。
- 本轮候选 ID 与命令：巡检 `results/research/a_share/event_theme_registry.json`、`results/research/a_share/event_theme_candidates.jsonl` 与 `results/research/a_share/event_theme_audit.jsonl`；为 `mrc_uec_ai_network_20260506_v0` 的 6 个候选追加 audit 记录，状态均为 `pending_primary_source_review / frozen=true / backtest_ready=false`。本轮不运行事件篮子回测命令。
- 本轮审计候选：`300394.SZ 天孚通信`、`688498.SH 源杰科技`、`300502.SZ 新易盛`、`300308.SZ 中际旭创`、`688195.SH 腾景科技`、`300408.SZ 三环集团`。最终 guard 显示 `candidate_count=6 / frozen_candidate_count=6 / pending_audit_count=6 / backtest_ready_count=0`。
- 未回测原因：仍缺公司公告、交易所披露或权威产业来源审计；来源未通过前，不做收益比较，不进入 tracked/winner，也不与 Path 4 强主题涌现混同。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> event_backtest_entry`。下一轮第一步是实现或补齐最小 `scripts/event_theme_backtest_entry.py` runner，同时给 6 个候选补 primary source 链接并把通过者写入 audit JSONL；若至少 4 个通过，首条命令为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01`。

## 本轮执行计划（2026-06-08 12:13 CST）

- 上一轮候选/结果摘要：上一轮 Path 5 还缺 `event_backtest_entry` runner 与来源审计；本轮完成 6 个冻结候选的主来源补链，registry 状态从 `source_audit_started` 推到 `source_audited / entry_probe_ready`。
- 本轮候选 ID 与来源审计：`mrc_uec_ai_network_20260506_v0`，候选为 `300394.SZ 天孚通信`、`688498.SH 源杰科技`、`300502.SZ 新易盛`、`300308.SZ 中际旭创`、`688195.SH 腾景科技`、`300408.SZ 三环集团`。已在 `event_theme_candidates.jsonl` 标记 `audit_status=source_audited / include_in_backtest=true`，并向 `event_theme_audit.jsonl` 追加 6 条 `backtest_ready=true` 记录。
- 本轮命令：新增最小 runner `scripts/event_theme_backtest_entry.py`，并执行 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01`。
- 入口结果：事件日 `2026-05-06` 后 20 个交易日，等权 basket 收益 `41.75%`，seed 权重收益 `43.85%`；60/120 日因可用交易日不足仍为 `insufficient_data`。这只是 event entry probe，不进入 winner/tracked，不作为有效策略结论。
- Path 4 对比提示：Path 5 的最小篮子更像早期事件解释层；下一轮需把该 20 日结果与 Path 4 同期 `emergent_theme` 持仓重合、是否提前捕捉强龙头、以及来源可审计性做横向比较。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> event_basket_registry`。首条命令为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60`；若脚本接口未支持 `--horizons`，先扩展 runner，再输出 Path 4 同期重合度与第二个事件篮子 registry 草案。

## 本轮执行计划（2026-06-08 17:37 CST）

- 上一轮候选/结果摘要：上一轮 runner 已可输出 20 日 entry probe，但缺 `--horizons` 参数和 Path 4 同期比较；本轮先补接口并重跑同一事件篮子。
- 本轮候选 ID 与命令：`mrc_uec_ai_network_20260506_v0`；命令为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60`。
- 入口结果：6 个已审计冻结候选全部 eligible；事件日后 20 个交易日等权收益 `41.75%`、seed 权重收益 `43.85%`；40/60 日仍因事件距当前样本不足而 `insufficient_data`。这仍是 entry probe，不进入 winner/tracked。
- 巡检结论：registry/candidates/audit 入口完整，`pending_audit_count=0`；但尚未形成第二个事件篮子，且 Path 4 同期持仓重合度还需要结构化输出。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> event_backtest_entry`。下一轮第一步继续扩展 entry runner 输出 Path 4 `signal28/cap08` 同期持仓重合度，并补第二个事件篮子 registry 草案；首条命令为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60`，同时新增一个 registry/candidates JSONL 审计任务。

## 本轮执行计划（2026-06-08 23:27 CST）

- 上一轮候选/结果摘要：上一轮 entry runner 已能输出 20 日事件篮子结果，但还需要与 Path 4 强主题涌现做结构化对照；本轮重跑入口结果并把 public/guard 同步到最新状态。
- 本轮候选 ID 与命令：`mrc_uec_ai_network_20260506_v0`；命令为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60`。
- 入口结果：6 个冻结候选全部 eligible；事件后 20 个交易日等权收益 `41.75%`、seed 权重收益 `43.85%`；40/60 日仍因可用交易日不足为 `insufficient_data`。这仍是 entry probe，不写入 winner/tracked。
- 巡检结论：registry/candidates/audit 入口完整，`pending_audit_count=0`；本轮没有新增第二事件篮子，原因是 A股 active refresh 耗时显著超预期，新增实验预算已投给 Path1/2/3/4 与 HK Path1/2/5。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> path4_comparison`。下一轮第一步扩展 `event_theme_backtest_entry.py` 输出与 Path 4 `signal30_leader80` 同期持仓/收益对比；首条命令仍为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60`，随后补第二个事件篮子 registry 草案。

## 本轮执行计划（2026-06-09 04:20 CST）

- 上一轮候选/结果摘要：上一轮 entry probe 仍缺 Path 4 结构化比较；本轮在同一已审计冻结篮子上重跑 20/40/60 日入口结果，并保持 entry probe 不进入 winner/tracked。
- 本轮候选 ID 与命令：`mrc_uec_ai_network_20260506_v0`；命令为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60`。
- 入口结果：6 个冻结候选全部 eligible；事件后 20 个交易日等权收益 `41.75%`、seed 权重收益 `43.85%`。个股 20 日收益中 `300408.SZ 三环集团` 为 `59.52%`、`300394.SZ 天孚通信` 为 `57.32%`、`300502.SZ 新易盛` 为 `49.72%`、`300308.SZ 中际旭创` 为 `48.95%`，`688195.SH 腾景科技` 仅 `1.98%`；40/60 日仍因可用交易日不足为 `insufficient_data`。
- 巡检结论：registry/candidates/audit 入口完整，`pending_audit_count=0 / backtest_ready_count=6`；本轮没有新增第二事件篮子，原因是新增策略预算已投给 A股 Path2/3/4 与 HK Path1/2/3/4/6/7，且 Path5 当前更需要 Path4 对比输出。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> event_basket_registry`。下一轮第一步补第二个事件篮子 registry/candidates 草案，同时扩展 `event_theme_backtest_entry.py` 输出与 Path 4 `signal30/leader80` 同期持仓重合度；首条命令仍为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60`。

## 本轮执行计划（2026-06-09 20:05 CST）

- 上一轮候选/结果摘要：上一轮 entry probe 已确认 `mrc_uec_ai_network_20260506_v0` 的 20 日事件后收益，但仍缺第二事件篮子和 Path 4 同期持仓重合度；本轮继续只维护入口和可审计候选，不进入 winner/tracked。
- 本轮候选 ID 与命令：`mrc_uec_ai_network_20260506_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60`。
- 入口结果：6 个冻结候选全部 eligible；事件后 20 个交易日等权收益 `41.75%`、seed 权重收益 `43.85%`。个股 20 日收益中 `300408.SZ 三环集团` 为 `59.52%`、`300394.SZ 天孚通信` 为 `57.32%`、`300502.SZ 新易盛` 为 `49.72%`、`300308.SZ 中际旭创` 为 `48.95%`、`688498.SH 源杰科技` 为 `33.00%`、`688195.SH 腾景科技` 为 `1.98%`；40/60 日仍因可用交易日不足为 `insufficient_data`。
- 巡检结论：最终 guard 显示 `basket_count=1 / frozen_candidate_count=6 / pending_audit_count=0 / backtest_ready_count=6`。本轮不把 entry probe 当成有效策略结论，也不写入 tracked。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> frozen_candidate_audit`，但当前 pending audit 为 `0`，因此该 focus 映射为“第二事件篮子审计池”。下一轮第一步新增第二个事件篮子 registry/candidates 草案并同步 audit JSONL；同时扩展 `event_theme_backtest_entry.py` 输出与 Path 4 `signal30/leader80` 同期持仓重合度。首条复核命令仍为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60`。

## 本轮执行计划（2026-06-09 22:26 CST）

- 上一轮候选/结果摘要：上一轮 Path 5 仍只有一个已审计冻结篮子，缺第二事件篮子与 Path 4 同期重合度；本轮受 10 个新增/确认 ID 预算约束，继续只做入口复核，不进入 winner/tracked。
- 本轮候选 ID 与命令：`mrc_uec_ai_network_20260506_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60`。
- 入口结果：6 个冻结候选全部 eligible；事件后 20 个交易日等权收益 `41.75%`、seed 权重收益 `43.85%`。40/60 日仍因可用交易日不足为 `insufficient_data`，不作为有效策略结论。
- 巡检结论：最终 guard 显示 `basket_count=1 / frozen_candidate_count=6 / pending_audit_count=0 / backtest_ready_count=6`，入口完整但样本数远不足。未新增第二篮子原因：本轮新增策略预算已投给 A股 Path1/2/3/4 与 HK Path1/2/3。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> event_backtest_entry`。下一轮第一步扩展 runner 输出 Path 4 `signal30/leader80/prom16` 同期持仓重合度，并新增第二事件篮子 registry/candidates 草案；首条复核命令仍为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60`。

## 本轮执行计划（2026-06-10 04:41 CST）

- 上一轮候选/结果摘要：上一轮要求 entry runner 输出 Path 4 同期持仓重合度；本轮扩展 `scripts/event_theme_backtest_entry.py`，新增 `path4_reference_overlap`、`--path4-reference-strategy-id` 和 `--path4-sample-tag`，默认参考改为公开快照中实际存在的 Path 4 `signal30/leader80` strategy detail。
- 本轮候选 ID 与命令：`mrc_uec_ai_network_20260506_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60`。
- 入口结果：6 个冻结候选全部 eligible；20 个交易日等权收益 `41.75%`、seed 权重收益 `43.85%`；40/60 日仍为 `insufficient_data`。Path 4 reference overlap 为 `0/6`、Path 4 最新持仓数 `18`、重合权重 `0.00%`，说明该事件篮子不是 Path 4 当前持仓的简单复述。
- 巡检结论：registry/candidates 仍为 `basket_count=1 / frozen_candidate_count=6 / pending_audit_count=0 / backtest_ready_count=6`。本轮不把入口 probe 写入 winner/tracked，也未新增第二篮子，原因是新增策略预算优先给 A股 Path1/2/3/4 与 HK Path1-7。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> path4_comparison`。下一轮第一步应保持 Path 4 overlap 输出并补第二事件篮子 registry/candidates 草案；首条命令仍为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn`，随后新增第二篮子审计记录。

## 本轮执行计划（2026-06-10 10:40 CST）

- 上一轮候选/结果摘要：上一轮 entry runner 已能输出 Path 4 overlap；本轮继续复核同一已审计冻结篮子，保持 Path 5 为事件知识图谱入口，不把事件 seed 写入 winner/tracked。
- 本轮候选 ID 与命令：`mrc_uec_ai_network_20260506_v0`；命令为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60`。
- 入口结果：6 个冻结候选全部 eligible；事件日后 20 个交易日等权收益 `41.75%`、seed 权重收益 `43.85%`。40/60 日仍因可用交易日不足为 `insufficient_data`。个股 20 日仍由 `300408.SZ 三环集团`、`300394.SZ 天孚通信`、`300502.SZ 新易盛`、`300308.SZ 中际旭创` 贡献主要弹性。
- Path 4 对比：默认参考 `core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn` 的 `since_2026_01` 持仓，overlap 为 `0/6`、Path 4 持仓数 `18`、重合权重 `0.00%`。该事件篮子继续显示为可审计事件解释层，而不是 Path 4 当前强主题持仓的复述。
- 巡检结论：最终 guard 显示 `basket_count=1 / frozen_candidate_count=6 / pending_audit_count=0 / backtest_ready_count=6`。本轮没有新增第二篮子，原因是新增策略预算已投给 A股 Path1/2/3/4 与 HK Path1-7；Path 5 仅保留入口 probe 和下一篮子设计。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> frozen_candidate_audit`。由于当前 pending audit 为 `0`，该 focus 映射为“第二事件篮子审计池”；下一轮第一步新增第二个 `event_theme_registry`/`event_theme_candidates` 草案并同步 audit JSONL，随后复跑 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn`。

## 本轮执行计划（2026-06-10 16:31 CST）

- 上一轮候选/结果摘要：上一轮要求新增第二事件篮子审计池；本轮新增 `ai_power_liquid_cooling_20260528_v0`，主题为 `AI 电力与液冷基础设施`，只作为冻结审计草案，不作为有效策略结论。
- 本轮候选 ID 与审计状态：第二篮子包含 `002837.SZ 英维克`、`002335.SZ 科华数据`、`002518.SZ 科士达`、`300442.SZ 润泽科技`、`300274.SZ 阳光电源`、`603063.SH 禾望电气`。已追加到 `event_theme_candidates.jsonl` 与 `event_theme_audit.jsonl`，全部为 `pending_primary_source_review / frozen=true / include_in_backtest=false / backtest_ready=false`。
- 本轮 entry probe 命令：已审计篮子 `mrc_uec_ai_network_20260506_v0` 复跑 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,60,120`。
- 入口结果：6 个已审计候选全部 eligible；事件后 20 个交易日等权收益 `41.75%`、seed 权重收益 `43.85%`，60/120 日因可用交易日不足仍为 `insufficient_data`。该结果继续保持 entry probe，不写入 winner/tracked。
- 巡检结论：registry 现有 `2` 个 baskets；第二篮子有 `6` 个 pending audit 候选，未进入回测。最终 guard 给出 `ashare_path5 -> event_basket_registry`，说明下一轮先补 registry/source audit，而不是把第二篮子直接回测。
- 下一轮 focus：下一轮第一步为第二篮子补主来源链接并把通过者写入 audit JSONL；只有至少 4 个候选 `source_audited` 后才允许回测。复核命令保留为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,60,120 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom18_emergent_theme_quality_gate_signal32_leader82_coverage_penalty_risk14_cap08_exit62_lowturn`。

## 本轮执行计划（2026-06-11 05:45 CST）

- 上一轮候选/结果摘要：上一轮第二篮子 `ai_power_liquid_cooling_20260528_v0` 仍是待审计草案；本轮完成 6 个候选的主来源审计，把 registry 推到 `source_audited / entry_probe_ready`，并保持 Path 5 为事件知识图谱入口，不写入 winner/tracked。
- 本轮候选 ID 与审计状态：第二篮子包含 `002837.SZ 英维克`、`002335.SZ 科华数据`、`002518.SZ 科士达`、`300442.SZ 润泽科技`、`300274.SZ 阳光电源`、`603063.SH 禾望电气`。已在 `event_theme_candidates.jsonl` 标记 `audit_status=source_audited / include_in_backtest=true`，并向 `event_theme_audit.jsonl` 追加 6 条 `backtest_ready=true` 审计记录。
- 本轮 entry probe 命令：复跑首篮子 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id mrc_uec_ai_network_20260506_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,60,120 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_mrc_uec_ai_network_20260506_v0.json`；同时运行第二篮子同参数命令，并把第二篮子写入默认 `event_theme_backtest_entry.json`。
- 入口结果：`mrc_uec_ai_network_20260506_v0` 20 日等权收益 `41.75%`、seed 权重收益 `43.85%`，60/120 日仍为 `insufficient_data`；与 Path 4 参考持仓 overlap 为 `4/6`、篮子重合率 `66.67%`、Path 4 重合权重 `24.45%`。`ai_power_liquid_cooling_20260528_v0` 因事件日更近，20/60/120 日均 `insufficient_data`，与 Path 4 overlap 为 `0/6`。
- 巡检结论：最终 guard 显示 `basket_count=2 / frozen_candidate_count=12 / pending_audit_count=0 / backtest_ready_count=12`。第二篮子已审计但还没有足够交易日，当前只作为可审计事件篮子入口，不作为有效策略结论。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> event_basket_registry`。下一轮第一条命令应先让第二篮子产出可比短窗：`.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0.json`；若 10 日仍不足，再补第三个 registry 草案而不是把 insufficient_data 当成结论。

## 本轮执行计划（2026-06-11 16:10 CST）

- 上一轮候选/结果摘要：上一轮要求第二篮子 `ai_power_liquid_cooling_20260528_v0` 先产出可比短窗；本轮执行 5/10/20 交易日 entry probe，并继续保持 Path 5 为事件知识图谱入口，不写入 winner/tracked。
- 本轮候选 ID 与命令：`ai_power_liquid_cooling_20260528_v0`；命令为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0.json`。
- 入口结果：候选数 `6`，可计算短窗为 `5` 个标的；事件后 5 日等权收益 `-7.60%`、seed 权重收益 `-7.31%`，10 日等权收益 `-16.04%`、seed 权重收益 `-15.50%`，20 日仍为 `insufficient_data`。与 Path 4 参考持仓 overlap 为 `0/6`，Path 4 重合权重 `0.00%`。
- 巡检结论：最终 guard 显示 `basket_count=2 / frozen_candidate_count=12 / pending_audit_count=0 / backtest_ready_count=12`。第二篮子的短窗表现明显弱于首篮子，不能作为有效策略结论；但它与 Path 4 当前持仓不重合，仍有事件解释层样本价值。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> event_backtest_entry`。下一轮第一步继续复跑第二篮子短窗，并观察 20 日是否可用：`.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id ai_power_liquid_cooling_20260528_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom12_emergent_theme_quality_gate_signal30_leader80_coverage_penalty_risk14_cap08_exit62_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_ai_power_liquid_cooling_20260528_v0.json`；若 20 日仍不足，再补第三个 registry 草案，不把当前负短窗当成最终策略结论。

## 本轮执行计划（2026-06-25 21:16 CST）

- 上一轮候选/结果摘要：本轮优先维护 Path 5 入口和来源审计，把 `high_speed_pcb_copper_clad_server_20260624_v0` 六个候选从 pending audit 推进到 `source_audited` 与 `include_in_backtest=true`；registry 更新为 `source_audited / entry_probe_ready`。这不是 winner 结论，只是事件篮子进入可比入口。
- 本轮候选 ID 与命令：`high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`。
- 入口结果：候选数 `6`，六个标的均 `status=ok`；由于事件日为 `2026-06-24`，20/40/60 日收益均为 `insufficient_data`、eligible_count `0`。与 Path 4 参考持仓对照为 `overlap_count=0/6`、Path 4 overlap weight `0.00%`。
- 巡检结论：最终 guard 显示 Path 5 `basket_count=4`、`frozen_candidate_count=24`、`pending_audit_count=0`、`backtest_ready_count=24`，focus 为 `event_basket_registry`。本轮完成来源审计和最小入口探针，但没有把未出收益窗口的 seed 当成有效策略结论。
- 下一轮 focus：优先继续扩 registry 质量或等数据后复跑短窗。若只做可比入口，第一条命令改用短 horizon：`.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`；若数据仍不足，下一轮先补第五个事件篮子草案和审计来源。

## 本轮执行计划（2026-06-26 09:46 CST）

- 上一轮候选/结果摘要：上一轮把 `high_speed_pcb_copper_clad_server_20260624_v0` 推到 `source_audited / entry_probe_ready`，但 20/40/60 日收益窗口不足；本轮按计划改用 5/10/20 日短 horizon 复核入口。
- 本轮候选 ID 与命令：`high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`。
- 入口结果：候选数 `6`，但事件日 `2026-06-24` 后仍只有 `1` 个可用交易日；5/10/20 日等权和 seed 权重组合均为 `insufficient_data / eligible_count=0`。与 Path 4 参考持仓对照为 `overlap_count=0/6`、Path 4 overlap weight `0.00%`。
- 巡检结论：Path 5 registry/candidates 入口仍完整，最终 guard 给出 `basket_count=4 / frozen_candidate_count=24 / pending_audit_count=0 / backtest_ready_count=24`。本轮没有把待出收益窗口的事件 seed 当成策略结论，也未写入 winner/tracked。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> frozen_candidate_audit`，当前 pending audit 为 `0`，因此映射为“第五事件篮子审计池或等数据后复跑短窗”。若继续可比入口，首条命令保持 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`；若仍不足，先补第五个事件篮子草案并同步来源审计。

## 本轮执行计划（2026-06-26 20:46 CST）

- 上一轮候选/结果摘要：上一轮 `high_speed_pcb_copper_clad_server_20260624_v0` 仍只有 1 个可用交易日；本轮继续按 5/10/20 日短 horizon 复核入口，并保持 Path 5 为事件知识图谱入口，不写入 winner/tracked。
- 本轮候选 ID 与命令：`high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`。
- 入口结果：候选数 `6`，六个候选 `status=ok`；事件日 `2026-06-24` 后仍只有 `1` 个可用交易日，5/10/20 日等权与 seed 权重组合均为 `insufficient_data / eligible_count=0`。与 Path 4 参考持仓对照为 `overlap_count=0/6`、Path 4 overlap weight `0.00%`。
- 巡检结论：最终 guard 显示 `basket_count=4 / frozen_candidate_count=24 / pending_audit_count=0 / backtest_ready_count=24`，registry/candidates 入口完整。本轮没有新增第五篮子，原因是新增/确认预算已投给 A股 Path2/3/4 与 HK Path1/2/3，且现有 PCB 事件篮子仍需先等收益窗口。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> event_backtest_entry`。下一轮第一条命令继续复跑可比短窗：`.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`；若仍不足，再补第五个事件篮子草案并同步来源审计。

## 本轮执行计划（2026-06-27 07:44 CST）

- 上一轮候选/结果摘要：上一轮 `high_speed_pcb_copper_clad_server_20260624_v0` 仍只有 1 个可用交易日；本轮继续按 5/10/20 日短 horizon 复核入口，并保持 Path 5 为事件知识图谱入口，不写入 winner/tracked。
- 本轮候选 ID 与命令：`high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`。
- 入口结果：候选数 `6`，六个候选 `status=ok`；事件日 `2026-06-24` 后只有 `2` 个可用交易日，5/10/20 日等权与 seed 权重组合均为 `insufficient_data / eligible_count=0`。
- 巡检结论：最终 guard 显示 `basket_count=4 / frozen_candidate_count=24 / pending_audit_count=0 / backtest_ready_count=24`，registry/candidates 入口完整。本轮没有把待出收益窗口的事件 seed 当成策略结论，也未写入 winner/tracked。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> event_basket_registry`。下一轮第一优先级是补第五个事件篮子草案并完成来源审计；若只做可比入口，首条命令继续复跑 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`。

## 本轮执行计划（2026-07-02 07:00 CST）

- 上一轮候选/结果摘要：上一轮要求优先补第五个事件篮子草案或继续复跑 PCB 短窗；本轮新增/确认预算投给 A股 Path1/2/4 与 HK Path2/3，Path 5 完成入口巡检和下一轮候选设计，不把事件 seed 当成策略 winner。
- 本轮候选 ID 与命令：本轮没有新增事件篮子或事件回测命令；巡检文件为 `results/research/a_share/event_theme_registry.json` 与 `results/research/a_share/event_theme_candidates.jsonl`，最终 guard 自动读取并确认入口状态。
- 巡检结论：最终 guard 显示 `basket_count=4`、`active_basket_count=4`、`frozen_candidate_count=24`、`pending_audit_count=0`、`backtest_ready_count=24`，`minimum_event_basket_entry.ready=true`。四个篮子仍为 `mrc_uec_ai_network_20260506_v0`、`ai_power_liquid_cooling_20260528_v0`、`ai_glasses_edge_terminal_20260424_v0`、`high_speed_pcb_copper_clad_server_20260624_v0`。
- 结论：Path 5 本轮没有 window winner、robust candidate 或 tracked payload 变化；原因是本路径仍处于事件篮子入口与来源审计层，且现有 PCB 事件仍需要更多交易日才可形成 5/10/20 日可比收益。没有新增第五篮子是预算约束，不是方向取消。
- 下一轮 focus：最终 guard 给出 `ashare_path5 -> event_basket_registry` 且 `stagnation_runs=49 / rotate`。下一轮第一优先级是补第五个事件篮子草案并完成来源审计；若先复跑现有入口，第一条命令为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`；若仍不足，先新增第五 registry/candidates 草案并写 audit JSONL。

## 本轮执行计划（2026-07-03 07:23 CST）

- 上一轮候选/结果摘要：上一轮要求优先补第五事件篮子或复跑 PCB 短窗；本轮在新增策略预算内选择复跑已审计 PCB 事件篮子的 5/10/20 日入口，并继续不把事件 seed 当作 winner/tracked。
- 本轮候选 ID 与命令：`high_speed_pcb_copper_clad_server_20260624_v0`；命令为 `AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`。
- 入口结果：6 个候选均 `status=ok`；事件后 5 个交易日等权收益 `-3.78%`、seed 权重收益 `-3.31%`。10/20 日仍为 `insufficient_data`，可用交易日仅 `6`。个股 5 日里 `002916.SZ 深南电路` 为 `+3.73%`、`002463.SZ 沪电股份` 为 `+1.16%`，`688183.SH 生益电子` 为 `-9.25%`。
- Path 4 对比：参考 `prom20/signal29/risk12/cap06/exit60` 的 `since_2026_01` 持仓，overlap 为 `0/6`、Path 4 overlap weight `0.00%`。该篮子仍是可审计事件解释层，不是 Path 4 当前强主题持仓的复述。
- 结论：Path 5 仍不写入 window winner、robust candidate 或 tracked payload；本轮没有新增第五篮子，原因是 A股/HK 新增实验预算已用于其它路径，且 PCB 篮子刚出现 5 日可比结果，仍需等 10/20 日窗口。
- 下一轮 focus：第一优先级仍是第五事件篮子草案与来源审计；若先复跑入口，首条命令保持 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom20_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk12_cap06_exit60_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4winner_prom20signal29.json`；若 10 日仍不足，则先新增第五 registry/candidates 草案并写 audit JSONL。
- Final guard 修正：最终轮换为 `ashare_path5 -> frozen_candidate_audit / rotate / stagnation_runs=52`。当前 pending audit 为 `0`，因此下一轮把该 focus 映射为“第五事件篮子来源审计池”，先补 registry/candidates/audit，再复跑 PCB 短窗入口。

## 本轮执行计划（2026-07-07 05:01 CST）

- 上一轮候选/结果摘要：上一轮 PCB 篮子 5D 开始可比但 10D/20D 不足；本轮最终 guard 给 `frozen_candidate_audit`，先巡检 registry/candidates，确认 4 个 active baskets、24 个 frozen candidates、`pending_audit_count=0`、`backtest_ready_count=24`。
- 本轮候选 ID 与命令：复跑 `high_speed_pcb_copper_clad_server_20260624_v0` 的 5/10/20 日入口，并使用已有 detail 的 Path4 robust 参考：`AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal29_risk06_20260707_iter.json`。
- 入口结果：6 个候选均可算 5D；5D 等权收益 `-3.78%`、seed 权重收益 `-3.31%`。10D/20D 仍为 `insufficient_data`，可用交易日 `8`，不能形成成熟事件收益结论。
- Path 4 对比：参考 `prom22/signal29/risk06/cap05/exit68` 的 `since_2026_01` 持仓，overlap 为 `0/6`、Path4 overlap weight `0.00%`。另尝试用本轮新 Path4 `signal30/risk06` 做 reference，但缺少 strategy detail，已删除该无效临时输出。
- 结论：Path 5 仍不写入 window winner、robust candidate 或 tracked payload；本轮没有新增第五篮子，原因是现有 PCB 篮子刚有 5D 负收益且 guard focus 指向来源复核，下一轮应先扩审计池或等 10D/20D 成熟。
- 下一轮 focus：若最终仍为 `frozen_candidate_audit`，第一动作先补第五事件篮子 registry/candidates/audit；若选择复跑现有入口，首条命令沿用本轮有效 reference，并把输出改为新文件名：`.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal29_risk06_next.json`。
- Final guard 修正：最终 guard 轮换为 `ashare_path5 -> event_backtest_entry / rotate / stagnation_runs=66`。下一轮第一动作应先复跑同一 PCB 篮子可比入口，等待 10D/20D 成熟；首条命令为 `.venv/bin/python scripts/event_theme_backtest_entry.py --basket-id high_speed_pcb_copper_clad_server_20260624_v0 --sample-tags since_2025_01,since_2026_01 --horizons 5,10,20 --path4-reference-strategy-id core_explore_80_20_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn --path4-sample-tag since_2026_01 --output-json results/research/a_share/event_theme_backtest_entry_high_speed_pcb_copper_clad_server_20260624_v0_path4_robust_prom22_signal29_risk06_next.json`；若 10D 仍不足，再补第五篮子来源审计池。
## Path6 分线说明（2026-07-22）

- 上一轮候选与结果摘要：Path5 仍是事件知识图谱入口，需继续依赖 approved/source-audited 冻结篮子；本轮没有用 Path6 的短动量结果替代 Path5 结论。
- 本轮候选 ID 与命令：Path5 未新增 event basket 回测，原因是本轮实验预算用于新建 Path6/Path8 并解决估值滞后。下轮仍使用文档中最近一条已审计 basket 的 `scripts/event_theme_backtest_entry.py` 命令。
- 下一轮 focus 提示：保持 `event_basket_registry -> frozen_candidate_audit -> event_backtest_entry -> path4_comparison` 顺序；Path6 只作为新的短窗收益基准，不改变 Path5 审计要求。
- Focus 候选池：沿用本文档现有 `event_basket_registry`、`frozen_candidate_audit`、`event_backtest_entry`、`path4_comparison` 各至少 2 个具体候选；本轮不新增未审计 seed。

## 2026-12-29 本轮记录 · ashare_path5

### 上一轮候选与结果摘要

最近可确认研究日期来自历史报告；表内日期为证据下界，非日更同步日期。 NOT RUN：本轮优先完成三线预登记机制验证；未分配本路径回测预算。同步/覆盖完整不算实跑。
评分卡：`results/research/iteration_20261229_01/scorecard.json`；逐线记录：`path_inventory.json`。未运行路径不得复用其他路径结果。

### 本轮候选 ID 与命令

冻结诊断候选：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`。

```sh
NOT RUN；恢复命令（仅在有新证据/新增端点时执行）：
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/iteration_20261229_01/next_event.json
```

### 下一轮 focus 提示

`event_backtest_entry`：停止新增相邻参数，改为固定候选的风险阶段、持仓、费用或容量诊断；无新结构证据不重复回测。 预期只在同截止、同窗口、同成本下产生新解释；若优势仅单股/单阶段或仍触发3pp/5pp/0.3护栏，停止该机制。未实现项先实现并验收，不将回放当新增实验。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/iteration_20261229_01/next_event.json
```

### Focus 候选池

以下是已有ID的诊断对照池，不是允许复活reject或相邻扩参；各focus在固定股票/权重/阶段/成本维度取相应审计，新增结构先写假设。
- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`。
- `path4_comparison`：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`。

explore universe保留定义与历史；本轮不扩active池。HK entry10归档1条，其它无新evict；Path7旧计划中的未实现质量防御腿需先实现与验收，不能当作已注册命令。

## 2026-12-30 本轮记录 · ashare_path5

### 上一轮候选与结果摘要

NOT RUN：三线新假设、A1估值缺陷修复与最久未跑Path7/HK7优先，未分配本路径新增订单实验；禁止以覆盖/同步充数。 上轮承诺落实及相对上轮变化：当前active电网篮子为source_audited；另一液冷篮子已archived，只能历史参照，不能当active事件。下一轮优先复核冻结事件日期/成员与20/40/60日成熟度，同Path4可比截止，未完成来源的新事件保持pending、不进回测。

### 本轮候选 ID 与命令

候选/参照：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`。

```sh
# NOT RUN；以下只作精确恢复/补缺，不计新增实验。
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/iteration_20261229_01/next_event.json
```

### 下一轮 focus 提示

`event_backtest_entry`：当前active电网篮子为source_audited；另一液冷篮子已archived，只能历史参照，不能当active事件。下一轮优先复核冻结事件日期/成员与20/40/60日成熟度，同Path4可比截止，未完成来源的新事件保持pending、不进回测。 相同截止/窗口/成本比较；涉及未实现结构先写实现与验收，不把当前恢复命令冒充新实验。支持/否定：中窗CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即不得晋级；若仅个股/单阶段贡献支持，保留观察，重复无改善停止。下一步诊断输入的恢复命令：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/iteration_20261229_01/next_event.json
```

### Focus 候选池

本轮不扩active；以下既有候选按focus执行对应信号/风险/成本诊断。规划中的质量防守腿/冻结订单约束尚未实现，不能直接调用不存在ID。
- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`；验证任务：当前active电网篮子为source_audited；另一液冷篮子已archived，只能历史参照，不能当active事件。下一轮优先复核冻结事件日期/成员与20/40/60日成熟度，同Path4可比截止，未完成来源的新事件保持pending、不进回测。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`；验证任务：当前active电网篮子为source_audited；另一液冷篮子已archived，只能历史参照，不能当active事件。下一轮优先复核冻结事件日期/成员与20/40/60日成熟度，同Path4可比截止，未完成来源的新事件保持pending、不进回测。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`；验证任务：当前active电网篮子为source_audited；另一液冷篮子已archived，只能历史参照，不能当active事件。下一轮优先复核冻结事件日期/成员与20/40/60日成熟度，同Path4可比截止，未完成来源的新事件保持pending、不进回测。
- `path4_comparison`：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`；验证任务：当前active电网篮子为source_audited；另一液冷篮子已archived，只能历史参照，不能当active事件。下一轮优先复核冻结事件日期/成员与20/40/60日成熟度，同Path4可比截止，未完成来源的新事件保持pending、不进回测。

没有新active/evict；reject停止同形扩参并保留历史；HK entry10和A3 hold0仍archive。正式window winner/robust/tracked角色不变。

## 2026-12-31 本轮记录 · ashare_path5

### 上一轮候选与结果摘要

**NOT RUN**；本轮保留三线探索与最久未跑Path4/HK1/3，未为本路径分配新增机制订单；A1 cohort/Path2补缺不计探索。 本轮兑现/调整：当前active电网篮子为source_audited；另一液冷篮子已archived，只能历史参照，不能当active事件。下一轮优先复核冻结事件日期/成员与20/40/60日成熟度，同Path4可比截止，未完成来源的新事件保持pending、不进回测。

### 本轮候选 ID 与命令

候选/参照：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`。以下为恢复/诊断命令，不计新增实验；复现前改用新唯一output-dir，保留本轮快照。

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/event_theme_backtest_entry.py --registry-json results/research/a_share/event_theme_registry.json --candidates-jsonl results/research/a_share/event_theme_candidates.jsonl --basket-id ai_datacenter_power_grid_202607_v0 --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --horizons 20,40,60 --path4-reference-strategy-id core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn --path4-sample-tag since_2026_01 --output-json results/research/iteration_20261229_01/next_event.json
```

### 下一轮 focus 提示

`event_backtest_entry`：当前active电网篮子为source_audited；另一液冷篮子已archived，只能历史参照，不能当active事件。下一轮优先复核冻结事件日期/成员与20/40/60日成熟度，同Path4可比截止，未完成来源的新事件保持pending、不进回测。 先固定截止/窗口/成本/可见性，再验证；CAGR损失>3pp、DD恶化>5pp或Sharpe下降>0.3不得晋级。未实现机制先实现PIT/同目标集合/资金/NAV验收，不创建虚构可执行ID。无独立OOS/成本/容量证据最多keep_watch；连续三轮无信息增量停止邻值扩参。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`；固定此二者做该focus的机制诊断，非新增相邻参数授权。
- `path4_comparison`：`ai_datacenter_power_grid_202607_v0`、`ai_power_liquid_cooling_20260528_v0`；固定此二者做该focus的机制诊断，非新增相邻参数授权。

完整证据：`results/research/iteration_20261231_01/scorecard.json`、`path_inventory.json`。无新增active/evict/archive；reject停止同形搜索并保留历史定义。

## 2027-01-01 本轮记录 · ashare_path5 · 20270101_01

### 上一轮候选与结果摘要

上轮状态NOT RUN，最后有效实跑2026-10-13。 上轮候选/参照`ai_datacenter_power_grid_202607_v0` / `ai_power_liquid_cooling_20260528_v0`，判定`NOT RUN`；关键证据与原待办：当前active电网篮子为source_audited；另一液冷篮子已archived，只能历史参照，不能当active事件。下一轮优先复核冻结事件日期/成员与20/40/60日成熟度，同Path4可比截止，未完成来源的新事件保持pending、不进回测。 本轮 **RUN / reject**。40/60日扣费净收益为负，否定持续性联合假设；强参照600183.SH在7/21涨停无法按预登记买入，其比较fail closed，不能声称相对胜出。 原始数据、scorecard及相对上轮调整见本轮报告；历史定义不删除。

### 本轮候选 ID 与命令

候选/参照：`ai_datacenter_power_grid_202607_v0__nextclose_cost_20270101`、`core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`。本轮真实隔离实跑。复现前复制本轮脚本及冻结配置至新的唯一运行目录并调整输出路径，不覆盖冻结证据。HK新ID仅在隔离runner内存注册，不能直接传正式backtest入口。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270101_01/event_nextclose.py
```

### 下一轮 focus 提示

`path4_comparison`：次日/同敞口扣费20/40/60日+1.926/-2.592/-7.960%，持续性reject；参照600183.SH涨停不可买，比较NOT RUN，不移除该股或追延成交。不再扫权重/持有期。 未实现候选先完成实现和验收，candidate_id=null，不编造命令。2020/2023 CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即禁止晋级；新机制的预登记支持条件未达到也不算支持。缺独立OOS/完整费用/容量最多观察，连续3轮无实质改善停止相邻扩参。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0__nextclose_cost_20270101`、`core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0__nextclose_cost_20270101`、`core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0__nextclose_cost_20270101`、`core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`；以此二者做明确机制诊断/参照，不授权邻值扫参。
- `path4_comparison`：`ai_datacenter_power_grid_202607_v0__nextclose_cost_20270101`、`core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`；以此二者做明确机制诊断/参照，不授权邻值扫参。

证据：`results/research/iteration_20270101_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270101.md`。正式active/evict/archive新增均0；HK5无效干预仅归档本轮研究定义，不改正式弱观察位。

## 2027-01-02 本轮记录 · ashare_path5 · 20270102_01

### 上一轮候选与结果摘要

上轮候选/参照`ai_datacenter_power_grid_202607_v0__nextclose_cost_20270101` / `core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`，状态RUN、判定reject，证据`results/research/iteration_20270101_01/scorecard.json`。 本轮**NOT RUN / NOT RUN**。本轮优先三线新假设与逾期A3/HK5联接；未分配新机制回测，既有方向维持停止/待实现，不能用同步/旧窗口充配额。 同截止关键指标与差值见本轮scorecard；未跑不覆盖原结论。

### 本轮候选 ID 与命令

候选/参照：`ai_datacenter_power_grid_202607_v0__nextclose_cost_20270101`、`core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`。以下仅补缺或NOT RUN的精确恢复输入，不计新实验；复现前复制runner至新唯一目录并调整输出，保留本轮冻结证据；归档ID仅诊断，不恢复active。

```sh
PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270103_01/event_nextclose.py
```

### 下一轮 focus 提示

`path4_comparison`：次日/同敞口扣费20/40/60日+1.926/-2.592/-7.960%，持续性reject；参照600183.SH涨停不可买，比较NOT RUN，不移除该股或追延成交。不再扫权重/持有期。 相比上轮：该路径本轮未推进，继续而非假称落实；下一轮按逾期排序。 未实现ID保持null。中窗CAGR下降>3pp、DD恶化>5pp或Sharpe下降>0.3不得promote，独立OOS/费用/容量缺失最多观察。

### Focus 候选池

- `event_basket_registry`：`ai_datacenter_power_grid_202607_v0__nextclose_cost_20270101`、`core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`；只用于明确机制诊断，不授权邻值扩参。
- `frozen_candidate_audit`：`ai_datacenter_power_grid_202607_v0__nextclose_cost_20270101`、`core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`；只用于明确机制诊断，不授权邻值扩参。
- `event_backtest_entry`：`ai_datacenter_power_grid_202607_v0__nextclose_cost_20270101`、`core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`；只用于明确机制诊断，不授权邻值扩参。
- `path4_comparison`：`ai_datacenter_power_grid_202607_v0__nextclose_cost_20270101`、`core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`；只用于明确机制诊断，不授权邻值扩参。

证据：`results/research/iteration_20270102_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270102.md`。新增正式active/evict/archive均0；旧归档状态保持，历史快照保留。
