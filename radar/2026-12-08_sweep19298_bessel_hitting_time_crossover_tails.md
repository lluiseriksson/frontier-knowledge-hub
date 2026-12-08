# Sweep #19298 — All-Order Bessel Hitting-Time Tail Expansions & Rational Crossover Regrouping (`arXiv:2612.08067`, Cycle #1736)

- **Date:** 2026-12-08
- **Paper:** *Bessel hitting-time tails: all-order expansions and critical crossover*, `arXiv:2612.08067` (`Stochastic Processes, Bessel Diffusions & Asymptotic Expansions (math.PR, math.CA)`)
- **Contribution:** [#17907 — `contributions/2026-12-08_bessel_hitting_time_crossover_tails/NOTE.md`](../contributions/2026-12-08_bessel_hitting_time_crossover_tails/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19328` | **Lemma ID:** `LEM-2026-12-08-333317095`
- **Verification:** **CLEAN PASS** — python -W error verify_bessel_hitting_time_crossover_tails.py -> CHECKS=168/168, OVERALL: ALL PASS; lean -DwarningAsError=true BesselHittingTimeCrossoverTails.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `ceeab418339c0ad4c974703b43395496505532f39a32503463bbfe07ddfe046b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Corollary cor:rational distinctness and k = r + q*h index regrouping across coprime rational indices nu = p/q in {1/2, 1/3, 2/3, 3/4, 2/5, 4/7} plus vanishing when q | k
Verified index-reversal scaling T_{-mu}(t) = c^{2*mu} T_{mu}(t) (c = a/b > 1), eventual hitting probability c^{-2*nu}, and exact rational e^{-lambda} crossover limits
Formalized regrouped exponent conservation (r + q*h)*p + (n - p*h)*q = r*p + n*q, q-nondivisibility, reversal scale monotonicity, and d=2 critical dim across 20 Lean 4.36.0 theorems
