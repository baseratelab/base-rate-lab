# Base Rate Lab: simulations for video 2, "$10,000, 20 years, two inflation rates"

Every number in the video that comes from a calculation or a simulation is printed by `simulations/sim_long2.py`.

```
pip install numpy
cd simulations
python sim_long2.py     # prints the results and writes results_long2.json
```

| In the video | Key in `results_long2.json` |
|---|---|
| $6,730 and $4,564, dollars needed, years to lose half | `two_worlds` (exact math) |
| 93 windows, best, worst, latest, 5 / 74 / 22 | `history` |
| 10,000 futures: $5,163, 45%, zero gained | `futures` (seed 2026, five-year blocks, 1948-2025) |
| The first future: its four blocks and $6,941 | `first_future` |
| 5% with data since 1985, and other choices of block and history | `futures_sensitivity` |
| Same 20 rates in another order: 17 and 14 full years | `shuffle` (withdrawals of $500 in today's money, at year end) |
| 0.39% savings rate, matching and beating inflation after tax | `interest` |
| Fixed $1,000 payment, 3% raises | `other_side` |

The fictional ad ($20,000 in 20 years) is 20,000 / 1.02^20 and 20,000 / 1.04^20.

## Data

`cpi_u_annual.csv`: CPI-U, U.S. city average, all items, annual averages (1982-84 = 100). 1913 to 2023 from the BLS historical table; 2024 and 2025 from the Federal Reserve Bank of Minneapolis table. The BLS did not publish an October 2025 value because of the lapse in federal funding, so read the 2025 average with that in mind.

## Limits

- Constant 2% and 4% are assumptions. So are the 22% tax, the 3% raises and the $500 withdrawals.
- The 20-year windows overlap: they are not independent.
- The futures only remix past inflation. They are not a forecast.
- The CPI follows an average basket. The Federal Reserve's 2% goal uses the PCE price index.
- Nothing here is financial advice.

License: MIT.
