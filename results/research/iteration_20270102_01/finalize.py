"""持久化三线证据、十六路径巡检、十二计划与研究决策。"""
from pathlib import Path
import sys,json,datetime,hashlib,subprocess
import pandas as pd
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT))
R=Path(__file__).resolve().parent;RUN=R.name.replace('iteration_','');DAY='2027-01-02';ASOF='2026-12-31'
load=lambda p:json.loads(Path(p).read_text())
write=lambda p,x:Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
old=load(R.parent/'iteration_20270101_01/scorecard.json');G=load(ROOT/'results/research/a_share/research_iteration_report.json')
M=['cagr','sharpe_ratio','max_drawdown','average_annual_turnover'];W=['since_2017_01','since_2020_01','since_2023_01','since_2025_01','since_2026_01']
def metrics(folder,sid):return {w:{k:float(load(folder/(sid+'__'+w)/'summary.json')['metrics'][k]) for k in M} for w in W}
def card(path,cid,rid,c,r,h):
    delta={w:{k:c[w][k]-r[w][k] for k in M} for w in c}
    breaches=[{'window':w,'metric':k,'delta':delta[w][k],'floor':floor} for w in ['since_2020_01','since_2023_01'] if w in delta for k,floor in [('cagr',-.03),('max_drawdown',-.05),('sharpe_ratio',-.3)] if delta[w][k]<floor]
    return dict(path=path,candidate_id=cid,current_winner_or_robust_id=rid,windows=list(c),candidate_metrics=c,current_winner_or_robust_metrics=r,delta=delta,stability_breaches=breaches,hypothesis=h,experiment_kind='new_hypothesis_confirmation',affects_official_winners=False)
