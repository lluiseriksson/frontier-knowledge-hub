# Sweep #20605 — Fermionic Backreaction on Gravitating Electroweak Sphalerons (`arXiv:2612.11452`, Cycle #2153)

- **Date:** 2026-12-08
- **Paper:** *Fermionic Backreaction on Gravitating Electroweak Sphalerons*, `arXiv:2612.11452` (`Electroweak Sphalerons & Non-Abelian Gauge Theory (hep-th)`)
- **Contribution:** [#18819 — `contributions/2026-12-08_sphaleron_electroweak_yang_mills_curvature/NOTE.md`](../contributions/2026-12-08_sphaleron_electroweak_yang_mills_curvature/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20635` | **Verifier SHA-256:** `1f4a410286a8d856df16c81b728827a41330b48a327a01954ad6a23f95aa16ee`
- **Verification:** **CLEAN PASS** — `python -W error verify_sphaleron_electroweak_yang_mills_curvature.py` -> `CHECKS=2`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SphaleronElectroweakYangMillsCurvature.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 2 exact-Q 3-color SU(2) gauge field strength configurations and Higgs symmetry-breaking potential bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including ymField_antisymm, higgsPot_nonneg, and higgsPot_eq_zero_of_pos_lam (ALL_ZERO_BAD)
