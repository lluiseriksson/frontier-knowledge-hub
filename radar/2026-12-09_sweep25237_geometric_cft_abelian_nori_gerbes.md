# Sweep #25237 — Geometric class field theory and abelianized Nori fundamental gerbes (`arXiv:2612.09908`, Cycle #2781)

- **Date:** 2026-12-09
- **Paper:** *Geometric class field theory and abelianized Nori fundamental gerbes*, `arXiv:2612.09908` (`Algebraic Geometry & Arithmetic, Geometric Class Field Theory & Nori Gerbes (math.AG, math.NT)`)
- **Contribution:** [#22801 — `contributions/2026-12-09_geometric_cft_abelian_nori_gerbes/NOTE.md`](../contributions/2026-12-09_geometric_cft_abelian_nori_gerbes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25142` | **Verifier SHA-256:** `6a79325e2ed39239427b10d6d0553d4c9224890c9637436b59bb9e61f618a104`
- **Verification:** **CLEAN PASS** — `python -W error verify_geometric_cft_nori.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GeometricCFTNori.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact finite-field/divisor suites across F_{p^2}/F_p Frobenius quotients (p=3,5,7,11), all 625 pairs of F_5[sqrt(2)] norm multiplicativity, and principal divisors
- Formalized 20 Init-only Lean 4.36.0 theorems including weil_gm_exact_seq_order, frobNorm_mul, and divDeg3_kernel_closed (ALL_ZERO_BAD)
