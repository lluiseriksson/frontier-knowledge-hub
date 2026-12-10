# Sweep #26760 — An elementary proof of Thomasse's directed path conjecture (`arXiv:2612.09406`, Cycle #2969)

- **Date:** 2026-12-10
- **Paper:** *An elementary proof of Thomasse's directed path conjecture*, `arXiv:2612.09406` (`Extremal Combinatorics & Directed Graphs (math.CO)`)
- **Contribution:** [#24114 — `contributions/2026-12-10_thomasse_directed_path/NOTE.md`](../contributions/2026-12-10_thomasse_directed_path/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26665` | **Verifier SHA-256:** `7e97ab388264ff303805fa1b1e13f069eab1750b8cf144a15b5e751c247864ad`
- **Verification:** **CLEAN PASS** — `python -W error verify_thomasse_directed_path.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ThomasseDirectedPath.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact integer suites covering shifted-set inclusion-exclusion, spare accounting bounds across (d,a,b,f), and regular tournament sharpness
- Formalized 20 Init-only Lean 4.36.0 theorems including spares_sum_exceeds_2d, indicator_incl_excl_step, and endpoint_size_y_monotone (ALL_ZERO_BAD)
