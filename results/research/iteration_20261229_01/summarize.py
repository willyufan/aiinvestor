"""从隔离实跑产物生成评分卡与描述性股票贡献；不更新正式赢家。"""
from pathlib import Path
import json,datetime,hashlib
import pandas as pd
R=Path(__file__).resolve().parent;ROOT=R.parents[2]
D=ROOT/'results/research/domestic_ai/experiments/20261229_01'
W=['since_2017_01','since_2020_01','since_2023_01','since_2025_01','since_2026_01']
MET=['cagr','sharpe_ratio','max_drawdown','average_annual_turnover','cumulative_trading_cost']
A='core_explore_80_20_total_mv_winner_core__aggr_05_95_prom8_core_multifactor_shape_control_20261008_manual'
AR='core_explore_80_20_total_mv_winner_core__aggr_05_95_prom8_sat_three_stage_buffered_cost_guard_risk20_breadth_v20260907'
H='hkconnect_path2_theme_entry10_20261006';HR='hkconnect_path2_theme_entry11_20261007'
def card(candidate,ref,c,r,path,hyp,outcome,windows):
 delta={w:{m:c[w][m]-r[w][m] for m in c[w] if m in r[w] and isinstance(c[w][m],(int,float))} for w in windows}
 breaches=[]
 for w in ['since_2020_01','since_2023_01']:
  if w not in delta:continue
  z=delta[w]
  for m,t in [('cagr',-.03),('max_drawdown',-.05),('sharpe_ratio',-.3)]:
   if z[m]<t:breaches.append({'window':w,'metric':m,'delta':z[m],'floor':t})
 return dict(candidate_id=candidate,current_winner_or_robust_id=ref,path=path,hypothesis=hyp,windows=windows,candidate_metrics=c,current_winner_or_robust_metrics=r,delta=delta,stability_breaches=breaches,outcome=outcome,affects_official_winners=False,counts_as_new_id=False)
def from_frame(frame,col,sid):
 return {row.sample_tag:{m:float(getattr(row,m)) for m in MET} for row in frame[frame[col]==sid].itertuples()}
cards=[]
a=pd.read_csv(R/'ashare_replay/comparison.csv')
cards.append(card(A,AR,from_frame(a,'strategy_base_id',A),from_frame(a,'strategy_base_id',AR),'ashare_path1','冻结父形态多因子能否降低中窗回撤至少3pp且CAGR不损失超过3pp。','reject',W))
h=pd.read_csv(R/'hkconnect/strategy_comparison_hkconnect.csv')
cards.append(card(H,HR,from_frame(h,'strategy_id',H),from_frame(h,'strategy_id',HR),'hkconnect_path2','新数据与修复行情下入口扩大优势能否脱离少数股票且不继续落后中窗。','archive',W))
def risk_frame(path,case):
 d=pd.read_csv(path);out={}
 for row in d[d.omit==case].itertuples():
  out['since_'+str(row.year)+'_01']={'cagr':row.cagr/100,'sharpe_ratio':row.sharpe,'max_drawdown':row.dd/100,'average_annual_turnover':row.turn/100}
 return out
