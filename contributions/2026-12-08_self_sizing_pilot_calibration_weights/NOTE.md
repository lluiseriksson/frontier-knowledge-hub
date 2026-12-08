# Optimal subsampling beyond first order: pooling with a self-sizing pilot (`arXiv:2612.11341`)

- **Cycle:** `#2177` | **Contrib:** `#18843` | **Sweep:** `#20629`
- **Opportunity ID:** `OPP-2026-12-08-20659`
- **Domain:** `Optimal Subsampling & Pooled Calibration Estimation (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_self_sizing_pilot_calibration_weights.py`](./verify_self_sizing_pilot_calibration_weights.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=db1587d7e002b1f1810c04d081b68caa9b8f317e765211c528a30b29c6538619`
- **Lean 4.36.0 Module:** [`lean/SelfSizingPilotCalibrationWeights.lean`](./lean/SelfSizingPilotCalibrationWeights.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies two-stage inclusion conservation u + (1 - u) pi_i = q_i and unbiased Horvitz-Thompson convex weight identity E[w] = 1.

- Verified 3 exact-Q self-sizing pilot probabilities confirming two-stage pooling unbiasedness for arbitrary convex split weights
- Formalized 20 Init-only Lean 4.36.0 theorems including weightExp_unbiased, pooledQ_ge_pilot, and ruleClip_idem (ALL_ZERO_BAD)
