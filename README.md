# aiinvestor

## 2026-09-25 策略研究进展

- 以 `2026-09-24` 为统一交易端点完成 A股 4 个、沪港通 9 个同窗口策略候选确认，另复核 1 个已审计 Path5 事件篮子；五窗口 scorecard 见 `results/research/a_share/research_iteration_scorecard_20260925.json`。Path2 精确补缺 20 个 base ID 后仍缺 `777/832`，正式 winner/robust 冻结。
- Path1 fast-pass 的 `core_explore_seed` 池归属已修正；同池重跑后周度仓位 buffered 与多因子 risk16 均因中窗收益退化而 `reject`。A股 Path3 周频候选 `reject`，独立 Path4 风险变体 `keep_watch`，Path5 冻结篮子 60D 尚未成熟。
- 沪港通 Path1/5/6/7 候选 `reject`，Path2/3/4 候选保留 `keep_watch`；Path3 额外确认 buffered 为 `reject`、defensive 为 `keep_watch`。`tracked_active` 同端点刷新后的 HK Path3/4/5 robust 仅为 `robust_observation`：**进入观察位，不是强稳定 winner**；部分窗口 winner 换位来自同步，不归因于本轮被拒候选。

## 2026-09-24 策略研究进展

- 统一到 `2026-09-23` 端点；Path2 精确补缺 20 个 base IDs，完整候选 `34→54/832`，剩余 `778` 个 blocking 缺口，正式 Path2 身份继续冻结。
- A股独立 Path4 `signal30/risk08/exit66` 对原 robust 的 2020/2023 CAGR 差为 `+0.28/-1.27pp`，2026 CAGR `-6.85%`；内部 2017 窗口与 robust 观察位切换，判 `robust_observation`：**进入观察位，不是强稳定 winner**，不进入实盘分配。
- HK Path6 `breadth24` 对 `monthly_smoke` 的 2020/2023 CAGR 差为 `-2.77/-4.33pp`，判 `reject`；已确认的 `monthly_smoke` 回到 2025 窗口 winner。Path5 冻结电力篮子 60D 仍不足。逐项对照见 `results/research/a_share/research_iteration_scorecard_20260924.json`。

## 2026-09-17 手动追加迭代

- 同一数据端点继续补齐 Path2 coverage 20 条，缺口由 `783/832` 降至 `763/832`；仍为 blocker，partial-universe 正式身份保持冻结。
- 13 个新增/确认动作判定为 `promote 1 / keep_watch 5 / robust_observation 1 / reject 6`。HK Path3 `theme_fast_weekly` 接替 2020/2023 window winner；`defensive` 进入 robust 观察位，但因最差回撤约 `-51.3%`、年换手约 `31x`，不是强稳定 winner。
- A股 Path1/3/4 新确认均未晋级；Path5 事件篮子继续 `keep_watch`。复用同日 kb-web 快照的原生 Path2 pilot 覆盖为0，本手动轮未新增 MCP 调用、未消耗额度。详见 [手动 scorecard](results/research/a_share/research_iteration_scorecard_20260917_manual.json)。

## 2026-09-17 策略研究进展

- 统一端点 `2026-09-16` 完成 A股 3 条、HK Path1-7 各 1 条新增/确认回测，并复核 1 个 Path5 事件篮子；本轮 scorecard 判定 `promote 2 / keep_watch 5 / reject 5`。
- HK Path3 既有 `hkconnect_path3_theme_fast_weekly_buffered` 五窗收益均高于原 theme-fast，接替 2020/2023/2026 window winner 与 robust；仍需关注约 `31-37x` 年换手和长窗高回撤。HK Path6 `monthly_smoke` 接替 2025 window winner，robust 仍为 lowvol。
- A股 Path1 risk16、Path3 return-recovery-v7、Path4 cap06-lowturn 均触发中窗收益或回撤护栏，未改变正式 winner/robust。Path5 power-grid 篮子 20D 为正、40D 约 `-0.6%`，60D 仍未成熟。
- Path2 coverage 从缺 `803/832` 降至 `783/832`；partial-universe 排名仅保留在 scorecard 的 provisional 诊断，正式 weighted/history/core-active 未被改写。完整卡片见 [本轮 scorecard](results/research/a_share/research_iteration_scorecard_20260917.json)。

## 2026-09-07 策略研究进展

- Path1 新候选 `core_explore_80_20_total_mv_winner_core__aggr_05_95_prom8_sat_three_stage_buffered_cost_guard_risk20_breadth_v20260907` 通过晋级流程，替换 2017 window winner 与 robust candidate。相对原 risk20，2020/2023 CAGR 提高 3.28/3.44 个百分点；2020 MaxDD 恶化 1.56 个百分点，2023 改善 2.19 个百分点，五窗保持正收益。
- 本轮实跑14个新证券参数（A股7/HK7）与1个成熟事件篮子，判定 promote 3 / keep_watch 4 / reject 7 / archive 1；HK Path6/7取得资格但正式winner/robust不变。
- Path2 coverage 718降至698，正式winner/robust与历史保持原发布版本，补缺后的新排名仅进入 provisional_tracks。A股Path4与HK Path5既有弱观察位仍不是强稳定winner。
- 13个旧证券候选及AI眼镜成熟事件篮子退出active；新的Path4 exit68变体三底座均reject并移出主题active列表。
- 完整逐路径记录、命令及判定：[本轮研究记录](docs/research_iteration_20260907.md)；[scorecard](results/research/a_share/research_iteration_scorecard_20260907.json)。

![Path1五窗口对比](docs/research_iteration_20260907_path1.png)


一个基于 Tushare Pro 的 A 股与沪港通组合回测、策略迭代项目。

> 2026-07-24 研究校准：A股 `share24` 仅成为 2025-window artifact winner；因 2020 CAGR 相对 Path1 robust 下降超过 6pp，判定仍为 `keep_watch`，不是正式 promote。HK Path4 v47 与 Path5 v35 为 `robust_observation`，进入观察位，不是强稳定 winner。

项目当前重点是构建并持续迭代一个月度调仓的 A 股选股框架，核心关注点包括：

- 使用动态股票池，而不是纯后视镜的静态冠军池
- 使用带真实交易费用的市值加权组合构建
- 使用 `core / explore / seed` 三层结构去发现和放大新强者
- 独立维护 A 股研究线与沪港通研究线，港股结论不并入 A 股 winner
- 使用本地缓存与可复现输出支持持续回测迭代

## 当前最佳策略

当前项目不再只用单一时间窗挑一个“唯一最佳策略”，而是并行维护 **4 条跟踪赢家线**：

- `since_2017_01`：长窗口
- `since_2020_01`：中窗口
- `since_2023_01`：短窗口
- `since_2025_01`：超短窗口

另外还增加了一个 **`since_2026_01` 今年窗口**，但它只用于展示当前 4 个窗口赢家在今年以来的表现：

- 不单独评选新的 `2026-window winner`
- 不加入 tracked winners 保存逻辑
- 不加入 core active family 默认比较
- 只出现在 tracked-winners 对比图里，作为今年以来的附加观察窗

自动任务会把最新赢家和指标更新到下面这个区块：

<!-- AUTO:WEIGHTED-WINNERS:START -->

项目当前维护 **四条研究路线**：

- **Path 1（胜出者核心主线）**：渐进优化路线，目标是在保持当前 winner-core 框架可交易、可控回撤的前提下，把长期 CAGR 持续推向 `25%~30%+`。
- **Path 2（无约束上限探索）**：追求更高收益上限的独立路线，可以脱离当前框架自由试验；近期重点是优先把 `2020` 与 `2023` 两个窗口推向 `40%+ CAGR`。Path 2 会独立记录自己的窗口赢家与鲁棒候选，不需要先超过 Path 1 才更新。
- **Path 3（周度高频调仓）**：专门跟踪纯周度换股候选，和“月度选股 + 周度仓位 overlay”分开评估，用于观察更高交易频率是否能带来可持续优势。
- **Path 4（月频强主题涌现）**：观察型 tracked-only 路线，目标是在不显性贴行业标签的前提下捕捉强主题扩散；暂不直接进入正式实盘分配。

当前验证窗口：

- `since_2017_01`：长窗口
- `since_2020_01`：中窗口
- `since_2023_01`：短窗口
- `since_2025_01`：超短窗口
- `since_2026_01`：今年窗口（只用于展示当前四个窗口赢家今年以来表现，不单独评选 winner）

