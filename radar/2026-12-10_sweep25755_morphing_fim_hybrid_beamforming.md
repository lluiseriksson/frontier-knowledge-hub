# Sweep #25755 — Morphing-Triggered Two-Timescale Hybrid Beamforming for Flexible Intelligent Metasurfaces (`arXiv:2612.09690`, Cycle #2854)

- **Date:** 2026-12-10
- **Paper:** *Morphing-Triggered Two-Timescale Hybrid Beamforming for Flexible Intelligent Metasurfaces*, `arXiv:2612.09690` (`MIMO Beamforming & Reconfigurable Metasurfaces, FIM Control (eess.SP)`)
- **Contribution:** [#23244 — `contributions/2026-12-10_morphing_fim_hybrid_beamforming/NOTE.md`](../contributions/2026-12-10_morphing_fim_hybrid_beamforming/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25660` | **Verifier SHA-256:** `c48f0fff10fc093f6048a1e2a168ca5ad2ba8895a4a57885c91dc7ea9338e61f`
- **Verification:** **CLEAN PASS** — `python -W error verify_morphing_fim.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MorphingFIMBeamforming.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering morphing overhead trigger/breakeven equivalence, delay saturation clamp U=0 at delta_m >= 1, and controller FLOP count
- Formalized 20 Init-only Lean 4.36.0 theorems including trigger_iff_breakeven_cleared, utility_zero_when_overhead_exceeds_epoch, and utility_le_gross_rate (ALL_ZERO_BAD)
