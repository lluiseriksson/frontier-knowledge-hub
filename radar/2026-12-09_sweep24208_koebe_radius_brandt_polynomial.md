# Sweep #24208 — Koebe Radius for Typically Real and Complex Univalent Polynomials (`arXiv:2612.10241`, Cycle #2642)

- **Date:** 2026-12-09
- **Paper:** *Koebe Radius for Typically Real and Complex Univalent Polynomials*, `arXiv:2612.10241` (`Complex Variables, Univalent Polynomials & Koebe Radius (math.CV)`)
- **Contribution:** [#21877 — `contributions/2026-12-09_koebe_radius_brandt_polynomial/NOTE.md`](../contributions/2026-12-09_koebe_radius_brandt_polynomial/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24113` | **Verifier SHA-256:** `28e49c48c5dbdec646ea24b6fb542c7c529a77175a9a649f03d655af6ae62696`
- **Verification:** **CLEAN PASS** — `python -W error verify_koebe_radius_brandt_polynomial.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KoebeRadiusBrandtPolynomial.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q rational Brandt Koebe radii (1, 1/2, 1/3), finite telescoping Koebe series identity, and Chebyshev U_2(1/2) = 0 checks
- Formalized 20 Init-only Lean 4.36.0 theorems including koebe_partial_n1_exact, cheb_u2_scale_homog, and koebe_denom_pos (ALL_ZERO_BAD)
