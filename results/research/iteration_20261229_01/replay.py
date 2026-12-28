"""只重定向输出的隔离原引擎回放；不改变策略、行情、成交或费用。"""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
import backtest_marketcap_etf as e
out=Path(__file__).resolve().parent/'ashare_replay'
out.mkdir(exist_ok=True)
e.build_output_dir=lambda sid,tag:out/(sid+'__'+tag)
e.build_pool_output_dir=e.build_output_dir
e.main(['--end-date','2026-12-28','--sample-tags','since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01','--only-base-ids','core_explore_80_20_total_mv_winner_core__aggr_05_95_prom8_core_multifactor_shape_control_20261008_manual,core_explore_80_20_total_mv_winner_core__aggr_05_95_prom8_sat_three_stage_buffered_cost_guard_risk20_breadth_v20260907','--comparison-csv',str(out/'comparison.csv')])
