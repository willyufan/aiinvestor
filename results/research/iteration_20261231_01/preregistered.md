# 开轮反思与预登记

读取12/30、12/29、12/28反思、评分卡、实验账本及十二plan。上轮Path8矩阵/范围诊断、A1估值修复、HK2入口联接已兑现；本轮兑现冻结持仓可行域、正式cohort静态识别；HK同集合消融暂缓，优先最久未跑HK1/3机制确认。停止协方差收缩/shape权重/现金脉冲/entry/base/hybrid邻值搜索。

国产AI：实现wide_corr_25_frozenexec25，仅用信号日协方差，在真实执行时对可交易目标做确定性标量投影，真实费用和冻结持仓纳入预测。先测冻结、费用、不可行样例；冻结腿不能卖出，无可行解如实标记。支持：四窗原/双费用/剔除300502全部实际风险≤26%，中窗CAGR代价≤3pp且DD改善≥2pp。若失败reject；仅可行域诊断也不得晋级。相同数据参照wide_corr_25_totalcny25、wide_corr_25和ref_raw_25。数值投影不是预算扩参。

A股：先识别正式活跃周频satellite overlay cohort并冻结旧指标。本轮按最久未跑Path4冻结signal30低换手对risk40强收益参照，五窗真实订单+NAV审计与最大贡献集中度；假设质量闸门能在2020/2023降低DD且不触3pp/5pp/0.3阈值，若单票解释优势不晋级。不因已有覆盖算探索。

HK：最久未跑Path1 overlay对双周lowvol、Path3 stable_weekly_lowvol对theme_fast_weekly_buffered，五窗capture-selection真实订单与NAV。假设低波机制改善中窗DD且不触收益稳定性阈值，入口/退出与费用贡献只作描述不作因果。失败停止频率/退出阈值邻值搜索。HK2同集合消融继续实现任务，不凭本轮其它path代替。

预算预留三线50/25/25，coverage≤20%，只补guard首1个ID四窗，固定12/30；全部独立输出。kb-web无新字段假设，不重复1.58%失败pilot，0新调用。

当前基线补充：开局正式A股Path4 robust实际为`core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`；先前两ID仅机制对照，追加该ID五窗真实审计，防止沿用旧robust。正式A1 robust现已不同于12/30记录，角色读取以本轮opening payload为准，不能照抄。

基线核对纠正：当前Path4 robust正是已实跑signal30候选，重复追加进程已识别并停止，不重复计数；risk40为另一个强收益机制对照。scorecard将current_winner_or_robust_id如实写signal30，并另列risk40差值；自我对照不构成策略改善证据。正式A1 cohort角色不同于旧报告，不照抄。

收轮前补充敏感性预登记：投影执行约束通过后，按已冻结股票全集逐公司剔除（A/H同公司同时剔除），保留25/26预算不变，对新candidate和wide_corr_25父版各四窗完整重选。此为同一候选稳健性确认，不计新增ID；任一公司剔除使中窗相对父版CAGR损失>3pp/Sharpe损失>0.3或DD恶化>5pp，保留keep_watch或reject，绝不据个股挑选结果改池。不是独立OOS。
