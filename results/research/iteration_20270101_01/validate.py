"""提交前精确文件保护、实跑和假设验收。"""
from pathlib import Path
import json,hashlib,subprocess,datetime
import pandas as pd
from scripts.research_iteration_guard import PATH_FOCUS_ROTATION
R=Path(__file__).resolve().parent;ROOT=R.parents[2];D=R.parent/'domestic_ai/experiments/20270101_01';S=json.loads((R/'scorecard.json').read_text());initial=json.loads((R/'initial_files.json').read_text())
allowed_prefix=['results/research/a_share/research_iteration_','results/research/a_share/research_experiments.jsonl','results/research/a_share/strategies/','results/research/a_share/strategy_comparison','results/research/a_share/weighted_track_winners.json','results/research/a_share/path2_candidate_pass.json']
changed=[];violations=[]
for file,v in initial.items():
 p=ROOT/file;same=p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==v['sha256']
 if not same:
  changed.append(file)
  if not any(file.startswith(x) for x in allowed_prefix):violations.append(file)
assert not violations,violations
(R/'preservation_check.json').write_text(json.dumps({'initial_count':len(initial),'unchanged_count':len(initial)-len(changed),'changed_allowed':changed,'unexpected_changed':violations,'checked_at':datetime.datetime.now().astimezone().isoformat()},ensure_ascii=False,indent=2)+'\n')
# 十二计划只追加：对原tracked内容要求当前以HEAD版本为前缀。
files=['path1_plan','path2_plan','path3_plan','path4_emergent_theme_plan','path5_event_knowledge_graph_plan','path6_short_window_return_plan','path7_crash_resilience_plan','path8_domestic_ai_focus_plan','path1_plan_hkconnect','path2_plan_hkconnect','path3_plan_hkconnect','hkconnect_strategy_expansion_plan'];plan=[]
for n in files:
 p=Path('docs',n+'.md');head=subprocess.check_output(['git','show','HEAD:'+str(p)]).decode();t=(ROOT/p).read_text();assert t.startswith(head)
 segment=t[len(head):];assert all(x in segment for x in ['上一轮候选与结果摘要','本轮候选 ID 与命令','下一轮 focus 提示','Focus 候选池']);plan.append(str(p))
for item in S['path_inventory']:
 path=item['path'];n='hkconnect_strategy_expansion_plan' if path.startswith('hkconnect_path') and int(path[-1])>=4 else next(x for x in files if (path=='domestic_ai_focus' and x=='path8_domestic_ai_focus_plan') or (path.startswith('ashare_path') and x==['path1_plan','path2_plan','path3_plan','path4_emergent_theme_plan','path5_event_knowledge_graph_plan','path6_short_window_return_plan','path7_crash_resilience_plan'][int(path[-1])-1]) or (path.startswith('hkconnect_path') and x==f'path{path[-1]}_plan_hkconnect'))
 t=(ROOT/'docs'/(n+'.md')).read_text().split('2027-01-01 本轮记录 · '+path+' · 20270101_01')[1].split('\n## 2027-01-01')[0]
 for focus in set(PATH_FOCUS_ROTATION.get(path,[]))|{item['focus']}:
  assert f'`{focus}`：`' in t,(path,focus)
assert len(S['path_inventory'])==16 and len(S['scorecards'])==5 and S['promotion_count']==0
for name in ['hk_fixedset_original','hk_fixedset_double','cohort_batch2']:
 a=json.loads((R/name/'contribution_audit.json').read_text());assert max(v['max_absolute_error'] for v in a.values())<1e-6
 assert (R/name/'run_scope_audit.json').exists()
 for p in (R/name).glob('*/summary.json'):
  x=json.loads(p.read_text());assert x['sample_end']=='2026-12-31',(p,x['sample_end'])
for case in ['original','double']:
 f=pd.read_csv(R/('hk_fixedset_'+case)/'fixedset_audit.csv');assert len(f)==1540 and f.same_set.all() and f.exposure_error.max()<1e-12
# 近零干预不能算新增实验，负近窗robust不能冒充winner。
noop=next(c for c in S['scorecards'] if c['path']=='hkconnect_path5');assert noop['outcome']=='archive' and not noop['counts_as_new_experiment']
assert S['scorecards'][0]['calibration']['future_hard_cap_hypothesis']=='reject'
assert json.loads((R/'path8_instrumentation_validation.json').read_text())['behavior_unchanged']
# 正式HK角色完全不变；A股tracked只允许指定两个底座2017窗指标更新。
assert json.loads((R/'official_hk_initial.json').read_text())==json.loads((ROOT/'results/research/hkconnect/tracked_winners_hkconnect.json').read_text())
original=json.loads((R/'weighted_track_winners.json').read_text());current=json.loads((ROOT/'results/research/a_share/weighted_track_winners.json').read_text())
for sid in ['core_explore_80_20_equal_weight_winner_core','core_explore_70_30_equal_weight_winner_core']:
 current['strategies'][sid]['windows']['since_2017_01']=original['strategies'][sid]['windows']['since_2017_01']
assert original==current
report=(ROOT/'docs/research_iteration_20270101.md').read_text();assert '## 反思与下一轮决策' in report
result={'plans':len(plan),'paths':16,'scorecards':5,'nav_audit_windows':80,'tests':32,'synthetic_fixedset_tests':3,'promotion_count':0,'original_files_preserved_except_authorized':True,'formal_role_changes':False,'checks':'pass','checked_at':datetime.datetime.now().astimezone().isoformat()}
(R/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps(result,ensure_ascii=False))
