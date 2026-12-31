from pathlib import Path
import json,hashlib,datetime
R=Path(__file__).resolve().parent;ROOT=R.parents[2];D=R.parent/'domestic_ai/experiments/20270101_01'
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  while block:=f.read(1024*1024):h.update(block)
 return {'path':str(p.relative_to(ROOT)),'bytes':p.stat().st_size,'sha256':h.hexdigest()}
# 不包括会在暂存时写回的本地清单/控制日志，避免循环哈希。
excluded={'initial_files.json','initial_status.bin','evidence_manifest.json','commit_files.json','staging.log'}
outputs=[digest(p) for root in [R,D] for p in sorted(root.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and 'public_details_validation' not in p.parts and p.name not in excluded]
sources=[digest(ROOT/n) for n in ['backtest_hkconnect.py','backtest_marketcap_etf.py','scripts/path8_execution.py','scripts/domestic_ai_core.py','scripts/hk_adjustment.py','scripts/audit_executed_contributions.py','scripts/research_iteration_guard.py','scripts/event_theme_backtest_entry.py','results/research/a_share/event_theme_registry.json','results/research/a_share/event_theme_candidates.jsonl','data_cache/trade_calendar.csv','data_cache/stock_basic.csv']]
cache=[]
for n in ['daily','adj_factor','daily_basic','fina_indicator','index_daily','index_weight','hkconnect/basic','hkconnect/daily_adj']:
 for p in sorted((ROOT/'data_cache'/n).glob('*.csv')):cache.append(digest(p))
for n in ['prepared_panel_cache','monthly_factor_cache','hkconnect/factor_cache']:
 for p in sorted((ROOT/'data_cache'/n).glob('*20261231*')):
  if p.is_file():cache.append(digest(p))
manifest={'as_of':'2026-12-31','generated_at':datetime.datetime.now().astimezone().isoformat(),'outputs':outputs,'sources':sources,'cache_inputs':cache,'large_raw_policy':'inputs.pkl/逐单/逐股贡献/完整选择事件与行情留本机；净值摘要配置和哈希提交。远程复现需要相同本地行情，哈希不代替数据本身。'}
(R/'evidence_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n');print('输出',len(outputs),'源码',len(sources),'行情缓存哈希',len(cache))
