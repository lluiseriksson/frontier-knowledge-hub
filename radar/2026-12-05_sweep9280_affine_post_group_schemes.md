# Sweep #9280 — Affine Post-Group Schemes, Co-Post-Hopf Duals & Non-Reduced alpha_p x alpha_p (`arXiv:2611.38019`, Cycle #627)

- **Date:** 2026-12-05
- **Paper:** *Affine post-group schemes and post-Lie algebras (arXiv:2611.38019)*, `arXiv:2611.38019` (`Algebraic Geometry / Hopf & Post-Lie Algebras`)
- **Contribution:** [#8946 — `contributions/2026-12-05_affine_post_group_schemes/NOTE.md`](../contributions/2026-12-05_affine_post_group_schemes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9310` | **Lemma ID:** `LEM-2026-12-05-333315986`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_affine_post_group_schemes.py) passed 2009 exact co-post-Hopf, non-reduced alpha_p x alpha_p, and S_3 conjugation checks (`CERT_SHA256=6b9698d77bea9fa11cab99f7dfa5b622bb5e628b133b718cdaa001153999f512`); Lean 4.36.0 (`AffinePostGroupSchemes.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `6b9698d77bea9fa11cab99f7dfa5b622bb5e628b133b718cdaa001153999f512`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 2009 exact checks across nilpotent R-points of alpha_p x alpha_p (p=3,5) proving PG1 distributivity, PG3 weighted associativity, sub-adjacent group inverse L_u^{-1}(-u), and skew-brace axioms invisible at reduced k-points.
Checked dual co-post-Hopf identities on F_p[X,Y]/(X^p,Y^p), functorial differentiation dX > dX = dY on Der_{k,eps}(H,k), and S_3 conjugation opposite-group multiplication.
Lean 4 AffinePostGroupSchemes.lean typechecked 20 theorems (0 bad axioms, CERT_SHA256 6b9698d77bea9fa11cab99f7dfa5b622bb5e628b133b718cdaa001153999f512).
