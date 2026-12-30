"""汇总隔离实跑证据，不写正式winner。"""
from pathlib import Path
import json,datetime
import pandas as pd
from scripts.audit_executed_contributions import compare_contributions
R=Path(__file__).resolve().parent
D=Path('results/research/domestic_ai/experiments/20261231_01')
W=['since_2017_01','since_2020_01','since_2023_01','since_2025_01','since_2026_01']
M=['cagr','sharpe_ratio','max_drawdown','average_annual_turnover','cumulative_trading_cost']
A='core_explore_90_10_equal_weight_winner_core__aggr_13_87_prom22_emergent_theme_quality_gate_signal30_leader78_coverage_penalty_risk08_cap05_exit66_lowturn'
AR='core_explore_90_10_total_mv_winner_core__aggr_02_98_prom2_emergent_theme_risk40_cap90'
H1='hkconnect_path1_monthly_equal_buffered_weekly_overlay_soft_exit34';H1R='hkconnect_path1_biweekly_lowvol'
H3='hkconnect_path3_theme_fast_weekly_buffered';H3R='hkconnect_path3_stable_weekly_lowvol'

def read(folder,sid):
 return {w:{k:float(json.loads((folder/(sid+'__'+w)/'summary.json').read_text())['metrics'][k]) for k in M} for w in W}
def risk(folder,sid,case):
 df=pd.read_csv(D/folder/(sid+'.csv'))
 return {'since_'+str(x.year)+'_01':dict(cagr=x.cagr/100,sharpe_ratio=x.sharpe,max_drawdown=x.dd/100,average_annual_turnover=x.turn/100) for x in df[df.omit==case].itertuples()}
def card(path,cid,rid,c,r,hypothesis):
 delta={w:{k:c[w][k]-r[w][k] for k in c[w]} for w in c}
 breaches=[dict(window=w,metric=k,delta=delta[w][k],floor=f) for w in ['since_2020_01','since_2023_01'] for k,f in [('cagr',-.03),('max_drawdown',-.05),('sharpe_ratio',-.3)] if delta[w][k]<f]
 return dict(path=path,candidate_id=cid,current_winner_or_robust_id=rid,windows=list(c),candidate_metrics=c,current_winner_or_robust_metrics=r,delta=delta,hypothesis=hypothesis,stability_breaches=breaches,outcome='reject' if breaches else 'keep_watch',affects_official_winners=False)
cs=[]
cid='wide_corr_25_frozenexec25';parent='wide_corr_25_totalcny25'
z=card('domestic_ai_focus',cid,parent,risk('risk_projected',cid,'control'),risk('risk_projected',parent,'control'),'执行前计入冻结腿/真实费用，只对可交易目标作25%风险投影；原/双费用/剔除新易盛实际风险≤26%，相对wide_corr_25中窗DD至少改善2pp，CAGR损失≤3pp。')
z['experiment_kind']='new_mechanism';z['stress_scenarios']={};z['risk_execution_audit']={}
for case in ['control','double','300502.SZ']:
 cm=risk('risk_projected',cid,case);pm=risk('risk_diagnostic','wide_corr_25',case);fm=risk('risk_diagnostic','ref_raw_25',case)
 z['stress_scenarios'][case]={'candidate':cm,'parent_totalcny25':risk('risk_projected',parent,case),'parent_wide_corr_25':pm,'strong_reference_ref_raw_25':fm}
 e=pd.read_csv(D/'risk_projected'/(cid+'_'+case+'_execution_risk.csv'))
 z['risk_execution_audit'][case]=dict(executions=len(e),max_actual_total_risk=float(e.total_cny_risk.max()),max_prediction_error=float(e.prediction_error.max()),infeasible_grid_count=int((~e.projection_feasible).sum()),missing_pairs=int(e.total_missing_pairs.sum()),adjusted_executions=int((e.projection_scale<1-1e-9).sum()))
 assert e.total_cny_risk.max()<=.26 and e.prediction_error.max()<1e-10 and e.total_missing_pairs.sum()==0
 for w in ['since_2020_01','since_2023_01']:
  assert cm[w]['cagr']-pm[w]['cagr']>=-.03 and cm[w]['max_drawdown']-pm[w]['max_drawdown']>=.02
