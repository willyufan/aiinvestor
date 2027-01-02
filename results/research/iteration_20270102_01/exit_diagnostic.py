"""真实成交退出/保护与未来收益标签联接；标签仅作回测后诊断。"""
from pathlib import Path
import sys,json,inspect,functools
import pandas as pd
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT))
R=Path(__file__).resolve().parent
market=sys.argv[1];assert market in ['ashare','hkconnect']
from scripts import audit_executed_contributions as audit
if market=='ashare':
    import backtest_marketcap_etf as e
    ids=['core_explore_80_20_equal_weight_winner_core__aggr_08_92_prom6_cost_guard_cap52_hold6_turn04_exit98_risk16_weekly','core_explore_80_20_equal_weight_winner_core__aggr_08_92_prom6_hold_protection_ablation_20261008_manual_weekly']
    runname='run_backtest';flag='--only-base-ids'
else:
    import backtest_hkconnect as e
    ids=['hkconnect_path5_pullback_continuation_monthly_quality_retest_v35_ytd_repair','hkconnect_path5_pullback_continuation_monthly_smoke']
    runname='run_hk_backtest';flag='--only-strategy-ids'
state={};rows=[];allstats={};original_run=getattr(e,runname);original_trade=e.compute_rebalance_trades;signature=inspect.signature(original_trade)
nextday=e.get_next_trading_day
def next_day(dates,signal):
    state['signal']=pd.Timestamp(signal)
    return nextday(dates,signal)
e.get_next_trading_day=next_day
if market=='ashare':
    constraint=e.apply_weekly_rebalance_constraints
    def constrain(target_weights,current_weights,holding_ages,strategy_config):
        result=constraint(target_weights,current_weights,holding_ages,strategy_config)
        count=int(strategy_config.get('weekly_min_hold_periods',0));bypass=result[2]['weekly_constraint_deleveraging_bypass']
        state['protected']={str(c) for c,v in current_weights.items() if not bypass and holding_ages.get(str(c),count)<count and v>target_weights.get(c,0)+1e-12}
        state['constraint']=result[2].copy();state['ages']=holding_ages.copy()
        assert len(state['protected'])==result[2]['weekly_min_hold_protected_count']
        return result
    e.apply_weekly_rebalance_constraints=constrain
diagnostics=e.build_stock_selection_diagnostics
def diagnostic(*a,**kw):
    result=diagnostics(*a,**kw);state['diagnostics']=result
    return result
e.build_stock_selection_diagnostics=diagnostic
@functools.wraps(original_trade)
def trade(*a,**kw):
    bound=signature.bind(*a,**kw);bound.apply_defaults();b=bound.arguments
    result=original_trade(*a,**kw)
    shadow=all(b[k]==0 for k in ['buy_commission','sell_commission_rate','stamp_rate_override'])
    if state.get('active') and not shadow:
        day=pd.Timestamp(b['rebalance_date']);signal=state['signal'];assert signal<day
        before={str(c) for c,v in b['current_values'].items() if abs(v)>1e-12};after={str(c) for c,v in result[0].items() if abs(v)>1e-12}
        for code in sorted(before|after):
            event=dict(**state.get('diagnostics',{}).get(code,{}),candidate_id=state['sid'],window=state['window'],signal_date=str(signal.date()),trade_date=str(day.date()),ts_code=code,
                execution_state='entry' if code not in before else 'exit' if code not in after else 'retained',
                hold_protected=code in state.get('protected',set()),holding_age=state.get('ages',{}).get(code),
                actual_weight_before=float(b['current_values'].get(code,0))/(float(b['current_values'].sum())+b['current_cash']),
                actual_weight_after=float(result[0].get(code,0))/float(result[0].sum()+result[1]))
            price=state['prices'][code];idx=price.index.get_loc(day)
            for h in [5,10,20]:
                event[f'future_{h}d_return']=float(price.iloc[idx+h]/price.iloc[idx]-1) if idx+h<len(price) else None
            rows.append(event)
    return result
e.compute_rebalance_trades=trade
def run(prepared,config):
    state.clear();state.update(active=True,sid=config.get('strategy_base_id',config.get('strategy_id')),window=config['sample_tag'],prices=prepared.price_ffill)
    result=original_run(prepared,config);state['active']=False
    return result
setattr(e,runname,run)
out=R/(market+'_exit')
sys.argv=[__file__,'--market',market,flag,','.join(ids),'--sample-tags','since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01','--end-date','2026-12-31','--output-dir',str(out)]
audit.main()
f=pd.DataFrame(rows);f.to_csv(out/'exit_events.csv',index=False)
for sid in ids:
    allstats[sid]={}
    for w in sorted(f.window.unique()):
        part=f[(f.candidate_id==sid)&(f.window==w)]
        stats={}
        for label,z in [('entry',part[part.execution_state=='entry']),('exit',part[part.execution_state=='exit']),('protected',part[part.hold_protected])]:
            stats[label]={}
            for h in [5,10,20]:
                x=z[f'future_{h}d_return'].dropna()
                stats[label][str(h)]={'count':len(x),'mean':float(x.mean()) if len(x) else None,'negative_fraction':float((x<0).mean()) if len(x) else None,'missing':len(z)-len(x)}
        allstats[sid][w]=stats
attribution={w:audit.compare_contributions(out/(ids[0]+'__'+w),out/(ids[1]+'__'+w)) for w in sorted(f.window.unique())}
(out/'diagnostic.json').write_text(json.dumps({'market':market,'ids':ids,'as_of':'2026-12-31','event_statistics':allstats,'attribution':attribution,'events':len(f),'affects_official_winners':False,'interpretation':'未来收益是评估标签，不进入信号；事件重叠/同票重复，非独立样本。不同路径股票与敞口仍不同，不能识别退出因果。'},ensure_ascii=False,indent=2,allow_nan=False)+'\n')
print('真实退出联接完成',market,len(f))