## Path 1：窗口跟踪赢家

### 2017 窗口赢家

- 鲁棒赢家：`core_explore_80_20_total_mv_winner_core__aggr_05_95_prom7_sat_three_stage_buffered_cost_guard_risk20_reconfirm`（核心80_探索20_总市值底座_胜出者核心__进攻5/95 晋升7只(卫星三档风险20成本再确认)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`17.91%` / `0.7658` / `-39.58%` / `3.11`
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_80_20_total_mv_winner_core__aggr_08_92_prom6__port_weekly_exposure_buffered`（核心80_探索20_总市值底座_胜出者核心__进攻8/92 晋升6只__月度选股_周度仓位调整(双周确认)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`21.56%` / `0.8116` / `-37.13%` / `3.81`

窗口指标（权重：2017-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `385.89%`, CAGR `17.91%`, Max DD `-39.58%`, Sharpe `0.7658`, Turnover `3.11`
- `2020-01-01` → `2026-08-06`: Total Return `290.52%`, CAGR `22.94%`, Max DD `-41.94%`, Sharpe `0.8218`, Turnover `3.39`
- `2023-01-01` → `2026-08-06`: Total Return `68.95%`, CAGR `15.71%`, Max DD `-42.76%`, Sharpe `0.5937`, Turnover `3.42`
- `2025-01-01` → `2026-08-06`: Total Return `83.91%`, CAGR `46.57%`, Max DD `-41.57%`, Sharpe `1.0001`, Turnover `4.89`
- `2026-01-01` → `2026-08-06`: Total Return `-5.62%`, CAGR `-9.28%`, Max DD `-43.18%`, Sharpe `0.3561`, Turnover `7.10`

### 2023 窗口赢家

- 鲁棒赢家：`core_explore_80_20_total_mv_winner_core__aggr_10_90_prom6`（核心80_探索20_总市值底座_胜出者核心__进攻10/90 晋升6只）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`17.92%` / `0.6636` / `-33.46%` / `3.47`
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_80_20_total_mv_winner_core__aggr_08_92_prom6_core_multifactor_profitability_industry_signal_reconfirm`（核心80_探索20_总市值底座_胜出者核心__进攻8/92 晋升6只(多因子盈利行业信号再确认)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`17.51%` / `0.5947` / `-29.43%` / `3.52`

窗口指标（权重：2023-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `109.42%`, CAGR `8.01%`, Max DD `-32.48%`, Sharpe `0.4944`, Turnover `3.19`
- `2020-01-01` → `2026-08-06`: Total Return `-0.37%`, CAGR `-0.06%`, Max DD `-32.56%`, Sharpe `0.0791`, Turnover `2.82`
- `2023-01-01` → `2026-08-06`: Total Return `80.88%`, CAGR `17.92%`, Max DD `-33.46%`, Sharpe `0.6636`, Turnover `3.47`
- `2025-01-01` → `2026-08-06`: Total Return `60.68%`, CAGR `34.67%`, Max DD `-33.34%`, Sharpe `0.9015`, Turnover `5.11`
- `2026-01-01` → `2026-08-06`: Total Return `-13.12%`, CAGR `-21.08%`, Max DD `-34.79%`, Sharpe `-0.0669`, Turnover `6.08`

### 2020 窗口赢家

- 鲁棒赢家：`core_explore_80_20_total_mv_winner_core__aggr_05_95_prom7_sat_three_stage_buffered_cost_guard_risk20_reconfirm`（核心80_探索20_总市值底座_胜出者核心__进攻5/95 晋升7只(卫星三档风险20成本再确认)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`22.94%` / `0.8218` / `-41.94%` / `3.39`
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_80_20_total_mv_winner_core__aggr_08_92_prom6_satellite_cost_guard`（核心80_探索20_总市值底座_胜出者核心__进攻8/92 晋升6只(卫星成本防守)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`19.63%` / `0.6419` / `-41.53%` / `3.29`

窗口指标（权重：2020-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `385.89%`, CAGR `17.91%`, Max DD `-39.58%`, Sharpe `0.7658`, Turnover `3.11`
- `2020-01-01` → `2026-08-06`: Total Return `290.52%`, CAGR `22.94%`, Max DD `-41.94%`, Sharpe `0.8218`, Turnover `3.39`
- `2023-01-01` → `2026-08-06`: Total Return `68.95%`, CAGR `15.71%`, Max DD `-42.76%`, Sharpe `0.5937`, Turnover `3.42`
- `2025-01-01` → `2026-08-06`: Total Return `83.91%`, CAGR `46.57%`, Max DD `-41.57%`, Sharpe `1.0001`, Turnover `4.89`
- `2026-01-01` → `2026-08-06`: Total Return `-5.62%`, CAGR `-9.28%`, Max DD `-43.18%`, Sharpe `0.3561`, Turnover `7.10`

### 2025 窗口赢家

- 鲁棒赢家：`core_explore_80_20_total_mv_winner_core__share_24_76_hold_2_8_ramp62_cost_guard`（核心80_探索20_总市值底座_胜出者核心__比例24/76(2+8 分步加仓62成本防守)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`60.68%` / `1.1230` / `-36.23%` / `4.63`
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_80_20_total_mv_winner_core__aggr_10_90_prom6__sat_three_stage_buffered_cost_guard_cashguard`（核心80_探索20_总市值底座_胜出者核心__进攻10/90 晋升6只__卫星周频三档风控(现金成本防守)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`40.99%` / `1.0062` / `-43.21%` / `4.77`

窗口指标（权重：2025-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `266.09%`, CAGR `14.48%`, Max DD `-33.90%`, Sharpe `0.6312`, Turnover `2.75`
- `2020-01-01` → `2026-08-06`: Total Return `199.04%`, CAGR `18.07%`, Max DD `-40.31%`, Sharpe `0.6533`, Turnover `3.03`
- `2023-01-01` → `2026-08-06`: Total Return `85.87%`, CAGR `18.82%`, Max DD `-39.23%`, Sharpe `0.6033`, Turnover `3.06`
- `2025-01-01` → `2026-08-06`: Total Return `112.90%`, CAGR `60.68%`, Max DD `-36.23%`, Sharpe `1.1230`, Turnover `4.63`
- `2026-01-01` → `2026-08-06`: Total Return `4.67%`, CAGR `7.98%`, Max DD `-38.40%`, Sharpe `0.3630`, Turnover `5.82`

## Path 1：鲁棒候选

### 四窗口鲁棒候选

- 策略：`core_explore_80_20_total_mv_winner_core__aggr_08_92_prom6_satellite_cost_guard`（核心80_探索20_总市值底座_胜出者核心__进攻8/92 晋升6只(卫星成本防守)）
- 鲁棒指标（平均 CAGR / 最低 CAGR / 平均 Sharpe / 最差 Max DD / 平均 Turnover）：`29.52%` / `19.05%` / `0.7305` / `-41.83%` / `3.57`

窗口指标：

- `2017-01-01` → `2026-08-06`: Total Return `432.93%`, CAGR `19.05%`, Max DD `-41.26%`, Sharpe `0.7140`, Turnover `3.02`
- `2020-01-01` → `2026-08-06`: Total Return `226.22%`, CAGR `19.63%`, Max DD `-41.53%`, Sharpe `0.6419`, Turnover `3.29`
- `2023-01-01` → `2026-08-06`: Total Return `99.69%`, CAGR `21.21%`, Max DD `-41.83%`, Sharpe `0.5840`, Turnover `3.47`
- `2025-01-01` → `2026-08-06`: Total Return `107.65%`, CAGR `58.18%`, Max DD `-41.07%`, Sharpe `0.9820`, Turnover `4.49`
- `2026-01-01` → `2026-08-06`: Total Return `4.13%`, CAGR `7.05%`, Max DD `-44.30%`, Sharpe `0.3296`, Turnover `5.55`

## Path 1：组合方案

- 组合ID：`path1_composite_robust_window_blend_v1`
- 组合逻辑：不再要求单一 winner 覆盖所有行情，按鲁棒候选与窗口赢家合并权重。
- 组合鲁棒指标（平均 CAGR / 最低 CAGR / 平均 Sharpe / 最差 Max DD / 平均 Turnover）：`26.85%` / `17.59%` / `0.7980` / `-41.03%` / `3.62`

当前组合成分：