stress=load(R/'path8_stress.json');err=load(R/'path8_error_diagnosis.json')
pc=old['scorecards'][0]
p8=card('domestic_ai_focus',pc['candidate_id'],pc['current_winner_or_robust_id'],pc['candidate_metrics'],pc['current_winner_or_robust_metrics'],'冻结执行权重，以信号前750日市场最差20日压力矩阵诊断后20日风险；非重叠召回+10pp且误报增幅≤20pp，2023后方向一致。')
p8.update(outcome='keep_watch',hypothesis_outcome='reject',diagnostic_model_id='past750_worst_market20_covariance',hypothesis_result='压力矩阵召回提高但误报远超20pp，连续风险MAE恶化，不接入择时、不扫窗口/预算。冻结交易策略仍keep_watch。',risk_calibration=stress,error_diagnosis=err,metric_provenance='权重/订单未改变，沿用同冻结12/31账户指标；本轮新计算是PIT压力模型，不冒充新的交易回测。',window_gaps={'since_2017_01':'该路径2020起；不制造2017历史'},independent_oos=False)
a=load(R/'ashare_exit/diagnostic.json');h=load(R/'hkconnect_exit/diagnostic.json')
ac=card('ashare_path3',a['ids'][1],a['ids'][0],metrics(R/'ashare_exit',a['ids'][1]),metrics(R/'ashare_exit',a['ids'][0]),'固定hold0与hold6真实净账户及退出/保护状态，检验持有保护是否通过少卖后反弹改善中窗DD≥2pp且CAGR损失≤3pp、Sharpe损失≤0.3；归档ID仅诊断。')
ac.update(outcome='archive',hypothesis_outcome='reject',diagnostic=a,reason='否定持有保护各中窗DD均改善2pp的联合假设：hold6在2020回撤较hold0深6.22pp、2023改善4.50pp，保护后20日收益+3.08%/-0.94%，阶段混合；2026保护后-4.28%。hold0维持既有archive，不恢复active。无法由不同股票/敞口识别单独退出因果。')
hc=card('hkconnect_path5',h['ids'][1],h['ids'][0],metrics(R/'hkconnect_exit',h['ids'][1]),metrics(R/'hkconnect_exit',h['ids'][0]),'质量确认版v35相对smoke应在2020/2023将执行后20日负收益入场比例降低至少10pp且不破稳定护栏；先辨认是否只是敞口防守。')
hc.update(outcome='reject' if hc['stability_breaches'] else 'keep_watch',hypothesis_outcome='reject',diagnostic=h,reason='v35失败入场比例未稳定下降10pp；smoke的中窗DD恶化触护栏。v35更低DD不能证明质量确认有效，两个配置还同时改变敞口、只数、cap和买卖阈值。正式v35仍为观察位，不是强稳定winner。',cost_limitations='现有HK引擎仅佣金，缺印花税/冲击；本轮未做双费用/容量/贡献最大公司剔除和独立OOS，禁止promote。')
cards=[p8,ac,hc]
next_priority={
 'domestic_ai':{'candidate_id':None,'reference_ids':['wide_corr_25_frozenexec25','wide_corr_25_totalcny25','wide_corr_25','ref_raw_25'],'finding':'最差市场压力段包络的误报64.3%，MAE由6.09pp升10.999pp；18个误报段未来个股波动与相关性变化平均均为负，不能把旧压力当未来风险预测。',
 'implementation_task':'停止该压力包络预测方向。下一次只做对称风险误差归因确认：同冻结四策略和实际成交，固定先波动后相关及反向顺序各做一遍，报告顺序敏感性及均分交互项；先验方差可加总≤1e-10、零方差/空仓和未来注入负例，不改权重/信号，不注册交易ID。独立前向等待12/31信号真实执行及完整20日。',
 'command':None,'existing_input_command':'PYTHONPATH=. .venv/bin/python results/research/iteration_20270102_01/path8_error_diagnosis.py','expected':'辨认本轮“波动与相关性”描述是否依赖分解顺序，不为误报模型调参。','falsification':'两种顺序对主要误差来源给出相反结论时，不发布单一归因结论；任何未来泄漏或残差>1e-10即NOT RUN。','stop_rule':'不扫750/20邻值、风险预算或收缩率；没有真实新月份不重复策略回放充实验。'},
 'ashare':{'candidate_id':None,'reference_ids':['core_explore_80_20_equal_weight_winner_core__aggr_03_97_prom3_liqmom_signal_mom61_20261009','core_explore_80_20_equal_weight_winner_core__aggr_03_97_prom3_core_6_1_liqmom_elastic_biweekly_risk20_exit40_cap14_cost_guard_v63_underrepresented_lowturn'],
 'finding':'本轮兑现逾期A3退出保护联接，hold0归档不复活；Path2仍最久未跑，coverage不能无限替代独立growth_elastic研究。',
 'implementation_task':'下一轮优先Path2既有v63与mom61信号消融的真实成交/阶段/个股贡献确认，先验两者除promotion_signal_mode外参数和alpha_pool一致，若不一致先隔离对齐且不编造新ID。A1 cohort第三批保留待办，不能声称余17条已统一。',
 'command':'AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market ashare --only-base-ids core_explore_80_20_equal_weight_winner_core__aggr_03_97_prom3_liqmom_signal_mom61_20261009,core_explore_80_20_equal_weight_winner_core__aggr_03_97_prom3_core_6_1_liqmom_elastic_biweekly_risk20_exit40_cap14_cost_guard_v63_underrepresented_lowturn --sample-tags '+','.join(W)+' --end-date 2026-12-31 --output-dir results/research/iteration_20270103_01/path2_signal_inputs',
 'expected':'区分独立growth_elastic排序信号的中周期收益、风险与费用，不借Path4结果。','falsification':'中窗CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即reject；若只单票/单阶段改善不支持泛化。','stop_rule':'coverage缺口未齐最多keep_watch；不调hold/exit邻值，不恢复hold0，不全量扫描。'},
 'hkconnect':{'candidate_id':None,'reference_ids':h['ids'],
 'finding':'v35的中窗低DD伴随显著股票敞口收缩；2023失败入场更高，当前跨配置比较不能识别确认延迟。',
 'implementation_task':'停止“质量确认已有效”叙述。先实现v35保留全部信号分数/资格池/风险档位/cap/费用，仅取消选股保留状态的结构消融；真实当前持仓仍送交易引擎，不能把组合清空。预跑确认目标确有变化、无未来信息、NAV≤1e-6，再内存注册研究ID做五窗/双成本一次验证。此结构尚未实现，不给虚构ID命令。',
 'command':None,'existing_input_command':'PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270102_01/exit_diagnostic.py hkconnect',
 'expected':'独立检验保留状态是否产生卖后反弹，避免同时变更六个参数。','falsification':'目标无实际改变则noop/不计探索；中窗护栏或任一关键事件联接失败不晋级。','stop_rule':'不扫entry/exit阈值或等权比例，保留HK2同目标集合待办。'}}
