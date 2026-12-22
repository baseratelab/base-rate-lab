"""Base Rate Lab, Short 2: a bet that wins on average and ruins most players.
Rule fixed before running: start with $100, bet everything 100 times on a fair coin.
Heads +50%, tails -40%. 1,000 players, seed 2026. No seed search."""
import json, os
import numpy as np
from math import comb
SEED, N, R, UP, DOWN, START = 2026, 1000, 100, 1.5, 0.6, 100.0
heads = np.random.default_rng(SEED).random((N, R)) < 0.5
W = START * np.cumprod(np.where(heads, UP, DOWN), axis=1)
W = np.hstack([np.full((N, 1), START), W])
if __name__ == "__main__":
    f = W[:, -1]
    p = sum(comb(R, k) for k in range(R + 1) if UP**k * DOWN**(R - k) > 1) / 2**R
    out = dict(seed=SEED, players=N, flips=R,
               ahead=int((f > START).sum()), behind=int((f < START).sum()),
               below_1_dollar=int((f < 1).sum()), median_final=float(np.median(f)), best=float(f.max()), mean_final_sample=float(f.mean()),
               exact_expected_value=START * 1.05**R, exact_median=START * (UP * DOWN)**(R // 2), exact_prob_ahead=p,
               behind_by_flip={str(r): int((W[:, r] < START).sum()) for r in (1, 2, 5, 10, 20, 50, 100)})
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_bet.json"), "w"), indent=1); print(json.dumps(out, indent=1))