- `core_explore_80_20_total_mv_winner_core__aggr_08_92_prom6_satellite_cost_guard`（核心80_探索20_总市值底座_胜出者核心__进攻8/92 晋升6只(卫星成本防守)）：`45.0%`；来源：robust-candidate
- `core_explore_80_20_total_mv_winner_core__aggr_05_95_prom7_sat_three_stage_buffered_cost_guard_risk20_reconfirm`（核心80_探索20_总市值底座_胜出者核心__进攻5/95 晋升7只(卫星三档风险20成本再确认)）：`40.0%`；来源：2017-01, 2020-01
- `core_explore_80_20_total_mv_winner_core__aggr_10_90_prom6`（核心80_探索20_总市值底座_胜出者核心__进攻10/90 晋升6只）：`10.0%`；来源：2023-01
- `core_explore_80_20_total_mv_winner_core__share_24_76_hold_2_8_ramp62_cost_guard`（核心80_探索20_总市值底座_胜出者核心__比例24/76(2+8 分步加仓62成本防守)）：`5.0%`；来源：2025-01

组合窗口指标：

- `2017-01-01` → `2026-08-06`: Total Return `373.42%`, CAGR `17.59%`, Max DD `-38.80%`, Sharpe `0.7510`, Turnover `3.06`
- `2020-01-01` → `2026-08-06`: Total Return `227.92%`, CAGR `19.73%`, Max DD `-40.45%`, Sharpe `0.7279`, Turnover `3.27`
- `2023-01-01` → `2026-08-06`: Total Return `84.82%`, CAGR `18.63%`, Max DD `-41.03%`, Sharpe `0.6462`, Turnover `3.43`
- `2025-01-01` → `2026-08-06`: Total Return `93.72%`, CAGR `51.43%`, Max DD `-39.86%`, Sharpe `1.0667`, Turnover `4.72`
- `2026-01-01` → `2026-08-06`: Total Return `-1.47%`, CAGR `-2.46%`, Max DD `-41.57%`, Sharpe `0.3642`, Turnover `6.23`

## Path 2：窗口跟踪赢家

### 2017 窗口赢家（Path 2）

- 鲁棒赢家：`core_explore_90_10_total_mv_winner_core__aggr_04_96_prom4_core_6_1_promo_liqmom_top12_risk26_mom_exit46_reconfirm96_caution58_cap22_cost_guard_v30_medium_cycle`（核心90_探索10_总市值底座_胜出者核心__进攻4/96 晋升4只(量价前12%, 动量三档26%, 出场46%, 恢复96, 谨慎58%, 单票22%, 成本防守v30中周期)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`12.68%` / `0.8160` / `-15.80%` / `4.45`
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_80_20_total_mv_winner_core__aggr_08_92_prom6_core_multifactor_quality_lowvol_industry_cost_guard_reconfirm`（核心80_探索20_总市值底座_胜出者核心__进攻8/92 晋升6只(多因子质量低波行业成本守门再确认)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`3.68%` / `0.2995` / `-31.23%` / `2.85`

窗口指标（权重：2017-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `214.24%`, CAGR `12.68%`, Max DD `-15.80%`, Sharpe `0.8160`, Turnover `4.45`
- `2020-01-01` → `2026-08-06`: Total Return `108.54%`, CAGR `11.79%`, Max DD `-14.98%`, Sharpe `0.7437`, Turnover `3.88`
- `2023-01-01` → `2026-08-06`: Total Return `-9.71%`, CAGR `-2.80%`, Max DD `-34.92%`, Sharpe `0.0396`, Turnover `3.74`
- `2025-01-01` → `2026-08-06`: Total Return `18.26%`, CAGR `11.10%`, Max DD `-38.65%`, Sharpe `0.5368`, Turnover `10.02`
- `2026-01-01` → `2026-08-06`: Total Return `-25.43%`, CAGR `-38.97%`, Max DD `-38.65%`, Sharpe `-0.4060`, Turnover `10.16`

### 2023 窗口赢家（Path 2）

- 鲁棒赢家：`core_explore_90_10_total_mv_winner_core__aggr_02_98_prom2_core_6_1_promo_liqmom_top15_risk50_mom_confirm80_amt110_cap95`（核心90_探索10_总市值底座_胜出者核心__进攻2/98 晋升2只(量价晋升前15%, 动量三档保留50%, 晋升确认80+量能110, 单票95%)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`39.04%` / `0.9405` / `-38.23%` / `1.94`
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_80_20_total_mv_winner_core__aggr_08_92_prom6_core_multifactor_quality_value_industry_cost_guard_reconfirm`（核心80_探索20_总市值底座_胜出者核心__进攻8/92 晋升6只(多因子质量价值行业成本守门再确认)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`16.57%` / `0.6528` / `-31.48%` / `3.16`

窗口指标（权重：2023-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `38.55%`, CAGR `3.46%`, Max DD `-60.28%`, Sharpe `0.2442`, Turnover `3.09`
- `2020-01-01` → `2026-08-06`: Total Return `-59.08%`, CAGR `-12.67%`, Max DD `-69.67%`, Sharpe `-0.3376`, Turnover `2.99`
- `2023-01-01` → `2026-08-06`: Total Return `226.98%`, CAGR `39.04%`, Max DD `-38.23%`, Sharpe `0.9405`, Turnover `1.94`
- `2025-01-01` → `2026-08-06`: Total Return `118.96%`, CAGR `63.53%`, Max DD `-30.69%`, Sharpe `1.1811`, Turnover `4.82`
- `2026-01-01` → `2026-08-06`: Total Return `-24.01%`, CAGR `-37.00%`, Max DD `-30.51%`, Sharpe `-0.7653`, Turnover `6.46`

### 2020 窗口赢家（Path 2）

- 鲁棒赢家：`core_explore_90_10_total_mv_winner_core__aggr_04_96_prom4_core_6_1_promo_liqmom_top12_risk26_mom_exit46_reconfirm96_caution58_cap22_cost_guard_v30_medium_cycle`（核心90_探索10_总市值底座_胜出者核心__进攻4/96 晋升4只(量价前12%, 动量三档26%, 出场46%, 恢复96, 谨慎58%, 单票22%, 成本防守v30中周期)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`11.79%` / `0.7437` / `-14.98%` / `3.88`
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_60_40_equal_weight_winner_core__aggr_03_97_prom3_core_6_1_liqmom_elastic_biweekly_risk18_exit38_cap12_cost_guard_v64_underrepresented_lowturn`（核心60_探索40_等权底座_胜出者核心__进攻3/97 晋升3只(量价弹性双周, 风险18%, 出场38%, 单票12%, 成本防守v64欠配低换手)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`7.44%` / `0.4199` / `-27.87%` / `8.24`

窗口指标（权重：2020-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `214.24%`, CAGR `12.68%`, Max DD `-15.80%`, Sharpe `0.8160`, Turnover `4.45`
- `2020-01-01` → `2026-08-06`: Total Return `108.54%`, CAGR `11.79%`, Max DD `-14.98%`, Sharpe `0.7437`, Turnover `3.88`
- `2023-01-01` → `2026-08-06`: Total Return `-9.71%`, CAGR `-2.80%`, Max DD `-34.92%`, Sharpe `0.0396`, Turnover `3.74`
- `2025-01-01` → `2026-08-06`: Total Return `18.26%`, CAGR `11.10%`, Max DD `-38.65%`, Sharpe `0.5368`, Turnover `10.02`
- `2026-01-01` → `2026-08-06`: Total Return `-25.43%`, CAGR `-38.97%`, Max DD `-38.65%`, Sharpe `-0.4060`, Turnover `10.16`

### 2025 窗口赢家（Path 2）

- 鲁棒赢家：`core_explore_90_10_total_mv_winner_core__aggr_02_98_prom2_core_6_1_promo_liqmom_top15_risk50_mom_confirm80_amt110_cap95`（核心90_探索10_总市值底座_胜出者核心__进攻2/98 晋升2只(量价晋升前15%, 动量三档保留50%, 晋升确认80+量能110, 单票95%)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`63.53%` / `1.1811` / `-30.69%` / `4.82`
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_80_20_equal_weight_winner_core__aggr_02_98_prom2_core_3_1_full_risk_cap95`（核心80_探索20_等权底座_胜出者核心__进攻2/98 晋升2只(核心3-1动量, 关闭熊市降仓, 单票95%)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`84.70%` / `1.3468` / `-29.01%` / `3.14`

