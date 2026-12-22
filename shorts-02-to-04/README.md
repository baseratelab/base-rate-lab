# Base Rate Lab: simulations for the Shorts

Run `pip install numpy`, then `python sim_bet.py`, `python sim_alarm.py` or `python sim_look.py`. Each script prints its results and writes the JSON file next to it. Seed 2026 in all three, fixed before running; no other seeds were tried.

| Short | Script | Assumptions |
|---|---|---|
| This bet wins on average | `sim_bet.py` | Fair coin, +50% / -40%, 1,000 players, 100 flips, all in every time |
| A 90% accurate crash alarm | `sim_alarm.py` | 1,000 weeks, exactly 50 crash weeks, alarm right 90% of the time in both kinds of week |
| Same portfolio, different looks | `sim_look.py` | 7% typical yearly growth, 15% volatility, normal daily log returns, 252 days, 20 years |

These are models, not market data, and not financial advice. The bet is from Ole Peters, "The ergodicity problem in economics", Nature Physics (2019), https://doi.org/10.1038/s41567-019-0732-0
