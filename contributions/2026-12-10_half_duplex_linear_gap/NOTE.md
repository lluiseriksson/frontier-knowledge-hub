# A Linear Separation Between Classical and Adversarial Half-Duplex Communication Complexity for Total Boolean Predicates (`arXiv:2612.08850`)

- **Cycle:** `#3181` | **Contrib:** `#25436` | **Sweep:** `#28307`
- **Opportunity ID:** `OPP-2026-12-10-28212`
- **Domain:** `Computational Complexity / Information Theory (cs.CC; cs.IT)`
- **Python Verifier (`-W error`):** [`verify_half_duplex_linear_gap.py`](./verify_half_duplex_linear_gap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e28949e9e6145334b30487e1682f0be513a7131e2d0c5505f747473104905c2f`
- **Lean 4.36.0 Module:** [`HalfDuplexLinearGap.lean`](./HalfDuplexLinearGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 4-round adversarial half-duplex separation Cov(U_4) = 17 > 16 = 2^4 thm:main-base, exponential (4/5)*(5/2)^h cover ceiling eq:five-halves-bound, and rectangle LP duality eq:lp-cov1.

- Verified 3 exact communication-complexity suites confirming 17^n > 16^n multi-word separation, exact (4/5)*(5/2)^h recurrence, and zero LP primal-dual gap
- Formalized 20 Init-only Lean 4.36.0 theorems including power_seventeen_gt_sixteen, seventeen_beats_sixteen, and rectangle_lp_duality_eq (ALL_ZERO_BAD)