窗口指标（权重：2025-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `38.55%`, CAGR `3.46%`, Max DD `-60.28%`, Sharpe `0.2442`, Turnover `3.09`
- `2020-01-01` → `2026-08-06`: Total Return `-59.08%`, CAGR `-12.67%`, Max DD `-69.67%`, Sharpe `-0.3376`, Turnover `2.99`
- `2023-01-01` → `2026-08-06`: Total Return `226.98%`, CAGR `39.04%`, Max DD `-38.23%`, Sharpe `0.9405`, Turnover `1.94`
- `2025-01-01` → `2026-08-06`: Total Return `118.96%`, CAGR `63.53%`, Max DD `-30.69%`, Sharpe `1.1811`, Turnover `4.82`
- `2026-01-01` → `2026-08-06`: Total Return `-24.01%`, CAGR `-37.00%`, Max DD `-30.51%`, Sharpe `-0.7653`, Turnover `6.46`

## Path 2：鲁棒候选

### 四窗口鲁棒候选

- 策略：`core_explore_60_40_equal_weight_winner_core__aggr_03_97_prom3_core_6_1_liqmom_elastic_biweekly_risk16_exit36_cap10_cost_guard_v70_underrepresented_lowturn`（核心60_探索40_等权底座_胜出者核心__进攻3/97 晋升3只(量价弹性双周, 风险16%, 出场36%, 单票10%, 成本防守v70欠配低换手)）
- 鲁棒指标（平均 CAGR / 最低 CAGR / 平均 Sharpe / 最差 Max DD / 平均 Turnover）：`9.22%` / `2.09%` / `0.4146` / `-30.44%` / `10.02`

窗口指标：

- `2017-01-01` → `2026-08-06`: Total Return `74.29%`, CAGR `6.05%`, Max DD `-27.59%`, Sharpe `0.3771`, Turnover `7.44`
- `2020-01-01` → `2026-08-06`: Total Return `44.08%`, CAGR `5.78%`, Max DD `-29.14%`, Sharpe `0.3553`, Turnover `7.90`
- `2023-01-01` → `2026-08-06`: Total Return `7.60%`, CAGR `2.09%`, Max DD `-22.86%`, Sharpe `0.2071`, Turnover `6.81`
- `2025-01-01` → `2026-08-06`: Total Return `39.62%`, CAGR `22.95%`, Max DD `-30.44%`, Sharpe `0.7189`, Turnover `17.92`
- `2026-01-01` → `2026-08-06`: Total Return `8.21%`, CAGR `14.65%`, Max DD `-30.44%`, Sharpe `0.5135`, Turnover `17.94`

## Path 3：窗口跟踪赢家

### 2017 窗口赢家（Path 3）

- 鲁棒赢家：`core_explore_80_20_equal_weight_winner_core__aggr_08_92_prom6_cost_guard_cap46_hold6_turn04_exit90_risk12_weekly_exit_buffer_v3_weekly`（核心80_探索20_等权底座_胜出者核心__进攻8/92 晋升6只(周频出场缓冲v3, 熊市12%, 单票46%, 持有6周, 换手4%, 出场90%)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`10.35%` / `0.7048` / `-20.43%` / `1.16`
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_80_20_equal_weight_winner_core__aggr_08_92_prom6_cost_guard_cap30_hold11_turn02_exit98_risk06_weekly`（核心80_探索20_等权底座_胜出者核心__进攻8/92 晋升6只(成本压力熊市6%, 单票30%, 持有11周, 换手2%, 出场98%, 单周)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`2.29%` / `0.4381` / `-16.17%` / `0.41`

窗口指标（权重：2017-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `153.45%`, CAGR `10.35%`, Max DD `-20.43%`, Sharpe `0.7048`, Turnover `1.16`
- `2020-01-01` → `2026-08-06`: Total Return `123.08%`, CAGR `13.14%`, Max DD `-27.09%`, Sharpe `0.7169`, Turnover `0.98`
- `2023-01-01` → `2026-08-06`: Total Return `20.39%`, CAGR `5.38%`, Max DD `-23.04%`, Sharpe `0.3943`, Turnover `0.59`
- `2025-01-01` → `2026-08-06`: Total Return `25.82%`, CAGR `15.47%`, Max DD `-25.86%`, Sharpe `0.5959`, Turnover `2.19`
- `2026-01-01` → `2026-08-06`: Total Return `-3.91%`, CAGR `-6.69%`, Max DD `-34.71%`, Sharpe `0.0819`, Turnover `3.36`

### 2023 窗口赢家（Path 3）

- 鲁棒赢家：`core_explore_70_30_equal_weight_winner_core__aggr_02_98_prom1_core_6_1_cash_off_and_cap100_weekly`（核心70_探索30_等权底座_胜出者核心__进攻2/98 晋升1只(核心6-1动量, 熊市空仓 and, 单票100%, 单周)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`27.21%` / `0.6942` / `-35.99%` / `11.77`
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_80_20_equal_weight_winner_core__aggr_08_92_prom6_cost_guard_cap46_hold7_turn03_exit98_risk14_turnover_repair_weekly`（核心80_探索20_等权底座_胜出者核心__进攻8/92 晋升6只(成本压力熊市14%, 单票46%, 持有7周, 换手3%, 出场98%, 单周换手修复)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`9.56%` / `0.8200` / `-14.28%` / `0.47`

窗口指标（权重：2023-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `607.56%`, CAGR `23.03%`, Max DD `-49.98%`, Sharpe `0.6837`, Turnover `9.39`
- `2020-01-01` → `2026-08-06`: Total Return `50.88%`, CAGR `6.53%`, Max DD `-53.63%`, Sharpe `0.3512`, Turnover `10.96`
- `2023-01-01` → `2026-08-06`: Total Return `134.31%`, CAGR `27.21%`, Max DD `-35.99%`, Sharpe `0.6942`, Turnover `11.77`
- `2025-01-01` → `2026-08-06`: Total Return `285.52%`, CAGR `132.89%`, Max DD `-35.62%`, Sharpe `1.4618`, Turnover `18.40`
- `2026-01-01` → `2026-08-06`: Total Return `44.88%`, CAGR `90.14%`, Max DD `-46.62%`, Sharpe `1.2322`, Turnover `23.26`

### 2020 窗口赢家（Path 3）

- 鲁棒赢家：`core_explore_80_20_equal_weight_winner_core__aggr_08_92_prom6_cash_off_and_cap60_hold3_turn05_exit94_weekly`（核心80_探索20_等权底座_胜出者核心__进攻8/92 晋升6只(熊市空仓and, 单票60%, 持有3周, 换手5%, 出场94%, 单周)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`13.25%` / `0.6665` / `-27.42%` / `1.87`
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_80_20_equal_weight_winner_core__aggr_08_92_prom6_cost_guard_cap54_hold5_turn05_exit98_risk16_weekly`（核心80_探索20_等权底座_胜出者核心__进攻8/92 晋升6只(成本压力熊市16%, 单票54%, 持有5周, 换手5%, 出场98%, 单周)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`17.10%` / `0.7426` / `-38.21%` / `1.54`

窗口指标（权重：2020-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `132.03%`, CAGR `9.32%`, Max DD `-32.32%`, Sharpe `0.5659`, Turnover `2.20`
- `2020-01-01` → `2026-08-06`: Total Return `124.48%`, CAGR `13.25%`, Max DD `-27.42%`, Sharpe `0.6665`, Turnover `1.87`
- `2023-01-01` → `2026-08-06`: Total Return `54.16%`, CAGR `13.01%`, Max DD `-29.31%`, Sharpe `0.6138`, Turnover `1.83`
- `2025-01-01` → `2026-08-06`: Total Return `62.56%`, CAGR `35.58%`, Max DD `-36.48%`, Sharpe `1.0232`, Turnover `3.67`
- `2026-01-01` → `2026-08-06`: Total Return `-1.83%`, CAGR `-3.15%`, Max DD `-31.33%`, Sharpe `0.1363`, Turnover `4.55`

### 2025 窗口赢家（Path 3）

- 鲁棒赢家：`core_explore_70_30_equal_weight_winner_core__aggr_01_99_prom1_core_6_1_cash_off_and_cap100_weekly`（核心70_探索30_等权底座_胜出者核心__进攻1/99 晋升1只(核心6-1动量, 熊市空仓 and, 单票100%, 单周)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`133.65%` / `1.4625` / `-35.61%` / `18.21`
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_80_20_equal_weight_winner_core__aggr_01_99_prom1_core_6_1_cash_off_and_cap100_weekly`（核心80_探索20_等权底座_胜出者核心__进攻1/99 晋升1只(核心6-1动量, 熊市空仓 and, 单票100%, 单周)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`225.21%` / `1.8326` / `-41.25%` / `15.31`

