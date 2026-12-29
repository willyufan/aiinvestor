import unittest
from types import SimpleNamespace
from unittest.mock import patch

import pandas as pd

import backtest_marketcap_etf as engine


class EmptyOverlayValuationTests(unittest.TestCase):
    def run_period(self, week_ends, satellite_codes):
        dates = pd.to_datetime(['2026-10-08', '2026-10-16', '2026-10-30'])
        prices = pd.DataFrame({'A': [10., 11., 12.]}, index=dates)
        prepared = SimpleNamespace(price_ffill=prices, week_end_dates=week_ends)
        with patch.object(engine, 'compute_rebalance_trades', side_effect=AssertionError('不应交易')):
            return engine.apply_weekly_satellite_risk_overlay(
                prepared=prepared, positions=pd.Series({'A': .6}), cash_value=.4,
                gross_positions=pd.Series({'A': .65}), gross_cash_value=.35,
                rebalance_date=dates[0], holding_month_end=dates[-1],
                base_target_weights=pd.Series({'A': .6}), core_codes={'A'},
                satellite_codes=satellite_codes,
                strategy_config={'risk_evaluation_frequency': 'weekly',
                                 'risk_overlay_scope': 'satellite_only'}, overlay_state={})

    def test_empty_satellite_sleeve_keeps_core_mark_to_market(self):
        result = self.run_period([pd.Timestamp('2026-10-16')], set())
        self.assertAlmostEqual(result[0]['A'], .72)
        self.assertAlmostEqual(result[2]['A'], .78)
        self.assertEqual(result[1], .4)
        self.assertEqual(result[3], .35)
        self.assertEqual(result[4], [])
        self.assertEqual(result[5]['weekly_overlay_trading_cost'], 0.)

    def test_no_weekly_evaluation_dates_still_values_period_end(self):
        result = self.run_period([], {'A'})
        self.assertAlmostEqual(result[0].sum() + result[1], 1.12)
        self.assertAlmostEqual(result[2].sum() + result[3], 1.13)
        self.assertEqual(result[5]['weekly_overlay_trade_count'], 0)
