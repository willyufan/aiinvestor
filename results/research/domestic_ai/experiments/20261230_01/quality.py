from pathlib import Path
import sys,pickle,time
import pandas as pd,numpy as np
from scripts import domestic_ai_core as c,path8_execution as e
D=Path(__file__).parent
if sys.argv[1:2]==['prep']:
 d=c.load_market_data()
 et=c.load_etf_basket_data(d.registry,d.calendar)
 kb=c.OptionalKbWebProvider(snapshot_root=c.KB_WEB_SNAPSHOT_ROOT,enabled=True)
 h=c.compute_monitor_history(d,kb_provider=kb,start_date=pd.Timestamp('2019-01-01')).set_index('trade_date')
 print(len(d.stocks),d.calendar[-1],flush=True)
 scores={}
 for day in [d.calendar[d.calendar<'2020-01-01'][-1]]+sorted(t for t in d.month_ends if d.calendar[-1]>=t>=pd.Timestamp('2020-01-01')):
  row=h.loc[str(day.date())]
  reg=c.classify_regime(row.crowding_score,row.prosperity_score)
  scores[day]=c.score_candidates_on_date(d,day,reg.defensive_b_bias,kb)
 with open(D/'inputs.pkl','wb') as f:pickle.dump((d,et,h,scores),f)
 sys.exit()
with open(D/'inputs.pkl','rb') as f:d,et,h,scores=pickle.load(f)
original_pick=c._pick_group_with_confirmation;orig=c.select_portfolio_for_date
cost=e.transaction_cost_for_trade
def run(m,omit):
 k=int(m[1]);rule=m[2:]
 excluded=set(omit.split('+'))
 def score(_,day,**kwargs):
  return {key:df[~df.ts_code.isin(excluded)] if any(x in excluded for x in df.ts_code) else df for key,df in scores[day].items()}
 def modify(*args,**kwargs):
  result=score(*args,**kwargs)
  f=result['core_a'].copy()
  if len(f) and rule.startswith('quality'):
   extra=f.trend_score if rule=='trend' else f.fundamental_score.fillna(50)
   f['score']=(.65*f.score+.35*extra).round(2)
   result['core_a']=f.sort_values(['vetoed','score'],ascending=[True,False])
  return result
 c.score_candidates_on_date=modify
 pick=original_pick
 def rotate(frame,*args,**kwargs):
  if rule=='renew' and not frame.empty and frame.subtag.iloc[0] in c.CORE_A_SUBTAGS:
   kwargs['swap_buffer']=7.5
  return pick(frame,*args,**kwargs)
 c._pick_group_with_confirmation=rotate
 def select(data,day,reg,*args,**kw):
  z=orig(data,day,reg,*args,per_core_a_subtag=k,**kw)
  a=z['core_a'];w=z['weights']
  for tag in c.CORE_A_SUBTAGS:
   group=[x for x in a if d.stocks[x].subtag==tag]
   if not group or not rule:continue
   budget=reg.target_core_a_weight/3
   if rule=='qualityCap':
    for x in group:w[x]=min(budget/k,.08 if k==2 else .06)
   if rule=='qualityRisk':
    vol=z['scored_a'].set_index('ts_code').vol120_pct
    q=[1/max(20.,vol[x]) for x in group]
    for x,v in zip(group,q):w[x]=min(budget*v/sum(q),budget*1.25/k)
   if rule=='qualityRank':
    for x,v in zip(group,[.60,.40] if k==2 else [.50,.30,.20]):w[x]=budget*v
  assert not set(w)&excluded and sum(w.values())<=1+1e-9
  z['cash_weight']=max(0,1-sum(w.values()))
  return z
 e.select_portfolio_for_date=select
 e.transaction_cost_for_trade=(lambda *a:2*cost(*a)) if omit=='double' else cost
 r=e.simulate(d,et,h,c.SAMPLE_WINDOWS[0]['start'],e.FOCUS)
 n=r['nav'];t=pd.DataFrame(r['rebalance_log'])
 assert all(not set(str(x).split(','))&excluded for x in t.holdings)
 assert (t.signal_date<t.date).all()
 if omit=='base':
  t.to_csv(D/(m+'_trades.csv'),index=False)
  n.to_csv(D/(m+'_nav.csv'))
  if not rule:
   old=pd.read_csv(D.parent/'20261228_repair/validated/curves.csv',index_col=0,parse_dates=True)['A'+str(k*3)]
   print(m,'previous max diff',abs(n.loc[old.index]-old).max(),flush=True)
   if k==1:
    now=pd.read_csv(D.parents[1]/'equity_curves_since_2020_01.csv',index_col=0,parse_dates=True).domestic_ai_focus_dynamic
    assert np.allclose(n,now,rtol=0,atol=1e-7)
 out=[]
 for yr in [2020,2023,2025,2026]:
  x=n.iloc[n.index.searchsorted(str(yr)+'-01-01')-1:]
  years=(x.index[-1]-x.index[0]).days/365.25
  rtn=x.pct_change().dropna()
  out.append([m,omit,yr,100*((x.iloc[-1]/x.iloc[0])**(1/years)-1),100*(x/x.cummax()-1).min(),rtn.mean()/rtn.std()*252**.5,t[t.date>=str(yr)].one_way_turnover.sum()*100/years])
 return out
for m in sys.argv[1:]:
 rows=[]
 cases=['base','double','688256.SH','300502.SZ','688256.SH+300502.SZ']+sorted(set(d.stocks)-{'688256.SH','300502.SZ'})
 for case in cases:
  start=time.time()
  rows+=run(m,case)
  pd.DataFrame(rows,columns=['model','omit','year','cagr','dd','sharpe','turnover']).to_csv(D/(m+'.csv'),index=False)
  print(m,case,round(rows[-4][3],2),round(time.time()-start,2),flush=True)
