# Interior Lipschitz estimates for a class of degenerate elliptic equations (`arXiv:2612.08925`)

- **Cycle:** `#3146` | **Contrib:** `#25036` | **Sweep:** `#27827`
- **Opportunity ID:** `OPP-2026-12-10-27732`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_degenerate_elliptic_lipschitz.py`](./verify_degenerate_elliptic_lipschitz.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6fd001a7e75e3439ea81e884050352dbce0959c56667f8f7e5b1aff617c088cd`
- **Lean 4.36.0 Module:** [`DegenerateEllipticLipschitz.lean`](./DegenerateEllipticLipschitz.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies weighted partial-trace monotonicity maindefinition/eq:cf-order, sharp criterion a_1 + a_n > 0 cor:sharp-criterion, block gap lemma lem:gap, and exact rescaling invariance of eq:sharp.

- Verified 3 exact-Q degenerate-elliptic viscosity suites confirming weighted eigenvalue trace ordering, gap-block matrix separation, and R -> c*R Lipschitz scaling invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including partial_trace_two_monotone, sharp_criterion_aext_pos, and viscosity_sandwich_nonneg (ALL_ZERO_BAD)
