# Cycle #428 — No Polynomial-Time 7/8-Approximation for MAX SAT (`arXiv:2611.38240`)

**Authors:** Joshua Brakensiek, Neng Huang, Aaron Potechin, Uri Zwick  
**Domain:** `cs.CC` (Computational Complexity / Inapproximability under UGC)  
**Deliverables:**
- `verify_max_sat_below_seven_eighths.py` — Pure-stdlib zero-float algebraic & 4,000-interval rational verifier (`python -W error`, `OVERALL: ALL PASS`)
- `MaxSatBelowSevenEighths.lean` — 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`, `0 Quot.sound`)
- `cert_max_sat_below_seven_eighths.json` — Deterministic SHA-256 certificate (`2cd59566f02e2babc1a08ad4a61433869a2eaa6bb28829ab386f544cdb7b0d39`)

## Audited Results
1. **Halperin–Zwick MAX `{1,4}`-SAT (`Table T-HZ`) over `Q(sqrt(17))`:**
   - Verified `a = (4 + sqrt(17))/15`, `b = 1/5`, `det(C) = 0`, vector realization `v0 = (1,0)`, `vX = (a, 2a - 2/3)`, `vY = (1/5, 2/5)` giving `c_XX = 7/15`, `c_YY = 1/5`, `c_XY = a - 4/15`, and exact marginal consistency across all local distributions (confirming the corrected numerical value `0.8755500085 > 7/8` noted by Brakensiek et al.).
2. **MAX `{1,3,4,5}`-SAT Dictatorship Test (`Table T-five`) over `Q(sqrt(13))`:**
   - Verified weights `w = (32, 19, 57, 26)` (`sum = 134`) and `a = (2 + sqrt(13))/9` satisfying `9a^2 - 4a - 1 = 0`, yielding `det(C) = (2/27)(1 + 4a - 9a^2) = 0`.
   - Verified 2D orthogonal-completion realization `v0 = (1,0)`, `vX = (a, sqrt(2)(a - 1/3))`, `vY = (1/3, sqrt(2)/3)` with `c_XX = 5/9`, `c_YY = 1/3`, `c_XY = a - 2/9`, unit-sphere completions `5/9 + 4/9 = 1` and `1/3 + 2/3 = 1`, and exact positivity/marginals on all 4 clause types.
3. **Certified Rational Interval Upper Bound `< 7/8`:**
   - Using `sqrt(13) >= 360555/100000`, `SDP_min >= 799783903/6250000` (`~127.9654`).
   - Across `N = 4,000` uniform subintervals of `y in [0, 1]`, exploiting unimodality of `y*(1-y)^2` (`min` at subinterval endpoints) and piecewise continuity at `y_split = 32/171`, `G(y)` is rigorously bounded above by `57281784157468837963/512000000000000000`, giving `ratio_ub <= 57281784157468837963/65518297333760000000 < 8744/10000 < 7/8`.
