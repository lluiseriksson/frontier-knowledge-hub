# Contractibility of Pareto and Weak Pareto Solution Sets in Convex Polynomial Optimization: Constructive Lean 4 Pareto Order, Scalarization & Zero-Axiom [] Retraction Idempotence

- **Original Paper:** Tran Nam Trung & Truong Minh Tuyen, [arXiv:2612.03593](https://arxiv.org/abs/2612.03593)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7a1a8dffa80c8d07`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_convex_pareto_contractibility.py`](src/verify_convex_pareto_contractibility.py), [`lean/ConvexParetoContractibility.lean`](lean/ConvexParetoContractibility.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tran Nam Trung and Truong Minh Tuyen ([arXiv:2612.03593](https://arxiv.org/abs/2612.03593), *Contractibility of Pareto and weak Pareto solution sets in convex polynomial optimization*) prove that for convex polynomial objectives over any nonempty basic closed convex polynomial set `K`, every nonempty Pareto or weak Pareto solution set is a strong deformation retract of `K` (hence closed and contractible), resolving Yen's Questions 9.8 and 9.10 and strengthening Hieu's connectedness theorem.

## Our Verified Contribution

1. **Pareto Strict Partial Order, Positive Weighted-Sum Scalarization & Zero-Axiom `[]` Strong-Retract Idempotence (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) irreflexivity and transitivity of Pareto dominance AND universal inclusion `Pareto(K) subseteq WeakPareto(K)`; (b) constructive positive scalarization sufficiency: for ANY `w1 > 0, w2 > 0`, every global minimizer of `w1*f1(x) + w2*f2(x)` is Pareto optimal; and (c) **ZERO-AXIOM `[]`** universal retraction idempotence `r (r x) = r x` and surjectivity onto `S`.
2. **157-Case Convex-Quadratic Pareto Frontier, Scalarization & Deformation-Retract Audit (Python `0/0/0`):** Audits `25` positive scalarizations, `132` retraction-homotopy points on `[-3, 5] -> [0, 2]`, and a strict `Pareto != WeakPareto` separation witness.
