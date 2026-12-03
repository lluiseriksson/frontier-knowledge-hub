# Output-Sensitive Algorithms for Pareto Sum: Constructive Lean 4 Universal Minkowski-Sum Dominance Preservation Pareto(A+B) = Pareto(Pareto(A)+Pareto(B)), Strict Partial Order & Zero-Axiom [] Pruning Kernel

- **Original Paper:** Geri Gokaj, Luzie Marianczuk, Carina Truschel, [arXiv:2612.04317](https://arxiv.org/abs/2612.04317)
- **Date (UTC):** 2026-12-03T11:43:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f23778f92f52bf92`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_pareto_minkowski_sum.py`](src/verify_pareto_minkowski_sum.py), [`lean/ParetoMinkowskiSum.lean`](lean/ParetoMinkowskiSum.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Geri Gokaj, Luzie Marianczuk, and Carina Truschel ([arXiv:2612.04317](https://arxiv.org/abs/2612.04317), *Output-sensitive Algorithms for Pareto sum*) design output-sensitive algorithms for computing the Pareto front of the Minkowski sum `A + B`.

## Our Verified Contribution

1. **Universal Minkowski-Sum Pareto-Dominance Preservation (`a' < a -> a' + b < a + b`), Universal Strict Partial-Order Irreflexivity & Transitivity & Zero-Axiom `[]` 2D Pruning Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively why dominated summands can never enter `Pareto(A + B)`.
2. **Exact-`Q` `Pareto(A + B) = Pareto(Pareto(A) + Pareto(B))` Verification, Antichain Tradeoff Order & Output-Sensitive Size Bound Audit (Python `0/0/0`):** confirms exact front reduction from 20 pairwise sums to 5 Pareto-optimal points.
