"""追加十二计划与十六路径，保留宪法及既有内容。"""
from pathlib import Path
import json,datetime
import pandas as pd
from scripts.research_iteration_guard import PATH_FOCUS_ROTATION
R=Path(__file__).resolve().parent;ROOT=R.parents[2];S=json.loads((R/'scorecard.json').read_text());G=json.loads((R/'guard_final.json').read_text());old=json.loads((R.parent/'iteration_20261231_01/path_inventory.json').read_text())
S['coverage_initial']={k:json.loads((R/'guard_initial.json').read_text())['coverage_gate'][k] for k in ['status','blocking_missing_count','warning_missing_count']}
S['coverage_final']={k:G['coverage_gate'][k] for k in ['status','blocking_missing_count','warning_missing_count']}
scope=next(x for x in G['coverage_gate']['scopes'] if x['scope_id']=='ashare_path2_candidate_universe');first=scope['rerun_commands'][0];S['next_coverage_command']='AIINVESTOR_FORCE_OFFLINE=1 '+first.split('--only-base-ids ')[0]+'--only-base-ids '+first.split('--only-base-ids ')[1].split(',')[0]+' --end-date 2026-12-31'
cohort=json.loads((R.parent/'iteration_20261231_01/engine_cohort.json').read_text());audits=json.loads((R/'cohort_batch2/contribution_audit.json').read_text());audited={k.rsplit('__since_',1)[0] for k in audits};remaining=[x for x in cohort['remaining_ids'] if x not in audited]
S['engine_cohort']={'active_count':cohort['active_count'],'branch_reachable':cohort['susceptible_count'],'new_requested_ids':cohort['remaining_ids'][:2],'new_requested_windows':10,'automatic_parent_windows':10,'remaining_ids':remaining,'remaining_count':len(remaining),'max_nav_error':S['nav_audit']['cohort_batch2']['max_error'],'no_claim_all_official_repaired':True}
cohortcmd='AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market ashare --only-base-ids '+','.join(remaining[:2])+' --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-31 --output-dir results/research/iteration_20270102_01/cohort_batch3'
S['next_cohort_command']=cohortcmd
S['export_validation']=json.loads((R/'export_validation.json').read_text());S['weighted_sync']={'formal_role_changes':False,'changed_metrics':json.loads((R/'weighted_sync_diff.json').read_text()),'applied':True,'hk_artifact_identical':True,'registry_identical':True}
S['kb_web']={'new_calls':0,'actual_credits':0,'reason':'无新字段假设，复用现有缓存信息；不重复1.58%覆盖失败pilot。','snapshots_searched':['data_cache/kb_web/snapshots/query_earnings_revision']}
S['next_priority']={
'domestic_ai':{'candidate_id':'wide_corr_25_frozenexec25','reference_ids':['wide_corr_25_totalcny25','wide_corr_25','ref_raw_25'],'finding':'执行点估计25%不是未来26%硬上限，最坏未来波动67.50%、冻结成交权重仍64.45%；投影与total父版未来分布近乎相同。','implementation_task':'先在冻结成交权重下，用信号日前已知的历史市场压力期重估协方差，分别报告个股波动/相关性压力与可行风险，不改变权重；只做一次预登记模型诊断，不注册邻值候选。实现signal_date切片、未来数据禁止、方差可加总及空持仓验收后，再对四窗/当前强参照比较。','new_candidate_id':None,'command':None,'existing_evidence_command':'PYTHONPATH=. .venv/bin/python results/research/iteration_20270101_01/path8_risk_decomposition.py','expected':'识别历史估计对共同冲击的低估，未验证时不声称替代风险模型优越。','falsification':'若风险低估无法由可见历史压力诊断分层，不引入新的择时/预算调整。','stop_rule':'不扫预算/回看窗口/收缩邻值；真实前向等待12/31信号之后首个执行与完整20日，不把历史切片叫独立OOS。'},
'ashare':{'candidate_id':None,'reference_ids':next(x for x in old if x['path']=='ashare_path3')['candidate_ids'],'finding':'Path5同敞口次日入场60日-7.96%，持续性否定；A2/A3仍逾7天，A1估值审计剩17条。','implementation_task':'优先Path3退出/保护事件联接：冻结已归档hold0与当前正式robust，按真实净账户共有股票权重、保护状态、退出事件与收益贡献联接。先实现可加总与NAV≤1e-6、signal<execute；归档ID仅诊断、不恢复active，再以五窗做一次退出保护机制确认。','command':None,'cohort_command':cohortcmd,'coverage_command':S['next_coverage_command'],'expected':'区分退出保护/股票暴露/成本，不能用调hold邻值代替解释。','falsification':'联接不完整或NAV误差>1e-6即NOT RUN；无法区别退出与股票选择则停止因果解释。','stop_rule':'不继续电网事件weight/horizon邻值，不补事后成员。Path2覆盖未齐最多keep_watch，后续在现有独立growth_elastic中先做中周期机制确认而不等828全清。'},
'hkconnect':{'candidate_id':None,'reference_ids':['hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair','hkconnect_path5_pullback_continuation_monthly_smoke'],'finding':'HK5原目标已等权，无效消融不计探索；HK4近窗改善但中窗DD不支持，HK6混合回撤与高换手否定联合假设。','implementation_task':'最高优先仍逾期HK5真实失败突破退出联接。冻结当前v35和smoke，先用已有capture-selection把signal分位/entry/exit与随后5/10/20日收益、净股票贡献联接，检验质量确认是否只延迟入场而错过上涨。先实现无未来信号、同执行日期/数据截止/费用、NAV与贡献可加总，再做五窗一次确认；HK2同集合任务继续待办。','command':None,'existing_input_command':'AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --capture-selection --only-strategy-ids hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair,hkconnect_path5_pullback_continuation_monthly_smoke --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-31 --output-dir results/research/iteration_20270102_01/hk5_inputs','expected':'分清确认延迟和选股，不再做等权混合比例。','falsification':'若收益来自不同股票/敞口而非退出联接，保持无法判断，不声称入场/退出因果。','stop_rule':'停止HK4/6等权比例扩参，HK5 noop归档研究定义，正式弱robust仅观察位。'}
}
# 同周执行日志跨度代理，另列目标，不能当人工/CPU时间。
def span(name):
 p=R/name;st=p.stat();return max(0,st.st_mtime-st.st_birthtime)
