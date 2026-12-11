# Infinitely many solutions for a nonhomogeneous Kirchhoff problem with vanishing coefficients and a nonnegative source (`arXiv:2612.17133`)

- **Cycle:** `#3594` | **Contrib:** `#27709` | **Sweep:** `#30945`
- **Opportunity ID:** `OPP-2026-12-11-30405`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_degenerate_kirchhoff_nonunique_pde.py`](./verify_degenerate_kirchhoff_nonunique_pde.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d84b1b0126d24cb85c1d02b56d3f479ee3ad2a84cc8ec014d7ff8b6d63aebfc4`
- **Lean 4.36.0 Module:** [`DegenerateKirchhoffNonuniquePde.lean`](./DegenerateKirchhoffNonuniquePde.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies degenerate nonhomogeneous Kirchhoff PDE solvability dichotomy |Z| = 0 vs |Z| > 0 (eq:domination, eq:quadratic, prop:atoms): cleared domination min(1, t)*(a + b) <= a + t*b for both t <= 1 and t >= 1, energy continuity Phi_0(T) + s^2*E(w), and measure-atom root t_c*(1 + t_c)^2.

- Verified 3 exact-Q degenerate-Kirchhoff suites confirming min(1,t) domination across t <= 1 & t >= 1, superharmonic energy thresholds, and t_c(1+t_c)^2 = E(G1)
- Formalized 20 Init-only Lean 4.36.0 theorems including domination_small_t, domination_large_t, and quadratic_energy_above_threshold (ALL_ZERO_BAD)
