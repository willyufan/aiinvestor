"""汇总逐线假设、指标、相同目标消融与限制，不写正式winner。"""
from pathlib import Path
import json,datetime
import pandas as pd,numpy as np
R=Path(__file__).resolve().parent;D=R.parent/'domestic_ai/experiments/20270101_01'
W=['since_2017_01','since_2020_01','since_2023_01','since_2025_01','since_2026_01']
M=['cagr','sharpe_ratio','max_drawdown','average_annual_turnover','cumulative_trading_cost']
def read(folder,sid):
    return {w:{k:float(json.loads((folder/(sid+'__'+w)/'summary.json').read_text())['metrics'][k]) for k in M} for w in W}
def risk(folder,sid,case):
    f=pd.read_csv(D/folder/(sid+'.csv'))
    return {f'since_{x.year}_01':dict(cagr=x.cagr/100,sharpe_ratio=x.sharpe,max_drawdown=x.dd/100,average_annual_turnover=x.turn/100) for x in f[f.omit==case].itertuples()}
def card(path,cid,rid,c,r,h):
    delta={w:{k:c[w][k]-r[w][k] for k in c[w]} for w in c}
    breaches=[dict(window=w,metric=k,delta=delta[w][k],floor=f) for w in ['since_2020_01','since_2023_01'] for k,f in [('cagr',-.03),('max_drawdown',-.05),('sharpe_ratio',-.3)] if w in delta and delta[w][k]<f]
    return dict(path=path,candidate_id=cid,current_winner_or_robust_id=rid,windows=list(c),candidate_metrics=c,current_winner_or_robust_metrics=r,delta=delta,hypothesis=h,stability_breaches=breaches,outcome='reject' if breaches else 'keep_watch',affects_official_winners=False)
cs=[];cid='wide_corr_25_frozenexec25';rid='wide_corr_25_totalcny25'
c=card('domestic_ai_focus',cid,rid,risk('risk_projected',cid,'control'),risk('risk_projected',rid,'control'),'冻结25/26阈值，检验执行后20日实际波动中位数/P90是否均低于父版；未来26%硬上限命题独立检验，不因执行约束合规而默认未来合规。')
c['experiment_kind']='new_hypothesis_confirmation';c['calibration']=json.loads((R/'path8_calibration.json').read_text());c['risk_decomposition']=json.loads((R/'path8_risk_decomposition.json').read_text());c['stress_scenarios']={};c['execution_checks']={}
for case in ['control','double','300502.SZ']:
    c['stress_scenarios'][case]={sid:risk(folder,sid,case) for sid,folder in [(cid,'risk_projected'),(rid,'risk_projected'),('wide_corr_25','risk_diagnostic'),('ref_raw_25','risk_diagnostic')]}
    f=pd.read_csv(D/'risk_projected'/(cid+'_'+case+'_execution_risk.csv'))
    c['execution_checks'][case]={'executions':len(f),'max_total_cny_risk':float(f.total_cny_risk.max()),'max_prediction_error':float(f.prediction_error.max()),'missing_pairs':int(f.total_missing_pairs.sum()),'infeasible_on_grid':int((~f.projection_feasible).sum())}
    assert f.total_cny_risk.max()<=.26 and f.prediction_error.max()<=1e-10 and not f.total_missing_pairs.sum()