z['strong_reference']={'candidate_id':'ref_raw_25','metrics':risk('risk_diagnostic','ref_raw_25','control')}
z['limitations']=['四窗连续账户切片，不是独立OOS','仅对执行点与信号日120日估计风险约束，不保证未来风险或持仓漂移','固定目标射线数值投影不证明全局可行域','历史池/PIT/公司行动/容量未全面独立复核；无promote']
cs.append(z)
z=card('ashare_path4',AR,A,read(R/'path4',AR),read(R/'path4',A),'固定强主题两机制确认：放宽主题风险/集中席位能否提高中窗收益而不破坏稳定性；同时审计质量闸门是否仅降低敞口/单票依赖。')
z['experiment_kind']='hypothesis_confirmation';z['quality_gate_observation']='当前robust signal30近窗为负，只属robust_observation，进入观察位，不是强稳定winner。';cs.append(z)
for path,cid,rid in [('hkconnect_path1',H1,H1R),('hkconnect_path3',H3,H3R)]:
 z=card(path,cid,rid,read(R/'hk13',cid),read(R/'hk13',rid),'冻结频率/信号机制确认；相对当前低波robust中窗不得触3pp/5pp/0.3阈值，短窗收益不能补偿长期风险。')
 z['experiment_kind']='hypothesis_confirmation';cs.append(z)
def aligned_compare(cdir,rdir):
 dirs=[cdir,rdir]
 frames=[pd.read_csv(p/'executed_daily_nav.csv').set_index('date') for p in dirs]
 dates=frames[0].index.union(frames[1].index).sort_values()
 normalized=[];leading=[]
 for p,df in zip(dirs,frames):
  missing=dates.difference(df.index)
  if len(missing) and not all(missing<df.index.min()):
   raise ValueError('不允许填补内部或末尾NAV缺口')
  dest=R/'attribution_aligned'/p.name;dest.mkdir(parents=True,exist_ok=True)
  out=df.reindex(dates)
  for col,val in [('nav',1.),('cash',1.),('stock_pnl',0.),('fee',0.),('stock_exposure',0.),('residual',0.)]:out.loc[missing,col]=val
  out.reset_index().rename(columns={'index':'date'}).to_csv(dest/'executed_daily_nav.csv',index=False)
  link=dest/'executed_stock_contributions.csv'
  if not link.exists():link.symlink_to((p/'executed_stock_contributions.csv').resolve())
  normalized.append(dest);leading.append(list(missing))
 result=compare_contributions(*normalized)
 result['leading_cash_only_dates']=leading
 return result
attribution={}
for folder,cid,rid in [('path4',AR,A),('hk13',H1,H1R),('hk13',H3,H3R)]:
 out={}
 for w in W:
  out[w]=aligned_compare(R/folder/(cid+'__'+w),R/folder/(rid+'__'+w))
 attribution[cid]=out
(R/'attribution.json').write_text(json.dumps(attribution,ensure_ascii=False,indent=2,allow_nan=False))
audit={folder:json.loads((R/folder/'contribution_audit.json').read_text()) for folder in ['path4','hk13']}
S=dict(run_id='20261231_01',as_of='2026-12-30',scorecards=cs,nav_audit={f:dict(windows=len(x),max_error=max(a['max_absolute_error'] for a in x.values())) for f,x in audit.items()},promotion_count=0,active_added=0,evicted=0,archived=0)
(R/'scorecard.json').write_text(json.dumps(S,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
for c in cs:print(c['path'],c['outcome'],{w:{k:round(v,5) for k,v in c['delta'][w].items()} for w in ['since_2020_01','since_2023_01']})
