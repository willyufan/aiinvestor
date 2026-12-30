# 2026-12-31 研究轮次 · 20261231_01

## 开轮反思、假设和预算

首次guard后读取最近三轮12/30、12/29、12/28报告、对应scorecard/实验账本与十二plan。开轮问题、预先支持/否定条件及中途新增敏感性假设见 [预登记](/Users/valselee/my-code/aiinvestor/results/research/iteration_20261231_01/preregistered.md)。共享行情写进程经只读筛查为空；全部离线，本轮三线冻结同截止2026-12-30。各自窗口内使用相同数据、费用与可见性，不跨市场排名。

上一轮已兑现：Path8矩阵/范围诊断、A1漏期末估值修复、HK2信号/入口联接；本轮兑现冻结持仓执行约束、A股正式cohort圈定及首批审计。HK2同集合消融暂缓，原因是先补最久未研究的HK1/3；未取消，保持实现任务。停止协方差收缩、shape权重、现金脉冲、entry/base/hybrid邻值搜索。A3退出保护联接仍未实现，不能拿别线代替。

本轮1个新结构、3个新假设确认，共4张scorecard；参照、逐公司敏感性、估值审计、补coverage、candidate-pass、导出均不另外计新增实验。无promote、正式角色/交易配置不变、active新增/evict/新archive均为0。研究reject只停止机制同形扩参，保留历史定义。未完成全部16路径每日实跑，6条超过7天。

## 国产 AI Path8

新增 `wide_corr_25_frozenexec25`：在已否定的 `wide_corr_25_totalcny25` 基础上，只在订单执行前使用信号日可见120日CNY协方差，纳入真实冻结腿、可买性、费用和现金自融资，对可交易目标沿原射线作确定性数值投影至25%。选择、A/B相对配权、预算25%/容差26%与交易规则不改；不会假装停牌可卖。固定65点网格加40次二分仅是数值求解，不是策略参数搜索；无网格可行点只报告“该射线网格未找到”，不声称全局不可行。

冻结/费用自融资/不可行三组合成验收通过；试算复制outstanding，未污染真实待成交状态。四窗×原费用、双费用、剔除300502均完整重选/订单实跑。实际成交后估计风险最高25%，预测误差≤5.56e-17，矩阵缺项0；原父版最高26.19%、剔除新易盛26.57%。这只约束执行点的历史估计风险，不保证未来波动或每日持仓漂移。

|原费用四窗|CAGR|MaxDD|Sharpe|年单边换手|
|---|---:|---:|---:|---:|
|2020起|31.09%|-31.11%|1.223|187.12%|
|2023起|47.31%|-27.79%|1.717|180.36%|
|2025起|53.15%|-27.79%|1.873|190.09%|
|2026起|16.80%|-27.79%|0.723|177.38%|

相对totalcny25，2020/2023 CAGR +0.167/+0.279pp，DD改善0.127/0.545pp。相对未做全组合约束的wide_corr_25，CAGR +0.397/+0.492pp，DD改善2.777/3.645pp；强参照ref_raw_25、全部差值及费用在scorecard。并不将微小收益增量包装为强泛化优势。

追加冻结股票全集逐公司排除（A/H同公司一并排除），38组公司、152对窗口完整重选；相对wide_corr_25中窗最差CAGR差-0.295pp、最小DD改善1.522pp、最小Sharpe差+0.037，未触3pp/5pp/0.3否决，所有执行点仍≤25%。剔除新易盛后的2020 CAGR27.52%，较未剔除31.09%下降3.57pp，依赖仍存在，只是没有破坏本机制相对父版的稳定性。未据剔除结果改池。

判定 **keep_watch**，人工研究观察，不写正式registry/monitor/榜单/账户。四窗均连续账户切片，历史事后池、公告PIT、历史通道成分、公司行动与容量未全面独立审计，未完成独立OOS；2017因路径2020起点不适用。原集中动态/静态、等权动态/静态离线基线保存在独立baseline目录，不能计新增探索。此次未再扫6/8/10/12席位或预算邻值。

