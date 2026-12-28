"""固定原Path2 ID与快照的隔离接入/覆盖pilot，不进入正式榜单。"""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT))
import backtest_marketcap_etf as e
out=ROOT/'data_cache/kb_web/backtests/pilot_20261229_01'
e.build_pool_output_dir=lambda sid,tag:out/(sid+'__'+tag)
e.build_output_dir=e.build_pool_output_dir
snapshot=next((ROOT/'data_cache/kb_web/snapshots').rglob('*.json'))
e.main(['--end-date','2026-12-28','--sample-tags','since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01','--only-base-ids','core_explore_60_40_equal_weight_winner_core','--comparison-csv',str(out/'baseline_comparison.csv'),'--kb-snapshot',str(snapshot),'--kb-require-tool','query_earnings_revision','--kb-overlay-weight','0.20','--kb-min-coverage','0.10'])
