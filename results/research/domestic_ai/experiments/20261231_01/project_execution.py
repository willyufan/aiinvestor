"""仅沿原可交易目标射线投影；不声称求解全部组合的全局可行域。"""
import numpy as np


def project(values, cash, target, tradable, buyable, markets, day, outstanding,
            covariance, close, budget=.25):
    codes = sorted(set(values) | set(target))
    cov = covariance.loc[codes, codes].to_numpy()
    if not np.isfinite(cov).all() or np.linalg.eigvalsh(cov).min() < -1e-10:
        raise ValueError('协方差缺失或非PSD')

    def trial(scale):
        weights = {c: w * scale if tradable.get(c, False) else w
                   for c, w in target.items()}
        pending = None if outstanding is None else set(outstanding)
        result = close(dict(values), cash, weights, tradable, buyable, markets, day, pending)
        nav = sum(result[0].values()) + result[1]
        w = np.array([result[0].get(c, 0.) / nav for c in codes])
        risk = float(np.sqrt(max(0., w @ cov @ w)))
        return risk, weights

    risk, weights = trial(1.)
    if risk <= budget:
        return weights, {'scale': 1., 'predicted_risk': risk, 'feasible_on_ray': True}
    # 固定数值求解精度；不是策略参数或收益最优化。
    grid = [(s, *trial(s)) for s in np.linspace(0., 1., 65)]
    feasible = [x for x in grid if x[1] <= budget]
    if not feasible:
        scale, risk, weights = min(grid, key=lambda x: x[1])
        return weights, {'scale': float(scale), 'predicted_risk': risk,
                         'feasible_on_ray': False, 'note': '固定网格未找到可行点，不是全局不可行证明'}
    lo = max(x[0] for x in feasible)
    hi = min(1., lo + 1. / 64)
    for _ in range(40):
        mid = (lo + hi) / 2
        if trial(mid)[0] <= budget:
            lo = mid
        else:
            hi = mid
    risk, weights = trial(lo)
    return weights, {'scale': float(lo), 'predicted_risk': risk, 'feasible_on_ray': True}


if __name__ == '__main__':
    import pandas as pd
    from scripts import path8_execution as e
    day = pd.Timestamp('2026-07-01')
    cov = pd.DataFrame(np.diag([.6**2, .4**2]), index=['A', 'B'], columns=['A', 'B'])
    for values, cash, frozen, feasible in [({'A': .2}, .8, True, True),
                                            ({'A': .7}, .3, True, False),
                                            ({}, 1., False, True)]:
        pending = {'A', 'B'}
        target, audit = project(values, cash, {'A': .5, 'B': .4},
                                {'A': not frozen, 'B': True}, {}, {'A': 'A', 'B': 'A'},
                                day, pending, cov, e.close_orders)
        assert audit['feasible_on_ray'] == feasible
        assert pending == {'A', 'B'}
        if feasible:
            assert audit['predicted_risk'] <= .25 + 1e-10
        result = e.close_orders(values, cash, target, {'A': not frozen, 'B': True}, {},
                                {'A': 'A', 'B': 'A'}, day, set(pending))
        assert result[1] >= 0
        if frozen:
            assert result[0]['A'] == values['A']
    print('冻结/不可行/费用资金及outstanding隔离验收通过')