times={'domestic_ai':sum(span(n) for n in ['path8_inputs.log','path8_project.log','path8_reference.log','path8_instrumentation.log','path8_reference_instrumentation.log','path8_calibration.log','path8_risk_decomposition.log']), 'ashare':sum(span(n) for n in ['cohort_batch2.log','event_nextclose.log']), 'hkconnect':sum(span(n) for n in ['hk_fixedset_original.log','hk_fixedset_double.log'])}
week=times.copy()
for day in ['20261229','20261230','20261231']:
 x=json.loads((R.parent/f'iteration_{day}_01/scorecard.json').read_text()).get('budget',{})
 t=x.get('log_span_seconds',x.get('seconds',{}))
 for k in week:week[k]+=float(t.get(k,0))
coverage=span('coverage.log')+span('public_dependency.log')
S['budget']={'log_span_seconds':times,'share_percent':{k:round(v/sum(times.values())*100,2) for k,v in times.items()},'week_log_span_seconds':week,'week_share_percent':{k:round(v/sum(week.values())*100,2) for k,v in week.items()},'coverage_and_dependency_seconds':coverage,'coverage_fraction_of_run_walltime':None,'research_line_targets':'50/25/25','activity_targets':'新机制40/优化40/稳健性20','classification_counts':{'new_mechanism':2,'new_hypothesis_confirmation':2,'diagnostic_no_intervention':1},'method':'日志跨度含并发/缓存准备/缓冲，不是CPU或人工时间；先单列实现设计未计时，不能按候选数量伪造时间达标；三线与40/40/20均未证实达到目标。','four_week_review':'2027-01-26'}
files={**{'ashare_path'+str(i):p for i,p in enumerate(['path1_plan','path2_plan','path3_plan','path4_emergent_theme_plan','path5_event_knowledge_graph_plan','path6_short_window_return_plan','path7_crash_resilience_plan'],1)},'domestic_ai_focus':'path8_domestic_ai_focus_plan',**{'hkconnect_path'+str(i):'path'+str(i)+'_plan_hkconnect' for i in [1,2,3]},**{'hkconnect_path'+str(i):'hkconnect_strategy_expansion_plan' for i in range(4,9)}}
cards={c['path']:c for c in S['scorecards']};decisions={x['path']:x['next_implementation_or_diagnostic'] for x in old}
decisions.update({'domestic_ai_focus':S['next_priority']['domestic_ai']['implementation_task'],'ashare_path1':'本轮下一2条cohort及2合法父各五窗净NAV通过；累计4条明确请求、剩17条，保持精确批次，不称已全部统一。core_multifactor代码实际64/64存在，本轮无新增多因子实验，停止shape扩参。','ashare_path2':'仅首ID四窗补缺，810→809/828；candidate-pass只是诊断。未用coverage代替中周期新机制，下一轮应从独立growth_elastic冻结一个当前强参照做机制确认，仍不得晋级。','ashare_path3':S['next_priority']['ashare']['implementation_task'],'ashare_path5':'次日/同敞口扣费20/40/60日+1.926/-2.592/-7.960%，持续性reject；参照600183.SH涨停不可买，比较NOT RUN，不移除该股或追延成交。不再扫权重/持有期。','hkconnect_path4':'固定集合等权中窗CAGR仅+0.131/+0.110pp，2023 DD恶化1.032pp；2026+4.379pp仅keep_watch，未支持2pp防守门槛。不扫配权混合比例。','hkconnect_path5':S['next_priority']['hkconnect']['implementation_task'],'hkconnect_path6':'固定集合等权2020 DD改善1.715pp，2023恶化0.649pp，2026收益-1.158pp且换手高，reject；停止等权比例搜索。'})
actual={
'domestic_ai_focus':'PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/domestic_ai/experiments/20270101_01/risk_total.py wide_corr_25_frozenexec25 wide_corr_25_totalcny25\n.venv/bin/python results/research/iteration_20270101_01/path8_calibration.py\nPYTHONPATH=. .venv/bin/python results/research/iteration_20270101_01/path8_risk_decomposition.py',
'ashare_path1':cohortcmd.replace('iteration_20270102_01/cohort_batch3','iteration_20270101_01/cohort_batch2').replace(','.join(remaining[:2]),','.join(cohort['remaining_ids'][:2])),
'ashare_path2':json.loads((R/'coverage_command.json').read_text())['command'],
'ashare_path5':'PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270101_01/event_nextclose.py',
**{f'hkconnect_path{i}':'PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270101_01/hk_fixedset.py original\nPYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/iteration_20270101_01/hk_fixedset.py double' for i in [4,5,6]}}
chunks={};inventory=[]
for item in old:
 p=item['path'];c=cards.get(p);valid=c is not None and c.get('counts_as_new_experiment',True)
 pair=[c['candidate_id'],c['current_winner_or_robust_id']] if c else item['candidate_ids']
 status='RUN' if valid else 'DIAGNOSTIC_NOOP' if c else 'DIAGNOSTIC_ONLY' if p=='ashare_path1' else 'COVERAGE_ONLY' if p=='ashare_path2' else 'NOT RUN'
 last='2027-01-01' if valid else item['last_confirmed_experiment_date'];days=(datetime.date(2027,1,1)-datetime.date.fromisoformat(last)).days
 focus=G.get('rotation',{}).get(p,{}).get('recommended_focus','risk_calibration' if p=='domestic_ai_focus' else 'defensive_sleeve')
 pool=list(dict.fromkeys([*PATH_FOCUS_ROTATION.get(p,[]),focus]))
 command=actual.get(p,item['next_replay_command'].replace('2026-12-30','2026-12-31').replace('2026-12-24','2026-12-31').replace('2026-12-28','2026-12-31'))
 reason='' if valid else '固定集合等权未形成有效权重干预，不计新策略实验。' if c else '仅估值审计，不计探索。' if p=='ashare_path1' else '仅增量补缺/candidate-pass，不计探索。' if p=='ashare_path2' else '本轮预算用于国产AI风险校准、A5事件与HK4/6配权结构，未实现该路径新机制；保留下一实现任务，不以同步充数。'
 row={**item,'status':status,'result':c['outcome'] if c else status,'candidate_ids':pair,'last_confirmed_experiment_date':last,'days_since':days,'focus':focus,'reason':reason,'actual_run_command':actual.get(p),'next_replay_command':command,'next_implementation_or_diagnostic':decisions[p],'restore_command_is_new_experiment':False,'no_promotion':True}
 inventory.append(row)
 result=c.get('reason',c.get('hypothesis_result','')) if c else reason
 text=f'\n## 2027-01-01 本轮记录 · {p} · 20270101_01\n\n### 上一轮候选与结果摘要\n\n上轮状态{item["status"]}，最后有效实跑{item["last_confirmed_experiment_date"]}。本轮 **{status} / {row["result"]}**。{result} 原始数据、scorecard及相对上轮调整见本轮报告；历史定义不删除。\n\n### 本轮候选 ID 与命令\n\n候选/参照：`{pair[0]}`、`{pair[1]}`。'+('本轮真实隔离实跑。' if valid else '下列为本轮诊断/补缺或未运行的恢复输入命令，不充作探索。')+'复现前复制本轮脚本及冻结配置至新的唯一运行目录并调整输出路径，不覆盖冻结证据。HK新ID仅在隔离runner内存注册，不能直接传正式backtest入口。\n\n```sh\n'+command+'\n```\n\n### 下一轮 focus 提示\n\n`'+focus+'`：'+decisions[p]+' 未实现候选先完成实现和验收，candidate_id=null，不编造命令。2020/2023 CAGR损失>3pp、DD恶化>5pp或Sharpe损失>0.3即禁止晋级；新机制的预登记支持条件未达到也不算支持。缺独立OOS/完整费用/容量最多观察，连续3轮无实质改善停止相邻扩参。\n\n### Focus 候选池\n\n'
 # 不把已归档noop继续放进待探索池。
 poolpair=item['candidate_ids'] if p=='hkconnect_path5' else pair
 for f in pool:text+=f'- `{f}`：`{poolpair[0]}`、`{poolpair[1]}`；以此二者做明确机制诊断/参照，不授权邻值扫参。\n'
 text+='\n证据：`results/research/iteration_20270101_01/scorecard.json`、`path_inventory.json`、`docs/research_iteration_20270101.md`。正式active/evict/archive新增均0；HK5无效干预仅归档本轮研究定义，不改正式弱观察位。\n'
 chunks.setdefault(files[p],[]).append(text)
for file,parts in chunks.items():
 p=ROOT/'docs'/(file+'.md');text=p.read_text();assert '2027-01-01 本轮记录' not in text
 p.write_text(text+''.join(parts))
(R/'path_inventory.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2)+'\n');S['path_inventory']=inventory
S['plan_validation']={'documents':len(chunks),'paths':len(inventory),'overdue_paths':[x['path'] for x in inventory if x['days_since']>7],'four_sections_per_path':True,'focus_pools_include_guard':True}
S['recorded_at']=datetime.datetime.now().astimezone().isoformat();(R/'scorecard.json').write_text(json.dumps(S,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
print('十二plan',len(chunks),'十六path',len(inventory),'逾期',S['plan_validation']['overdue_paths'],'日志跨度比例',S['budget']['share_percent'])
