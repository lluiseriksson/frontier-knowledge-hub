# Sweep #24704 — Infinitely badly approximable and singular affine forms (`arXiv:2612.10108`, Cycle #2693)

- **Date:** 2026-12-09
- **Paper:** *Infinitely badly approximable and singular affine forms*, `arXiv:2612.10108` (`Dynamical Systems & Diophantine Approximation, Singular Affine Forms (math.DS)`)
- **Contribution:** [#22298 — `contributions/2026-12-09_singular_affine_forms_dimension/NOTE.md`](../contributions/2026-12-09_singular_affine_forms_dimension/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24609` | **Verifier SHA-256:** `16f07e5694c8251b40a57c8764498fa2f402e3f4006f4820d023120680fdf10f`
- **Verification:** **CLEAN PASS** — `python -W error verify_singular_affine_forms_dimension.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SingularAffineFormsDimension.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Hausdorff dimension & dual kappa invariants (D*kappa = m+n-1) and exact torus inf-norm distances ||Aq - b||_{Z^m}
- Formalized 20 Init-only Lean 4.36.0 theorems including dimension_numerator_identity, dimension_nonneg, and dimension_symm (ALL_ZERO_BAD)