files={**{'ashare_path'+str(i):p for i,p in enumerate(['path1_plan','path2_plan','path3_plan','path4_emergent_theme_plan','path5_event_knowledge_graph_plan','path6_short_window_return_plan','path7_crash_resilience_plan'],1)},'domestic_ai_focus':'path8_domestic_ai_focus_plan',**{'hkconnect_path'+str(i):'path'+str(i)+'_plan_hkconnect' for i in [1,2,3]},**{'hkconnect_path'+str(i):'hkconnect_strategy_expansion_plan' for i in range(4,9)}}
from scripts.research_iteration_guard import PATH_FOCUS_ROTATION
cardmap={x['path']:x for x in cards};inventory=[];chunks={}
actual={'domestic_ai_focus':'PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270102_01/path8_stress.py\nPYTHONPATH=. .venv/bin/python results/research/iteration_20270102_01/path8_error_diagnosis.py','ashare_path3':'PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270102_01/exit_diagnostic.py ashare','hkconnect_path5':'PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270102_01/exit_diagnostic.py hkconnect','ashare_path2':'AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python backtest_marketcap_etf.py --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01 --only-base-ids core_explore_60_40_equal_weight_winner_core__aggr_01_99_prom1_core_6_1_cash_off_and_cap100 --end-date 2026-12-31'}
for item in old['path_inventory']:
    path=item['path'];c=cardmap.get(path);valid=c is not None
    status='RUN' if valid else 'COVERAGE_ONLY' if path=='ashare_path2' else 'NOT RUN'
    last=DAY if valid else item['last_confirmed_experiment_date'];days=(datetime.date.fromisoformat(DAY)-datetime.date.fromisoformat(last)).days
    focus=G['rotation'].get(path,{}).get('recommended_focus','risk_error_decomposition' if path=='domestic_ai_focus' else 'defensive_sleeve')
    pair=[c['candidate_id'],c['current_winner_or_robust_id']] if c else item['candidate_ids']
    decision=next_priority['domestic_ai' if path=='domestic_ai_focus' else 'ashare' if path=='ashare_path2' else 'hkconnect']['implementation_task'] if path in ['domestic_ai_focus','ashare_path2','hkconnect_path5'] else 'hold0仍archive。已完成退出保护联接；只保留描述性归因，停止hold邻值。下次需同一信号目标下局部保护反事实验收，尚未实现不注册。' if path=='ashare_path3' else item['next_implementation_or_diagnostic']
    reason='' if valid else '本轮优先三线新假设与逾期A3/HK5联接；未分配新机制回测，既有方向维持停止/待实现，不能用同步/旧窗口充配额。'
    if path=='ashare_path1':decision='A1 cohort第三批未做，保留17条明确请求；本轮core_multifactor实际64/64方向定义仍在，无新增多因子实跑，不以guard覆盖充探索。'
    command=actual.get(path,item['next_replay_command'])
    if path=='ashare_path1':command=old['next_priority']['ashare']['cohort_command']
    if not valid and path!='ashare_path2':command=command.replace('iteration_20270101_01','iteration_20270103_01').replace('iteration_20270102_01/cohort_batch3','iteration_20270103_01/cohort_batch3')
    row={**item,'status':status,'result':c['outcome'] if c else status,'candidate_ids':pair,'last_confirmed_experiment_date':last,'days_since':days,'focus':focus,'reason':reason,'actual_run_command':actual.get(path),'next_replay_command':command,'next_implementation_or_diagnostic':decision,'restore_command_is_new_experiment':False,'no_promotion':True}
    inventory.append(row)
    previous=f"上轮候选/参照`{item['candidate_ids'][0]}` / `{item['candidate_ids'][1]}`，状态{item['status']}、判定{item['result']}，证据`results/research/iteration_20270101_01/scorecard.json`。"
    result=c.get('hypothesis_result',c.get('reason','')) if c else reason
    text=f'\n## {DAY} 本轮记录 · {path} · {RUN}\n\n### 上一轮候选与结果摘要\n\n{previous} 本轮**{status} / {row["result"]}**。{result} 同截止关键指标与差值见本轮scorecard；未跑不覆盖原结论。\n\n### 本轮候选 ID 与命令\n\n候选/参照：`{pair[0]}`、`{pair[1]}`。以下'+('本轮真实新假设/机制诊断实跑' if valid else '仅补缺或NOT RUN的精确恢复输入，不计新实验')+'；复现前复制runner至新唯一目录并调整输出，保留本轮冻结证据；归档ID仅诊断，不恢复active。\n\n```sh\n'+command+'\n```\n\n### 下一轮 focus 提示\n\n`'+focus+'`：'+decision+' 相比上轮：'+('兑现已承诺的退出/风险诊断，依据结果停止无效预测或扩参。' if valid else '该路径本轮未推进，继续而非假称落实；下一轮按逾期排序。')+' 未实现ID保持null。中窗CAGR下降>3pp、DD恶化>5pp或Sharpe下降>0.3不得promote，独立OOS/费用/容量缺失最多观察。\n\n### Focus 候选池\n\n'
    poolpair=item['candidate_ids'] if path=='domestic_ai_focus' else pair
    for f in dict.fromkeys([*PATH_FOCUS_ROTATION.get(path,[]),focus]):text+=f'- `{f}`：`{poolpair[0]}`、`{poolpair[1]}`；只用于明确机制诊断，不授权邻值扩参。\n'
    text+='\n证据：`results/research/iteration_20270102_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270102.md`。新增正式active/evict/archive均0；旧归档状态保持，历史快照保留。\n'
    chunks.setdefault(files[path],[]).append(text)
