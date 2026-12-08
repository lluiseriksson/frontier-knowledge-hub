# Sweep #20595 — Deployment-Efficiency Claims in Federated IoT Intrusion Detection: Evidence, Complexity, and Cost Trade-offs (`arXiv:2612.11430`, Cycle #2143)

- **Date:** 2026-12-08
- **Paper:** *Deployment-Efficiency Claims in Federated IoT Intrusion Detection: Evidence, Complexity, and Cost Trade-offs*, `arXiv:2612.11430` (`Federated IoT Communication & Gradient Quantization (cs.NI)`)
- **Contribution:** [#18809 — `contributions/2026-12-08_federated_iot_comm_quantization_gap/NOTE.md`](../contributions/2026-12-08_federated_iot_comm_quantization_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20625` | **Verifier SHA-256:** `ac3530591044fa310dab2e474d39f909a71380bc57c8cd99a46c65da422d77e6`
- **Verification:** **CLEAN PASS** — `python -W error verify_federated_iot_comm_quantization_gap.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FederatedIotCommQuantizationGap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q federated communication budgets for 4/8/16-bit quantization against 32-bit dense rounds
- Formalized 20 Init-only Lean 4.36.0 theorems including denseRound_eq_pairs, quantUp_strict_saving, and roundComm_quant_le (ALL_ZERO_BAD)
