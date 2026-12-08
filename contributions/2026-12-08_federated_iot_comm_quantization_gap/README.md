# Cycle #2143 — Federated IoT Communication Volume & Quantization Gain (`arXiv:2612.11430`)

- **Paper:** Shakib Komasi, Saadat Izadi, Mahmood Ahmadi, *Deployment-Efficiency Claims in Federated IoT Intrusion Detection: Evidence, Complexity, and Cost Trade-offs*, [`arXiv:2612.11430`](https://arxiv.org/abs/2612.11430) (`cs.NI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_federated_iot_comm_quantization_gap.py`](./verify_federated_iot_comm_quantization_gap.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/FederatedIotCommQuantizationGap.lean`](./lean/FederatedIotCommQuantizationGap.lean)

## Verified Core Results
1. **Dense vs Quantized Upload Communication (`eq:comm`, `eq:dense`, `eq:quant`):** Exact rational checks confirming $C_{\mathrm{dense}} = 2 P b \sum_r m_r$ and quantization bitwidth reduction $q < b \implies P q < P b$ yielding positive communication bit savings $(b - q) P > 0$.
2. **Symmetric Round Upload-Download Conservation (`eq:comm`):** Exact check on bidirectional round traffic $U_{k,r} + D_{k,r}$ nonnegativity and monotonicity wrt participant count $m_r$.