复现前复制该研究目录至新唯一目录，先 `quality.py prep` 冻结输入，再运行 `risk_total.py wide_corr_25_frozenexec25 wide_corr_25_totalcny25`；逐公司用 `risk_total.py omit wide_corr_25_frozenexec25`，父版 `risk_diagnostic.py omit wide_corr_25`。全部命令要求 `PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python`，原输入和输出保留。

## A股 Path1–7

- **Path1：DIAGNOSTIC_ONLY**。60个refresh active中21条静态可达修复分支，17卫星、4组合；可达不等于实际历史有误。对当前正式robust `core_explore_80_20_total_mv_winner_core__aggr_08_92_prom6_cash_off__port_weekly_exposure` 与旧breadth参照 `core_explore_80_20_total_mv_winner_core__aggr_05_95_prom8_sat_three_stage_buffered_cost_guard_risk20_breadth_v20260907` 精确两ID×五窗审计。引擎另自动回放cash_off父策略五窗，合计15组净NAV最大误差4.22e-15，指标与当前正式同截止摘要15/15完全一致；不能把12/30报告的旧robust身份照抄为当前身份。剩19条继续分批验证，不宣称全部统一版本。
- **core_multifactor子段**：64/64是窗口存在；本轮无新增多因子/overlay实跑，不用cohort审计充数。shape权重继续停止。
- **Path2：NOT RUN新增实验**。只按guard首个缺口ID `core_explore_60_40_equal_weight_winner_core` 补2017/2020/2023/2025四窗，截止12/30，809→808/828，warning0，仍为唯一block。candidate-pass为诊断，不是回测，保持growth_elastic池口径；本路径最多keep_watch，因blocking缺口延后晋级。下一精确命令在最终guard/plan/scorecard，不跑全量。
- **Path3：NOT RUN**。hold0维持archive；退出/保护事件联接未实现，继续先实现验收，取消hold邻值。不能把Path1或其它纯周频参照当本路径新实验。
- **Path4：RUN，reject**。冻结 `core_explore_90_10_total_mv_winner_core__aggr_02_98_prom2_emergent_theme_risk40_cap90` 对当前robust `core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn`，两ID×五窗、真实成交/NAV审计。2020/2023 CAGR差-12.688/+19.706pp、DD恶化36.872/36.677pp；2023单窗高收益不能晋级。2023净对数优势0.70935，688691/688041两股合计0.71316，少票依赖明显；费用差仅-0.00624，不是主要解释。signal30本身2026 CAGR -6.72%，**进入观察位，不是强稳定winner**。没有手工主题追认、没有重写official winner。
- **Path5：NOT RUN**。读取registry/candidates，电网篮子source_audited、旧液冷篮子archived；未新增来源审计或事件篮子回测，保持冻结/pending边界，不把source_audited当实跑。
- **Path6：NOT RUN**。仅竞争2025/2026两窗，不算早期漏跑；新弱市敞口/费用机制未做，不进入跨窗winner。
- **Path7：NOT RUN**。承接上轮现金/脉冲reject，质量低波防守腿尚未实现，不编造候选或执行命令；停止现金比例扩参。

A股实验/审计均由 `scripts/audit_executed_contributions.py --market ashare --only-base-ids <明确IDs> --sample-tags <五窗> --end-date 2026-12-30 --output-dir <隔离目录>` 执行；补缺仅backtest_marketcap_etf精确scope。完整ID、命令、窗口与评分差值见scorecard和十六路径记录。

## HK Path1–8

