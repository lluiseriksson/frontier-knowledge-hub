# Proper Motions of M31 and M33 From Gaia DR4: Tighter Constraints on a Milky Way--Andromeda Merger (`arXiv:2612.10982`)

- **Cycle:** `#2337` | **Contrib:** `#20073` | **Sweep:** `#22124`
- **Opportunity ID:** `OPP-2026-12-09-22154`
- **Domain:** `Gaia DR4 Local-Group Proper-Motion Likelihood (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_gaia_dr4_mahalanobis_pdf.py`](./verify_gaia_dr4_mahalanobis_pdf.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=761d714ec12051888303eb3ee16296120acb138540154f5f463581ebcffba4c5`
- **Lean 4.36.0 Module:** [`lean/GaiaDr4MahalanobisPdf.lean`](./lean/GaiaDr4MahalanobisPdf.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bivariate proper-motion Mahalanobis Schur identity s^2*x^2 - 2*r*s*x*y + s^2*y^2 = (s*x - r*y)^2 + (s^2 - r^2)*y^2 >= 0 for |r| <= |s|.

- Verified 3 exact-Q Gaia DR4 Mahalanobis quadratic forms confirming Schur positivity and uniqueness of the zero-residual origin
- Formalized 20 Init-only Lean 4.36.0 theorems including mahSchur_eq_mahNum, mahNum_nonneg, and mahNum_zero_implies_origin (ALL_ZERO_BAD)
