import unittest
import pandas as pd
from scripts.audit_executed_contributions import reconstruct

class ExecutedContributionTests(unittest.TestCase):
    def fixtures(self):
        dates=pd.to_datetime(['2026-01-02','2026-01-05','2026-01-06'])
        prices=pd.DataFrame({'A':[10.,11.,12.], 'B':[20.,18.,19.]},index=dates)
        events=[{'date':dates[0],'before':{},'cash_before':1.,'after':{'A':.5},'cash_after':.49,'fee':.01},
                {'date':dates[1],'before':{'A':.55},'cash_before':.49,'after':{'B':.72},'cash_after':.30,'fee':.02}]
        equity=pd.DataFrame({'date':[dates[0],dates[1],dates[2]],'nav':[1.,1.02,1.06]})
        return prices,events,equity
    def test_executed_switch_cost_and_cash_reconstruct_nav(self):
        prices,events,equity=self.fixtures()
        daily,stocks,audit=reconstruct(prices,events,equity,'2026-01-06')
        self.assertTrue(audit['passed'])
        self.assertAlmostEqual(float(stocks[stocks.ts_code=='A'].pnl.sum()),.05)
        self.assertAlmostEqual(float(stocks[stocks.ts_code=='B'].pnl.sum()),.04)
        self.assertAlmostEqual(float(daily.fee.sum()),.03)
        self.assertAlmostEqual(float(daily.iloc[-1].nav),1.06)
    def test_wrong_actual_positions_fail_closed(self):
        prices,events,equity=self.fixtures();events[1]['before']['A']=.56
        with self.assertRaises(ValueError):reconstruct(prices,events,equity,'2026-01-06')
    def test_nav_mismatch_fails_closed(self):
        prices,events,equity=self.fixtures();equity.loc[2,'nav']=1.07
        with self.assertRaises(ValueError):reconstruct(prices,events,equity,'2026-01-06')
    def test_future_prices_do_not_change_past(self):
        prices,events,equity=self.fixtures()
        a,_,_=reconstruct(prices,events,equity,'2026-01-05')
        prices.iloc[2]=[999.,999.]
        b,_,_=reconstruct(prices,events,equity,'2026-01-05')
        pd.testing.assert_frame_equal(a,b)

class LinkedContributionTests(unittest.TestCase):
    def test_runner_excludes_gross_shadow_account_trades(self):
        import json
        import sys
        import tempfile
        from pathlib import Path
        from types import SimpleNamespace
        from unittest.mock import patch
        import backtest_marketcap_etf as engine
        from scripts import audit_executed_contributions as audit

        dates = pd.to_datetime(['2026-01-02', '2026-01-05'])
        prices = pd.DataFrame({'A': [10., 10.]}, index=dates)

        def run(prepared, config):
            positions, cash = pd.Series(dtype=float), 1.
            gross_positions, gross_cash = pd.Series(dtype=float), 1.
            for day in dates:
                positions, cash, *_ = engine.compute_rebalance_trades(
                    positions, cash, pd.Series({'A': .5}), day, ['A'])
                gross_positions, gross_cash, *_ = engine.compute_rebalance_trades(
                    gross_positions, gross_cash, pd.Series({'A': .5}), day, ['A'],
                    buy_commission=0., sell_commission_rate=0., stamp_rate_override=0.)
            return (pd.DataFrame({'date': dates, 'nav': [1., positions.sum() + cash]}),)

        def invoke(args):
            engine.run_backtest(SimpleNamespace(price_ffill=prices),
                                {'strategy_base_id': 'test', 'sample_tag': 'since_2026_01'})

        with tempfile.TemporaryDirectory(dir=audit.ROOT / 'results/research') as tmp:
            argv = ['audit', '--market', 'ashare', '--only-base-ids', 'test',
                    '--sample-tags', 'since_2026_01', '--end-date', '2026-01-05',
                    '--output-dir', tmp]
            with patch.object(engine, 'run_backtest', run), \
                    patch.object(engine, 'main', invoke), \
                    patch.object(engine, 'compute_rebalance_trades', engine.compute_rebalance_trades), \
                    patch.object(engine, 'build_output_dir', None, create=True), \
                    patch.object(engine, 'build_pool_output_dir', engine.build_pool_output_dir), \
                    patch.object(sys, 'argv', argv):
                audit.main()
            result = json.loads((Path(tmp) / 'contribution_audit.json').read_text())
            self.assertTrue(result['test__since_2026_01']['passed'])
            self.assertEqual(result['test__since_2026_01']['trade_calls'], 2)

    def test_comparison_reconstructs_log_nav_difference(self):
        import tempfile
        from pathlib import Path
        from scripts.audit_executed_contributions import compare_contributions
        prices,events,equity=ExecutedContributionTests().fixtures()
        a,stocks,_=reconstruct(prices,events,equity,'2026-01-06')
        with tempfile.TemporaryDirectory() as tmp:
            paths=[Path(tmp)/'a',Path(tmp)/'b']
            for p in paths:
                p.mkdir();a.to_csv(p/'executed_daily_nav.csv',index=False);stocks.to_csv(p/'executed_stock_contributions.csv',index=False)
            comparison=compare_contributions(*paths)
            self.assertAlmostEqual(comparison['net_log_return_delta'],0.)
            self.assertAlmostEqual(comparison['reconciliation_residual'],0.)
