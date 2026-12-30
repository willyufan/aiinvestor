"""静态圈定估值修复分支可达集合；不能凭可达性断言历史净值有误。"""
import json,hashlib
from pathlib import Path
import backtest_marketcap_etf as e
from scripts.active_strategy_scope import collect_ashare_refresh_active_ids
R=Path(__file__).resolve().parent
rows=[]
for sid in sorted(collect_ashare_refresh_active_ids()):
 base=e.strip_weekly_overlay_suffix(sid);variant=e.extract_winner_variant_id(base)
 config={'core_source_mode':'winner_core','base_weight_method':'total_mv' if '_total_mv_' in sid else 'equal_weight'}
 if variant:config.update(e._winner_variant_config(variant))
 if sid!=base:
  matches=[x for x in e.build_satellite_overlay_variants(base,'',config) if x['strategy_base_id']==sid]
  if matches:config=matches[0]
 frequency=config.get('risk_evaluation_frequency','monthly');scope=config.get('risk_overlay_scope','')
 susceptible=frequency=='weekly' and scope in {'satellite_only','portfolio_only'}
 rows.append(dict(strategy_base_id=sid,risk_frequency=frequency,scope=scope,susceptible=susceptible,classification='静态分支可达；空卫星影响satellite，空日期也可能影响portfolio，不证明实际净值偏差'))
audit_path=R/'cohort_batch1/contribution_audit.json'
audits=json.loads(audit_path.read_text()) if audit_path.exists() else {}
complete={k.rsplit('__since_',1)[0] for k in audits if sum(t.startswith(k.rsplit('__since_',1)[0]+'__since_') for t in audits)==5}
remaining=[x['strategy_base_id'] for x in rows if x['susceptible'] and x['strategy_base_id'] not in complete]
result=dict(active_count=len(rows),susceptible_count=sum(x['susceptible'] for x in rows),scope_counts={s:sum(x['susceptible'] and x['scope']==s for x in rows) for s in ['satellite_only','portfolio_only']},engine_sha256=hashlib.sha256(Path(e.__file__).read_bytes()).hexdigest(),audited_ids=sorted(complete),remaining_ids=remaining,rows=rows)
result['next_command']='AIINVESTOR_FORCE_OFFLINE=1 .venv/bin/python scripts/audit_executed_contributions.py --market ashare --only-base-ids '+','.join(remaining[:2])+' --sample-tags since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01 --end-date 2026-12-30 --output-dir results/research/iteration_20261231_01/cohort_batch2'
(R/'engine_cohort.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print('活跃/可达/已审计',len(rows),result['susceptible_count'],len(complete))