- **Path1：RUN，reject**。`hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_exit34` 对当前robust `hkconnect_path1_biweekly_lowvol` 五窗确认。2020 CAGR+2.16pp、DD改善3.05pp，但2023 CAGR-3.16pp、DD恶化6.88pp；2026 CAGR -10.51%对+10.42%。2026净对数缺口-0.19608，费用仅-0.00053；仅“降频省费”不足解释失败。不能把全部结果归因于频率，股票选择/敞口同时不同。
- **Path2：NOT RUN**。entry11/v27同目标集合消融仍未实现；上轮DD否定保留，entry10仍archive，不恢复entry/base/hybrid扩参。
- **Path3：RUN，reject**。`hkconnect_path3_theme_fast_weekly_buffered` 对当前robust `hkconnect_path3_stable_weekly_lowvol` 五窗确认。2020 CAGR-3.03pp、DD恶化35.54pp、Sharpe-0.333；2023 CAGR+3.19pp但DD恶化6.43pp。中窗年换手多约2830/2731pp，成本显著。2020净对数缺口-0.18976，费用差-0.11866（约62.5%），还有股票/链接路径差；费用并非唯一原因。2026 CAGR高20.30pp不能补偿中窗风险。
- **Path4：NOT RUN**。下一最久未跑优先，先实现固定目标集合质量/流动性消融，旧smoke仅恢复输入。
- **Path5：NOT RUN**。回踩/失败突破真实退出联接未做，停止retest邻值。
- **Path6：NOT RUN**。大市值/低波贡献与容量未拆分，停止hold邻值。
- **Path7：NOT RUN**。上轮v7/v2 keep_watch不变，未新增年度/风险状态诊断，不把旧结果写成本轮发现。
- **Path8：NOT RUN**。只要求2025/2026，未做新机制，历史修复不充数，未经长窗不进入正式跨窗赢家。

HK4/5/6同样保留明确候选和完整恢复命令，当前独立window winner/robust按开局artifact逐路径保存于official_roles_initial.json，没有本轮身份替换；负minCAGR/近窗观察位不称强winner。HK1/3四ID×五窗20组净NAV最大误差2.53e-15，capture-selection信号严格早于成交日，入场/退出/保留留痕。命令入口 `scripts/audit_executed_contributions.py --market hkconnect --capture-selection --only-strategy-ids <四IDs> --sample-tags <五窗> --end-date 2026-12-30 --output-dir <隔离目录>`。描述性贡献不识别因果。

## 反思与下一轮决策

1. **上轮决策落实**：Path8冻结腿/真实费用投影已实现、合成与实际执行验收完成；A股cohort圈定并完成首2条，剩19；HK最久未跑1/3已确认，HK2固定集合消融、A3事件联接与Path7防守腿未做，继续实现任务。未执行的原因是本轮轮换与评价完整性优先，不把重播当新探索。
2. **认知变化**：Path8旧失败主要是执行约束与目标约束不同，不能因此否定风险预算机制；新增确定性投影可解决本次错位，但未来风险、容量和独立样本仍未知。A股risk40的中窗高收益有明显少票依赖且长期DD代价过大，signal30防守也不等于有可用绝对收益。HK1亏损主要并非费用，HK3费用解释长期缺口的大部分但不足解释全部风险，下一步应分离股票/敞口/费用，不能继续阈值微调。
3. **失败与自我检查**：coverage是数据/截止缺口，不能说Path2信号已被否定。两机制频率/选股同时变化，现有分解只是描述，备选解释是股票选择/阶段而非频率；最小验证为固定同目标集合与实际敞口的原/双成本完整订单。Path4两股贡献可能是趋势阶段红利而非普遍主题能力，最小验证为完整公司排除重选，当前因已触DD护栏无需继续该候选晋级。Path8射线网格不能证明全局可行性；未验证的全空间结论保持未知。
4. **执行缺陷与纠正**：起初追加核对Path4 robust时发现它就是已跑signal30，已停止本轮重复进程，不计实验。实际贡献辅助比较因不同首次入场日期拒绝对齐；只补首次成交前现金NAV=1/费用0的日期，不填内部或末尾缺口，再验股票+费用可加总。cohort主进程15/10报错是审计器误把合法父策略视为超额窗口；已改为显式候选全覆盖、仅允许其合法父策略，缺候选/无关ID仍拒绝。3条新范围回归连同既有26项通过；已有15窗用修复校验重验，不额外重跑充数。
5. **停止与改变**：reject risk40、HK1 overlay和HK3快主题的跨窗稳健假设，停止相邻risk/cap/leader/exit/缓冲扩参；保留历史、无新active/evict/archive。Path8 keep_watch而非promote；旧失败totalcny25不因新机制通过而改判。数量低于常规目标的原因是机制诊断/评价审计优先，不凑无信息量变体，但16路径每日探索仍未达，不能用这个理由隐藏缺口。
6. **下一轮具体选择**：国产AI冻结新机制与25/26阈值，以12/31以后真实新月份作前向观察；没有新月份不重复刷新凑实验，独立OOS不足不晋级，执行风险>26%或预测误差>1e-10即停止。A股先精确cohort下一2条，独立研究优先A3退出保护联接/Path5冻结事件确认，先实现PIT与≤1e-6 NAV；不复活hold0。HK优先最久未跑4/5/6，以HK4固定集合质量/流动性消融为最高实现任务；验收固定集合/总敞口、signal<execute、NAV≤1e-6后才注册结构ID并做五窗成本/个股压力。不把尚未实现候选写成可执行命令。具体candidate/reference、任务、命令、支持/证伪与停止规则见scorecard.next_priority及对应plan。

