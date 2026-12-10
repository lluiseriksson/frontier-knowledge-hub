# Sweep #25229 — Beyond real hyperbolic space: network representation learning in the Bergman ball (`arXiv:2612.09932`, Cycle #2773)

- **Date:** 2026-12-09
- **Paper:** *Beyond real hyperbolic space: network representation learning in the Bergman ball*, `arXiv:2612.09932` (`Representation Learning & Kahler Geometry, Bergman Ball Embeddings (cs.LG, math.DG)`)
- **Contribution:** [#22793 — `contributions/2026-12-09_bergman_ball_hyperbolic_diastasis/NOTE.md`](../contributions/2026-12-09_bergman_ball_hyperbolic_diastasis/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25134` | **Verifier SHA-256:** `0e764c2507cc6553dcb9d47432eb5d52aa6081843ffa2036ebc0d59f0787ff93`
- **Verification:** **CLEAN PASS** — `python -W error verify_bergman_ball_diastasis.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BergmanBallDiastasis.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over 9 Bergman ball pairs (Lagrange wedge decomposition and 0 < k(x,y) <= 1), diastasis identities ([1, 7/2, 41/9]), and softmax Z=3/2
- Formalized 20 Init-only Lean 4.36.0 theorems including scalarKernelGap_eq_diff_sq, lagrange2d_identity, and poincareGap2_split_identity (ALL_ZERO_BAD)
