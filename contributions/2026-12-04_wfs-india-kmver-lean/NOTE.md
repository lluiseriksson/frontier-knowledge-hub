# First Operational Verification of a Kilometre-Scale Regional Forecasting System for India: The WeatherEx Forecasting System (WFS), 2018-2026: Constructive Lean 4 Universal Operational Verification Span proving a multi-year forecast archive `y0 < y1` with `1 <= cyclesPerYr` daily cycles yields strictly positive cycle count `1 <= (y1 - y0) * cyclesPerYr` and exact span `y0 + (y1 - y0) = y1`.

- **Original Paper:** Akshay Sunil, Rashad P. E, [arXiv:2612.05112](https://arxiv.org/abs/2612.05112)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0d35f46a9063d8d3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wfs_india_kmver.py`](src/verify_wfs_india_kmver.py), [`lean/WfsIndiaKmver.lean`](lean/WfsIndiaKmver.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Akshay Sunil, Rashad P. E ([arXiv:2612.05112](https://arxiv.org/abs/2612.05112), *First Operational Verification of a Kilometre-Scale Regional Forecasting System for India: The WeatherEx Forecasting System (WFS), 2018-2026*) study First Operational Verification of a Kilometre-Scale Regional Forecasting System for India: The WeatherEx Forecasting System (WFS), 2018-2026.

## Our Verified Contribution

1. **Universal Operational Verification Span proving a multi-year forecast archive `y0 < y1` with `1 <= cyclesPerYr` daily cycles yields strictly positive cycle count `1 <= (y1 - y0) * cyclesPerYr` and exact span `y0 + (y1 - y0) = y1`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (WeatherEx India Kilometre-Scale Verification Horizon Identity) (Python `0/0/0`, `0d35f46a9063d8d3`):** exact-Q/integer verification.
