"""Base Rate Lab, Short 4: same portfolio, different looking habits.
Rule fixed before running (assumptions, not market data): growth of 7% a year (median), volatility 15% a year,
252 trading days, 20 years, normal daily log returns. 10,000 simulated portfolios, seed 2026.
The drawn portfolio is a separate single path, also seed 2026. No seed search."""
import json, os
import numpy as np
SEED, G, VOL, D, Y, M = 2026, 0.07, 0.15, 252, 20, 10000
MU, SD = np.log(1 + G) / D, VOL / np.sqrt(D)
def one_path(): return np.random.default_rng(SEED).normal(MU, SD, D * Y)
def red(r, n): return (r.reshape(*r.shape[:-1], -1, n).sum(-1) < 0)
if __name__ == "__main__":
    P = one_path(); H = dict(day=1, month=21, year=D, twenty_years=D * Y)
    rng = np.random.default_rng(SEED + 1); acc = {k: [] for k in H}
    for _ in range(20):
        r = rng.normal(MU, SD, (M // 20, D * Y))
        for k, n in H.items(): acc[k].append(red(r, n).mean())
    out = dict(seed=SEED, portfolios=M, share_red={k: float(np.mean(v)) for k, v in acc.items()},
               one_path=dict(red_days=int(red(P, 1).sum()), days=D * Y, red_months=int(red(P, 21).sum()), months=240,
                             red_years=int(red(P, D).sum()), years=Y, final_multiple=float(np.exp(P.sum()))))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_look.json"), "w"), indent=1); print(json.dumps(out, indent=1))
