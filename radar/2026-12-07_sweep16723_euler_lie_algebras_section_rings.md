# Sweep #16723 — Euler Lie Algebras of Section Rings and Hom Twists (`arXiv:2612.07513`, Cycle #1386)

- **Date:** 2026-12-07
- **Paper:** *Euler Lie algebras of section rings and their Hom twists*, `arXiv:2612.07513` (`math.AG`)
- **Contribution:** [#15646 — `contributions/2026-12-07_euler_lie_algebras_section_rings/NOTE.md`](../contributions/2026-12-07_euler_lie_algebras_section_rings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16753` | **Lemma ID:** `LEM-2026-12-07-333316745`
- **Verification:** **CLEAN PASS** — 248/248 exact Euler bracket, Veronese embedding, Hom-Lie Jacobi & CI Hilbert checks pass (SHA-256 `b9a170b01778878ec6849feaaafd544f04e894fa896c37135c673c3e436cbf89`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified antisymmetry, Jacobi identity, and equal-degree cancellation (fh)k = f(hk) (thm:intrinsic-euler) for the Euler bracket [f E_R, h E_R] = (deg h - deg f) f h E_R.
- Verified Veronese embeddings f E_R -> d^(-1) phi(f) E_S across d in {1,2,3,4} (thm:embeddings) and regular multiplicative Hom-Lie Jacobi identities under graded automorphisms (thm:homlie).
- Checked the matched complete-intersection Hilbert vector (1,2,2,1) for C[x,y]/(x^2,y^3) vs C[x,y]/(xy,x^3+y^3), plus 20 zero-axiom constructive Lean 4.36.0 theorems.
