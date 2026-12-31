"""冻结执行约束对其后20日实际波动的时间顺序校准；不是独立OOS。"""
from pathlib import Path
import json
import pandas as pd,numpy as np
R=Path(__file__).resolve().parent;D=R.parent/'domestic_ai/experiments/20270101_01'
rows=[]
models={'wide_corr_25_frozenexec25':'risk_projected','wide_corr_25_totalcny25':'risk_projected','wide_corr_25':'risk_diagnostic','ref_raw_25':'risk_diagnostic'}
for sid,folder in models.items():
    n=pd.read_csv(D/folder/(sid+'_nav.csv'),index_col=0,parse_dates=True).iloc[:,0];r=n.pct_change()
    assert n.index.is_unique and n.index.is_monotonic_increasing and n.index[-1]==pd.Timestamp('2026-12-31')
    ex=pd.read_csv(D/folder/(sid+'_control_execution_risk.csv'),parse_dates=['signal_date','trade_date'])
    assert (ex.signal_date<ex.trade_date).all()
    ex=ex.drop_duplicates('trade_date',keep='last').sort_values('trade_date')
    next_unused=-1
    for x in ex.itertuples():
        idx=n.index.get_loc(x.trade_date)
        future=r.iloc[idx+1:idx+21]
        full=len(future)==20 and future.notna().all()
        disjoint=full and idx+1>=next_unused
        if disjoint:next_unused=idx+21
        rows.append({'candidate_id':sid,'signal_date':str(x.signal_date.date()),'trade_date':str(x.trade_date.date()),
            'estimated_risk':x.total_cny_risk,'future_observations':len(future),'complete_20d':full,'disjoint_20d':disjoint,
            'future_start':str(future.index[0].date()) if len(future) else None,'future_end':str(future.index[-1].date()) if len(future) else None,
            'realized_20d_vol':float(future.std()*np.sqrt(252)) if full else None,
            'realized_20d_return':float((1+future).prod()-1) if full else None})
f=pd.DataFrame(rows);f.to_csv(R/'path8_forward20.csv',index=False)
out={}
for sid in models:
    out[sid]={}
    for year in [2020,2023,2025,2026]:
        a=f[(f.candidate_id==sid)&(f.trade_date>=f'{year}-01-01')&f.complete_20d]
        b=a[a.disjoint_20d]
        def stats(x):
            return {'count':len(x),'median':float(x.realized_20d_vol.median()),'p90':float(x.realized_20d_vol.quantile(.9)),
                    'max':float(x.realized_20d_vol.max()),'above_26_count':int((x.realized_20d_vol>.26).sum()),
                    'above_26_fraction':float((x.realized_20d_vol>.26).mean()),'mean_future_return':float(x.realized_20d_return.mean())}
        out[sid][f'since_{year}_01']={'all_executions':stats(a),'nonoverlap':stats(b)}
control=f[(f.candidate_id=='wide_corr_25_frozenexec25')&f.complete_20d]
worst=control.sort_values('realized_20d_vol',ascending=False).iloc[0].to_dict()
result={'as_of':'2026-12-31','horizon':20,'results':out,'worst_candidate_execution':worst,
    'future_hard_cap_hypothesis':'reject' if (control.realized_20d_vol>.26).any() else 'not_falsified',
    'forward_new_month':{'signal_date':'2026-12-31','execution':'NOT RUN','reason':'缓存截止12/31，下一交易日尚未发生；不把新信号或历史切片算独立前向实跑'},
    'limitations':['策略选择发生在历史数据之后，时间顺序留出不是独立OOS','20日窗口可能覆盖后续再平衡，诊断真实策略路径而不是固定权重条件分布','all_executions存在重叠；nonoverlap贪心取互不重叠收益段，跨评分窗口仍重叠','未校准未来置信区间，不保证硬上限']}
(R/'path8_calibration.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
print('未来风险硬上限',result['future_hard_cap_hypothesis'],'最坏',worst)
for sid in models:print(sid,out[sid]['since_2020_01'])
