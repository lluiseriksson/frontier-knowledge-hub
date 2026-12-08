# Sweep #20629 — Optimal subsampling beyond first order: pooling with a self-sizing pilot (`arXiv:2612.11341`, Cycle #2177)

- **Date:** 2026-12-08
- **Paper:** *Optimal subsampling beyond first order: pooling with a self-sizing pilot*, `arXiv:2612.11341` (`Optimal Subsampling & Pooled Calibration Estimation (stat.ME)`)
- **Contribution:** [#18843 — `contributions/2026-12-08_self_sizing_pilot_calibration_weights/NOTE.md`](../contributions/2026-12-08_self_sizing_pilot_calibration_weights/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20659` | **Verifier SHA-256:** `db1587d7e002b1f1810c04d081b68caa9b8f317e765211c528a30b29c6538619`
- **Verification:** **CLEAN PASS** — `python -W error verify_self_sizing_pilot_calibration_weights.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SelfSizingPilotCalibrationWeights.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q self-sizing pilot probabilities confirming two-stage pooling unbiasedness for arbitrary convex split weights
- Formalized 20 Init-only Lean 4.36.0 theorems including weightExp_unbiased, pooledQ_ge_pilot, and ruleClip_idem (ALL_ZERO_BAD)
