# Sweep #22124 — Proper Motions of M31 and M33 From Gaia DR4: Tighter Constraints on a Milky Way--Andromeda Merger (`arXiv:2612.10982`, Cycle #2337)

- **Date:** 2026-12-09
- **Paper:** *Proper Motions of M31 and M33 From Gaia DR4: Tighter Constraints on a Milky Way--Andromeda Merger*, `arXiv:2612.10982` (`Gaia DR4 Local-Group Proper-Motion Likelihood (astro-ph.GA)`)
- **Contribution:** [#20073 — `contributions/2026-12-09_gaia_dr4_mahalanobis_pdf/NOTE.md`](../contributions/2026-12-09_gaia_dr4_mahalanobis_pdf/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22154` | **Verifier SHA-256:** `761d714ec12051888303eb3ee16296120acb138540154f5f463581ebcffba4c5`
- **Verification:** **CLEAN PASS** — `python -W error verify_gaia_dr4_mahalanobis_pdf.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GaiaDr4MahalanobisPdf.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gaia DR4 Mahalanobis quadratic forms confirming Schur positivity and uniqueness of the zero-residual origin
- Formalized 20 Init-only Lean 4.36.0 theorems including mahSchur_eq_mahNum, mahNum_nonneg, and mahNum_zero_implies_origin (ALL_ZERO_BAD)
