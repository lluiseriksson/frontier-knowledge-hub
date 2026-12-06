# Sweep #13394 — Basu-Mathew (arXiv:2504.19492): K_1-Stability of Symplectic Modules over Monoid Algebras (`arXiv:2504.19492`, Cycle #1172)

- **Date:** 2026-12-06
- **Paper:** *K_1-Stability of symplectic modules over monoid algebras*, `arXiv:2504.19492` (`math.KT`)
- **Contribution:** [#12506 — `contributions/2026-12-06_basu_mathew_k1_symplectic_monoid_algebras/NOTE.md`](../contributions/2026-12-06_basu_mathew_k1_symplectic_monoid_algebras/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13424` | **Lemma ID:** `LEM-2026-12-06-333316531`
- **Verification:** **CLEAN PASS** — verify_basu_mathew_k1_symplectic_monoid_algebras.py PASS 515/515 + BasuMathewSymplecticMonoid.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `58e906342c35d47a2508b2b2efd1d6f5f9f0142c7f8d44490e23f61ea6a40e01`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified G^T psi_n G = psi_n and explicit symplectic inverses across all long and short ESp_{2n} generators for n = 1, 2, 3, 4 plus the commutator identity [se_{0,2}(a), se_{2,1}(b)] = e_{0,1}(2ab).
Contrasted the normal non-c-divisible monoid cone <U, UV, UV^2> (failing 2-divisibility at (1,0)) against c-divisible towers L_c = Z[1/c]_{>=0} (c=2,3,5) and rank stability thresholds.
Formalized 20 constructive Lean 4.36.0 theorems proving sigma involution properties, Sp_4 generator invariance, symplectic commutator formulas, and Basu-Mathew rank bounds.
