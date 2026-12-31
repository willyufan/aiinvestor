# 2027-01-01 三线研究 · 20270101_01

## 开轮反思与预登记

首次guard后逐项读取最近12/31、12/30、12/29反思、对应scorecard、research_experiments.jsonl与十二plan。共享行情写进程只读筛查为空；三线冻结截止 **2026-12-31**，回测均离线。工作区已有13,584项dirty/untracked的哈希保留，未reset/checkout/clean、未切worktree。

本轮问题/预先支持条件与相对上轮调整见[预登记](/Users/valselee/my-code/aiinvestor/results/research/iteration_20270101_01/preregistered.md)。国产AI从“执行点估计风险合规”转向“执行后风险能否预测”；A股从原事件日毛收益转为次日/同敞口/扣费；HK由跨频率/选股共同变化改为正式robust内部固定目标集合/敞口配权消融。三线各有真实新假设/新结构实跑：国产AI1确认、A5 1确认、HK4/6各1结构；HK5无实际权重干预，不能计新实验。共5张卡，0 promote，正式active/evict/archive均0，研究noop归档1。

## 国产 AI Path8（优先线）

冻结 `wide_corr_25_frozenexec25` 与25%预算/26%执行容差，参照 `wide_corr_25_totalcny25`、`wide_corr_25`、`ref_raw_25`。四窗2020/2023/2025/2026、原/双费用/剔除300502完整重选成交；标准动态/静态/等权基线仅核对，不充探索。2017因路径2020起点不适用。所有实际执行点估计CNY风险≤25%、协方差无缺项、预测误差≤1e-10。新增实际权重日志前后4条控制NAV哈希逐字节相同。

|窗口|CAGR|MaxDD|Sharpe|年单边换手|
|---|---:|---:|---:|---:|
|since_2020_01|31.03%|-31.11%|1.222|187.05%|
|since_2023_01|47.20%|-27.79%|1.714|180.24%|
|since_2025_01|52.90%|-27.79%|1.866|189.83%|
|since_2026_01|16.50%|-27.79%|0.714|176.90%|

相对totalcny25中窗CAGR +0.167/+0.278pp，DD改善0.127/0.545pp；相对wide父版与强参照的完整四窗/双费用/公司排除指标在scorecard。判定 **keep_watch**，不因新截止日微小变化晋级。

**本轮新认识**：83个完整执行后20日窗口中，实际年化波动>26%的有20个（24.10%）；非重叠52段中14个（26.92%）。实际波动中位22.11%、P90 34.24%、最大67.50%。相对totalcny25的中位/P90几乎相同，未支持投影改善未来风险预测；相对wide父版中位23.25%、P90 35.76%略好。不能把重叠窗口计为独立样本。

最坏执行点为2024-09-02：事前估计24.907%，随后20日实际67.500%；冻结当时成交权重、仅使用随后协方差，仍有64.451%波动，故不只是后续再平衡/漂移。方差分解按固定“先波动、后相关”顺序：事前0.06204，个股波动变化+0.15944、相关性变化+0.19392、真实路径/漂移/费用残差+0.04024，合计实际0.45563；317组重构误差≤1.11e-16。这是顺序敏感的描述分解，不是独立因果识别。

因此**否定“25%估计预算保证未来26%硬上限”**，保留执行实现有效的认识，两者分开。12/31新月末信号的次日执行尚未发生，前向 **NOT RUN**；历史时间顺序校准不是独立OOS，缺容量/PIT独立核查，不晋级、不改实盘。

## A股 Path1–7

|路径|本轮状态与证据|决策|
|---|---|---|
|Path1|cohort下一2个明确ID及2个合法父各五窗，20组净NAV最大误差2.81e-15；累计明确请求4条，剩17条|仅评价审计，不计探索，精确batch3继续|
|Path1 / core_multifactor|读取代码实际方向集合；64个既有候选窗口存在，本轮无新增多因子或overlay实跑|shape扩参仍停止，不能把cohort当多因子进步|
|Path2|仅guard首`core_explore_60_40_equal_weight_winner_core`四窗补缺，810→809/828；candidate-pass仅诊断|新增机制NOT RUN，因blocking缺口延后晋级；独立growth_elastic不与Path4混池|
|Path3|退出/保护联接未实现，hold0维持archive|NOT RUN，逾期，下一优先实现，不恢复hold扩参|
|Path4|沿用上轮risk40 reject，本轮无新机制|NOT RUN，不把A5参照快照当Path4实验|
|Path5|冻结电网事件次日、同敞口、原/双费用实际买卖|持续性假设reject；参照涨停比较block，不声称相对胜出|
|Path6|未做新弱市机制，仅要求2025/2026|NOT RUN，早窗不算缺口，不进跨窗winner|
|Path7|质量低波防守腿尚未实现|NOT RUN，现金/脉冲邻值保持停止|

Path5候选 `ai_datacenter_power_grid_202607_v0__nextclose_cost_20270101`，basket=`ai_datacenter_power_grid_202607_v0`，source_audited六成员。信号7/20，7/21收盘成交；原日期毛收益probe另跑核对。主比较将事件仓与Path4事件前6/30快照均设43.866%股票敞口、相同入场/退出费率和日期，避免满仓对低敞口制造改善。

