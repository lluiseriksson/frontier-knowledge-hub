# Sweep #20606 — The Threshold for Primordial Black Hole Formation: Acoustic Response and Shape Parameters (`arXiv:2612.11403`, Cycle #2154)

- **Date:** 2026-12-08
- **Paper:** *The Threshold for Primordial Black Hole Formation: Acoustic Response and Shape Parameters*, `arXiv:2612.11403` (`Primordial Black Holes & Cosmological Perturbation Theory (astro-ph.CO, gr-qc, hep-ph)`)
- **Contribution:** [#18820 — `contributions/2026-12-08_pbh_acoustic_horizon_threshold/NOTE.md`](../contributions/2026-12-08_pbh_acoustic_horizon_threshold/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20636` | **Verifier SHA-256:** `eff1beb61541da48343006025501d9a3d3b7763cde3e5516c326653f0628cc75`
- **Verification:** **CLEAN PASS** — `python -W error verify_pbh_acoustic_horizon_threshold.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PbhAcousticHorizonThreshold.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q longitudinal metric perturbation profiles and radiation acoustic horizon scaling identities
- Formalized 20 Init-only Lean 4.36.0 theorems including metric_gap_invariant, metric_trace_sum, and soundHor3Sq_add_two (ALL_ZERO_BAD)