for file,parts in chunks.items():
    p=ROOT/'docs'/(file+'.md');t=p.read_text();marker=f'\n## {DAY} 本轮记录'
    # 同日已有内容只能追加；该脚本只生成本run一次。
    assert f'· {RUN}' not in t;p.write_text(t+''.join(parts))
def span(name):
    p=R/name;st=p.stat();return max(0.,st.st_mtime-st.st_birthtime)
times={'domestic_ai':sum(span(n) for n in ['path8_stress.log','path8_error_diagnosis.log','path8_baseline.log']),'ashare':span('ashare_exit.log')+span('ashare_exit_first_attempt.log'),'hkconnect':span('hkconnect_exit.log')+span('hkconnect_exit_first_attempt.log')}
week=times.copy()
for day in ['20261230','20261231','20270101']:
    s=load(R.parent/f'iteration_{day}_01/scorecard.json').get('budget',{});t=s.get('log_span_seconds',s.get('process_log_seconds',{}))
    for k in week:week[k]+=float(t.get(k,0))
elapsed=(datetime.datetime.now().astimezone()-datetime.datetime.fromisoformat(load(R/'started.json')['started_at'])).total_seconds()
budget=dict(log_span_seconds=times,share_percent={k:round(v/sum(times.values())*100,2) for k,v in times.items()},week_log_span_seconds=week,week_share_percent={k:round(v/sum(week.values())*100,2) for k,v in week.items()},coverage_seconds=span('coverage.log'),publication_dependency_seconds=span('public_dependency.log'),coverage_fraction_of_walltime=span('coverage.log')/elapsed,combined_maintenance_fraction_of_walltime=(span('coverage.log')+span('public_dependency.log'))/elapsed,elapsed_wall_seconds=elapsed,research_line_targets='50/25/25',activity_targets='新机制40/优化40/稳健性20',four_week_review='2027-01-26',activity_actual='本轮3项均为新假设确认/机制诊断；人工设计/实现未分类计时，不能用数量声称40/40/20达标。',method='日志跨度含缓存准备/等待/并发，不是人工或CPU时间；国产AI基线是维护不计新实验，单列包含关系。人工研究未分线精确计时，50/25/25未证实达标。',week_missing_days=['2026-12-29'],weekly_is_partial=True)
import backtest_marketcap_etf as e
direction=set(e.PATH1_FAST_PASS_DIRECTION_GROUPS['core_multifactor']);fast=set(e.PATH1_FAST_PASS_VARIANT_IDS)
codeaudit=dict(core_multifactor_direction_variant_count=len(direction),core_multifactor_fast_pass_intersection_count=len(direction&fast),path4_base_count=len(e.PATH4_THEME_DISCOVERY_BASE_IDS),path4_variant_count=len(e.PATH4_THEME_DISCOVERY_VARIANT_IDS),path4_path2_variant_intersection=sorted(set(e.PATH4_THEME_DISCOVERY_VARIANT_IDS)&set(e.PATH2_SCAN_VARIANT_IDS)))
nav={name:load(R/name/'contribution_audit.json') for name in ['ashare_exit','hkconnect_exit']}
S=dict(run_id=RUN,as_of=ASOF,recorded_at=datetime.datetime.now().astimezone().isoformat(),scorecards=cards,promotion_count=0,official_active_added=0,official_evicted=0,official_archived=0,coverage_initial=load(R/'guard_initial.json')['coverage_gate']['blocking_missing_count'],coverage_final=G['coverage_gate']['blocking_missing_count'],next_priority=next_priority,path_inventory=inventory,budget=budget,code_scope_audit=codeaudit,nav_audit={'windows':sum(map(len,nav.values())),'max_error':max(v['max_absolute_error'] for a in nav.values() for v in a.values()),'scope':{n:load(R/n/'run_scope_audit.json') for n in nav}},event_link_validation=load(R/'event_link_validation.json'),kb_web={'calls':0,'credits':0,'reason':'已读集成说明并查既有盈利修订快照；无本轮可证伪外部字段假设，不重复1.58%覆盖失败pilot，不倒填历史。'},export_validation=load(R/'export_validation.json'),plan_validation={'documents':len(chunks),'paths':len(inventory),'overdue_paths':[x['path'] for x in inventory if x['days_since']>7],'four_sections_per_path':True},opening_commitment_review={'domestic_ai':'已做PIT历史压力协方差、方差重构、未来注入负例；独立前向未发生。','ashare':'已做逾期A3退出保护联接，A1 cohort第三批未做，Path2仍只有补缺，下一轮优先独立中周期信号确认。','hkconnect':'已做逾期HK5真实失败入场/退出收益联接；HK2同集合未做，停止把v35低DD当质量信号有效。'})
write(R/'path_inventory.json',inventory);write(R/'scorecard.json',S)
# 去重追加14个逐窗实验记录；覆盖/同步无新增实验行。
ledger=ROOT/'results/research/a_share/research_experiments.jsonl';seen={loadline.get('entry_key') for line in ledger.read_text().splitlines() if line for loadline in [json.loads(line)]};entries=[]
for c in cards:
    for w in c['windows']:
        key=hashlib.sha256((RUN+c['path']+c['candidate_id']+w).encode()).hexdigest()[:20]
        if key in seen:continue
        entries.append(dict(entry_key=key,run_id=RUN,recorded_at=S['recorded_at'],as_of=ASOF,candidate_id=c['candidate_id'],path=c['path'],sample_tag=w,source='isolated_new_hypothesis_confirmation',outcome=c['outcome'],hypothesis_outcome=c['hypothesis_outcome'],metrics=c['candidate_metrics'][w],reference_id=c['current_winner_or_robust_id'],hypothesis=c['hypothesis'],scorecard_path=str((R/'scorecard.json').relative_to(ROOT)),counts_as_new_experiment=True,affects_official_winners=False))
