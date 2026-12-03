# Sweep #714 — `arXiv:2612.02968` (`cornulier_thom_nonsofic_sharp`)

- **Date:** 2026-12-03
- **Paper:** Peter Burton and Kate Juschenko, *"The dyadic de Cornulier--Thom group is hyperlinear and nonsofic"* ([arXiv:2612.02968](https://arxiv.org/abs/2612.02968))
- **Opportunity ID:** `OPP-2026-12-03-737`
- **Lemma Ledger ID:** `LEM-2026-12-03-14770`
- **Contribution:** [`contributions/2026-12-03_cornulier_thom_nonsofic_sharp/NOTE.md`](../contributions/2026-12-03_cornulier_thom_nonsofic_sharp/NOTE.md)
- **SHA-256 Certificate:** `9bc4fae321055161ee2d9e638f23d2e74258a8a567a616c08a38a6e119078e34`
- **Lean 4.36.0 Proof:** `20/20` theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Verified Advances
1. **Explicit Quantitative Nonsoficity Threshold (`1/6` Bound):** Proved universally `N <= 3*e_D + 2*e_Y + e_ret`, giving explicit finite lower bound `max(eps_D, eps_Y, eps_ret) >= 1/6`.
2. **Sharp `m = 3` Factor Minimality & Composite-Order Generalization:** Generalized Thm B to arbitrary composite order `d >= 2` and prime-power valuation `r >= 1`, proved `m = 2` fails via the diagonal escaping countermodel `(n, n)`, and proved `m = 4` requires step-2 equalities (exhibiting `(2, 0, 2, 0)` counterexample to step-1 alone).
3. **Exact `8x8` Matrix & Symplectic `J_5` Embedding Audit:** Verified all `8x8` `K_0(Z[1/d])` normalizer/conjugation relations (`d in {2,3,4,5,6,7,12}` in Python; `d in {2,3,6}` in Lean kernel) and exact `Lambda -> Sp_10(Q) x| H(Q^10)` homomorphism & symplectic preservation.
