# Sharp Stability and Extremal Cross-Norms for Tensorial Metric Reduction (`arXiv:2612.09943`)

- **Cycle:** `#2764` | **Contrib:** `#22784` | **Sweep:** `#25220`
- **Opportunity ID:** `OPP-2026-12-09-25125`
- **Domain:** `Functional Analysis & Tensor Norms, Extremal Cross-Norms (math.FA)`
- **Python Verifier (`-W error`):** [`verify_tensorial_cross_norms.py`](./verify_tensorial_cross_norms.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e978fb7e88228b011110c7424cac08e7751860c789e89d6626945715d7ba75fc`
- **Lean 4.36.0 Module:** [`lean/TensorialExtremalCrossNorms.lean`](./lean/TensorialExtremalCrossNorms.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Householder-rotated commuting projection Boolean sum B = E+F-EF idempotence, metric Pythagoras (77), and reasonable cross-norm bounds eps <= frob <= pi.

- Verified 3 exact-Q suites over commuting Householder orthogonal Boolean sums, Hilbert Pythagoras (77), and sharp stability D_4(3/2)^2 = 4
- Formalized 20 Init-only Lean 4.36.0 theorems including boolProjSum_idempotent, pyth3_ge_perp_dist, and cross_norm_sq_order_2 (ALL_ZERO_BAD)
