# Morphing-Triggered Two-Timescale Hybrid Beamforming for Flexible Intelligent Metasurfaces (`arXiv:2612.09690`)

- **Cycle:** `#2854` | **Contrib:** `#23244` | **Sweep:** `#25755`
- **Opportunity ID:** `OPP-2026-12-10-25660`
- **Domain:** `MIMO Beamforming & Reconfigurable Metasurfaces, FIM Control (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_morphing_fim.py`](./verify_morphing_fim.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c48f0fff10fc093f6048a1e2a168ca5ad2ba8895a4a57885c91dc7ea9338e61f`
- **Lean 4.36.0 Module:** [`MorphingFIMBeamforming.lean`](./MorphingFIMBeamforming.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies three-way equivalence among morphing trigger, rate threshold, and break-even epoch T_ep^* = 7/4 s (delta_m = 11/40, utility 203/40 > 24/5) plus 291,856-op complexity.

- Verified 3 exact-Q suites covering morphing overhead trigger/breakeven equivalence, delay saturation clamp U=0 at delta_m >= 1, and controller FLOP count
- Formalized 20 Init-only Lean 4.36.0 theorems including trigger_iff_breakeven_cleared, utility_zero_when_overhead_exceeds_epoch, and utility_le_gross_rate (ALL_ZERO_BAD)
