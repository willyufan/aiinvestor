"""固定正式robust目标集合与总敞口的隔离配权消融，不写正式注册表。"""
from pathlib import Path
import sys, json, copy
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
R=Path(__file__).resolve().parent

def equal_target(weights, cap):
    chosen=weights[weights>0]
    result=chosen.copy()
    if len(chosen):result[:]=float(chosen.sum())/len(chosen)
    assert set(result.index)==set(chosen.index)
    assert abs(result.sum()-weights.sum())<1e-12
    assert not len(result) or result.max()<=cap+1e-12
    return result

if sys.argv[1:]==['test']:
    for w,c in [(pd.Series({'A':.3,'B':.1}),.3),(pd.Series(dtype=float),.2),(pd.Series({'A':0.,'B':.1}),.2)]:
        x=equal_target(w,c);assert abs(x.sum()-w.sum())<1e-12
    print('固定集合/空仓/零权重三例通过');sys.exit()

case=sys.argv[1]
assert case in ['original','double']
import backtest_hkconnect as e
from scripts import audit_executed_contributions as audit
sources=json.loads((R/'official_hk_initial.json').read_text())['tracks']
parents={f'hkconnect_path{i}_fixedset_equal_20270101':sources[f'path{i}']['robust_candidate']['strategy_id'] for i in [4,5,6]}
variants={v['strategy_id']:v for v in e.HK_PATH1_VARIANTS+e.HK_PATH2_VARIANTS+e.HK_PATH3_VARIANTS+e.HK_EXPANSION_VARIANTS}
for cid,rid in parents.items():
    v=copy.deepcopy(variants[rid]);v.update(strategy_id=cid,strategy_name=cid,candidate_family='fixedset_weight_ablation')
    assert not v.get('risk_overlay_scope'), '本实验未支持附加overlay目标调用'
    e.HK_EXPANSION_VARIANTS.append(v)
if case=='double':e.HK_BUY_COMMISSION*=2;e.HK_SELL_COMMISSION*=2
original_run=e.run_hk_backtest;original_scores=e.build_hk_signal_scores;original_cap=e.apply_weight_cap_with_redistribution
state={};tape={};rows=[]
def run(prepared,config):
    state.clear();state.update(sid=config['strategy_id'],tag=config['sample_tag'],signal=None,ordinal=0)
    return original_run(prepared,config)
def scores(prepared,signal_date,signal_family):
    state.update(signal=str(signal_date),ordinal=0)
    return original_scores(prepared,signal_date,signal_family)
def cap(weights,cap):
    sid=state['sid'];rid=parents.get(sid,sid)
    key=(rid,state['tag'],state['signal'],state['ordinal']);state['ordinal']+=1
    if sid not in parents:
        result,cash=original_cap(weights,cap)
        assert key not in tape
        tape[key]=(result.copy(),cash,cap)
        return result,cash
    baseline,cash,refcap=tape[key]
    assert cap==refcap
    result=equal_target(baseline,cap)
    rows.append({'candidate_id':sid,'reference_id':rid,'window':state['tag'],'signal_date':state['signal'],
                 'same_set':set(result.index)==set(baseline[baseline>0].index),
                 'exposure_error':abs(result.sum()-baseline.sum()),'target_exposure':float(result.sum()),
                 'target_count':len(result),'max_weight':float(result.max()) if len(result) else 0.,
                 'max_weight_change':float((result-baseline.reindex(result.index)).abs().max()) if len(result) else 0.})
    return result,cash
e.run_hk_backtest=run;e.build_hk_signal_scores=scores;e.apply_weight_cap_with_redistribution=cap
ids=list(parents.values())+list(parents)
out=R/('hk_fixedset_'+case)
sys.argv=[str(__file__),'--market','hkconnect','--capture-selection','--only-strategy-ids',','.join(ids),
          '--sample-tags','since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01',
          '--end-date','2026-12-31','--output-dir',str(out)]
audit.main()
pd.DataFrame(rows).to_csv(out/'fixedset_audit.csv',index=False)
assert all(r['same_set'] and r['exposure_error']<1e-12 for r in rows)
(out/'experiment_config.json').write_text(json.dumps({'parents':parents,'cost_case':case,'buy_commission':e.HK_BUY_COMMISSION,'sell_commission':e.HK_SELL_COMMISSION,'stamp_rate':0.,'target_audits':len(rows),'affects_official_winners':False},ensure_ascii=False,indent=2)+'\n')
print('固定集合/总敞口验收通过',len(rows))
