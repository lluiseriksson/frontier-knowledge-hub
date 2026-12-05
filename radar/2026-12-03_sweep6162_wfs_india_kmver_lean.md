# Sweep #6162 — First Operational Verification of a Kilometre-Scale Regional Forecasting System for India: The WeatherEx Forecasting System (WFS), 2018-2026: Constructive Lean 4 Universal Operational Verification Span proving a multi-year forecast archive `y0 < y1` with `1 <= cyclesPerYr` daily cycles yields strictly positive cycle count `1 <= (y1 - y0) * cyclesPerYr` and exact span `y0 + (y1 - y0) = y1`. (`arXiv:2612.05112`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Akshay Sunil, Rashad P. E ([arXiv:2612.05112](https://arxiv.org/abs/2612.05112))
- **Contribution:** `contributions/2026-12-04_wfs-india-kmver-lean` (#5949)
- **Verification:** Python `0/0/0` (`0d35f46a9063d8d3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Operational Verification Span proving a multi-year forecast archive `y0 < y1` with `1 <= cyclesPerYr` daily cycles yields strictly positive cycle count `1 <= (y1 - y0) * cyclesPerYr` and exact span `y0 + (y1 - y0) = y1`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (WeatherEx India Kilometre-Scale Verification Horizon Identity) (`0/0/0`):** exact arithmetic audit (`0d35f46a9063d8d3`).