## 预算、同步与验收

日志跨度工作量近似占比国产AI12.89%、A股51.44%、HK35.67%，未达到50/25/25；含并发/缓冲，不是人工或CPU精确计时。周累计与本轮coverage秒数已在scorecard，覆盖仅首1ID×4窗，低于总研究预算20%；baseline/export不算探索。40/40/20新机制/优化/稳健性目标未达，人工分类未精确计时，不伪造实际占比。四周复评仍为2027-01-26。下一轮必须先保留国产AI预算，减少A股额外评价链路占用，同时三线实跑。

kb-web已读集成说明并查本地快照，只有既有盈利修订快照；无新可证伪字段假设，0新MCP/credits，不重复1.58%失败pilot，不倒填历史。此次没有外部网络采集，也没有将自然语言输出变成交易因子。

weighted和HK artifact隔离重建，JSON均与正式原件完全一致，不需要覆盖。live/public隔离导出实际执行但被80/20与70/30等权base的2017窗12/28估值<12/30行情阻断；原发布产物完整保留，未发布部分产物。精确恢复应只补这两ID对应窗口后重新检查，不照工具建议运行全量。最终guard Path2 808/828、warning0，其它scope通过。29项unittest、3组合成投影、四张卡、45组实际账户窗口验收、十二plan四段与所有focus双候选、十六路径巡检均留痕。cohort审计不计新增策略实验。

[完整评分卡](/Users/valselee/my-code/aiinvestor/results/research/iteration_20261231_01/scorecard.json) · [十六路径与恢复命令](/Users/valselee/my-code/aiinvestor/results/research/iteration_20261231_01/path_inventory.json) · [执行贡献](/Users/valselee/my-code/aiinvestor/results/research/iteration_20261231_01/attribution.json) · [公司剔除敏感性](/Users/valselee/my-code/aiinvestor/results/research/iteration_20261231_01/path8_company_sensitivity.csv) · [估值cohort](/Users/valselee/my-code/aiinvestor/results/research/iteration_20261231_01/engine_cohort.json)。大型inputs.pkl/逐单/股票贡献与原始日志留本机，净值/摘要/哈希随提交。提交和保护性校验结果在收尾追加。

### 提交与保护性校验

主提交 `6689cbe7ce9444d13ced8c9a1ea315a10e249b90` 已推送main，回读HEAD与origin/main为0/0、暂存区为空。只暂存本轮453个目标文件；开局12,875个已有dirty/untracked文件中，仅允许更新的guard report/state和实验账本3项变化，其余12,872项逐字节保持。未执行reset/checkout/clean，未创建或切换worktree。用户原README/HISTORY、源码改动、HK图表、正式研究角色与发布原件均保留。

live/public下一条精确恢复命令（发布依赖修复，不算新增实验；完成后重新检查下一过期scope）：

```sh
AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --end-date 2026-12-30 --sample-tags since_2017_01 --only-base-ids core_explore_80_20_equal_weight_winner_core,core_explore_70_30_equal_weight_winner_core
```

不得据此自动发布独立实验或将研究候选写入交易配置。
