"""只汇总隔离证据；不修改正式榜单或交易配置。"""
from pathlib import Path
import datetime
import hashlib
import json
import numpy as np
import pandas as pd

R = Path(__file__).resolve().parent
ROOT = R.parents[2]
D = ROOT / 'results/research/domestic_ai/experiments/20261230_01'
WINDOWS = ['since_2017_01', 'since_2020_01', 'since_2023_01', 'since_2025_01', 'since_2026_01']
METRICS = ['cagr', 'sharpe_ratio', 'max_drawdown', 'average_annual_turnover', 'cumulative_trading_cost']
A = 'core_explore_80_20_total_mv_winner_core__aggr_05_95_prom8_core_multifactor_shape_control_20261008_manual'
AR = 'core_explore_80_20_total_mv_winner_core__aggr_05_95_prom8_sat_three_stage_buffered_cost_guard_risk20_breadth_v20260907'
P7 = 'core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash50_static_fast_pulse_v3_defbar'
P7R = 'core_explore_80_20_equal_weight_winner_core__path7_crash_resilience_cash70_weekly30_fast_combined_v1_defbar'
P3R = 'core_explore_80_20_equal_weight_winner_core__aggr_08_92_prom6_cost_guard_cap54_hold5_turn05_exit98_risk16_weekly'
H = 'hkconnect_path2_theme_entry11_20261007'
HR = 'hkconnect_path2_high_return_monthly_quality_liquidity_v27_cost_guard'
H7 = 'hkconnect_path7_barbell_quality_growth_biweekly_defensive_core_sleeve_v7'
H7R = 'hkconnect_path7_barbell_quality_growth_biweekly_defensive_v2'


def read_metrics(folder, sid):
    out = {}
    for w in WINDOWS:
        p = folder / (sid + '__' + w) / 'summary.json'
        x = json.loads(p.read_text())
        out[w] = {m: float(x['metrics'][m]) for m in METRICS}
    return out


def risk_metrics(folder, sid, case='control'):
    df = pd.read_csv(folder / (sid + '.csv'))
    result = {'since_' + str(x.year) + '_01': {
        'cagr': x.cagr / 100, 'sharpe_ratio': x.sharpe,
        'max_drawdown': x.dd / 100, 'average_annual_turnover': x.turn / 100,
    } for x in df[df.omit == case].itertuples()}
    trades_path = folder / (sid + '_' + case + '_trades.csv')
    if not trades_path.exists() and case == 'control':
        trades_path = folder / (sid + '_trades.csv')
    if trades_path.exists():
        trades = pd.read_csv(trades_path)
        for window, metrics in result.items():
            metrics['cumulative_cost_drag'] = float(trades.loc[trades.date >= window[6:10], 'cost_drag'].sum())
    return result


def card(candidate, reference, path, c, r, hypothesis, outcome, kind):
    assert c.keys() == r.keys()
    delta = {w: {m: c[w][m] - r[w][m] for m in c[w]} for w in c}
    breaches = []
    for w in ['since_2020_01', 'since_2023_01']:
        for m, floor in [('cagr', -.03), ('max_drawdown', -.05), ('sharpe_ratio', -.3)]:
            if delta[w][m] < floor:
                breaches.append({'window': w, 'metric': m, 'delta': delta[w][m], 'floor': floor})
    return dict(candidate_id=candidate, current_winner_or_robust_id=reference,
                path=path, windows=list(c), candidate_metrics=c,
                current_winner_or_robust_metrics=r, delta=delta,
                stability_breaches=breaches, hypothesis=hypothesis, outcome=outcome,
                experiment_kind=kind, affects_official_winners=False)


cards = []
parent = risk_metrics(D / 'risk_diagnostic', 'wide_corr_25')
ref = risk_metrics(D / 'risk_diagnostic', 'ref_raw_25')
candidate = risk_metrics(D / 'risk_total', 'wide_corr_25_totalcny25')
z = card('wide_corr_25_totalcny25', 'wide_corr_25', 'domestic_ai_focus', candidate, parent,
         '仅新增全组合CNY风险25%约束；中窗CAGR损失不超过3pp且DD均改善至少2pp。', 'keep_watch', 'new_mechanism')
conditions = []
for w in ['since_2020_01', 'since_2023_01']:
    d = z['delta'][w]
    conditions.append(d['cagr'] >= -.03 and d['max_drawdown'] >= .02 and d['sharpe_ratio'] >= -.3)
actual = pd.read_csv(D / 'risk_total/wide_corr_25_totalcny25_control_execution_risk.csv')
conditions.append(bool(actual.total_missing_pairs.sum() == 0 and actual.total_cny_risk.max() <= .26))
z['outcome'] = 'keep_watch' if all(conditions) else 'reject'
z['precommitted_conditions_passed'] = conditions
z['strong_reference'] = {'candidate_id': 'ref_raw_25', 'metrics': ref,
                         'delta': {w: {m: candidate[w][m] - ref[w][m] for m in candidate[w]} for w in candidate}}
z['stress_scenarios'] = {case: {
    'candidate': risk_metrics(D / 'risk_total', 'wide_corr_25_totalcny25', case),
    'parent': risk_metrics(D / 'risk_diagnostic', 'wide_corr_25', case),
    'strong_reference': risk_metrics(D / 'risk_diagnostic', 'ref_raw_25', case),
} for case in ['double', '300502.SZ']}
z['limitations'] = ['2017未覆盖：路径起点2020；四窗均为连续账户切片而非独立样本外',
                    '事后固定股票池、历史公告/通道成分尚未逐条独立验证',
                    '实际风险为成交后可见历史估计，不是未来波动上限；未约束每日漂移风险',
                    '未满足独立滚动样本外/容量晋级条件；不自动晋级']
