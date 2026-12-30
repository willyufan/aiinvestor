from pathlib import Path
import json,datetime,hashlib
import pandas as pd
from scripts.research_iteration_guard import PATH_FOCUS_ROTATION
from scripts.results_layout import existing_strategy_result_file
R=Path(__file__).resolve().parent;ROOT=R.parents[2];D=ROOT/'results/research/domestic_ai/experiments/20261231_01'
S=json.loads((R/'scorecard.json').read_text());G=json.loads((R/'guard_final.json').read_text());old=json.loads(Path('results/research/iteration_20261230_01/path_inventory.json').read_text());cohort=json.loads((R/'engine_cohort.json').read_text())
now=datetime.datetime.now().astimezone().isoformat()
a=pd.read_csv(R/'path8_company_sensitivity.csv');mid=a[a.year.isin([2020,2023])]
S['scorecards'][0]['company_exclusion_sensitivity']={'companies':int(a.omit.nunique()),'window_pairs':len(a),'min_middle_cagr_delta_pp':float(mid.cagr_delta.min()),'min_middle_dd_delta_pp':float(mid.dd_delta.min()),'min_middle_sharpe_delta':float(mid.sharpe_delta.min()),'stability_breaches':int(((mid.cagr_delta < -3)|(mid.dd_delta < -5)|(mid.sharpe_delta < -.3)).sum()),'execution_risks':json.loads((R/'path8_company_risk.json').read_text()),'interpretation':'全部冻结公司剔除重选对照，不按结果改池；不属于独立OOS'}
checks=[]
for p in (R/'cohort_batch1').glob('*/summary.json'):
 x=json.loads(p.read_text());official=existing_strategy_result_file(x['strategy_base_id'],x['sample_tag'],'summary.json');y=json.loads(official.read_text()) if official.exists() else {}
 checks.append({'strategy_base_id':x['strategy_base_id'],'window':x['sample_tag'],'official_path':str(official),'same_end':x['sample_end']==y.get('sample_end'),'metrics_identical':x['metrics']==y.get('metrics')})
