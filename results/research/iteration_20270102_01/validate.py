"""独立检查研究判定、同截止窗口、账本和计划，不写交易配置。"""
from pathlib import Path
import json
import pandas as pd
ROOT=Path(__file__).resolve().parents[3];R=Path(__file__).resolve().parent
load=lambda p:json.loads(Path(p).read_text(),parse_constant=lambda x:(_ for _ in ()).throw(ValueError(x)))
s=load(R/'scorecard.json');assert len(s['scorecards'])==3 and s['promotion_count']==0
assert len(s['path_inventory'])==16
for c in s['scorecards']:
    assert len(c['windows'])==(4 if c['path']=='domestic_ai_focus' else 5)
    assert c['affects_official_winners'] is False
    assert c['hypothesis_outcome']=='reject'
    for w in c['windows']:
        for k in ['cagr','sharpe_ratio','max_drawdown','average_annual_turnover']:
            assert abs(c['candidate_metrics'][w][k]-c['current_winner_or_robust_metrics'][w][k]-c['delta'][w][k])<1e-10
assert s['nav_audit']['windows']==20 and s['nav_audit']['max_error']<1e-6
for market in ['ashare','hkconnect']:
    p=R/(market+'_exit');assert len(list(p.glob('*/summary.json')))==10
    for f in p.glob('*/summary.json'):assert load(f)['sample_end']=='2026-12-31'
    f=pd.read_csv(p/'exit_events_enriched.csv');assert (pd.to_datetime(f.signal_date)<pd.to_datetime(f.trade_date)).all()
    assert f[f.execution_state.isin(['entry','exit'])].selection_score.notna().any()
    for result in load(p/'diagnostic.json')['attribution'].values():assert abs(result['reconciliation_residual'])<1e-6
p8=s['scorecards'][0]['risk_calibration']['summary']['wide_corr_25_frozenexec25']['since_2020_01']['nonoverlap']
assert p8['envelope']['false_positive_rate']-p8['base']['false_positive_rate']>.2
assert p8['envelope']['mean_absolute_error']>p8['base']['mean_absolute_error']
assert s['scorecards'][1]['delta']['since_2020_01']['max_drawdown']>0 # 取消保护反而减少2020回撤。
h=s['scorecards'][2]['diagnostic'];a,b=h['ids']
assert not all(h['event_statistics'][b][w]['entry']['20']['negative_fraction']-h['event_statistics'][a][w]['entry']['20']['negative_fraction']>=.1 for w in ['since_2020_01','since_2023_01'])
files=['path1_plan','path2_plan','path3_plan','path4_emergent_theme_plan','path5_event_knowledge_graph_plan','path6_short_window_return_plan','path7_crash_resilience_plan','path8_domestic_ai_focus_plan','path1_plan_hkconnect','path2_plan_hkconnect','path3_plan_hkconnect','hkconnect_strategy_expansion_plan']
for n in files:
    t=(ROOT/'docs'/(n+'.md')).read_text();t=t[t.index('## 2027-01-02 本轮记录'):]
    for part in t.split('## 2027-01-02 本轮记录')[1:]:
        for section in ['上一轮候选与结果摘要','本轮候选 ID 与命令','下一轮 focus 提示','Focus 候选池']:assert '### '+section in part
        pool=part.split('### Focus 候选池')[1]
        assert all(line.count('`')>=6 for line in pool.splitlines() if line.startswith('- `'))
entries=[json.loads(x) for x in (ROOT/'results/research/a_share/research_experiments.jsonl').read_text().splitlines() if x]
our=[x for x in entries if x.get('run_id')=='20270102_01'];assert len(our)==14
assert len({x['entry_key'] for x in our})==14
protected=load(R/'preservation_validation.json');assert not protected['missing_existing']
assert set(protected['changed_existing'])=={'results/research/a_share/research_iteration_report.json','results/research/a_share/research_iteration_state.json'}
assert s['plan_validation']['overdue_paths']==['ashare_path2']
assert s['coverage_initial']==803 and s['coverage_final']==802
(R/'research_validation.json').write_text(json.dumps({'status':'pass','scorecards':3,'ledger_windows':14,'net_accounts':20,'plan_documents':12,'paths':16,'hypothesis_decisions_recomputed':True,'protected_initial_files':protected['unchanged_count'],'promotions':0},ensure_ascii=False,indent=2)+'\n')
print('研究判定、20账户、14账本、12计划、16路径与保护性验收通过')
