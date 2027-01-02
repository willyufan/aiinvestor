"""从引擎原始成交详情补联接诊断字段，保留逐单数据及NAV。"""
from pathlib import Path
import json
import pandas as pd
R=Path(__file__).resolve().parent
out={}
for market in ['ashare','hkconnect']:
    p=R/(market+'_exit');f=pd.read_csv(p/'exit_events.csv')
    lookup={}
    for directory in p.iterdir():
        if not directory.is_dir() or not (directory/'turnover.csv').exists():continue
        sid,w=directory.name.rsplit('__',1)
        for x in pd.read_csv(directory/'turnover.csv').itertuples():
            if not isinstance(x.trade_details_json,str) or not x.trade_details_json:continue
            for t in json.loads(x.trade_details_json):
                lookup[(sid,w,str(pd.Timestamp(x.date).date()),t['ts_code'])]=t
    keys=['signal_rank','signal_universe_count','selection_score','breakout_signal','quality_score','risk_stage','market_risk_off','target_total_exposure']
    rows=[];covered=0;required=0
    for z in f.to_dict('records'):
        detail=lookup.get((z['candidate_id'],z['window'],z['trade_date'],z['ts_code']),{})
        if z['execution_state'] in ['entry','exit']:
            required+=1;covered+=bool(detail)
        rows.append({**z,**{k:detail[k] for k in keys if k in detail}})
    assert covered==required,(market,covered,required)
    pd.DataFrame(rows).to_csv(p/'exit_events_enriched.csv',index=False)
    out[market]={'entry_exit_total':required,'matched_engine_trade_detail':covered,'all_signal_before_trade':bool((pd.to_datetime(f.signal_date)<pd.to_datetime(f.trade_date)).all()),'method':'引擎同date/code逐单原始详情，不重算/猜测评分，完全未改净值'}
(R/'event_link_validation.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False))