窗口指标（权重：2025-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `481.78%`, CAGR `20.50%`, Max DD `-50.80%`, Sharpe `0.6322`, Turnover `9.30`
- `2020-01-01` → `2026-08-06`: Total Return `48.91%`, CAGR `6.32%`, Max DD `-54.41%`, Sharpe `0.3473`, Turnover `10.86`
- `2023-01-01` → `2026-08-06`: Total Return `133.55%`, CAGR `27.09%`, Max DD `-36.07%`, Sharpe `0.6911`, Turnover `11.70`
- `2025-01-01` → `2026-08-06`: Total Return `287.50%`, CAGR `133.65%`, Max DD `-35.61%`, Sharpe `1.4625`, Turnover `18.21`
- `2026-01-01` → `2026-08-06`: Total Return `45.86%`, CAGR `92.38%`, Max DD `-46.70%`, Sharpe `1.2469`, Turnover `22.99`

## Path 3：鲁棒候选

### 四窗口鲁棒候选

- 策略：`core_explore_80_20_equal_weight_winner_core__aggr_08_92_prom6_cost_guard_cap54_hold5_turn05_exit98_risk16_weekly`（核心80_探索20_等权底座_胜出者核心__进攻8/92 晋升6只(成本压力熊市16%, 单票54%, 持有5周, 换手5%, 出场98%, 单周)）
- 鲁棒指标（平均 CAGR / 最低 CAGR / 平均 Sharpe / 最差 Max DD / 平均 Turnover）：`18.16%` / `7.08%` / `0.6708` / `-38.21%` / `1.99`

窗口指标：

- `2017-01-01` → `2026-08-06`: Total Return `120.78%`, CAGR `8.75%`, Max DD `-36.90%`, Sharpe `0.5009`, Turnover `2.08`
- `2020-01-01` → `2026-08-06`: Total Return `179.06%`, CAGR `17.10%`, Max DD `-38.21%`, Sharpe `0.7426`, Turnover `1.54`
- `2023-01-01` → `2026-08-06`: Total Return `27.41%`, CAGR `7.08%`, Max DD `-37.90%`, Sharpe `0.4080`, Turnover `1.37`
- `2025-01-01` → `2026-08-06`: Total Return `70.49%`, CAGR `39.69%`, Max DD `-37.83%`, Sharpe `1.0317`, Turnover `2.98`
- `2026-01-01` → `2026-08-06`: Total Return `19.94%`, CAGR `37.04%`, Max DD `-21.48%`, Sharpe `1.0141`, Turnover `1.85`

## Path 4：窗口跟踪赢家（观察）

### 2017 窗口赢家（Path 4）

- 鲁棒赢家：`core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal28_leader80_coverage_penalty_risk06_cap04_exit74_signal_quality_v4`（核心90_探索10_总市值底座_胜出者核心__进攻13/87 晋升23只(强主题涌现信号质量v4, 信号28%, 龙头80%, 熊市6%, 单票4%, 出场74%)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`2.28%` / `0.3205` / `-19.10%` / `1.76`

窗口指标（权重：2017-01=100%）：

- `2017-01-01` → `2026-10-16`: Total Return `24.70%`, CAGR `2.28%`, Max DD `-19.10%`, Sharpe `0.3205`, Turnover `1.76`
- `2020-01-01` → `2026-10-16`: Total Return `14.87%`, CAGR `2.06%`, Max DD `-19.10%`, Sharpe `0.2775`, Turnover `1.71`
- `2023-01-01` → `2026-10-16`: Total Return `-2.90%`, CAGR `-0.77%`, Max DD `-15.32%`, Sharpe `-0.0370`, Turnover `1.29`
- `2025-01-01` → `2026-10-16`: Total Return `2.15%`, CAGR `1.20%`, Max DD `-15.26%`, Sharpe `0.1575`, Turnover `2.50`
- `2026-01-01` → `2026-10-16`: Total Return `-7.02%`, CAGR `-8.82%`, Max DD `-15.76%`, Sharpe `-0.4124`, Turnover `2.97`

### 2023 窗口赢家（Path 4）

