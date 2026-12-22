"""Base Rate Lab, Short 3: a crash alarm that is "90% accurate".
Rule fixed before running: 1,000 weeks, exactly 50 are crash weeks (5%, an assumption).
In a crash week the alarm rings with probability 90%; in a calm week it stays silent with probability 90%.
Seed 2026. No seed search. 10,000 repeats check that the single run is typical."""
import json, os
import numpy as np
SEED, N, CRASH, ACC = 2026, 1000, 50, 0.90
rng = np.random.default_rng(SEED)
crash = np.zeros(N, bool); crash[rng.choice(N, CRASH, replace=False)] = True
right = rng.random(N) < ACC
ring = np.where(crash, right, ~right)
if __name__ == "__main__":
    tp, fp = int((ring & crash).sum()), int((ring & ~crash).sum())
    r2 = np.random.default_rng(SEED + 1)
    a, b = r2.binomial(CRASH, ACC, 10000), r2.binomial(N - CRASH, 1 - ACC, 10000)
    out = dict(seed=SEED, weeks=N, crash_weeks=CRASH, rings=tp + fp, true_alarms=tp, false_alarms=fp, missed=CRASH - tp,
               share_real=tp / (tp + fp), exact_share_real=45 / 140, share_real_10000_runs=float((a / (a + b)).mean()),
               always_silent_accuracy=(N - CRASH) / N, alarm_accuracy=float(right.mean()))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_alarm.json"), "w"), indent=1); print(json.dumps(out, indent=1))
