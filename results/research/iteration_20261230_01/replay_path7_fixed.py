import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
import backtest_marketcap_etf as e
out=Path(__file__).resolve().parent/'path7_fixed'
out.mkdir(exist_ok=True)
e.build_output_dir=lambda sid,tag:out/(sid+'__'+tag)
e.build_pool_output_dir=e.build_output_dir
e.main(['--end-date','2026-12-28','--sample-tags','since_2017_01,since_2020_01,since_2023_01,since_2025_01,since_2026_01','--only-base-ids','core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar,core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar,core_explore_80_20_equal_weight_winner_core__aggr_08_92_prom6_cost_guard_cap54_hold5_turn05_exit98_risk16_weekly','--comparison-csv',str(out/'comparison.csv')])
