# 2026-12-29 开轮反思与预登记

读取最近三轮 12/28、10/13、10/12 报告及评分卡、实验账本和全部计划。共享缓存写进程检查为空；保留原 dirty 改动，未切换工作树。

- 国产 AI：12/28 已完成复权修复、公司排除、动态扩容与风险预算；早期“集中四窗均落后”已撤回。最新认识为风险预算贡献大于相关调整，wide_corr 相对同预算 ref 尚有单股依赖。本轮新截止数据下冻结 wide_corr_25 / ref_raw_25，同四窗、原费用、双费用、剔除 300502，各重新生成订单；支持条件：2020/2023 CAGR各至少+1pp且DD不恶化，剔除后优势不反转；否则 keep_watch/reject，停止相关调整扩参。仅四窗连续账户切片，固定事后池，不能晋级。预算50%。
- A股：上轮 A3 已 archive，停止 hold/门槛相邻扩参；A1/core 诊断承诺未做，改优先确认已实现 shape_control 对当前 robust，五窗冻结至12/28并重构实际股票贡献。假设固定多因子结构能缓解中窗DD≥3pp且CAGR不降>3pp，Sharpe不降>0.3；仅弱防守进入观察。先核验ID可用，不实现相邻参数。A3事件联接仍未做，保留为后续实现任务，不能用本次A1代替。预算25%。
- HK：12/28仅修复行情并同步118策略，不算新增实验。10/13 entry10/entry11持仓差异假设尚未闭环；本轮冻结这两ID五窗至12/24，重构NAV及逐年共有/独有股票贡献。支持条件：中窗CAGR不再落后且2026优势剔除最大两股描述性贡献后仍正，否则否定普遍入口优势，停止 entry/base/hybrid搜索。不把描述性剔除当成订单重跑。预算25%。

Path2 coverage先分批仅补首个缺口ID四窗，最多20%时间；809缺口下不晋级。首次kb pilot复用9/16盈利修订不可变快照，先验哈希/PIT；不存在新字段需求，不调用外部工具。以1个 original Path2 做隔离五窗A/B，0.20 overlay/0.10 coverage，必需正向工具。若覆盖不足 fail closed，仅接入/覆盖pilot。

上轮已做：Path8复权/扩容/公司排除/风险预算；未做：A3退出联接、HK入口信号联接、独立前向样本；取消：A3自动刷新、HK相邻阈值/配权扩参。缺口与机制失败分开。

## Path8 新假设补充（运行前）
冻结对照重跑与12/28数值一致，不能重复计作新增探索。风险协方差使用逐对样本与缺项回退，组合风险预算可能依赖相关矩阵估计。本轮新增一次结构稳健性确认 `wide_corr_25_covdiag25`：仅风险预算协方差用 75%原矩阵+25%对角矩阵，选股及相关副仓配权保持原样；与 wide_corr_25、同预算 ref_raw_25 对照，不扫描收缩比例。支持条件：2020/2023 CAGR损失≤3pp，DD至少改善1pp，换手不增加25%；任一中窗DD恶化或单票排除优势逆转即否定稳健改善。不满足不调邻值，归档本收缩方向。四窗原成本、双成本、剔除新易盛均完整订单重跑。

## 本轮实跑结果

所有新增/确认实验均隔离；A股截止2026-12-28，HK截止2026-12-24，国产AI截止2026-12-28。不同市场截止不同，只在各自同口径内比较，不做三线收益排名。四窗国产AI来自连续账户切片，A股/HK五窗也相互重叠，均不能冒充独立样本外。

### 国产 AI Path8（优先线）

新增 `wide_corr_25_covdiag25`，冻结相关配权与选股，仅预算协方差向对角收缩25%。同父策略 `wide_corr_25`、强参照 `ref_raw_25` 比较。原成本/双成本/剔除新易盛三场景完整重选与成交，共12条窗口指标。判定 **reject**，无晋级。中窗相对父版 CAGR仅 +0.061/+0.019pp，MaxDD恶化0.594/0.737pp，换手增加约7.97/9.89pp（年单边百分比单位）。2026 CAGR+0.452pp不能掩盖中窗风险代价。相对同预算强参照，原wide本来就多约1.44/1.91pp回撤，收缩更差。停止这一估计模型的邻值扫描。

原始集中动态、集中静态、等权动态、等权静态基线均已重跑并保留 `baseline/backtest_summary.csv` 与连续净值；这些是对照，不能计作新增探索。上轮已经完成A/B仓消融、复权修复、公司排除和风险预算，本轮不推翻其边界：事后篮子、历史通道名单、PIT公告版本、FX与成交约束继承现有实现；未重新独立审计所有公司行动，不把单次加载视为这些风险全部排除。未再做6/8/10/12盲目集中度扫描，因为最近扩容和剔除结果已显示单票依赖。

