import sys
args=sys.argv[1:]
sys.argv[:]=[__file__]
omit=args[0]=='omit'
if omit:args=args[1:]
import quality as q
import pandas as pd
D=q.D/'risk_shrink'
D.mkdir(exist_ok=True)
orig=q.orig
simulate=q.e.simulate
close=q.e.close_orders
def orders(v,cash,t,tr,*rest):
 a=lambda x:set(x)&set(q.d.core_a_codes)
 frozen={x for x in a(v)-a(t) if not tr[x]}
 if len(frozen|a(t))>6:tr={**tr,**dict.fromkeys(a(t)-a(v),False)}
 r=close(v,cash,t,tr,*rest)
 assert len(a(r[0]))<=6
 return r
q.e.close_orders=orders
def capture(*a,**kw):
 r=simulate(*a,**kw)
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
 risk_cov=cov.loc[a,a].values
 risk_cov=.75*risk_cov+.25*np.diag(np.diag(risk_cov))
 risk=np.sqrt(max(0,v@risk_cov@v))
 scale=min(1,cap/max(risk,1e-8))
 for x in a:w[x]*=scale
 log.append(dict(day=day,count=len(a),risk=risk,scale=scale,core=sum(w[x] for x in a),xy=w.get('300502.SZ',0)))
 return z
import numpy as np
mat={};vol={}
window=int(__import__('os').environ.get('RISK_WINDOW','120'))
ret=q.d.adj_close.pct_change(fill_method=None)
for day in q.scores:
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
  extra=set();log=[]
  rows+=q.run('A1quality',case)
 pd.DataFrame(rows,columns=['model','omit','year','cagr','dd','sharpe','turn']).drop(columns='model').to_csv(D/(name+('_omit' if omit else '')+'.csv'),index=False)
 print(name,flush=True)
