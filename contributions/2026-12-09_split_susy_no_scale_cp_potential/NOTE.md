# Spontaneous CP Violation in Split Supersymmetry (`arXiv:2612.10254`)

- **Cycle:** `#2636` | **Contrib:** `#21871` | **Sweep:** `#24202`
- **Opportunity ID:** `OPP-2026-12-09-24107`
- **Domain:** `High Energy Physics - Phenomenology & Theory (hep-ph, hep-th)`
- **Python Verifier (`-W error`):** [`verify_split_susy_no_scale_cp_potential.py`](./verify_split_susy_no_scale_cp_potential.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9c00fff0a8c7842f24d219ede89b32b27f1769c51ca48d2c9328cc51de5a6ce7`
- **Lean 4.36.0 Module:** [`lean/SplitSusyNoScaleCpPotential.lean`](./lean/SplitSusyNoScaleCpPotential.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies no-scale F-term supergravity potential V_tree flatness at F_phi = 0, F_T = 3c^* decoupling, and complete-the-square lower bound.

- Verified 3 exact-Q Gaussian-rational F-term vacuum flatness, saddle cross-term identity, and global quadratic lower bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including vacuum_flat_along_ft, cross_term_zero_at_fterm, and complete_square_identity (ALL_ZERO_BAD)
