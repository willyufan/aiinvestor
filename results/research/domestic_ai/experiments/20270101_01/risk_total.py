import sys
args=sys.argv[1:]
sys.argv[:]=[__file__]
omit=args[0]=='omit'
if omit:args=args[1:]
import quality as q
import pandas as pd
D=q.D/'risk_projected'
D.mkdir(exist_ok=True)
orig=q.orig
simulate=q.e.simulate
close=q.e.close_orders
def orders(v,cash,t,tr,*rest):
 a=lambda x:set(x)&set(q.d.core_a_codes)
 frozen={x for x in a(v)-a(t) if not tr[x]}
 if len(frozen|a(t))>6:tr={**tr,**dict.fromkeys(a(t)-a(v),False)}
 if name.endswith('frozenexec25') and last_signal:
  from project_execution import project
  t, projection = project(v,cash,t,tr,rest[0],rest[1],rest[2],rest[3] if len(rest)>3 else None,
                           total_mat[last_signal[0]],close)
 else: projection = None
 r=close(v,cash,t,tr,*rest)
 assert len(a(r[0]))<=6
 if last_signal:
  day=rest[2]; a_codes=sorted(a(r[0])); nav=sum(r[0].values())+r[1]
  cv=mat[last_signal[0]].loc[a_codes,a_codes].values
  aw=np.array([r[0][x]/nav for x in a_codes])
  actual_risk=float(np.sqrt(max(0,aw@cv@aw)))
  all_codes=sorted(r[0]); full_cov=total_mat[last_signal[0]].loc[all_codes,all_codes]
  full_missing=int(full_cov.isna().sum().sum())
  tc=sorted(t);tw=np.array([t[x] for x in tc]);target_cov=total_mat[last_signal[0]].loc[tc,tc]
  target_total_risk=float(np.sqrt(max(0,tw@target_cov.values@tw))) if not target_cov.isna().any().any() else None
  fw=np.array([r[0][x]/nav for x in all_codes])
  total_risk=float(np.sqrt(max(0,fw@full_cov.values@fw))) if not full_missing else None
  executions.append(dict(signal_date=str(last_signal[0]),trade_date=str(day),actual_a_risk=actual_risk,total_cny_risk=total_risk,total_missing_pairs=full_missing,actual_weights_json=__import__('json').dumps({x:r[0][x]/nav for x in all_codes},sort_keys=True),target_total_cny_risk=target_total_risk,untradable_held=sum(not tr.get(x,False) for x in r[0]),
                         projection_scale=projection["scale"] if projection else 1.,projection_feasible=projection["feasible_on_ray"] if projection else True,prediction_error=abs(total_risk-projection["predicted_risk"]) if projection else 0.,budget=cap,breach=actual_risk>cap+.01,actual_a_weight=float(aw.sum()),
                         core_a_count=len(a_codes),target_a_weight=sum(t.get(x,0) for x in q.d.core_a_codes)))
 return r
q.e.close_orders=orders
def capture(*a,**kw):
 r=simulate(*a,**kw)
 pd.DataFrame(r['rebalance_log']).to_csv(D/(name+'_'+case+'_trades.csv'),index=False)
 if case=='control':
  r['nav'].to_csv(D/(name+'_nav.csv'))
  pd.DataFrame(log).to_csv(D/(name+'_signals.csv'),index=False)
  pd.DataFrame(r['rebalance_log']).to_csv(D/(name+'_trades.csv'),index=False)
 return r
