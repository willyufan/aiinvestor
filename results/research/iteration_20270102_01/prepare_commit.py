"""仅暂存本轮明确研究/同步文件；既有dirty源文件逐字节保留。"""
from pathlib import Path
import subprocess,json,hashlib
R=Path(__file__).resolve().parent;ROOT=R.parents[2];D=R.parent/'domestic_ai/experiments/20270102_01'
excluded={'initial_files.json','cache_write_check.json','commit_files.json','staging.log','sync_README.md','sync_HISTORY.md','weighted_track_winners.json','tracked_winner_history.json','core_active_registry.json','hk_tracked_validation.json'}
files={p for p in R.iterdir() if p.is_file() and p.name not in excluded and p.suffix in ['.py','.json','.md','.csv','.log']}
for name in ['ashare_exit','hkconnect_exit']:
    p=R/name
    for f in p.iterdir():
        if f.is_file() and f.name in ['diagnostic.json','contribution_audit.json','run_scope_audit.json','comparison.csv','strategy_comparison_hkconnect.csv']:files.add(f)
    for f in p.glob('*/*'):
        if f.name in ['summary.json','executed_daily_nav.csv','engine_equity_checkpoints.csv','equity_curve.csv','annual_returns.csv']:files.add(f)
files.update(f for f in (R/'formal_incremental').rglob('*') if f.is_file())
files.update(f for f in D.rglob('*') if f.is_file() and '__pycache__' not in f.parts and f.suffix in ['.csv','.json','.png'])
for n in ['path1_plan','path2_plan','path3_plan','path4_emergent_theme_plan','path5_event_knowledge_graph_plan','path6_short_window_return_plan','path7_crash_resilience_plan','path8_domestic_ai_focus_plan','path1_plan_hkconnect','path2_plan_hkconnect','path3_plan_hkconnect','hkconnect_strategy_expansion_plan','research_iteration_20270102']:files.add(ROOT/'docs'/(n+'.md'))
for n in ['research_iteration_report.json','research_iteration_state.json','research_experiments.jsonl','strategy_comparison.csv','strategy_comparison_base_method.csv','weighted_track_winners.json','tracked_winner_history.json','path2_candidate_pass.json']:files.add(ROOT/'results/research/a_share'/n)
paths=sorted(str(p.relative_to(ROOT)) for p in files)
assert not subprocess.check_output(['git','diff','--cached','--name-only'],cwd=ROOT).strip()
manifest={'files':paths,'count':len(paths),'total_bytes':sum((ROOT/p).stat().st_size for p in paths),'sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
(R/'commit_files.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
spec=Path('/private/tmp/aiinvestor_20270102_stage.paths');spec.write_bytes(b'\0'.join(p.encode() for p in paths)+b'\0')
subprocess.run(['git','add','-f','--pathspec-from-file='+str(spec),'--pathspec-file-nul'],cwd=ROOT,check=True)
actual={x for x in subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=ROOT).decode().split('\0') if x}
assert actual<=set(paths)
subprocess.run(['git','diff','--cached','--check'],cwd=ROOT,check=True)
manifest.update(staged_files=sorted(actual),staged_count=len(actual),cached_check='pass');(R/'commit_files.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('精确暂存',len(actual),'文件，',round(manifest['total_bytes']/1024/1024,2),'MiB')
