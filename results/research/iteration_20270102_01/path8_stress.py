"""固定持仓的PIT历史压力协方差诊断；不调整信号或权重。"""
from pathlib import Path
import sys,json,pickle,hashlib
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT))
R=Path(__file__).resolve().parent;D=R.parent/'domestic_ai/experiments/20270101_01'

def estimate(returns,benchmark,signal,weights):
    if weights.empty:return {'base':0.,'stress':0.,'variance_residual':0.}
    past=returns.loc[:signal,weights.index].tail(750)
    market=benchmark.loc[:signal].reindex(past.index)
    if len(past)<60:raise ValueError('历史不足60日')
    losses=(1+market).rolling(20,min_periods=20).apply(np.prod,raw=True)-1
    if losses.dropna().empty:raise ValueError('压力市场窗口不足')
    end=losses.idxmin();window=past.loc[:end].tail(20)
    if len(window)!=20 or window.isna().any().any():raise ValueError('最差市场段持仓行情缺项，不换段填补')
    pre=past.tail(120).cov(min_periods=60).to_numpy()*252
    post=window.cov().to_numpy()*252;w=weights.to_numpy()
    if not np.isfinite(pre).all() or not np.isfinite(post).all():raise ValueError('协方差缺项')
    assert window.index[-1]<=signal and past.index[-1]<=signal
    assert np.linalg.eigvalsh(post).min()>-1e-10
    old=float(w@pre@w);new=float(w@post@w)
    a=np.diag(pre);b=np.diag(post)
    if min(a)<=0:raise ValueError('原方差非正')
    mixed=float(w@(pre/np.sqrt(np.outer(a,a))*np.sqrt(np.outer(b,b)))@w)
    residual=abs(old+(mixed-old)+(new-mixed)-new);assert residual<1e-10
    return dict(base=float(np.sqrt(max(0,old))),stress=float(np.sqrt(max(0,new))),
        historical_stress_start=str(window.index[0].date()),historical_stress_end=str(end.date()),
        market_stress_return=float(losses.loc[end]),variance_vol_delta=mixed-old,
        variance_corr_delta=new-mixed,variance_residual=residual)

with (D/'inputs.pkl').open('rb') as f:d,*_=pickle.load(f)
marks=d.adj_close.ffill().copy();hk=list(d.hk_buyable.columns)
marks[hk]=d.hk_marks.reindex(columns=hk).mul(d.fx,axis=0)
ret=marks.pct_change(fill_method=None);market=d.benchmark_close.pct_change(fill_method=None)
prior=pd.read_csv(R.parent/'iteration_20270101_01/path8_forward20.csv')
rows=[];models={'wide_corr_25_frozenexec25':'risk_projected','wide_corr_25_totalcny25':'risk_projected','wide_corr_25':'risk_diagnostic','ref_raw_25':'risk_diagnostic'}
tests={'empty':estimate(ret,market,pd.Timestamp('2023-01-01'),pd.Series(dtype=float))['base']==0}
for sid,folder in models.items():
    executions=pd.read_csv(D/folder/(sid+'_control_execution_risk.csv')).drop_duplicates('trade_date',keep='last')
    for z in executions.itertuples():
        signal=pd.Timestamp(z.signal_date);trade=str(pd.Timestamp(z.trade_date).date())
        w=pd.Series(json.loads(z.actual_weights_json),dtype=float)
        row=dict(candidate_id=sid,signal_date=str(signal.date()),trade_date=trade)
        try:
            v=estimate(ret,market,signal,w)
            assert abs(v['base']-z.total_cny_risk)<1e-10
            v['envelope']=max(v['base'],v['stress'])
            if 'future_injection' not in tests:
                altered=ret.copy();altered.loc[altered.index>signal]=100.
                changed=market.copy();changed.loc[changed.index>signal]=-1.
                a=estimate(altered,changed,signal,w);tests['future_injection']=all(a[k]==v[k] for k in a)
                assert tests['future_injection']
            row.update(status='pass',**v)
        except ValueError as exc:row.update(status='NOT RUN',reason=str(exc))
        rows.append(row)
f=pd.DataFrame(rows).merge(prior[['candidate_id','trade_date','complete_20d','disjoint_20d','realized_20d_vol']],on=['candidate_id','trade_date'],validate='one_to_one')
f.to_csv(R/'path8_stress_rows.csv',index=False)
def stats(a,key):
    y=a.realized_20d_vol>.26;p=a[key]>.26;positive=int(y.sum());negative=int((~y).sum())
    return dict(count=len(a),positive=positive,negative=negative,alerts=int(p.sum()),
        recall=float((p&y).sum()/positive) if positive else None,
        false_positive_rate=float((p&~y).sum()/negative) if negative else None,
        mean_absolute_error=float((a[key]-a.realized_20d_vol).abs().mean()))
summary={}
for sid in models:
    summary[sid]={}
    for year in [2020,2023,2025,2026]:
        a=f[(f.candidate_id==sid)&(f.status=='pass')&f.complete_20d&(f.trade_date>=f'{year}-01-01')]
        summary[sid][f'since_{year}_01']={name:{k:stats(x,k) for k in ['base','envelope']} for name,x in [('all',a),('nonoverlap',a[a.disjoint_20d])]}
result=dict(as_of='2026-12-31',model='past750_worst_market20_covariance',summary=summary,
    missing_rows=int((f.status!='pass').sum()),tests=tests,input_hash=hashlib.sha256((D/'inputs.pkl').read_bytes()).hexdigest(),
    max_variance_residual=float(f.variance_residual.max()),affects_official_winners=False,
    limitations=['压力期由信号前市场收益确定，非事后选最坏组合；但模型本身事后研究选择，不是独立OOS','冻结的是实际执行后权重，只诊断执行风险；不能当成信号日可交易新策略','压力矩阵缺项不填零或换段，覆盖损失须报告','没有新月份执行，不晋级或修改实盘'])
(R/'path8_stress.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
print('冻结策略非重叠诊断',json.dumps(summary['wide_corr_25_frozenexec25'],ensure_ascii=False));print('缺项',result['missing_rows'],'测试',tests)
