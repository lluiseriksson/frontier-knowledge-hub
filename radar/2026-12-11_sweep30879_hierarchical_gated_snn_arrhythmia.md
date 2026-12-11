# Sweep #30879 — Hierarchically Gated Spiking Neural Networks for Interpretable Arrhythmia Detection (`arXiv:2612.17247`, Cycle #3528)

- **Date:** 2026-12-11
- **Paper:** *Hierarchically Gated Spiking Neural Networks for Interpretable Arrhythmia Detection*, `arXiv:2612.17247` (`Machine Learning (cs.LG); Signal Processing (eess.SP)`)
- **Contribution:** [#27643 — `contributions/2026-12-11_hierarchical_gated_snn_arrhythmia/NOTE.md`](../contributions/2026-12-11_hierarchical_gated_snn_arrhythmia/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30339` | **Verifier SHA-256:** `999390ed247923ef9be9242bfa15ab05bad65d17e5ea1560d86f46eea1ac9764`
- **Verification:** **CLEAN PASS** — `python -W error verify_hierarchical_gated_snn_arrhythmia.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HierarchicalGatedSnnArrhythmia.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q neuromorphic-ECG suites confirming 0.914 AUROC gain, 6x/40-240x/13.5x energy/memory efficiency, and convex gate monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including convex_gate_monotone_interval, mitbih_hg_rsnn_auroc_914, and eprop_memory_reduction_27_halves (ALL_ZERO_BAD)
