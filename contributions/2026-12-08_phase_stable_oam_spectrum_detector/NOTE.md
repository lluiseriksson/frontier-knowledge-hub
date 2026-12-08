# Phase-Stable OAM-Spectrum Detector (`arXiv:2612.10993`)

- **Cycle:** `#1965` | **Contrib:** `#18476` | **Sweep:** `#19972`
- **Opportunity ID:** `OPP-2026-12-08-20002`
- **Domain:** `Quantum Physics & Biphoton OAM Interferometry (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_phase_stable_oam_spectrum_detector.py`](./verify_phase_stable_oam_spectrum_detector.py) — `CHECKS=114`, `OVERALL: ALL PASS`, `CERT_SHA256=3654e656ba30afa7e686a656245d773690f08ca58940ac36c544b52cb88cc8c3`
- **Lean 4.36.0 Module:** [`lean/PhaseStableOamSpectrumDetector.lean`](./lean/PhaseStableOamSpectrumDetector.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Measures biphoton orbital-angular-momentum coincidence spectra P_{l_s}^{l_i} via common-path Sagnac interferometry canceling phase drift.

- Verified 114 exact-Q Laguerre-Gaussian OAM marginalizations, azimuthal l_s + l_i = l_pump conservation, and common-mode Sagnac phase cancellations
- Formalized 20 Init-only Lean 4.36.0 theorems including sagnacPhaseDiff_common_drift, oamResidual_conserved, and modeProbSq_nonneg (ALL_ZERO_BAD)
