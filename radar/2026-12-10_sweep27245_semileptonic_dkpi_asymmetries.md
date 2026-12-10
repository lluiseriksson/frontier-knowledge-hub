# Sweep #27245 — Scalar Contributions and Angular Asymmetries in D+ -> K- pi+ l+ nu_l Decays (`arXiv:2612.09316`, Cycle #3009)

- **Date:** 2026-12-10
- **Paper:** *Scalar Contributions and Angular Asymmetries in D+ -> K- pi+ l+ nu_l Decays*, `arXiv:2612.09316` (`High Energy Physics Phenomenology (hep-ph; hep-ex)`)
- **Contribution:** [#24524 — `contributions/2026-12-10_semileptonic_dkpi_asymmetries/NOTE.md`](../contributions/2026-12-10_semileptonic_dkpi_asymmetries/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27150` | **Verifier SHA-256:** `15ef80699959df7297fb6f3442c4ab606faee3cad2e7ad98e47d18d5183e51e9`
- **Verification:** **CLEAN PASS** — `python -W error verify_semileptonic_dkpi.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SemileptonicDKpiAsymmetries.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 4-body decay threshold Kallen positivity, helicity rate positivity, and q^2=0 form-factor regularity
- Formalized 20 Init-only Lean 4.36.0 theorems including kallen_threshold_factorization, kallen_nonneg_above_threshold, and scalar_wi_pos (ALL_ZERO_BAD)
