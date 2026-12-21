"""Base Rate Lab, video 1: how many of their NEXT 10 calls does a 10-for-10 trader get right?
10,000 simulated crowds of 1,000 traders (seed 2026). Every call is a fair coin flip.
Each trader who got 10 of 10 then makes 10 more fair-coin calls; we average the hits.
Expected: 5.00 (a coin). Result with seed 2026: 4.97 (9,847 perfect traders pooled)."""
import json
import numpy as np

rng = np.random.default_rng(2026)
tot, cnt = 0, 0
for _ in range(20):                                   # 20 batches x 500 crowds = 10,000 crowds
    calls = rng.random((500, 1000, 10)) < 0.5
    perfect = calls.all(axis=2)                       # 500 x 1000
    k = int(perfect.sum())
    nxt = rng.binomial(10, 0.5, size=k)               # their next 10 calls
    tot += int(nxt.sum()); cnt += k
out = {"avg": tot / cnt, "n": cnt}
print(json.dumps(out))
json.dump(out, open("next10.json", "w"))
