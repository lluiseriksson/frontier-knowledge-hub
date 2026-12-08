# Sweep #19846 — Positive Roots of Fewnomial Systems: Unified Lower and Upper Bounds, and a Sharp Bivariate Five-Nomial Bound (`arXiv:2612.11382`, Cycle #1839)

- **Date:** 2026-12-08
- **Paper:** *Positive Roots of Fewnomial Systems: Unified Lower and Upper Bounds, and a Sharp Bivariate Five-Nomial Bound*, `arXiv:2612.11382` (`Real Algebraic Geometry & Fewnomials (math.AC, math.AG)`)
- **Contribution:** [#18350 — `contributions/2026-12-08_positive_roots_fewnomial_systems/NOTE.md`](../contributions/2026-12-08_positive_roots_fewnomial_systems/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19876` | **Verifier SHA-256:** `3221feaaa1c6478f11d32611a94d6c25ed468a6ae7c8b545e883fb163ec1af53`
- **Verification:** **CLEAN PASS** — `python -W error verify_positive_roots_fewnomial_systems.py` -> `CHECKS=49`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PositiveRootsFewnomialSystems.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact binomial <= (3/2) 2^{C(d,2)} n^d inequality across n in [2..7], d in [0..6], exact sharpness at (2,1)=3, five-nomial bound 6 < 8 <= 12, and Gale orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems for bivariate five-nomial containment (6 < 8 <= 12), tightness at (n,d)=(2,1), and support monotonicity (ALL_ZERO_BAD)