cards.append(z)
diagnostics = {}
for sid in ['ref_raw_25', 'wide_corr_25']:
    cases = {}
    for case in ['control', 'double', '300502.SZ']:
        mat = pd.read_csv(D / 'risk_diagnostic' / (sid + '_' + case + '_matrix_audit.csv'))
        exe = pd.read_csv(D / 'risk_diagnostic' / (sid + '_' + case + '_execution_risk.csv'))
        cases[case] = dict(min_pair_count=int(mat.min_pair_count.min()),
                           missing_selected_pairs=int(mat.missing_selected_pairs.sum()),
                           min_eigenvalue=float(mat.min_eigenvalue.min()),
                           max_scale_error=float(mat.scale_error.max()),
                           max_actual_a_risk=float(exe.actual_a_risk.max()),
                           max_actual_total_cny_risk=float(exe.total_cny_risk.max()),
                           total_cny_over_26_count=int((exe.total_cny_risk > .26).sum()),
                           missing_total_pairs=int(exe.total_missing_pairs.sum()),
                           executions=len(exe))
    diagnostics[sid] = cases

z = card(A, AR, 'ashare_path1', read_metrics(R / 'ashare_fixed', A), read_metrics(R / 'ashare_fixed', AR),
         '修复漏估值后shape_control能否降低中窗DD且不损失超过3pp CAGR。', 'reject', 'implementation_confirmation')
z['engine_version'] = 'weekly_overlay_period_end_valuation_fix'
old = json.loads((ROOT / 'results/research/iteration_20261229_01/scorecard.json').read_text())['scorecards'][1]
z['old_engine_metric_differences'] = {
    who: {w: {m: current[w][m] - previous[w][m] for m in current[w]}
          for w in WINDOWS}
    for who, current, previous in [
        ('candidate', z['candidate_metrics'], old['candidate_metrics']),
        ('reference', z['current_winner_or_robust_metrics'], old['current_winner_or_robust_metrics'])]}
cards.append(z)

z = card(P7, P7R, 'ashare_path7', read_metrics(R / 'path7_fixed', P7), read_metrics(R / 'path7_fixed', P7R),
         '现金/快跌脉冲防守在新端点是否仍能同时提供中窗CAGR至少3%、近窗非负和可投资防守。', 'reject', 'mechanism_confirmation')
z['strong_external_reference'] = {'candidate_id': P3R, 'metrics': read_metrics(R / 'path7_fixed', P3R),
                                  'meaning': '未缩放周频进攻参照；v1仅是现金/脉冲消融，不以弱参照制造晋级'}
z['outcome'] = ('keep_watch' if all(z['candidate_metrics'][w]['cagr'] >= .03
                                   for w in ['since_2020_01', 'since_2023_01'])
                and z['candidate_metrics']['since_2026_01']['cagr'] >= 0 else 'reject')
cards.append(z)
cards.append(card(H, HR, 'hkconnect_path2', read_metrics(R / 'hk_signal', H), read_metrics(R / 'hk_signal', HR),
                  '入口/信号联接后entry11的中窗收益改善是否同时满足回撤稳定性。', 'reject', 'signal_execution_confirmation'))
cards.append(card(H7, H7R, 'hkconnect_path7', read_metrics(R / 'hkconnect', H7), read_metrics(R / 'hkconnect', H7R),
                  '当前robust的核心防守腿是否在中窗及近窗同时改善DD而无超过3pp收益代价。', 'keep_watch', 'mechanism_confirmation'))

audits = {}
for name in ['ashare_fixed', 'hk_signal', 'hkconnect']:
    data = json.loads((R / name / 'contribution_audit.json').read_text())
    audits[name] = {'windows': len(data), 'max_absolute_error': max(x['max_absolute_error'] for x in data.values())}
logs = {}
for p in R.glob('*.log'):
    s = p.stat()
    logs[p.name] = {'seconds': round(s.st_mtime - s.st_birthtime, 3), 'bytes': s.st_size}
out = dict(run_id=R.name.replace('iteration_', ''), generated_at=datetime.datetime.now().astimezone().isoformat(),
           market_as_of={'domestic_ai': '2026-12-29', 'ashare': '2026-12-28', 'hkconnect': '2026-12-24'},
           metric_units='CAGR/MaxDD为小数，turnover为年倍数；delta=candidate-reference',
           scorecards=cards, risk_matrix_and_execution_diagnostics=diagnostics, nav_audits=audits,
           hk_attribution=json.loads((R / 'hk_attribution.json').read_text()), log_times=logs,
           kb_web={'new_mcp_calls': 0, 'new_credits': 0, 'reason': '无新数据假设；既有1.58%覆盖失败不反复试跑'},
           export_validation=json.loads((R / 'export_validation.json').read_text()),
           promotion_count=0, active_additions=0,
           budget={'target_line_shares': [.5, .25, .25], 'target_mechanism_shares': [.4, .4, .2],
                   'note': '日志跨度含并发等待/缓冲，不能当精确研究时间；本轮以A股估值缺陷修复为主，分配目标未达。'})
(R / 'scorecard.json').write_text(json.dumps(out, ensure_ascii=False, indent=2, allow_nan=False) + '\n')
manifest = []
for folder in [R / 'ashare_fixed', R / 'path7_fixed', R / 'hk_signal', R / 'hkconnect', D]:
    for p in sorted(folder.rglob('*')):
        if p.is_file():
            manifest.append({'path': str(p.relative_to(ROOT)), 'bytes': p.stat().st_size,
                             'sha256': hashlib.sha256(p.read_bytes()).hexdigest()})
(R / 'evidence_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
print([(c['path'], c['candidate_id'], c['outcome']) for c in cards])
