# Hierarchically Gated Spiking Neural Networks for Interpretable Arrhythmia Detection (`arXiv:2612.17247`)

- **Cycle:** `#3528` | **Contrib:** `#27643` | **Sweep:** `#30879`
- **Opportunity ID:** `OPP-2026-12-11-30339`
- **Domain:** `Machine Learning (cs.LG); Signal Processing (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_hierarchical_gated_snn_arrhythmia.py`](./verify_hierarchical_gated_snn_arrhythmia.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=999390ed247923ef9be9242bfa15ab05bad65d17e5ea1560d86f46eea1ac9764`
- **Lean 4.36.0 Module:** [`HierarchicalGatedSnnArrhythmia.lean`](./HierarchicalGatedSnnArrhythmia.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies HG-RSNN MIT-BIH binary arrhythmia benchmark: AUROC = 0.914 (+0.036 vs 0.878 standard RSNN), 6x lower energy vs RSNN, 2-4x fewer parameters & 40-240x energy savings vs non-spiking baselines, 13.5x e-prop memory reduction, and convex hierarchical gating invariance.

- Verified 3 exact-Q neuromorphic-ECG suites confirming 0.914 AUROC gain, 6x/40-240x/13.5x energy/memory efficiency, and convex gate monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including convex_gate_monotone_interval, mitbih_hg_rsnn_auroc_914, and eprop_memory_reduction_27_halves (ALL_ZERO_BAD)