- 鲁棒赢家：`core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2`（核心80_探索20_总市值底座_胜出者核心__进攻13/87 晋升23只(强主题涌现容量v2, 信号29%, 龙头78%, 熊市4%, 单票4%, 出场72%)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`1.25%` / `0.1895` / `-28.23%` / `2.50`
- 二次 scorecard 判定：`robust_observation`。该 ID 进入窗口观察位，不是强稳定 winner；2020/2023 MaxDD 护栏均触发，且 2026 CAGR 为负，不具备 `promote` 资格。
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn`（核心90_探索10_总市值底座_胜出者核心__进攻13/87 晋升22只(强主题涌现, 覆盖惩罚, 信号29%, 龙头78%, 熊市6%, 单票5%, 出场68%, 低换手)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`1.41%` / `0.2154` / `-17.54%` / `1.82`

窗口指标（权重：2023-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `72.40%`, CAGR `5.84%`, Max DD `-26.13%`, Sharpe `0.4450`, Turnover `2.58`
- `2020-01-01` → `2026-08-06`: Total Return `39.34%`, CAGR `5.16%`, Max DD `-26.13%`, Sharpe `0.3702`, Turnover `2.65`
- `2023-01-01` → `2026-08-06`: Total Return `4.55%`, CAGR `1.25%`, Max DD `-28.23%`, Sharpe `0.1895`, Turnover `2.50`
- `2025-01-01` → `2026-08-06`: Total Return `24.79%`, CAGR `14.91%`, Max DD `-28.15%`, Sharpe `0.6458`, Turnover `4.62`
- `2026-01-01` → `2026-08-06`: Total Return `-6.14%`, CAGR `-10.12%`, Max DD `-27.05%`, Sharpe `0.0040`, Turnover `4.95`

### 2020 窗口赢家（Path 4）

- 鲁棒赢家：`core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn`（核心90_探索10_总市值底座_胜出者核心__进攻13/87 晋升22只(强主题涌现, 覆盖惩罚, 信号29%, 龙头78%, 熊市6%, 单票5%, 出场68%, 低换手)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`2.90%` / `0.3183` / `-17.75%` / `2.20`
- 单窗口最高收益（被鲁棒检验过滤）：`core_explore_90_10_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal28_leader80_coverage_penalty_risk06_cap04_exit74_signal_quality_v4`（核心90_探索10_总市值底座_胜出者核心__进攻13/87 晋升23只(强主题涌现信号质量v4, 信号28%, 龙头80%, 熊市6%, 单票4%, 出场74%)）
  - 该窗口指标（CAGR / Sharpe / Max DD / Turnover）：`2.06%` / `0.2775` / `-19.10%` / `1.71`

窗口指标（权重：2020-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `35.17%`, CAGR `3.19%`, Max DD `-17.75%`, Sharpe `0.3665`, Turnover `2.25`
- `2020-01-01` → `2026-08-06`: Total Return `20.72%`, CAGR `2.90%`, Max DD `-17.75%`, Sharpe `0.3183`, Turnover `2.20`
- `2023-01-01` → `2026-08-06`: Total Return `5.16%`, CAGR `1.41%`, Max DD `-17.54%`, Sharpe `0.2154`, Turnover `1.82`
- `2025-01-01` → `2026-08-06`: Total Return `10.52%`, CAGR `6.48%`, Max DD `-17.10%`, Sharpe `0.4785`, Turnover `3.65`
- `2026-01-01` → `2026-08-06`: Total Return `-2.30%`, CAGR `-3.84%`, Max DD `-15.96%`, Sharpe `0.0492`, Turnover `4.14`

### 2025 窗口赢家（Path 4）

- 鲁棒赢家：`core_explore_80_20_total_mv_winner_core__aggr_13_87_prom23_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk04_cap04_exit72_capacity_v2`（核心80_探索20_总市值底座_胜出者核心__进攻13/87 晋升23只(强主题涌现容量v2, 信号29%, 龙头78%, 熊市4%, 单票4%, 出场72%)）
- 加权指标（CAGR / Sharpe / Max DD / Turnover）：`14.91%` / `0.6458` / `-28.15%` / `4.62`
- 二次 scorecard 判定：`robust_observation`。窗口 CAGR 改善不能抵消跨窗回撤与 2026 负收益，进入观察位，不是强稳定 winner。

窗口指标（权重：2025-01=100%）：

- `2017-01-01` → `2026-08-06`: Total Return `72.40%`, CAGR `5.84%`, Max DD `-26.13%`, Sharpe `0.4450`, Turnover `2.58`
- `2020-01-01` → `2026-08-06`: Total Return `39.34%`, CAGR `5.16%`, Max DD `-26.13%`, Sharpe `0.3702`, Turnover `2.65`
- `2023-01-01` → `2026-08-06`: Total Return `4.55%`, CAGR `1.25%`, Max DD `-28.23%`, Sharpe `0.1895`, Turnover `2.50`
- `2025-01-01` → `2026-08-06`: Total Return `24.79%`, CAGR `14.91%`, Max DD `-28.15%`, Sharpe `0.6458`, Turnover `4.62`
- `2026-01-01` → `2026-08-06`: Total Return `-6.14%`, CAGR `-10.12%`, Max DD `-27.05%`, Sharpe `0.0040`, Turnover `4.95`

## Path 4：鲁棒候选（观察）

### 四窗口鲁棒候选

- 策略：`core_explore_90_10_total_mv_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal29_leader78_coverage_penalty_risk06_cap05_exit68_lowturn`（核心90_探索10_总市值底座_胜出者核心__进攻13/87 晋升22只(强主题涌现, 覆盖惩罚, 信号29%, 龙头78%, 熊市6%, 单票5%, 出场68%, 低换手)）
- 鲁棒指标（平均 CAGR / 最低 CAGR / 平均 Sharpe / 最差 Max DD / 平均 Turnover）：`3.49%` / `1.41%` / `0.3447` / `-17.75%` / `2.48`

窗口指标：

- `2017-01-01` → `2026-08-06`: Total Return `35.17%`, CAGR `3.19%`, Max DD `-17.75%`, Sharpe `0.3665`, Turnover `2.25`
- `2020-01-01` → `2026-08-06`: Total Return `20.72%`, CAGR `2.90%`, Max DD `-17.75%`, Sharpe `0.3183`, Turnover `2.20`
- `2023-01-01` → `2026-08-06`: Total Return `5.16%`, CAGR `1.41%`, Max DD `-17.54%`, Sharpe `0.2154`, Turnover `1.82`
- `2025-01-01` → `2026-08-06`: Total Return `10.52%`, CAGR `6.48%`, Max DD `-17.10%`, Sharpe `0.4785`, Turnover `3.65`
- `2026-01-01` → `2026-08-06`: Total Return `-2.30%`, CAGR `-3.84%`, Max DD `-15.96%`, Sharpe `0.0492`, Turnover `4.14`

<!-- AUTO:WEIGHTED-WINNERS:END -->

当不同窗口的赢家不同时，项目会同时保留它们，作为防过拟合的护栏。README 中的 `strategy_comparison_*` 图展示跟踪赢家，`strategy_family_*` 图现在只展示默认参与展示的 **core active family**。更宽的 **research active family** 仍继续参与回测与迭代，用于保留更大的候选范围；历史实验策略会保留在 `results/` 中作为 **archive family** 供追溯，但默认不再进入 README、默认图表和默认比较脚本。

A 股各路径在四个窗口下的赢家变化历史，持续记录在：

- [HISTORY.md](HISTORY.md)
- [docs/path1_plan.md](docs/path1_plan.md)
- [docs/path2_plan.md](docs/path2_plan.md)

## 沪港通独立研究线

沪港通结果独立维护，不并入 A 股 `winner_only` 结论。`2026-04-22` 起，港股窗口的 `sample_start` 统一对齐到**首个可执行调仓点**，因此本节数值应以这次重算后的基线为准。

当前 tracked winners（市场数据截止 `2026-05-22`；tracked payload `as_of=2026-05-22`；月频/双周信号生效日多为 `2026-04-30`，周频信号生效日可到 `2026-05-22`，信号生效日仍按各策略真实评估点生成）：

当前港股各窗口都从各自首个可执行调仓点起算；月频/双周 Path 1/2 当前信号样本多截止 `2026-04-30`，周频 Path 3 当前信号样本可到 `2026-05-15`。

三条研究路径按如下口径维护：

- **Path 1：实盘稳健线**，保留月度/双周稳健候选，后续主攻“月度调仓 + 周度风控/卫星”。
- **Path 2：收益上限探索线**，保留月度/双周高收益候选，继续探索主题、突破、高集中与高弹性结构。
- **Path 3：纯周度调仓线**，只纳入周度信号、周度换股候选，单独评估高频交易价值。

- Path 1：
  - `since_2017_01`：`hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_exit36`
  - `since_2020_01`：`hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft`
  - `since_2023_01`：`hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft`
  - `since_2025_01`：`hkconnect_path1_monthly_equal_buffered_weekly_overlay_cashguard`
  - robust candidate：`hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_exit36`
- Path 2：
  - `since_2017_01 / since_2020_01`：`hkconnect_path2_theme_monthly_cost_control`
  - `since_2023_01`：`hkconnect_path2_theme_monthly`
  - `since_2025_01`：`hkconnect_path2_breakout_concentrated_monthly`
  - robust candidate：`hkconnect_path2_theme_monthly_cost_control`
- Path 3：
  - `since_2017_01`：`hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`
  - `since_2020_01`：`hkconnect_path3_theme_fast_weekly_buffered`
  - `since_2023_01`：`hkconnect_path3_theme_fast_weekly_buffered`
  - `since_2025_01`：`hkconnect_path3_theme_fast_weekly_turnover_guard`
  - robust candidate：`hkconnect_path3_stable_weekly_equal_buffered_wide_cost_guard`
- `since_2026_01`：只做观察，不进入 tracked winners；当前 raw leader 分别是 `hkconnect_path1_biweekly_cashoff`（Path 1）、`hkconnect_path2_breakout_concentrated_monthly`（Path 2）与 `hkconnect_path3_equal_elastic_cashoff_weekly`（Path 3）

关键窗口指标：

- Path 1 `since_2020_01`：`32.33% CAGR / -14.83% MaxDD / 1.5504 Sharpe / 3.40 Turnover`（`hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft`）
- Path 1 `since_2023_01`：`34.60% CAGR / -14.83% MaxDD / 1.7299 Sharpe / 3.13 Turnover`（`hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft`）
- Path 1 `since_2025_01`：`42.95% CAGR / -13.36% MaxDD / 1.6581 Sharpe / 3.45 Turnover`（`hkconnect_path1_monthly_equal_buffered_weekly_overlay_cashguard`）
- Path 2 `since_2020_01`：`29.86% CAGR / -19.10% MaxDD / 1.1680 Sharpe / 5.65 Turnover`（`hkconnect_path2_theme_monthly_cost_control`）
- Path 2 `since_2023_01`：`31.22% CAGR / -16.07% MaxDD / 1.4133 Sharpe / 6.02 Turnover`（`hkconnect_path2_theme_monthly`）
- Path 2 `since_2025_01`：`97.73% CAGR / -7.23% MaxDD / 2.3476 Sharpe / 9.05 Turnover`（`hkconnect_path2_breakout_concentrated_monthly`）
- Path 3 `since_2020_01`：`26.55% CAGR / -34.43% MaxDD / 0.8906 Sharpe / 30.99 Turnover`（`hkconnect_path3_theme_fast_weekly_buffered`）
- Path 3 `since_2023_01`：`38.42% CAGR / -19.56% MaxDD / 1.2564 Sharpe / 29.76 Turnover`（`hkconnect_path3_theme_fast_weekly_buffered`）
- Path 3 `since_2025_01`：`70.38% CAGR / -13.25% MaxDD / 1.8766 Sharpe / 32.03 Turnover`（`hkconnect_path3_theme_fast_weekly_turnover_guard`）

相关产物：

- [docs/path1_plan_hkconnect.md](docs/path1_plan_hkconnect.md)
- [docs/path2_plan_hkconnect.md](docs/path2_plan_hkconnect.md)
- [docs/path3_plan_hkconnect.md](docs/path3_plan_hkconnect.md)
- [results/research/hkconnect/tracked_winners_hkconnect.json](results/research/hkconnect/tracked_winners_hkconnect.json)

![HK Connect Path1 Comparison](docs/strategy_comparison_hkconnect_path1.png)

![HK Connect Path2 Comparison](docs/strategy_comparison_hkconnect_path2.png)

![HK Connect Path3 Comparison](docs/strategy_comparison_hkconnect_path3.png)

当前主策略框架使用：

- 核心池：`沪深300 + 科创50`
- 探索池：`中证500 + 科创100 + 科创200`
- 月度调仓
- 前复权价格
- 总市值底座
- 从 explore/seed 晋升到 `winner_core`
- 按不同跟踪线调整 `winner_core` 的稳定核心 / 晋升核心分配
- 真实买卖佣金与印花税

## 中文详细说明

README 中间这部分只解释当前研究框架，不重复写死顶部自动区块里的最新数值。

当前项目已经从“只追一个总冠军策略”，演进成 **三条研究路径 + 四个验证窗口**：

- **Path 1：渐进优化路径**
  - 仍然基于 `winner_core` 主线持续优化
  - 目标是在可交易、可控回撤的前提下，把现阶段常见的 `20%~26% CAGR` 推向 `25%~30%+`
  - 重点关注：晋升机制、核心/卫星结构、仓位节奏、系统风控
  - 当前已经增加了显式研究计划文件：[docs/path1_plan.md](docs/path1_plan.md)
  - 后续迭代应优先围绕计划文件中定义的 `3-5` 个方向推进，而不是无差别扫全部历史变体

- **Path 2：无约束上限探索**
  - 不受当前框架限制，可以尝试更激进或完全不同的方案
  - 目标优先冲收益上限，近期重点是先把 `2020` 和 `2023` 两个窗口推向 `40%+ CAGR`
  - 这条路径会独立记录自己的窗口赢家与鲁棒候选，不需要先打赢 Path 1 才保留
  - 当前也已经增加显式研究计划文件：[docs/path2_plan.md](docs/path2_plan.md)
  - 当前已开始独立候选生成，重点拆成三类方向：
    - 高集中突破
    - 高成长主线
    - 动量 / 等权高弹性

- **Path 3：周度高频调仓**
  - 专门跟踪纯周度换股候选，不和“月度选股 + 周度仓位 overlay”混在同一条线里
  - 目标是评估更高交易频率是否能形成可持续优势，同时单独观察换手和回撤代价
  - 当前会独立记录四窗口赢家与四窗口鲁棒候选

四个验证窗口分别是：

- `2017-01 起`：长窗口，检验跨牛熊长期稳定性
- `2020-01 起`：中窗口，当前最重要的主比较窗口
- `2023-01 起`：短窗口，检验近年行情适应性
- `2025-01 起`：超短窗口，检验最新市场环境下的爆发力

### 当前主框架

目前项目的主框架仍然是：

- 动态股票池，而不是固定后视镜冠军池
- `核心 / 探索 / 种子` 三层结构，负责“发现 -> 验证 -> 放大”
- `winner_core` 负责把探索层跑出来的强者逐步提升为核心重仓
- 真实计入佣金、印花税和调仓成本

核心资产的发现逻辑，当前更强调：

- 中期动量与短期回避
- 行业强度与行业内龙头强度
- 业绩加速与质量过滤
- 晋升核心后的分阶段加仓

### Active Family 与 Archive Family

当前项目不再把“历史上试过的所有策略”都混在默认比较里，而是分成两层：

- **active family**
  - 当前仍在持续研究、会进入 README 默认展示和默认图表的策略集合
  - 目前主要集中在 `核心80_探索20` 的 `index_core / winner_core` 主线，以及其现役卫星风控变体

- **archive family**
  - 历史上做过、但当前不再作为默认比较对象的旧策略
  - 结果仍保留在 `results/` 中方便追溯
  - 默认不会再进入 README 顶部摘要、默认图表和默认比较脚本

这样做的目的，是把当前真正还在竞争的策略与历史试验策略隔离开，避免 README 和图表被旧版本噪音干扰。

### 结果对比图

下面四张图分别展示：

- `2017-01 起` 长样本
- `2020-01 起` 中样本
- `2023-01 起` 短样本
- `2025-01 起` 超短样本
- `2026-01 起` 今年窗口（只展示当前四个窗口赢家、基准和静态参考的今年表现）

每张图都包含：

- 净值曲线
- 风险收益散点
- 指标表

图中最关键的策略包括：

- `SSE Composite`：上证指数基准，用于看策略相对大盘的超额表现
- `Large Cap Static`：你最早给定的大市值池，当前放在 `2020-01`、`2023-01` 与 `2025-01` 三个窗口里作为静态参考
- `Kechuang Static`：你最早给定的科创池，因科创板发布时间较晚，当前放在 `2020-01`、`2023-01` 与 `2025-01` 三个窗口
- `80/20 Index Core`：优化前的动态基线
- `80/20 Winner Core`：标准版胜出者核心
- `80/20 Winner Core (Aggressive)`：当前长中样本的最佳动态版本

#### 2017-01 起

![Strategy Comparison Since 2017-01](docs/strategy_comparison_since_2017_01.png)

#### 2020-01 起

![Strategy Comparison Since 2020-01](docs/strategy_comparison_since_2020_01.png)

#### 2023-01 起

![Strategy Comparison Since 2023-01](docs/strategy_comparison_since_2023_01.png)

#### 2025-01 起

![Strategy Comparison Since 2025-01](docs/strategy_comparison_since_2025_01.png)

#### 2026-01 起（今年窗口，仅 tracked winners）

![Strategy Comparison Since 2026-01](docs/strategy_comparison_since_2026_01.png)

### Core Active Family 对比图

下面四张图只展示当前默认参与展示的 **core active family**。  
更宽的 **research active family** 仍然继续跑，用于给自动迭代提供更大的候选空间；已经淘汰的旧策略则保留在 `results/` 中作为 archive family，默认不再出现在这里。

#### 2017-01 起（core active family）

![Strategy Family Since 2017-01](docs/strategy_family_since_2017_01.png)

#### 2020-01 起（core active family）

![Strategy Family Since 2020-01](docs/strategy_family_since_2020_01.png)

#### 2023-01 起（core active family）

![Strategy Family Since 2023-01](docs/strategy_family_since_2023_01.png)

#### 2025-01 起（core active family）

![Strategy Family Since 2025-01](docs/strategy_family_since_2025_01.png)

## 实盘交易平台（MVP）

项目当前已经同步搭建了一个可用于日常实盘操作的网页平台，定位是：

- 单用户
- 多账户
- 策略白名单只来自 tracked winners
- 人工执行调仓，不直接对接券商交易接口
- 研究端低频更新，实盘端日频查看与执行

当前实盘平台主程序：

- [live_trading_platform.py](live_trading_platform.py)
- [scripts/export_live_platform_data.py](scripts/export_live_platform_data.py)

### 当前已支持的能力

- 展示 tracked winners 白名单策略
- 单用户、多账户管理
- 账户绑定策略
- 手工输入 / 编辑当前持仓
- 自动拉取当前价格
  - 交易时间优先分钟线实时价
  - 非交易时间显示上一交易日收盘价
- 展示当前持仓盈亏、账户总盈亏、账户总盈亏率
- 生成正式调仓单与偏离修正单
- 任务页逐笔录入实际成交
- 当累计成交与建议股数一致时自动标记任务为已执行
- 交易流水记录
  - 实际成交
  - 估算执行
  - 手工持仓同步
  - 手工新增 / 编辑交易

### 当前实盘平台的使用方式

1. 研究端先导出可实盘策略快照
2. 在实盘平台中创建账户并绑定某个 tracked winner 策略
3. 手工录入当前账户持仓
4. 每天查看今日建议
   - 正式调仓
   - 偏离修正
   - 策略切换建议
   - 无需操作
5. 生成任务单并人工去券商执行
6. 在任务页逐笔录入实际成交，平台自动回写账户

### 启动方式

```bash
cd /Users/valselee/my-code/aiinvestor
.venv/bin/python scripts/export_live_platform_data.py
.venv/bin/python live_trading_platform.py
```

浏览器打开：

- [http://127.0.0.1:8787](http://127.0.0.1:8787)

### 当前定位

这套平台当前仍然是 **Stage 1：研究结果到人工执行之间的操作平台**。

也就是说：

- 平台负责生成建议与任务
- 你负责实际下单
- 平台负责回写与留痕

后续如果需要，再继续往 CSV 导入、券商接口对接、自动执行等方向扩展。

## 2026-10-03 策略迭代

完成12个新参数与12个历史候选五窗口竞争：17个reject、4个keep_watch、3个archive，无promote，正式winner/robust身份不变。Path2覆盖缺口741降至721，晋级冻结；完整指标、命令与判定见 `results/research/a_share/research_iteration_scorecard_20261003.json`。归档候选不再进入A股2026榜；HK正式角色及标记按tracked身份导出，raw排名独立保留。


## 2026-10-05 多路径研究迭代

- 完成12个新增参数与18个历史确认的五窗竞争：新增1 promote / 1 keep_watch / 10 reject；完整30张scorecard为1 promote / 4 keep_watch / 25 reject。五窗同市场端点为A股2026-09-30、HK2026-10-02。
- HK Path2 `hkconnect_path2_theme_entry09_20261005` 通过现有相邻验证函数，接替robust及2026观察窗口；2020/2023 CAGR相对原robust提高0.37/1.02pp，minCAGR由11.62%升至12.31%，最差MaxDD由-31.43%改善为-28.72%，年均换手约7.89倍。
- A股Path2严格补guard首批20个IDs，缺口667→647/832，正式身份仍冻结；A股Path1 caution38仅keep_watch。18个reject IDs退出刷新、历史保留；A股Path4与HK Path4/5的现有robust存在近窗负收益，进入观察位，不是强稳定 winner。Path5冻结篮子20D +11.70%、40D -0.60%、60D不足，不能晋级。
- 完整假设、逐窗指标、成本与判定见 `results/research/a_share/research_iteration_scorecard_20261005.json`；九份plan记录12条路径下一轮精确命令。

## 2026-10-08 十二路径策略竞争

- 完成12个真实新参数（A股5/HK7）五窗口同市场同端点回测，判定 1 promote / 2 keep_watch / 9 reject；A股端点2026-09-30，HK端点2026-10-07。覆盖补缺与事件复核不计新增。
- HK Path6 `hkconnect_path6_lowvol_hold18_20261008` 判定 promote；2020/2023 CAGR相对原robust提高 0.79/1.72pp，五窗净CAGR/Sharpe提高、换手与成本下降。2017 MaxDD恶化0.98pp、中窗0.08/0.23pp，保留风险监测；真实窗口winner锚点四项代码相邻验证通过。已接替HK Path6正式robust和2026窗口winner，其余正式身份未变。
- Path2首批20-ID四窗口补缺592→572/832，正式身份冻结；A4/HK4/HK5弱robust进入观察位，不是强稳定 winner。Path5冻结篮子20D +11.70%、40D -0.60%、60D不足，keep_watch。
- 完整假设、逐窗CAGR/Sharpe/MaxDD/换手/成本、判定与下一轮精确命令见 `results/research/a_share/research_iteration_scorecard_20261008.json` 和 `docs/research_iteration_20261008.md`；HK Path6五窗对比图为 `docs/strategy_comparison_hkconnect_path6_20261008.png`。

## 2026-10-08 手动反思与机制验证

- 完成12个新机制消融（A股5/HK7）五窗口同截止日比较；判定 {'reject': 11, 'robust_observation': 1}，正式winner/robust/tracked均未改变。Path2精确20-ID补缺 572→552/832，仍阻断。
- 停止重复相邻调参；A股用冻结形态区分多因子信号与风控混杂。HK5提高配置未修复2026，且部分持仓记录合计超过100%，只作诊断；HK3权重映射无法显著降低交易事件。下一轮优先机制归因与资金约束审计。
- 本轮完整预登记、逐窗父/正式参照delta、决策与可执行下一轮诊断命令见 `results/research/a_share/research_iteration_scorecard_20261008_manual.json`；反思保存于 `docs/research_iteration_20261008.md`，九份plan已更新。
- 11/12实验被候选/参照资金约束验收阻断；目标100%但小额卖单冻结可导致负现金的最小用例已复现，收益差仅诊断，不据此晋级。live/public因正式估值9/30落后raw cache10/08而导出失败；下一轮先修复资金约束、同配置复跑与精确发布ID估值补齐。


## 2026-10-09 资金预算修复与机制确认

共享调仓引擎按实际卖单所得与双边费用限制买单预算，修复小额卖单被冻结后仍被用来融资的问题。两市场五窗口统一截止2026-10-08；完成1个新增配置、11项有效配置确认与1项无效配置诊断，判定为9 reject、2 keep_watch、2 robust_observation。正式window winner/robust身份保持，指标已刷新；raw展示top1有8项变化，非正式晋级；负近窗/负minCAGR的A股Path1–4、HK Path4/5/7观察位不是强稳定winner。

Path2精确20-ID补缺与活跃刷新后，缺口801→770/832，禁止晋级；覆盖、活跃刷新与事件成熟度复核不计新增实验。A股下一轮先诊断Path2排序→晋升状态→目标权重传导；HK先验配权风险收益取舍，再实现一项冻结entry10的hybrid对照。停止无依据的相邻权重、hold与cap扩参。

完整五窗口、换手/成本、12路径首命令与收轮反思见[本轮报告](docs/research_iteration_20261009.md)和[scorecard](results/research/a_share/research_iteration_scorecard_20261009.json)；[机制对比图](docs/strategy_mechanism_comparison_20261009.png)为本轮独立图，保留已有图表。


### 2026-10-10 信号传导与配权机制迭代

- A股与HK均完成同2026-10-09五窗口竞争：2新增机制消融、2机制确认，4张scorecard全部reject，无正式晋级。Path2精确20-ID补缺807→787/828，正式身份保持；新A股门槛ID仅隔离runner注册，HK hybrid为隔离诊断定义（reject），不扩active。
- 证据：信号进入晋升掩码和状态，实际目标被后续选股门槛消除；移除重复6-1门槛可改变持仓却令2023 CAGR下降3.92pp。HK hybrid中窗仅+0.17/-0.11pp，停止比例扩参；下一轮A股转Path3阶段归因，HK先实现固定股票集合的配权对照。
- live43/public55榜项与136详情；10项定向测试通过。反思、12路径首命令和四卡五窗指标见docs/research_iteration_20261010.md及results/research/a_share/research_iteration_scorecard_20261010.json。新增配额未达12–18，未用补缺/同步/参照凑数。


### 2026-10-12 策略机制验证

五窗同截止2026-10-09完成A股Path3持有保护参数确认（keep_watch）与HK Path2固定父目标集合base配权新实验（reject），无正式晋级。A3中窗CAGR差-2.62/-2.53pp，2020回撤改善但2023恶化；HK中窗相对entry10仅+0.33/+0.11pp，停止该配权族。Path2精确20-ID补缺后仍缺716/828，正式身份冻结；partial candidate-pass含历史跨池行，不作晋级证据。

反思、十二路径候选/首命令及两市场下一轮股票贡献实现验收见[研究报告](docs/research_iteration_20261012.md)、[五窗scorecard](results/research/a_share/research_iteration_scorecard_20261012.json)与[机制对比图](docs/strategy_mechanism_comparison_20261012.png)。本轮为研究验证，不是新策略发布。


## 2026-10-13 实际执行贡献研究

A3持有保护消融与HK2 entry10/entry11五窗口同截止10/12确认，真实成交/现金/费用重构净NAV最大误差1.42e-15。A3第三轮跨窗防守未改善转archive；HK2仅keep_watch，无正式身份晋级。Path2精确20-ID补缺798→778/828，并过滤跨池排名；12路径、九plan及下一轮事件诊断见 docs/research_iteration_20261013.md。


### 2026-12-30 研究与估值修复

修复周频卫星overlay在无卫星/无评估日时漏期末估值；两策略五窗净NAV审计通过。旧引擎结果与新结果需分版本，正式活跃cohort尚未全量重验。国产AI全组合CNY预算候选虽改善回撤，仍因冻结持仓实际风险超26%判reject；无研究晋级或交易配置替换。详见 [本轮反思与证据](docs/research_iteration_20261230.md)。