### A股 Path1–7

Path1：冻结 `aggr_05_95_prom8_core_multifactor_shape_control_20261008_manual` 对当前robust `aggr_05_95_prom8_sat_three_stage_buffered_cost_guard_risk20_breadth_v20260907`，完整base ID均见下表和评分卡。五窗原引擎完整实跑，**reject**。2020/2023 CAGR差 −12.01/+4.41pp，MaxDD改善9.85/10.53pp；2020触发3pp收益稳定性护栏。真实 `ADJACENT_VALIDATION_THRESHOLDS` 四项均通过，仍被二次稳定性规则拒绝，不能把相邻验证通过写成晋级。

core_multifactor 子段：按代码实际64个方向变体核验，仅确认1条冻结结构，未新增overlay，不假设9×overlay。guard 64/64 complete仅证明窗口存在，不代表64条本轮重算。

Path2：只对guard首个缺口 `core_explore_60_40_equal_weight_winner_core` 增量补2017/2020/2023/2025四窗；另补2026单窗修复公开导出依赖，均不计探索。缺口809→808，完整19→20/828，仍block。candidate-pass执行但仅诊断，不能当回测。kb-web pilot见下文。

Path3：NOT RUN；归档hold0维持停止，退出/保护事件联接尚未实现，不能用A1结果代替。Path4：NOT RUN；63/63覆盖存在，无blocking补缺命令，不把旧主题结果充当本轮发现。Path5：NOT RUN；保留冻结来源/事件篮子，未新增审计或成熟度回测。Path6：NOT RUN；仍只竞争2025/2026两窗，上轮费用压力不是新订单实跑。Path7：NOT RUN；旧质量/低波防守腿计划尚未实现，回放命令仅针对真实注册的旧现金/脉冲对照，不能用未实现ID执行。

### HK Path1–8

Path2：`hkconnect_path2_theme_entry10_20261006` 对当前robust `hkconnect_path2_theme_entry11_20261007` 五窗原引擎重跑并核验实际成交。2020/2023 CAGR差 −1.59/−1.59pp，2026差−1.33pp，五窗均落后。历史10/10、10/12、10/13及本轮无跨窗改善，判定 **archive**；加入 `HK_ARCHIVED_STRATEGY_IDS`，保留定义和历史，停止自动active刷新。未改正式window winner/robust。

净NAV重构最大误差9.07e-16。2026净对数差−0.009884，独有00358正贡献+0.007769不足抵消参照独有02899的−0.022597；共有段+0.004951，费用差−0.000007。旧“03328/00857驱动近窗优势”的认识来自旧端点/旧行情，本轮不再成立；不能泛化为扩大入口的因果效应。已产出逐年股票贡献，未完成信号分位与入口事件联接。

HK Path1、3、4、5、6、7、8：均 NOT RUN；12/28修复行情重算只作数据版本基线，不冒充本轮新增/确认。逐路径候选/窗口/恢复命令和上次可确认研究日见下表。Path8只要求2025/2026两窗；其它path五窗。内部robust若minCAGR或2026为负，只属 robust_observation（keep_watch），进入观察位，不是强稳定 winner。本轮没有将任何候选新写入robust/tracked。

### kb-web 接入/覆盖 pilot

复用9/16盈利修订快照30条，哈希/PIT加载通过；0次新MCP、0新credits。真实采集日9/17以前不可见，不倒填历史。original Path2 base为60/40等权赢家核心，预登记五窗、overlay0.20、mincoverage0.10、必需query_earnings_revision、独立baseline_comparison.csv。首窗至2026-09-30正向覆盖仅1.58%，门禁fail closed。状态为覆盖受阻，后续窗口 **NOT RUN**；无完整overlay scorecard，不报告收益改善、不降低10%要求、不扩大逐股调用。本轮不再尝试Path5外部调用，因无新可证伪来源假设。

### 十六路径巡检与恢复命令

最近实跑日期为已读报告可确认的研究日期下界，不是最近估值/同步日期；覆盖完整不代表按日探索。11条路径超过7天，已明确未完成每日/轮换目标。下一轮在保留国产AI50%目标预算的同时，先按最久未跑安排Path7实现验收与HK1/3/4/5/6/7诊断；不以全量回测补研究配额。

