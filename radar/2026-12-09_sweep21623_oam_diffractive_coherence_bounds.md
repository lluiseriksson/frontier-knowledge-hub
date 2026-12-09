# Sweep #21623 — Robust orbital angular momentum-multiplexed diffractive inference under partial coherence (`arXiv:2612.11110`, Cycle #2281)

- **Date:** 2026-12-09
- **Paper:** *Robust orbital angular momentum-multiplexed diffractive inference under partial coherence*, `arXiv:2612.11110` (`OAM Diffractive Optics & Partial Coherence (physics.optics)`)
- **Contribution:** [#19627 — `contributions/2026-12-09_oam_diffractive_coherence_bounds/NOTE.md`](../contributions/2026-12-09_oam_diffractive_coherence_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21653` | **Verifier SHA-256:** `c8a3f6bc3348808005c5bcc836c50b5a15a995e62286bea79ef295ceff6e5898`
- **Verification:** **CLEAN PASS** — `python -W error verify_oam_diffractive_coherence_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OamDiffractiveCoherenceBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q OAM ensemble average-power minus coherent-power variance decompositions
- Formalized 20 Init-only Lean 4.36.0 theorems including coh_plus_diff_eq_ens, varGap2_eq_diff_sq, and cohPower2_le_ensPower2 (ALL_ZERO_BAD)
