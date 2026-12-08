# Sweep #18197 — Bivariate Bernstein Negative Principal Minor (`arXiv:2612.06360`, Cycle #1525)

- **Date:** 2026-12-08
- **Paper:** *Negative Principal Minors of Bivariate Bernstein-Bezier Collocation Matrices*, `arXiv:2612.06360` (`Approximation Theory / Total Positivity & Spline Collocation (math.NA, math.CO)`)
- **Contribution:** [#17025 — `contributions/2026-12-08_schumaker_bernstein_negative_minor/NOTE.md`](../contributions/2026-12-08_schumaker_bernstein_negative_minor/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18227` | **Lemma ID:** `LEM-2026-12-08-333316884`
- **Verification:** **CLEAN PASS** — python -W error verify_schumaker_bernstein_negative_minor.py -> CHECKS=373/373, OVERALL: ALL PASS; lean -DwarningAsError=true SchumakerBernsteinNegativeMinor.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `de7b04e321882e139ff2ab2568818c9cabab27d5240a243fcd3d77307e306faa`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Bareiss integer verification of Q_m * C = diag(d^m * a!) and Jacobi complementary minor identity on bivariate grids m = 3, 4
Exact 11x11 integer matrix evaluation of E = G + T and O = G - T at d = 41 proving -131*10^566 < det(E) < -130*10^566 and 495*10^567 < det(O) < 496*10^567
Certifies order-758 negative interior minor det M_41[Lambda^o, Lambda^o] < 0 refuting Schumaker strong conjecture (P) and Floater's monomial-power positivity conjecture
