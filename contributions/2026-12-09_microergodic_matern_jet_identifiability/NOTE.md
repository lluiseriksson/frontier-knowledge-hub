# A general framework for identifiability and estimation of microergodic parameters: the Matern model and beyond (`arXiv:2612.10006`)

- **Cycle:** `#2731` | **Contrib:** `#22751` | **Sweep:** `#25187`
- **Opportunity ID:** `OPP-2026-12-09-25092`
- **Domain:** `Statistics Methodology, Matern Microergodic Jet Identifiability (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_microergodic_matern.py`](./verify_microergodic_matern.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fe2ddccbf16a0c8802201fffbf9b6ca1630ba3509ab30a4b3cd7b9f0d6eb4798`
- **Lean 4.36.0 Module:** [`lean/MicroergodicMaternJetIdent.lean`](./lean/MicroergodicMaternJetIdent.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies upper-triangular jet transformation mu = T^(-T)*c ([2,1,4]), spectral decay hierarchy, and Hilbert-Schmidt Fisher info (15/2).

- Verified 3 exact-Q suites over triangular basis inversion mu=[2,1,4], monotone jet spectral decay, and Hilbert-Schmidt Fisher norm 15/2
- Formalized 20 Init-only Lean 4.36.0 theorems including fisher_pos_of_diag_nonzero, tri_lower_diag_unique_mu0, and hsNormSq2_scale (ALL_ZERO_BAD)
