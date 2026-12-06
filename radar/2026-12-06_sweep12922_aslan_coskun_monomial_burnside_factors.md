# Sweep #12922 — Aslan-Coskun (arXiv:2505.15150): Composition Factors of Monomial Burnside Rings (`arXiv:2505.15150`, Cycle #1145)

- **Date:** 2026-12-06
- **Paper:** *The p-Biset Functor of Monomial Burnside Rings I: Composition Factors*, `arXiv:2505.15150` (`math.RT`)
- **Contribution:** [#12059 — `contributions/2026-12-06_aslan_coskun_monomial_burnside_factors/NOTE.md`](../contributions/2026-12-06_aslan_coskun_monomial_burnside_factors/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12952` | **Lemma ID:** `LEM-2026-12-06-333316504`
- **Verification:** **CLEAN PASS** — verify_aslan_coskun_monomial_burnside_factors.py PASS 20/20 + AslanCoskunMonomialBurnside.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `f412a01551eaaed2e75d62b680d1b63abf7709b81c12e2bd25c51f8682d75dd4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact matrix rank and 1-dimensional S_p = span(Reg - sum phi_k) linearization kernel for cyclic C_p (p in {2,3,5,7,11}), plus C_4 (kernel dim 3) and C_p x C_p (kernel dim p^2+p+1).
Checked Brauer induction surjectivity and rational Burnside vs Dade group kernel ranks across C_p, C_4, C_2 x C_2, and D_8.
Formalized 20 constructive Lean 4.36.0 theorems proving dim ker(Lin_{C_p}) = 1 for all p, C_p x C_p restriction-kernel formula p^2 + p + 1, and GL_2(F_p) automorphism orders.