|期限|原费用同敞口净收益|双费用同敞口净收益|原费用满仓敏感性|
|---|---:|---:|---:|
|20日（8/18）|+1.926%|+1.876%|+4.389%|
|40日（9/15）|-2.592%|-2.637%|-5.907%|
|60日（10/21）|-7.960%|-8.001%|-18.144%|

40/60日为负，否定收益持续性联合假设，不笼统说“事件机制全无效”。Path4强参照包含600183.SH，7/21涨停（+9.9968%），按预登记无法买入，所有参照场景 **blocked_execution**，差值为null，不顺延/不剔除该股。原脚本首次全场景assert中止后，改为逐场景fail closed，保留参照block而继续可成交的事件场景；没有重建一个乐观参照。冻结六成员存在既有覆盖选择，四个未覆盖成员不事后补池；公告时间沿用旧审计未逐份刷新。单事件重叠20/40/60期限不是五窗策略验证，最多观察，本次持续性reject。

## HK Path1–8

新增研究ID仅在隔离runner内存注册，正式HK variant列表/比较表完全未写入。Path4/5/6参照为开局正式robust，分别 `hkconnect_path4_liquidity_momentum_biweekly_smoke`、`hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair`、`hkconnect_path6_lowvol_hold18_20261008`。每窗先跑参照，候选复用其每个信号日最终目标集合/总敞口，仅集合内等权；固定的是**目标**，实际冻结持仓/费用后权重可不同。

五窗2017/2020/2023/2025/2026 × 原/双费用，合计60组实际账户；每种费用1540次集合/敞口验收完全相同，最大净NAV误差1.69e-15，signal<execute。成本模型仅佣金，未含HK印花税/冲击；当前用最新可得港股通名单作为静态池，存在历史成员/幸存者偏差，不能宣称历史通道PIT验收通过。容量/最大贡献公司排除/独立OOS未全，0晋级。

|路径|本轮状态/候选|关键结果与判定|
|---|---|---|
|Path1|NOT RUN|上轮overlay reject保持，停止exit邻值|
|Path2|NOT RUN|entry10继续archive，entry11/v27同集合任务仍未实现|
|Path3|NOT RUN|上轮快主题reject保持，不扫频率/缓冲|
|Path4|`hkconnect_path4_fixedset_equal_20270101`|2020/2023 CAGR +0.131/+0.110pp，DD改善0.510pp/恶化1.032pp；2026 CAGR +4.379pp。未满足中窗2pp防守条件，**keep_watch**，不因近窗晋级|
|Path5|`hkconnect_path5_fixedset_equal_20270101`|最大权重改变1.73e-18，指标和NAV只浮点差，原目标本来已等权。**archive**本轮无效干预，不计新增有效实验；正式v35近窗负收益，**进入观察位，不是强稳定winner**|
|Path6|`hkconnect_path6_fixedset_equal_20270101`|2020 DD改善1.715pp，2023恶化0.649pp，2023/2026 CAGR -0.445/-1.158pp，换手增加，**reject**等权防守联合假设|
|Path7|NOT RUN|v7/v2旧keep_watch保持，未重复旧确认|
|Path8|NOT RUN|只竞争2025/2026，本轮无新机制，未经长窗不入跨窗winner|

双费用中各自候选/参照同口径完整指标见scorecard；HK4近窗改善不能泛化为信号配权无效，HK6也不能由两个风险差值推断全部低波机制失效。HK5零干预是本轮设计自检缺陷，及时停止同形等权搜索，下一轮必须换成真实失败突破入口/退出联接。

## 反思与下一轮决策

