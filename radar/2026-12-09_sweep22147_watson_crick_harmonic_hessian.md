# Sweep #22147 — Study of nuclear quantum effects in Watson-Crick base pairs (`arXiv:2612.10906`, Cycle #2360)

- **Date:** 2026-12-09
- **Paper:** *Study of nuclear quantum effects in Watson-Crick base pairs*, `arXiv:2612.10906` (`Born-Oppenheimer Vibrational Hessian & Nuclear Quantum Effects (physics.chem-ph)`)
- **Contribution:** [#20096 — `contributions/2026-12-09_watson_crick_harmonic_hessian/NOTE.md`](../contributions/2026-12-09_watson_crick_harmonic_hessian/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22177` | **Verifier SHA-256:** `05ebbb33674bec5fbd044e398e030175e887873bbb5b09688b4ff882d681f91b`
- **Verification:** **CLEAN PASS** — `python -W error verify_watson_crick_harmonic_hessian.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WatsonCrickHarmonicHessian.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q harmonic Hessian, 2x2 PSD minor determinant, and isotope zero-point energy drop certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including hess2Quad_complete_sq, hess2Quad_nonneg_psd, and harmPot2_scale_disp (ALL_ZERO_BAD)
