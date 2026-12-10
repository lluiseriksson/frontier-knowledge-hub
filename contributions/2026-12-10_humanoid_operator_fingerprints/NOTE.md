# Who Moved the Robot? Humanoid Datasets Remember Their Operators (`arXiv:2612.08583`)

- **Cycle:** `#3263` | **Contrib:** `#25518` | **Sweep:** `#28389`
- **Opportunity ID:** `OPP-2026-12-10-28294`
- **Domain:** `Robotics / AI / Cryptography & Security (cs.RO; cs.AI; cs.CR)`
- **Python Verifier (`-W error`):** [`verify_humanoid_operator_fingerprints.py`](./verify_humanoid_operator_fingerprints.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fe4c1ad9e6944cbb326e141caa546056e93db2b6be2d546d3ccd59dcf6a84fd7`
- **Lean 4.36.0 Module:** [`HumanoidOperatorFingerprints.lean`](./HumanoidOperatorFingerprints.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies EMA prototype centroid contraction d_after = (9/10)^2 * d_before = 81/20 (appendix), composite multi-stream spatial adjacency blending A_bar (methodology), and adversarial privacy-utility objective L_anon = -19/20 (eq:anon).

- Verified 3 exact-Q humanoid motion-privacy suites confirming EMA distance contraction 81/20, multi-graph adjacency composition, and adversarial anonymization objective
- Formalized 20 Init-only Lean 4.36.0 theorems including ema_error_contraction_identity, reconstruction_l2_nonneg, and ema_weight_sum_one (ALL_ZERO_BAD)
