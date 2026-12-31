"""只暂存本轮明确文件；原始用户dirty和大型逐股输入保留本机。"""
from pathlib import Path
import json,subprocess,hashlib
R=Path(__file__).resolve().parent;ROOT=R.parents[2];D=R.parent/'domestic_ai/experiments/20270101_01'
files=set()
excluded={'initial_files.json','initial_status.bin','commit_files.json','sync_README.md','sync_HISTORY.md'}
for p in R.iterdir():
 if p.is_file() and p.name not in excluded and p.suffix in ['.py','.json','.md','.csv','.log']:files.add(p)
for directory in ['hk_fixedset_original','hk_fixedset_double','cohort_batch2']:
 for p in (R/directory).rglob('*'):
  if not p.is_file():continue
  if p.parent==R/directory and p.suffix in ['.json','.csv']:files.add(p)
  elif p.name in ['summary.json','executed_daily_nav.csv','engine_equity_checkpoints.csv','equity_curve.csv','annual_returns.csv']:files.add(p)
for p in D.rglob('*'):
 if p.is_file() and '__pycache__' not in p.parts and p.suffix in ['.py','.json','.csv','.png'] and not p.name.endswith('_trades.csv'):
  files.add(p)
# 本轮docs只追加，正式常规变更限guard/对照表/两基础指标/诊断产物。
for name in ['path1_plan','path2_plan','path3_plan','path4_emergent_theme_plan','path5_event_knowledge_graph_plan','path6_short_window_return_plan','path7_crash_resilience_plan','path8_domestic_ai_focus_plan','path1_plan_hkconnect','path2_plan_hkconnect','path3_plan_hkconnect','hkconnect_strategy_expansion_plan','research_iteration_20270101']:
 files.add(ROOT/'docs'/(name+'.md'))
for name in ['research_iteration_report.json','research_iteration_state.json','research_experiments.jsonl','strategy_comparison.csv','strategy_comparison_base_method.csv','weighted_track_winners.json','path2_candidate_pass.json']:
 files.add(ROOT/'results/research/a_share'/name)
paths=sorted(str(p.relative_to(ROOT)) for p in files)
# 暂存区必须原先为空，不能裹挟用户既有暂存。
assert not subprocess.check_output(['git','diff','--cached','--name-only'],cwd=ROOT).strip()
manifest={'files':paths,'total_bytes':sum((ROOT/p).stat().st_size for p in paths)}
(R/'commit_files.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
spec=Path('/private/tmp/aiinvestor_20270101_stage.paths');spec.write_bytes(b'\0'.join(p.encode() for p in paths)+b'\0')
subprocess.run(['git','add','-f','--pathspec-from-file='+str(spec),'--pathspec-file-nul'],cwd=ROOT,check=True)
actual=set(subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=ROOT).decode().strip('\0').split('\0'))
expected=set(paths)
# 没有变更的既有文件不会进入cached，实际不得超出清单。
assert actual<=expected, sorted(actual-expected)
subprocess.run(['git','diff','--cached','--check'],cwd=ROOT,check=True)
manifest.update(staged_files=sorted(actual),staged_count=len(actual),cached_check='pass')
(R/'commit_files.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('精确暂存',len(actual),'文件，目标总量',round(manifest['total_bytes']/1024/1024,2),'MiB')
