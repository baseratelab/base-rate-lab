[README.md](https://github.com/user-attachments/files/36719208/README.md)
# Video 1: "1,000 traders, one genius"

Every number in the video that comes from a simulation is produced by the scripts in `simulations/`.
All randomness uses NumPy's `default_rng` with a public seed. Exact results (binomial math) do not depend on a seed.

## Run it

```
pip install -r requirements.txt
cd simulations
python sim_long1.py        # the 1,000-trader elimination, the seed search, the base-rate math, power tables
python sim_long1_ext.py    # 15-year streak model, one year of 1,000 coin-flip traders, regression to the mean, calls needed, 11-of-12 weeks
python sim_next10.py       # 10,000 crowds: how a 10-for-10 trader does on the next 10 calls
```

Each script prints its results and writes a JSON file. The JSON files in this repo are the outputs we got; re-running gives identical files.

## The seed story (told in the video)

Seed 2026 produced no trader with 10 correct calls in a row. We tried the next seeds (2027, 2028) and kept the first one that gave a survivor: **2029**, which produced Trader 266. That is exactly the filter the video warns about: you only hear about the runs that worked. The first seed with a survivor is recorded in `results_long1.json` (`first_seed_with_genius`).

## What each headline number comes from

| In the video | Where it comes from |
|---|---|
| Survivors by day for seed 2029 | `sim_long1.py` (`alive_by_round_at_that_seed`) |
| Chance that at least one of 1,000 traders gets 10 in a row (62.4%), crowd needed for 95% | exact math in `sim_long1.py` |
| 10-for-10 trader's next 10 calls average 4.97 (a coin: 5.00) | `sim_next10.py` (seed 2026, 10,000 crowds) |
| 15-year streak, 50% and 40% per year (1 in 2,427, 34%, 87%, 1.7%, 8.2%) | `sim_long1_ext.py`, model assumptions, not data |
| One year, 1,000 traders, 250 coin-flip trades, 1% risk (115 above +20%, best +56%, 550 lost money) | `sim_long1_ext.py` (seed 2026). The 1,000 curves drawn in the video are illustrative paths that end at those exact results; the 0.05%-per-trade cost overlay is drawn in the video code and is not computed here |
| Regression to the mean (63 to 50, 65 to 53) | `sim_long1_ext.py` |
| Calls needed to prove an edge (65% = 69, 60% = 158, 55% = 620, 52% = 3,886) | exact math in `sim_long1_ext.py`: 5% false alarms, 80% power, even payoffs |
| 11 winning weeks of 12 (1 in 315; 96% among 1,000 coin-flippers) | exact math in `sim_long1_ext.py` |

## Limits, stated plainly

- These are simulations of fair coins and simple models. They show what luck alone can produce; they do not measure any real trader or fund.
- The "fictional example" screens in the video (magazine cover, course, trading screenshot, subscription offer) are made up.
- Market figures from S&P Dow Jones Indices come from their published reports (Persistence Scorecard and SPIVA U.S. Scorecard, year-end 2025). Links are in the video description. We did not recompute them.
- Bill Miller's numbers come from the fund's own shareholder reports filed with the SEC and from his Q4 2005 letter (links below). We did not recompute them. In that letter, Miller himself called the streak "a fortunate accident of the calendar".
- Nothing here is financial advice.

## Sources (not simulated)

- S&P Dow Jones Indices, [Persistence Scorecard, Year-End 2025](https://www.spglobal.com/spdji/en/documents/spiva/persistence-scorecard-year-end-2025.pdf). Of 505 top-quartile U.S. stock funds in 2021, none stayed in the top quartile in each of the next four years; 49% of the top-half large-cap funds of 2023 were still in the top half at the end of 2025
- S&P Dow Jones Indices, [SPIVA U.S. Scorecard, Year-End 2025](https://spglobal.com/spdji/en/documents/spiva/spiva-us-year-end-2025.pdf). 89.93% of large-cap funds trailed the S&P 500 over 15 years
- Bill Miller, [Q4 2005 market commentary](https://millervalue.com/letters/515/) (Miller Value Partners letter archive). The fund beat the S&P 500 in each of the 15 calendar years through 2005, and the "fortunate accident of the calendar" quote
- Legg Mason Value Trust, Inc., shareholder report for the quarter ended December 31, 2006 (SEC Form N-30B-2). Bill Miller's commentary: calendar 2006 was the first year under his sole management that the fund trailed the S&P 500, after 15 consecutive years of outperformance: [sec.gov](https://www.sec.gov/Archives/edgar/data/0000357235/000095013307000813/w27575nv30bv2.htm)
- Legg Mason Value Trust, Inc., shareholder report for the period ended December 31, 2008 (SEC Form N-30B-2). Calendar 2008: Primary Class -55.05%, S&P 500 -37.00%: [sec.gov](https://sec.gov/Archives/edgar/data/357235/000119312509042218/dn30b2.htm)

## License

MIT (see `LICENSE` at the top of the repository).