c['hypothesis_result']='执行实现仍合规；未来硬上限明确否定。相对totalcny25后20日波动中位数/P90基本相同，未支持投影提高未来风险预测能力；相对wide父版尾部有所改善。保持keep_watch，不晋级。'
c['limitations']=['四窗连续账户切片，不是四份独立样本','12/31新信号的次日执行NOT RUN，尚无独立前向证据','2017不适用，本路径2020起；成本、容量、PIT/历史池未全面独立审计']
cs.append(c)
e=json.loads((R/'event_nextclose.json').read_text());keys=['20d','40d','60d'];cm={h:e['candidate_metrics'][f'event_matched__cost1__{h}'] for h in keys};rm={h:e['candidate_metrics'][f'path4_matched__cost1__{h}'] for h in keys}
c={'path':'ashare_path5','candidate_id':e['candidate_id'],'current_winner_or_robust_id':e['reference_id'],'basket_id':e['basket_id'],'windows':keys,'candidate_metrics':cm,'current_winner_or_robust_metrics':rm,'delta':{h:{k:None for k in M} for h in keys},'hypothesis':'冻结同敞口事件篮子信号后次日收盘成交，扣费20/40/60日持续正收益，60日优于事件前Path4冻结持仓。','experiment_kind':'new_hypothesis_confirmation','outcome':'reject','reason':'40/60日扣费净收益为负，否定持续性联合假设；强参照600183.S H在7/21涨停无法按预登记买入，其比较fail closed，不能声称相对胜出。'.replace('600183.S H','600183.SH'),'cost_scenarios':e['candidate_metrics'],'audit_status':e['source_audit_status'],'affects_official_winners':False,'limitations':e['limitations'],'window_gaps':{'since_2017_01':'事件尚未发生，不能形成独立历史事件样本','since_2020_01':'同一2026事件，不能重贴窗口标签','since_2023_01':'同一2026事件，不能重贴窗口标签','since_2025_01':'同一2026事件，不能重贴窗口标签','since_2026_01':'仅单事件20/40/60重叠期限，未通过策略五窗验证'}}
cs.append(c)
parents=json.loads((R/'hk_fixedset_original/experiment_config.json').read_text())['parents']
for cid,rid in parents.items():
    path='hkconnect_'+cid.split('_')[1]
    c=card(path,cid,rid,read(R/'hk_fixedset_original',cid),read(R/'hk_fixedset_original',rid),'同信号日完全固定正式robust最终目标集合/总敞口，仅改为集合内等权；中窗至少一窗DD改善2pp且另一不恶化，并不触3pp/5pp/0.3。')
    c['experiment_kind']='new_mechanism_ablation';c['cost_scenarios']={case:{'candidate':read(R/('hk_fixedset_'+case),cid),'reference':read(R/('hk_fixedset_'+case),rid)} for case in ['original','double']}
    f=pd.read_csv(R/'hk_fixedset_original/fixedset_audit.csv');f=f[f.candidate_id==cid]
    c['fixed_target_validation']={'signal_count':len(f),'same_set':bool(f.same_set.all()),'max_exposure_error':float(f.exposure_error.max()),'max_weight_change':float(f.max_weight_change.max())}
    if f.max_weight_change.max()<1e-12:
        c.update(outcome='archive',archive_only=True,experiment_kind='diagnostic_no_intervention',counts_as_new_experiment=False,reason='原参照在已选集合内本来已等权，权重最大变化仅浮点噪声，NAV不变；停止该无效消融，不计新增策略探索。正式robust仍近窗负收益，进入观察位，不是强稳定winner。')
    elif path=='hkconnect_path4':
        c.update(outcome='keep_watch',reason='中窗CAGR仅小幅提升、2023 DD略恶化，未达到预登记防守支持；2026有收益改善，保留一次前向观察，不扫混合配权比例。')
    else:
        c.update(outcome='reject',reason='中窗DD一好一坏，改善不足2pp，2023与2026收益下降且换手更高；未支持等权防守联合假设，停止该方向扩参。')
    if c['stability_breaches']:c['outcome']='reject'
    c['limitations']=['历史事后假设不是独立OOS','仅佣金模型，未含港股印花税/冲击，未完成容量/最大贡献公司排除，不晋级','固定的是信号日目标集合/敞口；不可交易与费用后实际持仓可不同，不能混称实际权重固定']
    cs.append(c)
nav={}
for name in ['hk_fixedset_original','hk_fixedset_double','cohort_batch2']:
    p=R/name/'contribution_audit.json'
    if p.exists():
        x=json.loads(p.read_text());nav[name]={'windows':len(x),'max_error':max(a['max_absolute_error'] for a in x.values()),'scope_complete':(R/name/'run_scope_audit.json').exists()}
S={'run_id':'20270101_01','as_of':'2026-12-31','scorecards':cs,'nav_audit':nav,'promotion_count':0,'official_active_added':0,'official_evicted':0,'official_archived':0,'research_archived_noop':1,'recorded_at':datetime.datetime.now().astimezone().isoformat()}
(R/'scorecard.json').write_text(json.dumps(S,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
for c in cs:print(c['path'],c['candidate_id'],c['outcome'])
