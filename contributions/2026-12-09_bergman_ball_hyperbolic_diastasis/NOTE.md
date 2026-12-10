# Beyond real hyperbolic space: network representation learning in the Bergman ball (`arXiv:2612.09932`)

- **Cycle:** `#2773` | **Contrib:** `#22793` | **Sweep:** `#25229`
- **Opportunity ID:** `OPP-2026-12-09-25134`
- **Domain:** `Representation Learning & Kahler Geometry, Bergman Ball Embeddings (cs.LG, math.DG)`
- **Python Verifier (`-W error`):** [`verify_bergman_ball_diastasis.py`](./verify_bergman_ball_diastasis.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0e764c2507cc6553dcb9d47432eb5d52aa6081843ffa2036ebc0d59f0787ff93`
- **Lean 4.36.0 Module:** [`lean/BergmanBallDiastasis.lean`](./lean/BergmanBallDiastasis.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Lagrange-Poincare Bergman kernel bounds across 9 point pairs, real diastasis cosh values ([1, 7/2, 41/9]), and scale-invariant softmax (Z=3/2).

- Verified 3 exact-Q suites over 9 Bergman ball pairs (Lagrange wedge decomposition and 0 < k(x,y) <= 1), diastasis identities ([1, 7/2, 41/9]), and softmax Z=3/2
- Formalized 20 Init-only Lean 4.36.0 theorems including scalarKernelGap_eq_diff_sq, lagrange2d_identity, and poincareGap2_split_identity (ALL_ZERO_BAD)
