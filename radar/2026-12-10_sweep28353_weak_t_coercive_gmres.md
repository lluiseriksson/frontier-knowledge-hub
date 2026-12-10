# Sweep #28353 — Convergence of GMRES for preconditioned weakly T-coercive operator equations with an application to operator preconditioning (`arXiv:2612.08715`, Cycle #3227)

- **Date:** 2026-12-10
- **Paper:** *Convergence of GMRES for preconditioned weakly T-coercive operator equations with an application to operator preconditioning*, `arXiv:2612.08715` (`Numerical Analysis (math.NA)`)
- **Contribution:** [#25482 — `contributions/2026-12-10_weak_t_coercive_gmres/NOTE.md`](../contributions/2026-12-10_weak_t_coercive_gmres/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28258` | **Verifier SHA-256:** `82fc4aee390eaf411264d603d13f68a60233ebd3859d07fa16dcca76bb7a67cb`
- **Verification:** **CLEAN PASS** — `python -W error verify_weak_t_coercive_gmres.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WeakTCoerciveGmres.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q operator-preconditioning suites confirming -A^{-1} delta_{B,C}(A) A^{-1} = A^{-1}C - BA^{-1}, weak T-coercivity pairing, and exact PAu = Pb match
- Formalized 20 Init-only Lean 4.36.0 theorems including generalized_derivation_inverse_id, generalized_derivation_rhs_id, and garding_coercivity_slack (ALL_ZERO_BAD)
