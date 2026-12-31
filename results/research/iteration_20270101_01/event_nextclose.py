"""冻结事件篮子下一交易日、相同敞口/费用的单事件确认。"""
from pathlib import Path
import sys,json,hashlib
import pandas as pd,numpy as np
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT))
from scripts import event_theme_backtest_entry as event
import backtest_marketcap_etf as engine
R=Path(__file__).resolve().parent
B='ai_datacenter_power_grid_202607_v0'
RID='core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn'
basket=event.load_registry(event.DEFAULT_REGISTRY,B);signal=basket['event_time']
candidates=[x for x in event.load_jsonl(event.DEFAULT_CANDIDATES) if x['basket_id']==B and x['include_in_backtest'] and x['audit_status'] in event.AUDITED_STATUSES]
assert len(candidates)==6 and all(x['as_of']<=signal for x in candidates)
ref=event.load_path4_weights_as_of(RID,'since_2026_01',signal);assert ref['status']=='ok' and ref['reference_as_of']<=signal
rw=pd.Series({x['ts_code']:x['weight'] for x in ref['weights']});exposure=float(rw.sum());assert 0<exposure<=1
cw=pd.Series({x['ts_code']:x['weight_seed'] for x in candidates});cw=cw/cw.sum()*exposure
cal=pd.read_csv(ROOT/'data_cache/trade_calendar.csv');cal=cal[cal.is_open==1].cal_date.sort_values()
dates=list(cal[(cal>signal)&(cal<='2026-12-31')]);assert len(dates)>60
codes=sorted(set(cw.index)|set(rw.index));prices={};raw={};manifest={}
for code in codes:
    prices[code]=pd.Series({x.trade_date:x.adj_close for x in event.load_adjusted_series(code)})
    p=ROOT/'data_cache/daily'/f'{code}.csv';raw[code]=pd.read_csv(p).set_index('trade_date')
    manifest[str(p.relative_to(ROOT))]=hashlib.sha256(p.read_bytes()).hexdigest()
    p=ROOT/'data_cache/adj_factor'/f'{code}.csv';manifest[str(p.relative_to(ROOT))]=hashlib.sha256(p.read_bytes()).hexdigest()
price=pd.DataFrame(prices).reindex(dates[:61]);assert not price.isna().any().any(), '共同交易日缺价，不以事后交集挑样本'
def executable(code,day,side):
    row=raw[code].loc[day];limit=19.8 if code.startswith(('300','301','688')) else 9.8
    return row['vol']>0 and (row.pct_chg<limit if side=='buy' else row.pct_chg>-limit)
results={};series={}
for name,w in [('event_matched',cw),('path4_matched',rw),('event_full',cw/exposure)]:
    for mult in [1,2]:
        for horizon in [20,40,60]:
            start,end=dates[0],dates[horizon]
            blocked=[{'ts_code':c,'side':side,'date':day} for c in w.index for side,day in [('buy',start),('sell',end)] if not executable(c,day,side)]
            if blocked:
                results[f'{name}__cost{mult}__{horizon}d']={'status':'blocked_execution','blocked_orders':blocked,'start':start,'end':end}
                continue
            values,cash,_,_,buy=engine.compute_rebalance_trades(pd.Series(dtype=float),1.,w,pd.Timestamp(start),w.index,
                buy_commission=engine.BUY_COMMISSION*mult,sell_commission_rate=engine.SELL_COMMISSION*mult,
                stamp_rate_override=engine.STAMP_DUTY_POST_20230828*mult)
            nav=[1.,float(values.sum()+cash)];navdates=[signal,start]
            for day,prior in zip(dates[1:horizon+1],dates[:horizon]):
                values=values*price.loc[day,values.index]/price.loc[prior,values.index]
                nav.append(float(values.sum()+cash));navdates.append(day)
            after,cash,_,_,sell=engine.compute_rebalance_trades(values,cash,pd.Series(dtype=float),pd.Timestamp(end),w.index,
                buy_commission=engine.BUY_COMMISSION*mult,sell_commission_rate=engine.SELL_COMMISSION*mult,
                stamp_rate_override=engine.STAMP_DUTY_POST_20230828*mult)
            assert after.empty and cash>=0
            nav[-1]=cash;n=pd.Series(nav,index=navdates);ret=n.pct_change().dropna();years=(pd.Timestamp(end)-pd.Timestamp(signal)).days/365.25
            key=f'{name}__cost{mult}__{horizon}d'
            results[key]={'cagr':float(n.iloc[-1]**(1/years)-1),'sharpe_ratio':float(ret.mean()/ret.std()*np.sqrt(252)),
                'max_drawdown':float((n/n.cummax()-1).min()),'average_annual_turnover':float((buy['one_way_turnover']+sell['one_way_turnover'])/years),
                'total_return':float(n.iloc[-1]-1),'cumulative_trading_cost':float(buy['trading_cost']+sell['trading_cost']),
                'start':start,'end':end,'observations':len(ret),'exposure':float(w.sum())}
            series[key]=n
pd.DataFrame(series).to_csv(R/'event_nextclose_nav.csv')
output={'candidate_id':B+'__nextclose_cost_20270101','basket_id':B,'signal_date':signal,'entry_date':dates[0],'as_of':'2026-12-31',
    'reference_id':RID,'reference_as_of':ref['reference_as_of'],'event_weights':cw.to_dict(),'reference_weights':rw.to_dict(),
    'candidate_metrics':results,'source_audit_status':'source_audited','raw_price_hashes':manifest,
    'limitations':['仅一个事件及重叠持有期，不是五个独立样本','六个覆盖成员由既有冻结记录指定，四个未覆盖成员未纳入，存在覆盖选择偏差','公告PIT沿用既有来源审计，未重新逐份核实发布时间','固定快照参照不是动态Path4实盘收益','未建模冲击和容量，最多keep_watch'],
    'affects_official_winners':False}
(R/'event_nextclose.json').write_text(json.dumps(output,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
print('下一交易日同敞口/费用确认完成',dates[0],{k:round(v['total_return']*100,3) if 'total_return' in v else v['status'] for k,v in results.items()})
