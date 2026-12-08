# Sweep #19881 — Squarefree monomial ideals with linear quotients (`arXiv:2612.11296`, Cycle #1874)

- **Date:** 2026-12-08
- **Paper:** *Squarefree monomial ideals with linear quotients*, `arXiv:2612.11296` (`Commutative Algebra & Monomial Ideals (math.AC)`)
- **Contribution:** [#18385 — `contributions/2026-12-08_squarefree_linear_quotient_ideals/NOTE.md`](../contributions/2026-12-08_squarefree_linear_quotient_ideals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19911` | **Verifier SHA-256:** `1ce34cd8005c94450c16ca86559f786aea2cd570a1c419fc201d706b9d4294b5`
- **Verification:** **CLEAN PASS** — `python -W error verify_squarefree_linear_quotient_ideals.py` -> `CHECKS=11`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SquarefreeLinearQuotientIdeals.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact minimal colon-ideal variable checks (u_1..u_{k-1}):u_k of cardinality 1, order-reversal failure detection, antichain non-containment, and regularity bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for mapping-cone regularity shifts, degree-stratum strict chains, and squarefree colon degree arithmetic (ALL_ZERO_BAD)