pw=W[1:]
cs=risk_frame(D/'risk_shrink/wide_corr_25.csv','control');wr=risk_frame(D/'risk/wide_corr_25.csv','control');rr=risk_frame(D/'risk/ref_raw_25.csv','control')
z=card('wide_corr_25_covdiag25','wide_corr_25',cs,wr,'domestic_ai_focus','仅预算协方差25%向对角收缩；期望中窗回撤改善≥1pp且CAGR损失≤3pp。','reject',pw)
z['counts_as_new_id']=True
z['strong_reference']={'candidate_id':'ref_raw_25','metrics':rr,'delta':{w:{m:cs[w][m]-rr[w][m] for m in cs[w]} for w in pw}}
z['cost_and_omit']={case:{'candidate':risk_frame(D/'risk_shrink/wide_corr_25.csv',case),'frozen_parent':risk_frame(D/'risk/wide_corr_25.csv',case),'strong_reference':risk_frame(D/'risk/ref_raw_25.csv',case)} for case in ['double','300502.SZ']}
z['limitations']=['连续净值四窗相互重叠，2017缺口为路径起点2020','固定事后股票池；缺独立前向样本','公司行动未逐一独立审计；缺协方差回退仍需审计','结构预算估计压力测试不等于可晋级策略']
cards.insert(0,z)
attr=json.loads((R/'hk_attribution.json').read_text())
# 按年度可加总的对数股票贡献差；仅描述性归因，不重选股票。
frames=[]
for sid in [H,HR]:
 p=R/'hkconnect'/(sid+'__since_2017_01');daily=pd.read_csv(p/'executed_daily_nav.csv');stocks=pd.read_csv(p/'executed_stock_contributions.csv')
 prev=daily.nav.shift(fill_value=1.);ret=daily.nav/prev-1
 import numpy as np
 daily['link']=np.where(ret==0,1.,np.log1p(ret)/ret.replace(0,1.))
 stocks=stocks.merge(daily[['date','link']],on='date',validate='many_to_one');stocks['log']=stocks.return_contribution*stocks.link;stocks['year']=pd.to_datetime(stocks.date).dt.year
 frames.append(stocks.groupby(['year','ts_code']).log.sum())
years=(frames[0].subtract(frames[1],fill_value=0)).rename('log_delta').reset_index();years.to_csv(R/'hk_year_stock_delta.csv',index=False)
audit=json.loads((R/'hkconnect/contribution_audit.json').read_text())
logs={}
for p in R.glob('*.log'):
 s=p.stat();logs[p.name]={'birth':datetime.datetime.fromtimestamp(s.st_birthtime).astimezone().isoformat(),'last_write':datetime.datetime.fromtimestamp(s.st_mtime).astimezone().isoformat(),'log_span_seconds':round(s.st_mtime-s.st_birthtime,3)}
out={'run_id':'20261229_01','generated_at':datetime.datetime.now().astimezone().isoformat(),'market_as_of':{'ashare':'2026-12-28','hkconnect':'2026-12-24','domestic_ai':'2026-12-28'},'metric_units':'CAGR/MaxDD为小数，turnover为年倍数；delta=candidate-reference','scorecards':cards,'hk_attribution':attr,'hk_nav_audit_max_error':max(x['max_absolute_error'] for x in audit.values()),'kb_pilot':{'status':'blocked_coverage','outcome':'reject','counts_as_strategy_experiment':False,'base_id':'core_explore_60_40_equal_weight_winner_core','required_positive_tool':'query_earnings_revision','positive_coverage_ratio':.0158,'required_minimum':.10,'date_failed':'2026-09-30','new_mcp_calls':0,'new_credits':0,'snapshot_hash':'e89f47604416fe225b486e46c1aca06cf79b13b41f696d5640e998c58eb9e20d','affects_official_winners':False},'ashare_attribution':{'status':'blocked','residual_before':.8997318495093951,'residual_after_gross_filter':.8997318495093951,'interpretation':'混入gross影子账户已单测修正，但A1 overlay账户仍无法重构；不得声称实际贡献已验证。'},'log_time_evidence':logs,'research_budget':{'target_line_shares':{'domestic_ai':.5,'ashare':.25,'hkconnect':.25},'target_mechanism_shares':{'new_mechanism':.4,'optimization':.4,'robustness':.2},'note':'实际时间按各日志跨度估算，存在缓冲/并发；不是精确CPU计量，不声称达到50/25/25或40/40/20。三线实验均完成，新增1结构稳健性候选、A1/HK各1假设确认。'}}
(R/'scorecard.json').write_text(json.dumps(out,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
# 原始证据可留本机；提交摘要与哈希，避免数百MiB明细入库。
manifest=[]
for folder in [R/'ashare_replay',R/'hkconnect',D]:
 for p in sorted(folder.rglob('*')):
  if p.is_file():manifest.append({'path':str(p.relative_to(ROOT)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(R/'evidence_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
print([(x['candidate_id'],x['outcome'],len(x['stability_breaches'])) for x in cards]);print('HK最大误差',out['hk_nav_audit_max_error'])