(R/'cohort_official_comparison.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2))
S['engine_cohort']={'active_count':cohort['active_count'],'branch_reachable_count':cohort['susceptible_count'],'audited_requested_ids':len(set(cohort['audited_ids']) & {r['strategy_base_id'] for r in cohort['rows'] if r['susceptible']}),'parent_audit_windows':5,'remaining':len(cohort['remaining_ids']),'official_metrics_match_count':sum(x['same_end'] and x['metrics_identical'] for x in checks),'comparison_count':len(checks)}
S['coverage_final']={k:G['coverage_gate'][k] for k in ['status','blocking_missing_count','warning_missing_count']}
scope=next(s for s in G['coverage_gate']['scopes'] if s['scope_id']=='ashare_path2_candidate_universe')
S['next_coverage_command']=scope['rerun_commands'][0]
S['next_priority']={
 'domestic_ai':{'candidate_id':'wide_corr_25_frozenexec25','reference_ids':['wide_corr_25_totalcny25','wide_corr_25','ref_raw_25'],'finding':'冻结腿预计成交投影解决目标/实际错位；38家公司剔除相对父版均未破稳定性。','task':'冻结实现与参数，先建立12/31之后新数据的研究前向观察；仅在有新完整月份时做同端点重选及实际风险核验。历史四窗不能充作独立OOS。','command':'PYTHONPATH=. AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python results/research/domestic_ai/experiments/20261231_01/risk_total.py wide_corr_25_frozenexec25 wide_corr_25_totalcny25','acceptance':'先复制quality.py/project_execution.py/risk_total.py到新唯一目录，prep冻结新输入，再执行命令对应副本；原目录保留。所有执行点≤26%，预测误差≤1e-10；同窗口同截止同费用，仍按3pp/5pp/0.3护栏。','falsification':'新月份风险超26%、缺矩阵或预测误差超限立即reject；无独立样本前不得promote。','stop_rule':'无新增月份不反复刷新以凑实验；连续三次观察无实质改善archive。不改预算邻值。'},
 'ashare':{'candidate_id':None,'finding':'Path4 risk40中窗回撤代价不可接受，signal30近窗仍负；估值修复分支可达21条，2条请求已审计。','task':'继续精确cohort下一2条；新机制优先最久未跑Path3退出/保护事件联接或Path5冻结篮子来源与成熟度确认，先实现事件联接并以≤1e-6 NAV验收，不恢复hold0或risk40扩参。','command':cohort['next_command'],'acceptance':'cohort净NAV≤1e-6、同12/30指标比较；新候选先实现完整事件字段与PIT/资金回归，再给可执行ID。','falsification':'任何净NAV残差失败停止该cohort比较/晋级；单票解释不算普遍主题优势。','stop_rule':'不继续signal/leader/risk/cap邻值搜索，无新结构证据不注册ID。'},
 'hkconnect':{'candidate_id':None,'finding':'Path1长期与近期方向相反；Path3费用占2020净对数缺口约62.5%，但不能单凭减费解释风险。','task':'优先最久未跑HK4/5/6；HK4先实现固定目标集合的质量/流动性消融，预先冻结股票集合、风险档位与总敞口，再做原/双成本订单和最大贡献公司排除。HK2同集合消融继续排队，不用本轮HK1/3代替。','reproduction_command':next(x['next_replay_command'] for x in old if x['path']=='hkconnect_path4').replace('2026-12-24','2026-12-30'),'acceptance':'实现固定集合验收、signal<execute、NAV≤1e-6；五窗3pp/5pp/0.3护栏，成本/个股/独立样本不全不得晋级。','falsification':'固定集合后收益优势消失则否定选股之外的泛化优势；只费用改善不解释DD则不改阈值。','stop_rule':'停止HK1 exit邻值与HK3频率/缓冲微调，保留历史定义。'}
}
# 日志跨度只作近似工作量，不冒充人工/CPU计时。
def span(name):
 p=R/name;z=p.stat();return max(0,z.st_mtime-z.st_birthtime)
times={'domestic_ai':sum(span(x) for x in ['path8_inputs.log','path8_project.log','path8_reference.log','path8_omit.log','path8_parent_omit.log']), 'ashare':sum(span(x) for x in ['path4.log','cohort_batch1.log']), 'hkconnect':span('hk13.log')}
S['budget']={'log_span_seconds':times,'share_percent':{k:round(v/sum(times.values())*100,2) for k,v in times.items()},'coverage_seconds':span('coverage.log'),'method':'日志跨度求和含并发/缓冲，非CPU/人工精确计时；baseline/export不计实验','target_not_met':True,'week_log_span_seconds':{k:v+dict(domestic_ai=45.9,ashare=1349.4,hkconnect=298.6)[k] for k,v in times.items()},'new_optimization_robustness_target':'40/40/20未达；本轮以机制确认和估值验收为主，人工未分类计时，不伪造实际比例','four_week_review':'2027-01-26'}
cards={c['path']:c for c in S['scorecards']}
decisions={x['path']:x['next_implementation_or_diagnostic'] for x in old}
decisions.update({'domestic_ai_focus':S['next_priority']['domestic_ai']['task']+' '+S['next_priority']['domestic_ai']['stop_rule'],'ashare_path1':'已圈定60个refresh active中21条修复分支可达（17卫星/4组合）；本轮2请求×5窗及1父策略×5窗通过，剩19条分批审计；不能把父策略当新增实验。core_multifactor64/64仅窗口存在，本轮无新增多因子。','ashare_path4':'risk40相对当前signal30 robust在2020/2023 DD恶化36.87/36.68pp，reject；2023净对数优势0.70935中688691/688041合计0.71316，存在明显单票/少票依赖。停止相邻risk/cap/leader调参，改真实主题席位与持仓贡献诊断。signal30近窗-6.72%，进入观察位，不是强稳定winner。','hkconnect_path1':'overlay相对当前双周低波robust，2023 CAGR-3.16pp、DD恶化6.88pp；2026 CAGR-10.51%对10.42%，reject。2026净对数缺口0.19608仅0.00053为费用，否定仅频率费用解释；下一步固定目标集合/敞口再分离选股。','hkconnect_path3':'快主题周频2020 CAGR-3.03pp、DD恶化35.54pp，年换手多约2830pp，reject；费用净对数代价0.11866占总缺口0.18976约62.5%，仍有非费用部分。停止缓冲/频率邻值，先同目标集合双成本完整成交诊断。'})
actual={
'domestic_ai_focus':S['next_priority']['domestic_ai']['command'],
'ashare_path4':'AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market ashare --only-base-ids '+','.join([cards['ashare_path4']['candidate_id'],cards['ashare_path4']['current_winner_or_robust_id']])+' --sample-tags '+','.join(cards['ashare_path4']['windows'])+' --end-date 2026-12-30 --output-dir results/research/iteration_20261231_01/path4',
}
for p in ['hkconnect_path1','hkconnect_path3']:
 c=cards[p];actual[p]='AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market hkconnect --capture-selection --only-strategy-ids '+c['candidate_id']+','+c['current_winner_or_robust_id']+' --sample-tags '+','.join(c['windows'])+' --end-date 2026-12-30 --output-dir results/research/iteration_20261231_01/'+p+'_reproduction'
files={**{'ashare_path'+str(i):p for i,p in enumerate(['path1_plan','path2_plan','path3_plan','path4_emergent_theme_plan','path5_event_knowledge_graph_plan','path6_short_window_return_plan','path7_crash_resilience_plan'],1)},'domestic_ai_focus':'path8_domestic_ai_focus_plan',**{'hkconnect_path'+str(i):'path'+str(i)+'_plan_hkconnect' for i in [1,2,3]},**{'hkconnect_path'+str(i):'hkconnect_strategy_expansion_plan' for i in range(4,9)}}
chunks={};inventory=[]
for item in old:
 p=item['path'];c=cards.get(p);pair=[c['candidate_id'],c['current_winner_or_robust_id']] if c else item['candidate_ids'];done=c is not None
 focus=G.get('rotation',{}).get(p,{}).get('recommended_focus','frozen_execution_oos' if p=='domestic_ai_focus' else 'defensive_sleeve')
 pool=list(dict.fromkeys([*PATH_FOCUS_ROTATION.get(p,[]),focus]))
 replay=actual.get(p,item['next_replay_command'].replace('2026-12-24','2026-12-30').replace('2026-12-28','2026-12-30'))
 if p=='ashare_path2':replay=S['next_coverage_command']
 if p=='ashare_path1':replay=cohort['next_command']
 status='RUN' if done else 'DIAGNOSTIC_ONLY' if p=='ashare_path1' else 'NOT RUN'
 reason='' if done else '本轮保留三线探索与最久未跑Path4/HK1/3，未为本路径分配新增机制订单；A1 cohort/Path2补缺不计探索。'
 row={**item,'status':status,'candidate_ids':pair,'last_confirmed_experiment_date':'2026-12-31' if done else item['last_confirmed_experiment_date'],'focus':focus,'reason':reason,'next_replay_command':replay,'next_implementation_or_diagnostic':decisions[p],'result':c['outcome'] if c else 'NOT RUN','restore_command_is_new_experiment':False}
 row['days_since']=(datetime.date(2026,12,31)-datetime.date.fromisoformat(row['last_confirmed_experiment_date'])).days;inventory.append(row)
 result=(f"`{pair[0]}` **{c['outcome']}**；同窗口scorecard含CAGR/Sharpe/MaxDD/turnover及差值。" if c else '**NOT RUN**；'+reason)
 text=f'\n## 2026-12-31 本轮记录 · {p}\n\n### 上一轮候选与结果摘要\n\n{result} 本轮兑现/调整：{decisions[p]}\n\n### 本轮候选 ID 与命令\n\n候选/参照：`{pair[0]}`、`{pair[1]}`。以下为'+('真实隔离实验' if done else '恢复/诊断命令，不计新增实验')+f'；复现前改用新唯一output-dir，保留本轮快照。\n\n```sh\n{replay}\n```\n\n### 下一轮 focus 提示\n\n`{focus}`：{decisions[p]} 先固定截止/窗口/成本/可见性，再验证；CAGR损失>3pp、DD恶化>5pp或Sharpe下降>0.3不得晋级。未实现机制先实现PIT/同目标集合/资金/NAV验收，不创建虚构可执行ID。无独立OOS/成本/容量证据最多keep_watch；连续三轮无信息增量停止邻值扩参。\n\n### Focus 候选池\n\n'
 for f in pool:text+=f'- `{f}`：`{pair[0]}`、`{pair[1]}`；固定此二者做该focus的机制诊断，非新增相邻参数授权。\n'
 text+='\n完整证据：`results/research/iteration_20261231_01/scorecard.json`、`path_inventory.json`。无新增active/evict/archive；reject停止同形搜索并保留历史定义。\n'
 chunks.setdefault(files[p],[]).append(text)
for file,parts in chunks.items():
 p=ROOT/'docs'/(file+'.md');text=p.read_text();marker='\n## 2026-12-31 本轮记录';text=text.split(marker)[0];p.write_text(text+''.join(parts))
(R/'path_inventory.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2)+'\n');S['path_inventory']=inventory
S['export_validation']=json.loads((R/'export_validation.json').read_text());S['recorded_at']=now
(R/'scorecard.json').write_text(json.dumps(S,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
print('十二计划',len(chunks),'十六路径',len(inventory),'逾期',sum(x['days_since']>7 for x in inventory),'预算',S['budget']['share_percent'],'cohort',S['engine_cohort'])
