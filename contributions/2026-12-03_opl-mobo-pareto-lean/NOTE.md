# Optimistic Predicate Logic: Rethinking Multi-Objective Bayesian Optimization: Constructive Lean 4 Universal bi-objective Pareto transitivity proving if candidate `y` dominates `x` componentwise (`x1 <= y1 /\ x2 <= y2`) and `z` dominates `y` (`y1 <= z1 /\ y2 <= z2`), then `z` dominates `x` (`x1 <= z1 /\ x2 <= z2`)

- **Original Paper:** Quoc Phong Nguyen, Sunil Gupta, Bryan Kian Hsiang Low, Patrick Jaillet, Svetha Venkatesh, [arXiv:2612.02926](https://arxiv.org/abs/2612.02926)
- **Date (UTC):** 2026-12-04T04:51:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a21232838f0ec3c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_opl_mobo_pareto.py`](src/verify_opl_mobo_pareto.py), [`lean/OplMoboPareto.lean`](lean/OplMoboPareto.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Quoc Phong Nguyen, Sunil Gupta, Bryan Kian Hsiang Low, Patrick Jaillet, Svetha Venkatesh ([arXiv:2612.02926](https://arxiv.org/abs/2612.02926), *Optimistic Predicate Logic: Rethinking Multi-Objective Bayesian Optimization*) study Optimistic Predicate Logic: Rethinking Multi-Objective Bayesian Optimization.

## Our Verified Contribution

1. **Universal bi-objective Pareto transitivity proving if candidate `y` dominates `x` componentwise (`x1 <= y1 /\ x2 <= y2`) and `z` dominates `y` (`y1 <= z1 /\ y2 <= z2`), then `z` dominates `x` (`x1 <= z1 /\ x2 <= z2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Optimistic Predicate Logic Multi-Objective Pareto Dominance Transitivity) (Python `0/0/0`, `a21232838f0ec3c4`):** exact-Q/integer verification.
