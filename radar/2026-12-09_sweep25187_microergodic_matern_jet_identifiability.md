# Sweep #25187 — A general framework for identifiability and estimation of microergodic parameters: the Matern model and beyond (`arXiv:2612.10006`, Cycle #2731)

- **Date:** 2026-12-09
- **Paper:** *A general framework for identifiability and estimation of microergodic parameters: the Matern model and beyond*, `arXiv:2612.10006` (`Statistics Methodology, Matern Microergodic Jet Identifiability (stat.ME)`)
- **Contribution:** [#22751 — `contributions/2026-12-09_microergodic_matern_jet_identifiability/NOTE.md`](../contributions/2026-12-09_microergodic_matern_jet_identifiability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25092` | **Verifier SHA-256:** `fe2ddccbf16a0c8802201fffbf9b6ca1630ba3509ab30a4b3cd7b9f0d6eb4798`
- **Verification:** **CLEAN PASS** — `python -W error verify_microergodic_matern.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MicroergodicMaternJetIdent.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over triangular basis inversion mu=[2,1,4], monotone jet spectral decay, and Hilbert-Schmidt Fisher norm 15/2
- Formalized 20 Init-only Lean 4.36.0 theorems including fisher_pos_of_diag_nonzero, tri_lower_diag_unique_mu0, and hsNormSq2_scale (ALL_ZERO_BAD)