q.e.simulate=capture
def select(d,day,reg,prev,b,stop,**kw):
 z=orig(d,day,reg,[x for x in prev if x not in extra],b,stop,**kw)
 extra.clear()
 f=z['scored_a']
 data={r.ts_code:r for r in f.itertuples() if not r.vetoed}
 pairs=[]
 for x in z['core_a']:
  p=data[x]
  y=next((y for y,r in data.items() if y!=x and r.subtag==p.subtag and y not in stop and not any(y==a and h in z['core_b'] for a,h in d.ah_pairs)),None)
  if not y:continue
  r=data[y]
  gap=abs(p.score-r.score)
  good=r.fundamental_score>=55
  ok=rule=='sync' or (rule=='wide' and good and gap<=10)
  if ok:pairs.append((x,y,good and gap<=10))
 if rule.startswith('sync') and (len(pairs)!=3 or sum(v for x,y,v in pairs)<(3 if rule=='sync3' else 2)):pairs=[]
 cov=mat[day]
 last_signal[:]=[day]
 w=z['weights']
 for x,y,_ in pairs:
  frac=.4
  if mode in ('vol','corr','mix'):
   vx,vy=vol[day][x],vol[day][y]
   frac=min(.4,.4*vx/vy)
   if mode!='vol':
    rho=cov.at[x,y]/(vx*vy)
    frac*=min(1,max(.25,2*(1-rho)))
  w[y]=w[x]*frac;w[x]-=w[y]
  extra.add(y);z['core_a'].append(y)
 a=z['core_a']
 if mode in ('stock','mix'):
  for x in a:w[x]=min(w[x],.08/vol[day][x])
 v=np.array([w[x] for x in a])
 if mode in ("limit","equal","marginal"):
  if mode=="marginal":
   cv=cov.loc[a,a].values@v
   total=np.sqrt(max(0,v@cv))
   for x,u in zip(a,cv):
    if u>0:w[x]=min(w[x],.075*total/u)
  else:
   for x in a:w[x]=min(w[x],.12 if mode=="limit" else .10)
  v=np.array([w[x] for x in a])
 risk=np.sqrt(max(0,v@cov.loc[a,a].values@v))
 scale=min(1,cap/max(risk,1e-8))
 for x in a:w[x]*=scale
 all_codes=sorted(w)
 full_cov=total_mat[day].loc[all_codes,all_codes]
 if full_cov.isna().any().any():raise ValueError('全组合风险协方差缺项，停止实验')
 if np.linalg.eigvalsh(full_cov.values).min() < -1e-10:raise ValueError('全组合协方差非PSD，停止实验')
 fw=np.array([w[x] for x in all_codes]);total_target_risk=float(np.sqrt(max(0,fw@full_cov.values@fw)))
 total_scale=min(1,.25/max(total_target_risk,1e-8))
 for x in all_codes:w[x]*=total_scale
 raw=ret.loc[:day].tail(window)[a]
 counts=raw.notna().astype(int).T@raw.notna().astype(int)
 raw_cov=raw.cov(min_periods=60)*252
 min_eigen=float(np.linalg.eigvalsh(cov.loc[a,a].values).min())
 log.append(dict(day=day,count=len(a),risk=risk,scale=scale,core=sum(w[x] for x in a),xy=w.get('300502.SZ',0),
                 min_pair_count=int(counts.values.min()),missing_selected_pairs=int(raw_cov.isna().sum().sum()),
                 min_eigenvalue=min_eigen,post_target_risk=float(risk*scale*total_scale),total_target_risk=total_target_risk,total_scale=total_scale,
                 scale_error=abs(scale-min(1,cap/max(risk,1e-8))),last_data_date=str(raw.index[-1])))
 return z
import numpy as np
mat={};vol={};total_mat={}
marks=q.d.adj_close.ffill().copy()
hk=list(q.d.hk_buyable.columns)
marks[hk]=q.d.hk_marks.reindex(columns=hk).mul(q.d.fx,axis=0)
cny_returns=marks.pct_change(fill_method=None)
window=int(__import__('os').environ.get('RISK_WINDOW','120'))
ret=q.d.adj_close.pct_change(fill_method=None)
for day in q.scores:
 total_mat[day]=cny_returns.loc[:day].tail(window).cov(min_periods=60)*252
 r=ret.loc[:day].tail(window)
 c=r.cov(min_periods=60).fillna(0)*252
 for x in c:
  if c.at[x,x]<=0:c.at[x,x]=.60**2
 mat[day]=c
 vol[day]={x:np.sqrt(c.at[x,x]) for x in c}
q.orig=select
for name in args:
 rule,mode,num=name.split('_')[:3]
 cap=int(num)/100 if int(num) else 10
 rows=[]
 cases=(['+'.join(p) for p in q.d.ah_pairs]+sorted(set(q.d.stocks)-{x for p in q.d.ah_pairs for x in p})) if omit else ['control','double','300502.SZ']
 for case in cases:
  extra=set();log=[];executions=[];last_signal=[]
  rows+=q.run('A1quality',case)
  pd.DataFrame(executions).to_csv(D/(name+'_'+case+'_execution_risk.csv'),index=False)
  pd.DataFrame(log).to_csv(D/(name+'_'+case+'_matrix_audit.csv'),index=False)
 pd.DataFrame(rows,columns=['model','omit','year','cagr','dd','sharpe','turn']).drop(columns='model').to_csv(D/(name+('_omit' if omit else '')+'.csv'),index=False)
 print(name,flush=True)
