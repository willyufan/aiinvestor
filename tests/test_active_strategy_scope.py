from __future__ import annotations

import json
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import patch

import backtest_hkconnect as hk
import backtest_marketcap_etf as ashare
from scripts import active_strategy_scope as scope


class ActiveStrategyScopeTest(unittest.TestCase):
    def test_top_n_backfills_after_filtering_all_reference_sources(self) -> None:
        eligible = {"csv_first", "csv_second", "live_first", "live_second", "tracked"}
        ranked = ("undefined", "archived", "live_first", "live_second")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            comparison = root / "comparison.csv"
            comparison.write_text(
                "strategy_id,strategy_base_id,sample_tag,cagr\n"
                "undefined,undefined,since_2020_01,0.9\n"
                "archived,archived,since_2020_01,0.8\n"
                "csv_first,csv_first,since_2020_01,0.7\n"
                "csv_second,csv_second,since_2020_01,0.6\n",
                encoding="utf-8",
            )
            for market, collect, eligible_helper, winner_file in (
                ("a_share", scope.collect_ashare_refresh_active_ids,
                 "_eligible_ashare_ids", "weighted_track_winners.json"),
                ("hkconnect", scope.collect_hkconnect_refresh_active_ids,
                 "_eligible_hkconnect_ids", "tracked_winners_hkconnect.json"),
            ):
                with self.subTest(market=market):
                    (root / winner_file).write_text(json.dumps([
                        {"strategy_id": "archived"}, {"strategy_id": "tracked"}
                    ]), encoding="utf-8")
                    (root / "strategy_registry.json").write_text(json.dumps({
                        "strategies": [{"market_scope": market, "strategy_id": "undefined"}],
                        "winner_leaderboards": {
                            market: {"entries": [{"strategy_id": name} for name in ranked]}
                        },
                    }), encoding="utf-8")

                    def research_file(name, **_):
                        return comparison if name.endswith(".csv") else root / name

                    with (
                        patch.object(scope, "RESULTS_LIVE_DIR", root),
                        patch.object(scope, eligible_helper, return_value=eligible),
                        patch.object(scope, "existing_research_file", side_effect=research_file),
                    ):
                        self.assertEqual(
                            {"csv_first", "live_first", "tracked"}, collect(include_top_n=1)
                        )
                        self.assertEqual(eligible, collect(include_top_n=5))

    def test_real_definition_sets_exclude_archived_strategies(self) -> None:
        ashare_archive = (
            ashare.get_archive_strategy_base_ids()
            | set(ashare.PATH2_ARCHIVED_STRATEGY_BASE_IDS)
            | set(ashare.PATH3_ARCHIVED_WEEKLY_STRATEGY_IDS)
        )
        a_ids = scope._eligible_ashare_ids()
        self.assertIn(ashare.WINNER_ONLY_STRATEGY_ID, a_ids)
        self.assertTrue(a_ids.isdisjoint(ashare_archive))
        hk_ids = scope._eligible_hkconnect_ids()
        self.assertTrue(hk_ids)
        self.assertTrue(hk_ids.isdisjoint(hk.HK_ARCHIVED_STRATEGY_IDS))

    def test_empty_ashare_refresh_stops_before_loading_data(self) -> None:
        with (
            patch.object(ashare, "collect_ashare_refresh_active_ids", return_value=set()),
            patch.object(ashare, "prepare_data") as prepare,
        ):
            with self.assertRaisesRegex(SystemExit, "No refresh_active strategy IDs"):
                ashare.main(["--family-scope", "refresh_active"])
            prepare.assert_not_called()

    def test_daily_hk_refresh_uses_top_one_and_stops_on_empty_scope(self) -> None:
        args = Namespace(
            allow_hk_akshare_fallback=False,
            start_date="2020-01-01",
            end_date="2026-12-17",
            sample_tags="",
            only_strategy_ids="",
            family_scope="tracked_active",
        )
        with (
            patch.object(hk, "parse_args", return_value=args),
            patch.object(hk, "TUSHARE_DAILY_TOKEN", "test"),
            patch.object(hk, "ensure_hk_directories"),
            patch.object(hk.ts, "pro_api"),
            patch.object(hk, "collect_hkconnect_refresh_active_ids", return_value=set()) as collect,
            patch.object(hk, "prepare_hkconnect_data") as prepare,
        ):
            with self.assertRaisesRegex(SystemExit, "No tracked_active strategy IDs"):
                hk.main()
            collect.assert_called_once_with(include_top_n=1)
            prepare.assert_not_called()
