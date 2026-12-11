# Sweep #30920 — Field-induced shift and broadening of the superconducting transition in strained epitaxial V/Pd bilayers (`arXiv:2612.17190`, Cycle #3569)

- **Date:** 2026-12-11
- **Paper:** *Field-induced shift and broadening of the superconducting transition in strained epitaxial V/Pd bilayers*, `arXiv:2612.17190` (`Materials Science (cond-mat.mtrl-sci)`)
- **Contribution:** [#27684 — `contributions/2026-12-11_strained_epitaxial_v_pd_bilayers/NOTE.md`](../contributions/2026-12-11_strained_epitaxial_v_pd_bilayers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30380` | **Verifier SHA-256:** `0008bbf0e25781119dfed7b542ef03ded8f754dcf9df5165bb5359ed5ce3ece7`
- **Verification:** **CLEAN PASS** — `python -W error verify_strained_epitaxial_v_pd_bilayers.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StrainedEpitaxialVPdBilayers.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q superconductivity suites confirming GL collapse T* invariance, biaxial Poisson c-axis expansion, and van der Pauw permutation laws
- Formalized 20 Init-only Lean 4.36.0 theorems including gl_effective_temp_shift_cleared, biaxial_compressive_strain_expands_c, and bilayer_thickness_difference (ALL_ZERO_BAD)
