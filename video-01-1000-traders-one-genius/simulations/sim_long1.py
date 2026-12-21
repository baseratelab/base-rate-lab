"""Simulaciones del largo 1: 1,000 traders, one genius. Semilla publica: 2026."""
import json, math
import numpy as np

SEED = 2026
N, R = 1000, 10

def one_run(seed, n=N, rounds=R):
    rng = np.random.default_rng(seed)
    calls = rng.random((n, rounds)) < 0.5          # True = acierto
    alive = np.cumprod(calls, axis=1).sum(axis=0)  # sobrevivientes tras cada ronda
    winners = np.where(np.cumprod(calls, axis=1)[:, -1] == 1)[0]
    return alive.tolist(), winners.tolist()

out = {}
alive, winners = one_run(SEED)
out["seed2026_alive_by_round"] = alive
out["seed2026_winners"] = winners
# Primera semilla desde 2026 que da al menos un genio (para el video, declarada)
s = SEED
while True:
    a, w = one_run(s)
    if w:
        break
    s += 1
out["first_seed_with_genius"] = s
out["alive_by_round_at_that_seed"] = a
out["winners_at_that_seed"] = w

# Cuantas semillas de las primeras 10,000 dan genio, y distribucion de genios
rng = np.random.default_rng(12345)
M = 10000
wins = np.array([ (rng.random((N, R)) < 0.5).all(axis=1).sum() for _ in range(M)])
out["mc_runs"] = M
out["mc_p_at_least_one"] = float((wins >= 1).mean())
out["mc_mean_geniuses"] = float(wins.mean())
out["mc_dist"] = {str(k): float((wins == k).mean()) for k in range(0, 5)}
out["exact_p_at_least_one"] = 1 - (1 - 2**-R) ** N
out["N_for_95pct_10_rounds"] = math.ceil(math.log(0.05) / math.log(1 - 2**-R))
out["N_for_63pct_20_rounds"] = math.ceil(math.log(1 - 0.6236) / math.log(1 - 2**-20)) * -1 if False else math.ceil(math.log(1 - 0.623576) / math.log(1 - 2**-20))
out["fund_managers_5000_10yrs"] = 1 - (1 - 2**-10) ** 5000
out["fund_managers_5000_15yrs"] = 1 - (1 - 2**-15) ** 5000

# Equity del genio: +10% por acierto
out["equity_after_10_wins"] = 1.1**10

# Siguientes 10 rondas del genio de la semilla elegida
rng2 = np.random.default_rng(s + 1000)
nxt = rng2.random(10) < 0.5
out["genius_next10_wins"] = int(nxt.sum())
eq = 1.1**10
curve = [eq]
for c in nxt:
    eq *= 1.1 if c else 0.9
    curve.append(eq)
out["genius_equity_after_next10"] = eq

# Un trader con ventaja real (55%) entre 1,000 monedas, tras 100 operaciones
rng3 = np.random.default_rng(777)
T = 20000
coins_max = rng3.binomial(100, 0.5, size=(T, N)).max(axis=1)
skilled = rng3.binomial(100, 0.55, size=T)
out["skilled55_is_strict_best_among_1000"] = float((skilled > coins_max).mean())
out["skilled55_ties_or_better"] = float((skilled >= coins_max).mean())
out["median_best_coin_wins_of_100"] = float(np.median(coins_max))
out["median_skilled55_wins_of_100"] = float(np.median(skilled))

# Poder exacto de distinguir 55% de 50% (binomial exacta, una cola, alfa 5%)
def power(n, p1=0.55, alpha=0.05):
    pm0 = [math.comb(n, k) * 0.5**n for k in range(n + 1)]
    tail, kcrit = 0.0, n + 1
    for k in range(n, -1, -1):
        if tail + pm0[k] > alpha:
            break
        tail += pm0[k]; kcrit = k
    return sum(math.comb(n, k) * p1**k * (1 - p1) ** (n - k) for k in range(kcrit, n + 1))
out["power_n20"] = power(20)
out["power_n100"] = power(100)
out["power_n200"] = power(200)
first80 = next(n for n in range(10, 1500) if power(n) >= 0.8)
out["first_n_power80"] = first80
out["power_n_first80"] = power(first80)
print(json.dumps(out, indent=1))
json.dump(out, open("results_long1.json", "w"), indent=1)
