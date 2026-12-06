# Sweep #12937 — Taroyan (arXiv:2505.03978): De Rham Theory in Derived Differential Geometry (`arXiv:2505.03978`, Cycle #1160)

- **Date:** 2026-12-06
- **Paper:** *de Rham Theory in Derived Differential Geometry*, `arXiv:2505.03978` (`math.DG`)
- **Contribution:** [#12074 — `contributions/2026-12-06_taroyan_derham_derived_differential_geometry/NOTE.md`](../contributions/2026-12-06_taroyan_derham_derived_differential_geometry/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12967` | **Lemma ID:** `LEM-2026-12-06-333316519`
- **Verification:** **CLEAN PASS** — verify_taroyan_derham_derived_differential_geometry.py PASS 52/52 + TaroyanDeRhamDerivedDG.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `880f6c814c084672bb0c2f741e7a6de007e19276d739e8f3db2f22b714a181d7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified rational Poincare homotopy inverses d o h = id on truncated Koszul polynomials and fat-point R[x]/(x^m) cohomology H^0=R, H^1=0 across m=2..7.
Checked exterior Hodge graded Euler vanishing sum (-1)^k C(n,k) = 0, real algebraic hyperbola vs C^infty constant-sheaf jump (1 vs 2), and null-sequence connected strata.
Formalized 20 constructive Lean 4.36.0 theorems proving derived cotangent shift additivity, fat-point Euler characteristics, Hodge filtration monotonicity, and exterior identities.
