# Sweep #20625 — What Sentinel-1 Adds to Dense Sentinel-2 Time Series for Canopy Height Mapping (`arXiv:2612.11360`, Cycle #2173)

- **Date:** 2026-12-08
- **Paper:** *What Sentinel-1 Adds to Dense Sentinel-2 Time Series for Canopy Height Mapping*, `arXiv:2612.11360` (`Multimodal Earth Observation & Gated Fusion (cs.CV)`)
- **Contribution:** [#18839 — `contributions/2026-12-08_sentinel_canopy_gated_fusion/NOTE.md`](../contributions/2026-12-08_sentinel_canopy_gated_fusion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20655` | **Verifier SHA-256:** `bbecd235449178595d40900bddce9e720b345516d4ae9a33eb7172890287c480`
- **Verification:** **CLEAN PASS** — `python -W error verify_sentinel_canopy_gated_fusion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SentinelCanopyGatedFusion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q SAR-optical gated fusion vectors and weighted auxiliary losses across active/closed gates
- Formalized 20 Init-only Lean 4.36.0 theorems including gatedZ_zero_gate, totalLoss2_ge_main, and tokenEmbed_optical_only (ALL_ZERO_BAD)
