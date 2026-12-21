from __future__ import annotations

from typing import Any

from scripts.results_layout import (
    A_SHARE_SCOPE,
    HKCONNECT_SCOPE,
    RESULTS_LIVE_DIR,
    existing_research_file,
    normalize_market_scope,
)
from scripts.winner_id_utils import collect_csv_topn, collect_ids, load_json


def _collect_leaderboard_topn(
    obj: Any, target: set[str], top_n: int, eligible_ids: set[str]
) -> None:
    if top_n <= 0:
        return
    if isinstance(obj, dict):
        entries = obj.get("entries")
        if isinstance(entries, list):
            selected = 0
            for item in entries:
                if not isinstance(item, dict):
                    continue
                strategy_id = str(item.get("strategy_id") or item.get("strategy_base_id") or "")
                if strategy_id in eligible_ids:
                    target.add(strategy_id)
                    selected += 1
                    if selected == top_n:
                        break
            return
        for value in obj.values():
            _collect_leaderboard_topn(value, target, top_n, eligible_ids)
    elif isinstance(obj, list):
        for item in obj:
            _collect_leaderboard_topn(item, target, top_n, eligible_ids)


def _collect_live_registry_ids(
    market_scope: str,
    target: set[str],
    *,
    eligible_ids: set[str],
    leaderboard_top_n: int = 1,
    include_core_active: bool = True,
) -> None:
    payload = load_json(RESULTS_LIVE_DIR / "strategy_registry.json")
    if not isinstance(payload, dict):
        return

    def add_items(items: Any) -> None:
        if not isinstance(items, list):
            return
        for item in items:
            if not isinstance(item, dict):
                continue
            scope = normalize_market_scope(str(item.get("market_scope") or A_SHARE_SCOPE))
            if scope != market_scope:
                continue
            strategy_id = str(item.get("strategy_id") or item.get("strategy_base_id") or "")
            if strategy_id:
                target.add(strategy_id)

    add_items(payload.get("strategies"))
    if include_core_active:
        add_items(payload.get("core_active_strategies"))
    leaderboards = payload.get("winner_leaderboards") or {}
    if isinstance(leaderboards, dict):
        _collect_leaderboard_topn(
            leaderboards.get(market_scope) or {}, target, leaderboard_top_n, eligible_ids
        )


def _eligible_ashare_ids() -> set[str]:
    from backtest_marketcap_etf import get_refresh_eligible_strategy_base_ids

    return get_refresh_eligible_strategy_base_ids()


def _eligible_hkconnect_ids() -> set[str]:
    from backtest_hkconnect import (
        HK_ARCHIVED_STRATEGY_IDS,
        HK_EXPANSION_VARIANTS,
        HK_PATH1_VARIANTS,
        HK_PATH2_VARIANTS,
        HK_PATH3_VARIANTS,
    )

    variants = HK_PATH1_VARIANTS + HK_PATH2_VARIANTS + HK_PATH3_VARIANTS + HK_EXPANSION_VARIANTS
    return {str(variant["strategy_id"]) for variant in variants} - HK_ARCHIVED_STRATEGY_IDS


def _collect_core_active_ids(target: set[str]) -> None:
    payload = load_json(existing_research_file("core_active_registry.json"))
    if not isinstance(payload, dict):
        return
    for key in ("current_winner_ids", "current_refresh_only_ids"):
        for value in payload.get(key) or []:
            if value:
                target.add(str(value))
    collect_ids(payload.get("strategies") or [], target)
    collect_ids(payload.get("refresh_only_strategies") or [], target)


def collect_ashare_refresh_active_ids(*, include_top_n: int = 1) -> set[str]:
    eligible_ids = _eligible_ashare_ids()
    strategy_ids: set[str] = set()
    collect_ids(load_json(existing_research_file("weighted_track_winners.json")), strategy_ids)
    _collect_core_active_ids(strategy_ids)
    _collect_live_registry_ids(
        A_SHARE_SCOPE, strategy_ids, eligible_ids=eligible_ids, leaderboard_top_n=include_top_n
    )
    collect_csv_topn(
        existing_research_file("strategy_comparison_base_method.csv"),
        id_col="strategy_base_id",
        target=strategy_ids,
        top_n=include_top_n,
        eligible_ids=eligible_ids,
    )
    return strategy_ids & eligible_ids


def collect_ashare_live_active_ids(*, include_top_n: int = 5) -> set[str]:
    eligible_ids = _eligible_ashare_ids()
    strategy_ids: set[str] = set()
    _collect_live_registry_ids(
        A_SHARE_SCOPE,
        strategy_ids,
        eligible_ids=eligible_ids,
        leaderboard_top_n=include_top_n,
        include_core_active=False,
    )
    return strategy_ids & eligible_ids


def collect_hkconnect_refresh_active_ids(*, include_top_n: int = 5) -> set[str]:
    eligible_ids = _eligible_hkconnect_ids()
    strategy_ids: set[str] = set()
    collect_ids(
        load_json(existing_research_file("tracked_winners_hkconnect.json", market_scope=HKCONNECT_SCOPE)),
        strategy_ids,
    )
    _collect_live_registry_ids(
        HKCONNECT_SCOPE, strategy_ids, eligible_ids=eligible_ids, leaderboard_top_n=include_top_n
    )
    collect_csv_topn(
        existing_research_file("strategy_comparison_hkconnect.csv", market_scope=HKCONNECT_SCOPE),
        id_col="strategy_id",
        target=strategy_ids,
        top_n=include_top_n,
        eligible_ids=eligible_ids,
    )
    return strategy_ids & eligible_ids


def collect_hkconnect_live_active_ids(*, include_top_n: int = 5) -> set[str]:
    eligible_ids = _eligible_hkconnect_ids()
    strategy_ids: set[str] = set()
    _collect_live_registry_ids(
        HKCONNECT_SCOPE,
        strategy_ids,
        eligible_ids=eligible_ids,
        leaderboard_top_n=include_top_n,
        include_core_active=False,
    )
    return strategy_ids & eligible_ids