with ledger.open('a') as f:
    for x in entries:f.write(json.dumps(x,ensure_ascii=False,allow_nan=False)+'\n')
S['ledger_entries_added']=len(entries);write(R/'scorecard.json',S)
def table(c):
    result=['|窗口|候选CAGR|参照CAGR|CAGR差pp|候选MaxDD|MaxDD差pp|候选Sharpe|Sharpe差|候选换手|换手差pp|','|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for w,m in c['candidate_metrics'].items():
        r=c['current_winner_or_robust_metrics'][w];d=c['delta'][w]
        result.append(f'|{w}|{m["cagr"]:.2%}|{r["cagr"]:.2%}|{d["cagr"]*100:+.3f}|{m["max_drawdown"]:.2%}|{d["max_drawdown"]*100:+.3f}|{m["sharpe_ratio"]:.3f}|{d["sharpe_ratio"]:+.3f}|{m["average_annual_turnover"]:.2%}|{d["average_annual_turnover"]*100:+.3f}|')
    return '\n'.join(result)
text=f'''# {DAY} 三线研究 · {RUN}

## 开轮反思与预登记

首次guard后读取12/30、12/31、1/1最近三轮反思、scorecard、实验账本及十二plan。上轮PIT压力模型、A3退出/保护、HK5真实失败突破联接尚未实现，本轮继续并兑现；A1 cohort第三批与HK2同集合待办未做，原因是三线新假设和逾期路径优先，继续保留。国产AI以风险预测诊断为主，A/H不再相邻扩参。具体问题、选择理由、相对上一轮调整及支持/否定条件见[预登记]({R/'preregistered.md'})。

开局保留14,381个已有dirty/untracked文件哈希；不reset/checkout/clean、不创建或切换worktree。并行周检正在其他目录回测，不中止别人任务；本轮原始缓存12,072文件两次读回无变化后运行独立国产AI基线，基线截止12/31。PIT压力诊断使用上轮已冻结inputs.pkl，另存内容哈希；无联网或模型调用。

三线各1项新增可证伪假设实际运行：国产AI风险模型诊断、A3保护机制确认、HK5失败入场确认；共3张scorecard、14逐窗记录，不把32行基线、补缺、candidate-pass或同步当新实验。无新增交易策略ID、无promote、无正式active/evict/archive改变，hold0保持已有archive。

## 国产AI Path8

冻结`wide_corr_25_frozenexec25`，参照`wide_corr_25_totalcny25`、`wide_corr_25`、`ref_raw_25`。本轮每次实际成交后权重固定，协方差只使用信号日前750日中市场最差20日；不换股、不调权、不调整预算，CNY含HK/FX。压力段持仓行情缺项直接NOT RUN，不填零或事后换段。四策略共317条可对照历史执行，压力估计缺62条（冻结策略19条）；冻结策略未来20日完整可评价64段，非重叠38段。选择性覆盖不能泛化成全样本结果。

非重叠2020窗：26%超限10段，压力包络命中6段（60%），正常28段误报18段（64.29%），未满足误报增加≤20pp条件；2023后召回42.86%、误报46.67%，方向未改善。连续风险MAE从6.091pp恶化到10.999pp。**reject该历史压力预测假设**，冻结策略维持**keep_watch**，不接入择时。基础25%投影天然使26%告警为0，单说召回提升是评价缺陷；必须同时看误报与连续误差。

误报18段中，压力协方差相对当前估计增加方差的波动项均值+0.05648、相关性项+0.02049，但随后真实变化分别-0.01491/-0.00192；11段选用了2020-03-23压力段，压力段年龄中位297.5日。支持“旧广谱压力可能过度保守”的描述性解释，不证明时效因果。分解固定先波动后相关，顺序敏感，下一轮先检验这一评价缺陷，不扫窗口邻值。

空仓=0、未来行情注入不改变估计、原风险重构和方差可加总≤1e-10均通过。以下收益指标来自权重不变的同截止冻结账户，**不是新回测收益**；完整其他强参照/原双费用/公司剔除冻结证据沿用上轮，不冒充本轮压力交易测试。

{table(p8)}

独立基线另行实际运行32行：集中动态/集中静态、池等权静态/动态、ETF/混合等均保存净值和配置。2017不适用，Path8从2020起；12/31新信号之后尚无真实新交易日和完整20日前向，**NOT RUN**。历史PIT切片及重叠窗不是独立OOS，不晋级。

## A股Path1–7

本轮Path3候选`{ac['candidate_id']}`（已归档hold0），强参照`{ac['current_winner_or_robust_id']}`（hold6）。五窗同截止、同费用完整实际净账户，记录保护股票/年龄、entry/exit/retained与后5/10/20日个股标记收益，实际股票贡献/费用可重构净收益差。

{table(ac)}

归档hold0仍**archive**，不因重新诊断恢复active。hold6的2020/2023 CAGR较hold0高2.350/2.606pp，但2020 MaxDD深6.219pp、2023改善4.503pp；2026 CAGR为-4.84%对+13.27%，不能只选一个窗口复活旧候选。保护股票随后20日均值在2020/2023/2026为+3.081%/-0.944%/-4.283%，**否定跨阶段普遍防守联合假设**，不能直接归为保护机制全无价值。2020净对数优势0.14673，股票腿项+0.17112、敞口-0.01783、链接-0.00416、费用-0.00241；2023优势0.09418、费用-0.00050，费用不足以解释主体。当前hold6近窗负收益，**进入观察位，不是强稳定winner**。中窗收益/风险与事件标签共同评价，不能用不同最终股票和敞口直接识别退出因果。逐窗事件和归因在[诊断]({R/'ashare_exit/diagnostic.json'})，原始实际成交/保护联接保存，不用信号权重替代实际权重。

|路径|本轮动作|结果/未跑原因与下一步|
|---|---|---|
|Path1|NOT RUN；A1 cohort第三批未做|仍余17条明确请求；精确恢复命令在inventory，不称引擎cohort已全部统一|
|Path1/core_multifactor|代码实际64方向、fast-pass交集64；无新增实跑|guard覆盖不是研究；停止shape邻值，不能算多因子进步|
|Path2|首个guard ID四窗增量+candidate-pass诊断|缺803→802/828；新增中周期机制NOT RUN，因blocking缺口延后晋级，下一轮最高优先v63/mom61真实贡献确认|
|Path3|hold0/hold6五窗退出保护联接|兑现逾期承诺，归档维持，事件统计与差值见scorecard|
|Path4|NOT RUN|上轮risk40 reject保持，不借A3或事件结果充数，停止risk/cap邻值|
|Path5|NOT RUN|上轮次日同敞口持续性reject保持，参照涨停block不删除股票；不扫事件权重/持有期|
|Path6|NOT RUN|只竞争2025/2026，无新增弱市机制；早窗不算缺口|
|Path7|NOT RUN|质量低波防守腿未实现；现金/脉冲相邻扩参继续停止|

## HK Path1–8

HK5候选`{hc['candidate_id']}`，参照正式robust `{hc['current_winner_or_robust_id']}`。五窗真实净账户、12,779条跨窗口事件行（含重复，不是12,779个独立样本），每个entry/exit逐单联接信号分位/原始诊断、5/10/20日标记收益和实际股票贡献。标记收益是评估标签，从不进入信号，卖后收益不代表一定可成交再买。

{table(hc)}

失败入场（执行后20日个股负收益）比例：v35/smoke在2020为52.00%/55.05%，2023为55.05%/53.74%，2026为67.86%/51.72%，**否定稳定降低10pp假设**。smoke虽有中窗收益优势，却使MaxDD恶化超5pp，**reject**其替换资格。v35近窗仍负收益：**进入观察位，不是强稳定winner**。

2023 v35-smoke净对数差-0.05576，敞口项-0.11024、股票腿+0.00380、链接项+0.04349、费用+0.00718；2026优势+0.16213中敞口+0.08753、股票腿+0.06542、链接+0.00779、费用+0.00138。费用不足以解释中窗收益代价；不同股票/总敞口仍混杂，不能声称确认延迟因果。两个配置实际同时改变risk档位、max_holdings32/14、cap1.2%/13%、买卖阈值，并非仅质量确认。HK引擎费用缺印花税/冲击，无完整成本/容量/最大贡献公司排除/独立OOS，不晋级。

|路径|本轮|决定|
|---|---|---|
|HK1|NOT RUN|旧overlay reject，固定集合/敞口拆分待做|
|HK2|NOT RUN|entry10保持archive，同目标集合待办继续，不扫entry|
|HK3|NOT RUN|快主题reject，停止频率/缓冲邻值|
|HK4|NOT RUN|上轮固定集合等权仅keep_watch；停止混合比例搜索|
|HK5|新假设五窗实跑|失败入场稳定改善否定；保留v35观察，不晋级|
|HK6|NOT RUN|上轮等权防守联合假设reject保持|
|HK7|NOT RUN|旧v7 keep_watch，年度/风险状态归因待做|
|HK8|NOT RUN|仅竞争2025/2026，未做长窗不入跨窗正式赢家|

## 反思与下一轮决策

1. **上轮动作落实**：PIT压力协方差、A3退出/保护、HK5真实失败突破联接已做，分别链接本轮pressure/diagnostic/scorecard；前向新月份NOT RUN，A1 cohort第三批、Path2独立中周期、HK2同集合未做，明确继续。相比上一轮不再停留于承诺，退出联接已有净账户证据；未完成项不取消也不照抄为已执行命令。
2. **认知变化**：国产AI市场最差段不等于持仓未来高风险，误报与MAE否定压力包络预测；A股保护机制必须分开净值整体、保护事件后收益和股票选择，归档候选不因局部事件被复活；HK低回撤可以主要来自低敞口而非更好的入场质量，当前结果未识别延迟因果。无法判断的因果保留未知。
3. **失败与自我检查**：压力缺项是数据覆盖限制，误报过多是模型/阶段匹配失败；Path2是coverage问题，不是信号被否定。首次退出runner因未保留compute_rebalance_trades签名导致KeyError，已用functools.wraps修正、失败日志保留，修正不改策略订单。A/H事件研究有重叠、重复股票、历史静态池幸存者偏差、标记价格非强制成交等限制；可能是敞口或选择造成表观退出效应，最小验证是固定全部信号/风险条件仅去除保留状态。国产AI顺序分解可能混淆波动/相关性归因，下一轮优先双顺序验收。没有把基线告警0、弱参照、短窗爆发或缺完整成本包装成晋级。
4. **停止与改变**：停止最差市场压力包络预测与750/20邻值，继续冻结25/26机制等真实前向；hold0不恢复active，停止hold/entry/exit/等权比例凑变体。HK停止“质量确认已有效”叙述，改单一保留状态结构消融。所有停止保留历史结果，不物理删除。未达到16路径每日实跑，不能用巡检/同步补足配额；本轮3项假设不是新增3个可交易策略。
5. **下一轮最高优先**：国产AI先实现双顺序风险方差分解、交互项均分及负例，验收≤1e-10后同四策略四窗确认，不改预算/择时；A股转逾期Path2 v63/mom61冻结参数/池及五窗贡献确认，coverage未齐不promote；HK先实现冻结v35所有参数仅取消选股保留状态，预跑必须有真实干预、signal<execute、NAV≤1e-6，再内存注册新ID及五窗/双费用。未实现的两个候选ID保持null，完整预期/证伪/停止规则和现有输入命令在scorecard.next_priority，并落实对应plan。

## 覆盖、预算、同步与验收

16路径全量巡检、十二plan每轮四段和所有guard focus至少双候选池完成；逾7天路径见inventory（A3/HK5本轮已补真实研究，不能用估值日刷新其他路径）。初guard缺803而上轮末809的先前6项改善来自其他任务，不冒记本轮；本轮首ID四窗只贡献803→802，最终guard仍block、warning0，其它scope通过。精确next coverage以最终guard为准，禁止全量。

coverage实耗日志跨度{budget['coverage_seconds']:.1f}秒，占本轮当前墙钟{budget['coverage_fraction_of_walltime']:.1%}；额外公开估值依赖{budget['publication_dependency_seconds']:.1f}秒独立列示，两者合计{budget['combined_maintenance_fraction_of_walltime']:.1%}，不把同步算探索。日志代理国产AI/A/H={budget['share_percent']['domestic_ai']:.2f}/{budget['share_percent']['ashare']:.2f}/{budget['share_percent']['hkconnect']:.2f}%，未达到50/25/25；人工实现/研究未精确分线计时，不伪造达标。40/40/20也未证实，周统计只含有数据日期，12/29缺记录，四周复评2027-01-26。

weighted和HK artifacts均隔离重建；正式身份不会因独立实验更换，必要指标同步另行比较。live/public首次隔离实际执行被两等权基础策略2020窗12/28估值阻断，仅补这两个ID/一个窗口后再验，禁止全量live_active建议。最终导出结果和下一过期scope见export_validation；未通过时保留正式发布原件。

20项定向unittest通过；PIT未来注入/空仓/方差验收、A/H共20组净账户NAV重构、逐单entry/exit原始诊断联接、scorecard严格JSON/护栏与plan结构验收留痕。kb-web0调用/0credits，无本轮明确外部字段假设，不重复失败pilot。提交、保护性校验及同步最终状态在收尾追加。

[评分卡]({R/'scorecard.json'}) · [16路径与精确命令]({R/'path_inventory.json'}) · [PIT压力逐执行]({R/'path8_stress_rows.csv'}) · [风险误差诊断]({R/'path8_error_diagnosis.json'}) · [HK事件联接]({R/'hkconnect_exit/diagnostic.json'}) · [导出门禁]({R/'export_validation.json'})。
'''
p=ROOT/'docs/research_iteration_20270102.md';existing=p.read_text() if p.exists() else '';assert f'· {RUN}' not in existing;p.write_text(existing+('\n\n' if existing else '')+text)
print('三张卡、14窗口账本、十二plan、十六路径报告已写入')