|路径|本轮|上次确认研究日|冻结诊断候选ID|
|---|---|---|---|
|ashare_path1|RUN|2026-12-29|`core_explore_80_20_total_mv_winner_core__aggr_05_95_prom8_core_multifactor_shape_control_20261008_manual`<br>`core_explore_80_20_total_mv_winner_core__aggr_05_95_prom8_sat_three_stage_buffered_cost_guard_risk20_breadth_v20260907`|
|ashare_path2|NOT RUN|2026-10-10|`core_explore_70_30_equal_weight_winner_core`<br>`core_explore_80_20_equal_weight_winner_core__aggr_02_98_prom2_core_3_1_cash_off_and_cap90`|
|ashare_path3|NOT RUN|2026-10-13|`core_explore_80_20_equal_weight_winner_core__aggr_08_92_prom6_cost_guard_cap52_hold6_turn04_exit98_risk16_weekly`<br>`core_explore_80_20_equal_weight_winner_core__aggr_01_99_prom1_core_6_1_cash_off_and_cap100_weekly`|
|ashare_path4|NOT RUN|2026-10-08|`core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`<br>`core_explore_90_10_total_mv_winner_core__aggr_02_98_prom2_emergent_theme_risk40_cap90`|
|ashare_path5|NOT RUN|2026-10-13|`ai_datacenter_power_grid_202607_v0`<br>`ai_power_liquid_cooling_20260528_v0`|
|ashare_path6|NOT RUN|2026-12-28|`core_explore_80_20_equal_weight_winner_core__path6_short_window_weekly_pullback_top3_cashoff_v4_weekly`<br>`core_explore_80_20_total_mv_winner_core__path6_short_window_monthly_3_1_top2_risk15_v5`|
|ashare_path7|NOT RUN|2026-08-12|`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar`<br>`core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar`|
|domestic_ai_focus|RUN|2026-12-29|`ref_raw_25`<br>`wide_corr_25`|
|hkconnect_path1|NOT RUN|2026-10-08|`hkconnect_path1_biweekly_lowvol`<br>`hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_exit34`|
|hkconnect_path2|RUN|2026-12-29|`hkconnect_path2_theme_entry11_20261007`<br>`hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard`|
|hkconnect_path3|NOT RUN|2026-10-08|`hkconnect_path3_stable_weekly_lowvol`<br>`hkconnect_path3_theme_fast_weekly_buffered`|
|hkconnect_path4|NOT RUN|2026-10-08|`hkconnect_path4_liquidity_momentum_biweekly_smoke`<br>`hkconnect_path4_quality_momentum_monthly_smoke`|
|hkconnect_path5|NOT RUN|2026-10-08|`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`<br>`hkconnect_path5_pullback_continuation_monthly_smoke`|
|hkconnect_path6|NOT RUN|2026-10-08|`hkconnect_path6_lowvol_hold18_20261008`<br>`hkconnect_path6_large_liquid_core_monthly_smoke`|
|hkconnect_path7|NOT RUN|2026-10-08|`hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7`<br>`hkconnect_path7_barbell_quality_growth_monthly_smoke`|
|hkconnect_path8|NOT RUN|2026-12-28|`hkconnect_path8_short_window_momentum_weekly_top5_cashoff_v2`<br>`hkconnect_path8_short_window_momentum_weekly_top8_risk20_v1`|

逐条完整恢复命令在 [path_inventory.json](../results/research/iteration_20261229_01/path_inventory.json)。十二份plan均追加四段与各focus至少两个具体诊断候选，保留宪法和原文；未实现结构明确先实现验收，回放命令不计探索。

## 反思与下一轮决策

