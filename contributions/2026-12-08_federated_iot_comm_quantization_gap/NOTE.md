# Deployment-Efficiency Claims in Federated IoT Intrusion Detection: Evidence, Complexity, and Cost Trade-offs (`arXiv:2612.11430`)

- **Cycle:** `#2143` | **Contrib:** `#18809` | **Sweep:** `#20595`
- **Opportunity ID:** `OPP-2026-12-08-20625`
- **Domain:** `Federated IoT Communication & Gradient Quantization (cs.NI)`
- **Python Verifier (`-W error`):** [`verify_federated_iot_comm_quantization_gap.py`](./verify_federated_iot_comm_quantization_gap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ac3530591044fa310dab2e474d39f909a71380bc57c8cd99a46c65da422d77e6`
- **Lean 4.36.0 Module:** [`lean/FederatedIotCommQuantizationGap.lean`](./lean/FederatedIotCommQuantizationGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact dense bidirectional volume C_dense = 2 P b sum m_r and quantized uplink reduction P q < P b saving ratio (b - q)/b.

- Verified 3 exact-Q federated communication budgets for 4/8/16-bit quantization against 32-bit dense rounds
- Formalized 20 Init-only Lean 4.36.0 theorems including denseRound_eq_pairs, quantUp_strict_saving, and roundComm_quant_le (ALL_ZERO_BAD)
