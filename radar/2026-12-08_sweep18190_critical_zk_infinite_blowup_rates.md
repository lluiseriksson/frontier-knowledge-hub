# Sweep #18190 — Critical 2D ZK Infinite-Point Blow-Up Rates (`arXiv:2612.06354`, Cycle #1518)

- **Date:** 2026-12-08
- **Paper:** *Infinite-point blow-up rates for the critical two-dimensional Zakharov-Kuznetsov equation*, `arXiv:2612.06354` (`Nonlinear Dispersive PDE / Blow-Up Dynamics (math.AP)`)
- **Contribution:** [#17018 — `contributions/2026-12-08_critical_zk_infinite_blowup_rates/NOTE.md`](../contributions/2026-12-08_critical_zk_infinite_blowup_rates/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18220` | **Lemma ID:** `LEM-2026-12-08-333316877`
- **Verification:** **CLEAN PASS** — python -W error verify_critical_zk_infinite_blowup_rates.py -> CHECKS=538/538, OVERALL: ALL PASS; lean -DwarningAsError=true CriticalZkInfiniteBlowupRates.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `a8b5d04f3e1dbd4f0a2dd852d46a7f9ef2a0a7bf84df8449ae8fe59ce3bfcf29`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact power-law involution A_* = nu/(2*nu - 1) <-> nu = A_*/(2*A_* - 1) obeying (2*A_* - 1)(2*nu - 1) = 1 across nu > 1/2
Exact tail-matching relation kappa*a_*(A_*-1) = A_*[1-(c-1)A_*] simplifying first-integral exponent to (2-c)A_*/(A_*-1) and recovering gKdV at c=2
Exact resonant nu=1 logarithmic tail cancellation and c != 1 constant tail limit exclusion of L^2(R) trace for pure square-root blow-up
