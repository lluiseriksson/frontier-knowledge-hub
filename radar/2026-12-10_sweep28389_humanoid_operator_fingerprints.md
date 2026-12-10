# Sweep #28389 — Who Moved the Robot? Humanoid Datasets Remember Their Operators (`arXiv:2612.08583`, Cycle #3263)

- **Date:** 2026-12-10
- **Paper:** *Who Moved the Robot? Humanoid Datasets Remember Their Operators*, `arXiv:2612.08583` (`Robotics / AI / Cryptography & Security (cs.RO; cs.AI; cs.CR)`)
- **Contribution:** [#25518 — `contributions/2026-12-10_humanoid_operator_fingerprints/NOTE.md`](../contributions/2026-12-10_humanoid_operator_fingerprints/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28294` | **Verifier SHA-256:** `fe4c1ad9e6944cbb326e141caa546056e93db2b6be2d546d3ccd59dcf6a84fd7`
- **Verification:** **CLEAN PASS** — `python -W error verify_humanoid_operator_fingerprints.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HumanoidOperatorFingerprints.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q humanoid motion-privacy suites confirming EMA distance contraction 81/20, multi-graph adjacency composition, and adversarial anonymization objective
- Formalized 20 Init-only Lean 4.36.0 theorems including ema_error_contraction_identity, reconstruction_l2_nonneg, and ema_weight_sum_one (ALL_ZERO_BAD)
