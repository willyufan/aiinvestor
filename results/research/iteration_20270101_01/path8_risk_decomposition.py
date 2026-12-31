"""把冻结权重的未来协方差变化与真实路径风险分开；固定先波动、后相关顺序。"""
from pathlib import Path
import sys,pickle,json,hashlib
import pandas as pd,numpy as np
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT))
R=Path(__file__).resolve().parent;D=R.parent/'domestic_ai/experiments/20270101_01'
with (D/'inputs.pkl').open('rb') as f:d,_,_,_=pickle.load(f)
marks=d.adj_close.ffill().copy();hk=list(d.hk_buyable.columns);marks[hk]=d.hk_marks.reindex(columns=hk).mul(d.fx,axis=0);ret=marks.pct_change(fill_method=None)
joined=pd.read_csv(R/'path8_forward20.csv');rows=[]
models={'wide_corr_25_frozenexec25':'risk_projected','wide_corr_25_totalcny25':'risk_projected','wide_corr_25':'risk_diagnostic','ref_raw_25':'risk_diagnostic'}
for sid,folder in models.items():
    ex=pd.read_csv(D/folder/(sid+'_control_execution_risk.csv')).drop_duplicates('trade_date',keep='last');ex['trade_day']=pd.to_datetime(ex.trade_date).dt.strftime('%Y-%m-%d');ex=ex.set_index('trade_day')
    for x in joined[(joined.candidate_id==sid)&joined.complete_20d].itertuples():
        z=ex.loc[x.trade_date];weights=pd.Series(json.loads(z.actual_weights_json));codes=list(weights.index);w=weights.values
        past=ret.loc[:pd.Timestamp(z.signal_date),codes].tail(120)
        future=ret.loc[pd.Timestamp(x.future_start):pd.Timestamp(x.future_end),codes]
        assert len(future)==20 and not future.isna().any().any()
        pre=past.cov(min_periods=60).values*252;post=future.cov().values*252
        oldvar=np.diag(pre);newvar=np.diag(post);assert min(oldvar)>0
        corr=pre/np.sqrt(np.outer(oldvar,oldvar));new_vol_old_corr=corr*np.sqrt(np.outer(newvar,newvar))
        old=float(w@pre@w);mixed=float(w@new_vol_old_corr@w);new=float(w@post@w);actual=x.realized_20d_vol**2
        estimate_error=abs(np.sqrt(max(0,old))-z.total_cny_risk);assert estimate_error<1e-10
        vol_delta=mixed-old;corr_delta=new-mixed;path_delta=actual-new
        assert abs(old+vol_delta+corr_delta+path_delta-actual)<1e-10
        rows.append({'candidate_id':sid,'trade_date':x.trade_date,'signal_date':x.signal_date,'nonoverlap':x.disjoint_20d,
            'estimated_variance':old,'volatility_variance_delta':vol_delta,'correlation_variance_delta':corr_delta,
            'path_and_drift_variance_delta':path_delta,'fixed_weights_future_vol':float(np.sqrt(max(0,new))),
            'realized_strategy_vol':x.realized_20d_vol,'estimate_reconstruction_error':estimate_error})
f=pd.DataFrame(rows);f.to_csv(R/'path8_risk_decomposition.csv',index=False)
worst=f[f.candidate_id=='wide_corr_25_frozenexec25'].sort_values('realized_strategy_vol',ascending=False).iloc[0].to_dict()
notes={'worst_execution':worst,'row_count':len(f),'max_estimate_error':float(f.estimate_reconstruction_error.max()),
 'method':'固定先更新个股波动、再更新相关性；各项为方差变化，可加总但顺序敏感，不是独立因果归因。path_and_drift包含权重漂移、真实再平衡、费用与条件估计差。',
 'conclusion':'未来风险硬上限失败可在冻结执行权重条件下检查；不把估计风险合规等同未来风险保证。'}
(R/'path8_risk_decomposition.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
old=json.loads((R/'path8_nav_before_instrumentation.json').read_text());checks={p:hashlib.sha256(Path(p).read_bytes()).hexdigest()==h for p,h in old.items()};assert all(checks.values())
(R/'path8_instrumentation_validation.json').write_text(json.dumps({'nav_hashes_identical':checks,'behavior_unchanged':True},ensure_ascii=False,indent=2)+'\n')
print(json.dumps(notes,ensure_ascii=False))