1. **上轮决策落实**：国产AI冻结实施且完成新的风险校准/方差分解，真实新月份前向仍NOT RUN；A1下一2条cohort与A5冻结事件已做，A3联接/Path7防守腿未做；HK4/5/6固定集合实现已做，HK5无干预不算完成新机制，HK2同集合仍未做。每项候选/卡/命令均落在scorecard.opening_commitment_review、next_priority及对应plan；未做原因是本轮研究与验证预算，不自动取消承诺。
2. **三线认知变化**：国产AI执行估计约束可靠不等于预测风险可靠，最坏风险跳升在固定权重下已存在，须先审计模型对共同冲击的可见诊断。A股电网事件20日正收益不能外推到60日，下一交易日/成本评价比原事件日毛收益更接近可执行口径；涨停参照比较未知，不制造相对胜出。HK等权的跨窗防守优势不足：Path4只有近窗希望，Path6高换手抵消微小防守变化，Path5根本无实际干预，不能拿候选数量当研究进步。
3. **失败分类与备选解释**：Path2是coverage/截止缺口；A1是评价引擎版本审计；Path5属于事件持续性与市场阶段、覆盖选择/成交可执行性共同限制，尚不能归因于新闻因子；HK4/6属配权机制与成本/阶段，固定目标已控制选择混杂但实际交易路径仍可能不同；Path8属未来波动/相关性估计误差及路径漂移。最小区分验证分别为：Path8信号前可见历史压力协方差诊断；A3实际退出/保护联接；HK5失败突破入口/退出与收益联接。未实现的结论保持假设，不声称因果。
4. **停止与改变**：不扫风险预算、协方差收缩、shape、hold、entry/exit邻值；停止电网事件权重/持有期凑变体、HK4/6等权混合比例，归档HK5 noop研究定义而不修改正式观察位。没有弱参照制造改善、没有单短窗晋级、没有忽略费用限制；研究数量低于全部路径配额明确披露，不能把同步/审计充作探索。
5. **下一轮最高优先**：国产AI先实现历史压力期可见风险估计诊断，candidate_id=null、尚无新候选命令；保持当前机制/参数与已知强参照，用当前四窗同端点复算后再评，不追刚观察的2024危机选参数。A股优先逾期Path3退出/保护事件联接，固定归档候选与当前robust，仅诊断不复活active；PIT与NAV≤1e-6通过后五窗一次确认，Path2独立中周期设计不能再无限等全池清零。HK优先逾期Path5 v35/smoke真实入口/退出联接，先实现再五窗同成本确认，停止等权noop；HK2待办继续。具体实现、候选/参照、既有输入命令、支持/否定、停止规则均在next_priority及十二plan，未实现ID不写成可执行命令。

## 覆盖、预算、同步与收尾

16路径巡检、12计划四段与guard各focus双候选池完成；逾7天剩 **A股Path2、Path3、HK Path5**（HK5 noop未重置有效研究日期），较上轮6条减少3条。没有达到16路径每天实跑，也不能声称周轮换缺口清零。

初guard Path2缺810/828，首ID四窗增量后末guard809/828，warning0，其它scope通过。coverage+两基础策略2017窗公开依赖精确补跑共约99.0秒，约当前轮次墙钟13.3%，低于20%；没有使用research_active/all全量补缺。A1 cohort有20组账户但只2个明确请求，不膨胀成新策略数。

执行日志跨度比例国产AI/A股/HK为 **4.73/39.64/55.63%**，明显未达50/25/25；实现/阅读/反思的人工作业未分线计时，不能据此宣称真实人工预算达标。40/40/20也未证实达标，候选数量不等于实验时间。已知周记录合计在scorecard，缺失天单列，不补零伪造完整周统计；国产AI四周复评仍为2027-01-26，下一轮应先限制A/H缓存准备与额外审计规模。

weighted在隔离副本重建，只有两基础策略2017窗10项截止指标必要更新，已同步正式weighted payload，window winner/robust身份无变化；registry和HK artifact与开局完全一致。保留用户README/HISTORY/三张HK图。live/public均在隔离目录实际导出；补完两基础策略2017窗后，仍被相同两ID **since_2020_01估值12/28 < raw12/31**阻断，正式发布原件保持，未发布部分结果。下一精确恢复只补这两ID的2020窗后重验，不能用工具建议的全量live_active越过预算。

kb-web已读集成说明、搜索快照；无新可证伪字段假设，0新MCP/credits，不重复1.58%失败pilot。32项既有定向unittest、HK固定集合/空仓/零权重三例、Path8风险估计/方差可加总/4NAV哈希相同、HK60窗+A1 20窗净值验收通过。首次隔离weighted缺既有fallback快照而拒绝，复制开局正式payload到隔离目标后重建完成，原件未被失败尝试覆盖。

[完整评分卡](/Users/valselee/my-code/aiinvestor/results/research/iteration_20270101_01/scorecard.json) · [十六路径/命令](/Users/valselee/my-code/aiinvestor/results/research/iteration_20270101_01/path_inventory.json) · [逐执行未来20日](/Users/valselee/my-code/aiinvestor/results/research/iteration_20270101_01/path8_forward20.csv) · [风险分解](/Users/valselee/my-code/aiinvestor/results/research/iteration_20270101_01/path8_risk_decomposition.json) · [事件实际买卖/费用](/Users/valselee/my-code/aiinvestor/results/research/iteration_20270101_01/event_nextclose.json) · [导出门禁](/Users/valselee/my-code/aiinvestor/results/research/iteration_20270101_01/export_validation.json)。大型inputs.pkl/逐股成交/贡献留本机，净值/摘要/配置/输入哈希进入提交。提交、保护性校验和最终guard在收尾追加。

### 提交前保护性验收

十二计划仅追加，保留原宪法与前轮内容；16路径、5卡、22条逐窗隔离研究账本、32测试和80组净值重构验收通过。开局13,584个已有dirty/untracked中13,580个逐字节不变，许可变化仅candidate-pass、guard report/state与研究账本4项；普通同步新增只含两基础策略2017窗指标与对应comparison。用户源码、README/HISTORY、HK图表与发布产物均保持；正式角色/账户/交易信号无变化。精确暂存清单在本机`results/research/iteration_20270101_01/commit_files.json`，最终提交/push读回结果见本轮自动化记忆与线程反馈。未完成项与恢复命令保留，不因提交称全部研究已完成。
