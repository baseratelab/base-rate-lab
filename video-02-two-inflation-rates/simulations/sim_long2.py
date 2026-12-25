"""Base Rate Lab, video 2: "$10,000, 20 years, two inflation rates".
Prints every number used in the video and writes results_long2.json.
Randomness: NumPy default_rng with public seed 2026. Everything else is exact arithmetic."""
import csv, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SEED, START, YEARS = 2026, 10_000.0, 20
R = {}

# ---- 1. Two worlds, exact arithmetic (assumption: constant 2% and 4% a year, money earns nothing)
def left(i, n=YEARS): return START / (1 + i) ** n
R["two_worlds"] = {f"{int(i*100)}pct": dict(
    buys=left(i), lost=START - left(i), lost_pct=100 * (1 - left(i) / START),
    path=[left(i, n) for n in range(YEARS + 1)],
    needed_to_match=START * (1 + i) ** YEARS,
    years_to_half=math.log(2) / math.log(1 + i),
    years_to_lose_first_1000=math.log(START / 9000) / math.log(1 + i)) for i in (0.02, 0.04)}
R["loss_ratio_4_vs_2"] = R["two_worlds"]["4pct"]["lost"] / R["two_worlds"]["2pct"]["lost"]

# ---- 2. History: every 20-year window of CPI-U annual averages, 1913-2025
rows = list(csv.DictReader(open(os.path.join(HERE, "cpi_u_annual.csv"))))
yr = np.array([int(r["year"]) for r in rows]); cpi = np.array([float(r["cpi_u_annual_avg"]) for r in rows])
assert (np.diff(yr) == 1).all() and yr[0] == 1913 and yr[-1] == 2025
s = np.arange(len(yr) - YEARS)
win_left = START * cpi[s] / cpi[s + YEARS]; win_rate = (cpi[s + YEARS] / cpi[s]) ** (1 / YEARS) - 1
def w(k): return dict(start=int(yr[k]), end=int(yr[k] + YEARS), buys=float(win_left[k]), rate_pct=float(100 * win_rate[k]))
R["history"] = dict(windows=len(s), worst=w(int(win_left.argmin())), best=w(int(win_left.argmax())), latest=w(len(s) - 1),
    median_buys=float(np.median(win_left)), median_rate_pct=float(100 * np.median(win_rate)),
    n_gained=int((win_left > START).sum()), n_worse_than_2pct=int((win_left < left(.02)).sum()), n_worse_than_4pct=int((win_left < left(.04)).sum()),
    last_start_that_gained=int(yr[s][win_left > START].max()),
    all=[[int(yr[k]), float(win_left[k])] for k in s])

# ---- 3. 10,000 possible futures: five-year blocks of real postwar inflation (1948-2025), glued at random
infl = cpi[1:] / cpi[:-1] - 1; iy = yr[1:]
def futures(first, block, seed, n=10_000):
    x = infl[iy >= first]; rng = np.random.default_rng(seed)
    st = rng.integers(0, len(x) - block + 1, size=(n, math.ceil(YEARS / block)))
    idx = (st[:, :, None] + np.arange(block)).reshape(n, -1)[:, :YEARS]
    return START / np.cumprod(1 + x[idx], axis=1)
def summ(p):
    f = p[:, -1]; q = np.percentile(f, [5, 50, 95])
    return dict(p5=float(q[0]), median=float(q[1]), p95=float(q[2]), below_2pct_world=float(100 * (f < left(.02)).mean()),
                below_4pct_world=float(100 * (f < left(.04)).mean()), below_half=float(100 * (f < START / 2).mean()), gained=float(100 * (f > START).mean()))
main = futures(1948, 5, SEED); R["futures"] = summ(main)
R["futures"]["seeds_2026_2035_median"] = [summ(futures(1948, 5, k))["median"] for k in range(2026, 2036)]
_x = np.random.default_rng(SEED).integers(0, int((iy >= 1948).sum()) - 4, size=(10_000, 4))[0]; _y = iy[iy >= 1948]      # same first draw as futures()
R["first_future"] = dict(blocks=[[int(_y[b]), int(_y[b + 4])] for b in _x], buys=float(main[0, -1]))
R["futures_sensitivity"] = {"single_years_not_blocks": summ(futures(1948, 1, SEED)), "ten_year_blocks": summ(futures(1948, 10, SEED)),
                            "all_history_since_1914": summ(futures(1914, 5, SEED)), "since_1985": summ(futures(1985, 5, SEED))}

# ---- 4. Same 20 years, shuffled 10,000 times. Assumptions: withdraw $500 (today's money) at the end of each year.
real20 = infl[-YEARS:]; assert iy[-YEARS] == 2006
def payments(rates, w0=500.0):
    """rates (n, years) -> years of full withdrawals paid within the horizon and cash left"""
    rates = np.atleast_2d(rates); cost = w0 * np.cumprod(1 + rates, axis=1); cum = np.cumsum(cost, axis=1)
    return (cum <= START + 1e-9).sum(axis=1), cum
rng = np.random.default_rng(SEED)
sh = np.stack([rng.permutation(real20) for _ in range(10_000)])
untouched = START / np.prod(1 + sh, axis=1); full, cum = payments(sh)
asc, desc = np.sort(real20)[None], np.sort(real20)[::-1][None]
R["shuffle"] = dict(rates_pct=[float(100 * v) for v in real20], untouched_min=float(untouched.min()), untouched_max=float(untouched.max()),
    full_payments={int(k): int((full == k).sum()) for k in np.unique(full)}, actual_order=int(payments(real20)[0][0]),
    calm_first=int(payments(asc)[0][0]), hot_first=int(payments(desc)[0][0]),
    total_cost_calm_first=float(payments(asc)[1][0, -1]), total_cost_hot_first=float(payments(desc)[1][0, -1]), total_cost_actual=float(payments(real20)[1][0, -1]),
    constant_2pct=int(payments(np.full(20, .02))[0][0]), constant_4pct=int(payments(np.full(20, .04))[0][0]), zero=int(payments(np.zeros(20))[0][0]))

# ---- 5. Money that earns interest (exact). National average savings rate 0.39% (FDIC via FRED, Nov 2026); 22% tax is an assumption
def real_end(rate, i, tax=0.0): return START * ((1 + rate * (1 - tax)) / (1 + i)) ** YEARS
R["interest"] = {f"infl{int(i*100)}": dict(avg_savings_039=real_end(.0039, i), matching_rate_no_tax=real_end(i, i), matching_rate_tax22=real_end(i, i, .22),
    breakeven_rate_after_22_tax_pct=100 * i / .78, plus1_no_tax=real_end(i + .01, i), plus1_tax22=real_end(i + .01, i, .22)) for i in (.02, .04)}

# ---- 6. The other side: raises and fixed debts (exact, assumption: 3% raise every year; a fixed $1,000 monthly payment)
R["other_side"] = {f"infl{int(i*100)}": dict(raise3_real_change_pct=100 * ((1.03 / (1 + i)) ** YEARS - 1), payment_1000_feels_like=1000 / (1 + i) ** YEARS) for i in (.02, .04)}

if __name__ == "__main__":
    json.dump(R, open(os.path.join(HERE, "results_long2.json"), "w"), indent=1)
    P = json.loads(json.dumps(R)); P["history"].pop("all"); [P["two_worlds"][k].pop("path") for k in P["two_worlds"]]
    print(json.dumps(P, indent=1))
