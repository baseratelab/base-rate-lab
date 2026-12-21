"""Cifras de las escenas nuevas del largo 1 (version 10-13 min).
Todo se calcula aqui. Semilla publica 2026 para lo aleatorio; lo exacto no depende de semilla.
Ningun parametro se ajusto despues de ver resultados.
"""
import json
import numpy as np
from scipy.stats import binom

SEED = 2026
rng = np.random.default_rng(SEED)
out = {"seed": SEED}


# ---------- A. Racha de 15 anios por pura suerte (exacto) ----------
def p_streak(p, n, r):
    """P(un fondo tiene al menos una racha de r aciertos seguidos en n anios)."""
    state = np.zeros(r + 1)
    state[0] = 1.0
    for _ in range(n):
        new = np.zeros(r + 1)
        new[r] += state[r]
        for k in range(r):
            new[0] += state[k] * (1 - p)
            new[k + 1] += state[k] * p
        state = new
    return float(state[r])


# validacion del DP contra Monte Carlo con una racha corta (r=8, n=40, p=0.5)
q_dp = p_streak(0.5, 40, 8)
trials = 200_000
x = rng.random((trials, 40)) < 0.5
run = np.zeros(trials, dtype=int)
hit = np.zeros(trials, dtype=bool)
for t in range(40):
    run = np.where(x[:, t], run + 1, 0)
    hit |= run >= 8
out["A_validacion"] = {"dp": q_dp, "mc": float(hit.mean())}

A = {}
for p in (0.5, 0.4):
    q = p_streak(p, 40, 15)
    A[str(p)] = {
        "q_un_fondo": q,
        "una_en": 1 / q,
        "crowd": {str(N): 1 - (1 - q) ** N for N in (1000, 5000, 10000)},
    }
out["A_racha15_en_40_anios"] = A

# ---------- B. El anio de un trader favorito ----------
trades, stake = 250, 0.01
W = rng.binomial(trades, 0.5, size=1000)
eq = (1 + stake) ** W * (1 - stake) ** (trades - W)
# umbral exacto de aciertos para terminar >= +20 %
need = int(np.ceil((np.log(1.2) - trades * np.log(1 - stake)) / (np.log(1 + stake) - np.log(1 - stake))))
p_ge = float(binom.sf(need - 1, trades, 0.5))
out["B_anio"] = {
    "trades": trades,
    "stake": stake,
    "aciertos_necesarios_para_+20%": need,
    "p_exacta_ser_>=+20%": p_ge,
    "esperado_en_1000": 1000 * p_ge,
    "esta_cohorte": {
        "n_>=+20%": int((eq >= 1.2).sum()),
        "mejor": float(eq.max()),
        "peor": float(eq.min()),
        "mediana": float(np.median(eq)),
        "n_perdieron": int((eq < 1).sum()),
    },
}

# ---------- C. Regresion a la media ----------
def regression(share_skilled, skill=0.55, crowds=4000, n=1000, calls=100, top=10):
    n_sk = int(round(share_skilled * n))
    p = np.full(n, 0.5)
    p[:n_sk] = skill
    w1 = rng.binomial(calls, p, size=(crowds, n))
    w2 = rng.binomial(calls, p, size=(crowds, n))
    key = w1 + rng.random((crowds, n)) * 0.5  # desempate al azar
    idx = np.argpartition(-key, top - 1, axis=1)[:, :top]
    r = np.arange(crowds)[:, None]
    return {
        "share_skilled": share_skilled,
        "top10_primeras_100_media": float(w1[r, idx].mean()),
        "top10_siguientes_100_media": float(w2[r, idx].mean()),
        "fraccion_habil_en_top10": float((idx < n_sk).mean()) if n_sk else 0.0,
    }


out["C_regresion"] = {
    "todas_monedas": regression(0.0),
    "10pct_habiles_55": regression(0.10),
}

# ---------- D. Cuantas operaciones para probar una ventaja ----------
def n_needed(p1, alpha=0.05, power=0.8, nmax=20000):
    for n in range(10, nmax):
        k = int(binom.isf(alpha, n, 0.5)) + 1  # menor k con P(X>=k|0.5) <= alpha
        while binom.sf(k - 1, n, 0.5) > alpha:
            k += 1
        if binom.sf(k - 1, n, p1) >= power:
            return n
    return None


D = {}
for p1 in (0.52, 0.55, 0.60, 0.65):
    D[str(p1)] = n_needed(p1)
out["D_n_para_80pct_potencia"] = D

# ---------- E. Ejemplo trabajado: 11 de 12 semanas ganadoras ----------
p11 = float(binom.sf(10, 12, 0.5))
out["E_11_de_12"] = {
    "p_un_trader": p11,
    "una_en": 1 / p11,
    "al_menos_uno_en_1000": 1 - (1 - p11) ** 1000,
}

json.dump(out, open("results_long1_ext.json", "w"), indent=1)
print(json.dumps(out, indent=1))
