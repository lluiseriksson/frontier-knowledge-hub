# Sweep #14810 — Ikeda-Shimozono-Yamaguchi (arXiv:2408.10956): Equivariant K-Homology of Affine Grassmannian & Double k-Schurs (`arXiv:2408.10956`, Cycle #1253)

- **Date:** 2026-12-07
- **Paper:** *Equivariant K-homology of affine Grassmannian and K-theoretic double k-Schur functions*, `arXiv:2408.10956` (`math.RT`)
- **Contribution:** [#13847 — `contributions/2026-12-07_ikeda_shimozono_yamaguchi_double_k_schur/NOTE.md`](../contributions/2026-12-07_ikeda_shimozono_yamaguchi_double_k_schur/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14840` | **Lemma ID:** `LEM-2026-12-07-333316612`
- **Verification:** **CLEAN PASS** — verify_ikeda_shimozono_yamaguchi_double_k_schur.py PASS 63/63 + IkedaShimozonoYamaguchiDoubleKSchur.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `85dc3bd904ee9b41dbd64648cb3c951c0168a11c2faac5bee84cb8a027d817b9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Laurent-polynomial quadratic laws T_i^2 = -T_i, D_i^2 = D_i and zero-remainder division across all generators (0,1), (1,2), and affine (2,0) of affine Weyl type A_2^{(1)}.
Confirmed all three affine Coxeter braid relations T_a T_b T_a = T_b T_a T_b and D_a D_b D_a = D_b D_a D_b plus symmetry of D_1(1 - x_1^{-1}).
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving quadratic/idempotent equivalence T^2=-T <-> D^2=D, affine root zero-sum, dual b_i sum symmetry, and rank identities.
