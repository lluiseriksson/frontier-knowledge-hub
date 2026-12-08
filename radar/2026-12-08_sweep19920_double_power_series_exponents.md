# Sweep #19920 — Power Series Methods with Real Exponents for Double Sequences (`arXiv:2612.11073`, Cycle #1913)

- **Date:** 2026-12-08
- **Paper:** *Power Series Methods with Real Exponents for Double Sequences*, `arXiv:2612.11073` (`Summability Theory & Functional Analysis (math.FA)`)
- **Contribution:** [#18424 — `contributions/2026-12-08_double_power_series_exponents/NOTE.md`](../contributions/2026-12-08_double_power_series_exponents/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19950` | **Verifier SHA-256:** `5a9c03f1ac0ae3155c17519e05a0a9e9419cdfb453cf2674a8569d3a2110ce99`
- **Verification:** **CLEAN PASS** — `python -W error verify_double_power_series_exponents.py` -> `CHECKS=295`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DoublePowerSeriesExponents.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q column regularity ratios b^v (1 - b) <= 1 - b -> 0, polynomial bivariate doubling Pi(2X,Y) <= C Pi(X,Y), and exact checkerboard statistical density 1/4
- Formalized 20 Init-only Lean 4.36.0 theorems for regularity gap bounds, exact bivariate power doubling, and bounded exponent perturbations (ALL_ZERO_BAD)
