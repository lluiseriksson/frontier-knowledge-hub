# Sweep #20055 — SpyCraft: Learning Image Retouching Agents through Asymmetric-Information Self-Play (`arXiv:2612.11545`, Cycle #2048)

- **Date:** 2026-12-08
- **Paper:** *SpyCraft: Learning Image Retouching Agents through Asymmetric-Information Self-Play*, `arXiv:2612.11545` (`Asymmetric Self-Play & Unbiased EMA Baselines (cs.CV)`)
- **Contribution:** [#18559 — `contributions/2026-12-08_spycraft_geometric_crafteval_bias/NOTE.md`](../contributions/2026-12-08_spycraft_geometric_crafteval_bias/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20085` | **Verifier SHA-256:** `e8e1effd3fa735373c532e4c72ea8c5083608735aa4e8c387a12196252c86715`
- **Verification:** **CLEAN PASS** — `python -W error verify_spycraft_geometric_crafteval_bias.py` -> `CHECKS=35`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SpycraftGeometricCraftevalBias.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 35 exact-Q EMA debiasing identities across step horizons, convex hull bounds, and 4-metric CraftEval AM-GM inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems including emaUpdate_stationary, ema_weight_complement_one, and ema_diag_preserve (ALL_ZERO_BAD)
