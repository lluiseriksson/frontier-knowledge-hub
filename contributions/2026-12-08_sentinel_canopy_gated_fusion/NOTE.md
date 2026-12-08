# What Sentinel-1 Adds to Dense Sentinel-2 Time Series for Canopy Height Mapping (`arXiv:2612.11360`)

- **Cycle:** `#2173` | **Contrib:** `#18839` | **Sweep:** `#20625`
- **Opportunity ID:** `OPP-2026-12-08-20655`
- **Domain:** `Multimodal Earth Observation & Gated Fusion (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_sentinel_canopy_gated_fusion.py`](./verify_sentinel_canopy_gated_fusion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bbecd235449178595d40900bddce9e720b345516d4ae9a33eb7172890287c480`
- **Lean 4.36.0 Module:** [`lean/SentinelCanopyGatedFusion.lean`](./lean/SentinelCanopyGatedFusion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Sentinel-1/2 gated residual embedding recovery under gate closure and weighted main+auxiliary loss monotonicity L_main + (1/2) L_aux >= L_main.

- Verified 3 exact-Q SAR-optical gated fusion vectors and weighted auxiliary losses across active/closed gates
- Formalized 20 Init-only Lean 4.36.0 theorems including gatedZ_zero_gate, totalLoss2_ge_main, and tokenEmbed_optical_only (ALL_ZERO_BAD)
