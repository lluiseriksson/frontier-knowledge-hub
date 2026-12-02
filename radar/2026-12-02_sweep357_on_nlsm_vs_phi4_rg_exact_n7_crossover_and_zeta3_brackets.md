# Sweep #357 — O(N) NLSM vs Vector phi^4 Perturbative RG: Exact N > 7 Crossover, 4-Loop Partial-Fraction Identity & Pure-Q zeta(3) Crossing Brackets (`arXiv:2611.40136`)

- **Date (UTC):** 2026-12-02T16:42:13Z
- **Original author(s):** Abouzeid M. Shalaby ([source](https://arxiv.org/abs/2611.40136))
- **Contribution:** `contributions/2026-12-02_on-nlsm-vs-phi4-rg-exact-n7-crossover-4loop-partial-fractions-and-zeta3-brackets` (#339)
- **Verification:** Python `0/0/0` (`100dae650323acd5`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Universal Constructive `N > 7` Effective-Parameter Crossover (`effective_parameter_crossover_N7`):** proves over all `N >= 3` that `1/(N-2) < 3/(N+8) <=> N >= 8` (exact equality `1/5 = 3/15` at `N = 7`), plus universal two-loop `eta`-ratio divergence `|T_2/T_1| = (N-1)/(N-2) > 1` for all `N >= 3`.
  - **Exact Universal 4-Loop Partial-Fraction Decomposition (`c3_partial_fraction_identity`):** certifies over `Int` the exact `1/M, 1/M^2, 1/M^3` expansion of `c_3(N)` in `M = N - 2` (`-(30 - 14N + N^2 + (54 - 18N)Z) = -M^2 + (18Z + 10)M - (18Z + 6)`).
  - **Rigorous Pure-`Q` `zeta(3)` Bracket Certifying Both 4-Loop Crossings (ZERO-AXIOM):** using strictly certified rational bounds `zeta(3) in (1202056/1000000, 1202057/1000000)` with zero floats, certifies `N^* in (11.58, 11.59)` (`T_4 = T_3` optimal-truncation crossing) and `N_0 in (32.73, 32.75)` (`c_3 = 0` sign-change crossing) directly in the Lean 4 kernel!