1. **上轮决策落实**：Path8复权/公司剔除/风险预算已于12/28执行，本轮先核验强参照，再新增一次协方差估计稳健性试验；冻结结果对照不计新探索。A3实际退出/保护事件联接未做，原因是本轮最久未验证的A1多因子确认和审计失败占用预算，继续保留一次实现任务，不恢复已归档候选自动刷新。HK实际股票/费用重构和逐年贡献已做；入口事件/信号分位联接未做，下一轮先实现。暂停A3 hold与HK entry/base/hybrid相邻扩参的承诺已落实。
2. **认知变化**：国产AI的波动预算收益改善不意味着协方差估计更保守就有更好风险收益：单次25%收缩四窗无DD改善，反而降低中窗Sharpe；支持停止参数扫面，尚不能否定所有风险模型。A股多因子固定形态更低DD的结论得到支持，但2020收益代价−12pp，否定“风险改善且长期收益可维持”的联合假设；相邻护栏4/4通过仍不足。HK入口扩大新端点五窗落后，旧近窗两股解释不再适用；当前主要是参照持有02899的阶段性收益而非费用。所有判断均以scorecard/逐窗指标/净NAV记录可追溯。
3. **失败与自我检查**：Path2是覆盖与PIT信号密度失败，不是已经证明盈利修订因子无效。A1实际贡献审计最大误差0.8997，归因证据无效；已发现并单测修复gross影子成交混入，但真实overlay仍同误差，不能把这一修正称为完整修复。备选解释为overlay估值检查点/账户链路与runner假设不一致；最小验证是保存按账户分离的真实成交、逐检查点联接，再用合成overlay和真实单窗验证≤1e-6。Path8备选解释是收缩降低估计相关性后提高敞口，或成分差异/协方差缺项回退；最小验证为相同信号的预算前后权重、配对样本、PSD、风险估计日志，暂未实现，明确为假设。HK备选解释为修复后的市场风险档位/新端点收益而不是入口因果；最小验证固定两套配置逐年信号/入口联接。无弱参照制造改善，无单短窗晋级，费用双倍与个股排除只在Path8完整实跑；A/H未做全成本压力与最大贡献股票重选，故无晋级。
4. **停止与改变**：reject协方差收缩候选，不扫描邻比例；reject A1 shape_control，不扫因子权重；archive HK entry10，不继续阈值/配权。没有新active候选，无需挤占候选池；HK active归档1条，历史不删除。实际新增1结构稳健性候选+A/H各1确认，远低于常规数量目标，原因是遵守三轮停止规则、审计及覆盖失败，不为数量凑变体。三线实跑已达，16路径每日目标未达。
5. **下一轮决策**：国产AI最高优先先实现 `ref_raw_25`/`wide_corr_25` 的协方差/实际风险日志（不创建虚构可执行ID），核验预算缩放可复算，新增月份再前向观察；若风险改善仍仅靠单票或估计缺项，停止泛化风险预算优势。A股最高优先修复已失败的A1账户审计，冻结shape_control/当前robust，先单窗与合成overlay验收再五窗；收益稳定性否定保持，不复活扩参。HK最高优先已归档entry10的诊断收尾，转当前entry11与五窗强参照做信号/入口/年度联接；无新结构证据不注册候选。三线完整对照ID、最小改动、可复现命令、预期、证伪和停止规则已落到对应plan与scorecard.next_priority；未实现任务的回放命令仅复现，不冒充下一轮新实验。

## 预算、同步和验收

初始guard补缺仅1个ID×4窗，日志跨度48.3秒；另2026单窗25.3秒为公开依赖修复，均不计新增。国产AI四周优先周期本轮启动，2027-01-26复评。按日志首次创建至最后写入粗估，Path8约23.5秒、A股研究/两次失败审计约109.8秒、HK约56.8秒，约12%/58%/30%，明显未达50%/25%/25%；并发和日志缓冲使其不是精确CPU/人工计量。40%新机制/40%优化/20%稳健性目标也未达，本轮以确认与诊断为主，不把基线/导出时间充作新机制预算。首轮周累计单独记录，不伪造过往四周配额。

42项unittest通过，含新gross影子账户回归；pytest未安装，改用项目现有unittest，未安装依赖。HK五窗实际NAV验收通过；A股原引擎十组五窗完成，实际贡献审计仍blocked。五窗A1/HK与四窗Path8 scorecard、差值、费用/换手及真实相邻验证已保存。研究晋级数0，正式window winner/robust身份未变；HK tracked候选明细移除entry10，账户/交易信号未修改。

weighted updater在隔离目标重建，其JSON与正式文件逐字段相同，无需覆盖。HK artifacts已运行，tracks与开局完全相同，恢复用户原三张dirty图表。live/public导出及最后guard状态将在收尾追加；独立实验从未进入正式comparison、monitor、看板或账户。Path2正常补缺和依赖单窗为正式常规增量，按白名单落盘。

[完整评分卡](../results/research/iteration_20261229_01/scorecard.json) · [真实相邻验证](../results/research/iteration_20261229_01/adjacent_validation.json) · [输入与产物哈希](../results/research/iteration_20261229_01/evidence_manifest.json) · [HK实际贡献](../results/research/iteration_20261229_01/hk_attribution.json) · [十二计划/十六路径](../results/research/iteration_20261229_01/path_inventory.json)

### 收尾状态

live已成功导出40策略。public先因60/40原base的2026估值过期中断，精确单窗补至12/28后重试，又被同底座v63的2020窗12/17估值阻断。按“估值过期保留原件”要求，已恢复开局public_snapshot及所有原详情，仅清理本轮额外生成的文件；不以覆盖预算外的全量刷新绕过门禁。当前public未发布本轮结果。后续恢复：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --end-date 2026-12-28 --sample-tags since_2020_01 --only-base-ids core_explore_60_40_equal_weight_winner_core__aggr_03_97_prom3_core_6_1_liqmom_elastic_biweekly_risk20_exit40_cap14_cost_guard_v63_underrepresented_lowturn
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/generate_public_snapshot.py
```

此为发布依赖修复，不计探索；若出现下一过期ID继续按报告精确scope增量，预算外不承诺当轮清零。最终guard仍block：Path2缺808/828，warning0；研究实验账本另追加3条真实预登记记录。正式角色不变，HK entry10从active范围归档，并从tracked payload的候选metadata移除；正式winner/robust身份不变，不物理删除历史。
