# Bilevel Optimization of Acyclicity Penalties for DAG Learning: Constructive Lean 4 Universal Cyclic-Penalty Objective Inflation proving positive penalty weight `lam >= 1` and cycle residual `hVal >= 1` strictly inflate penalized loss `loss < loss + lam * hVal`

- **Original Paper:** Ali Azizpour, Gonzalo Mateos, Santiago Segarra, [arXiv:2612.00293](https://arxiv.org/abs/2612.00293)
- **Date (UTC):** 2026-12-04T12:06:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e7a1375ddd5262e6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bilevel_dag_pen.py`](src/verify_bilevel_dag_pen.py), [`lean/BilevelDagPen.lean`](lean/BilevelDagPen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ali Azizpour, Gonzalo Mateos, Santiago Segarra ([arXiv:2612.00293](https://arxiv.org/abs/2612.00293), *Bilevel Optimization of Acyclicity Penalties for DAG Learning*) study Bilevel Optimization of Acyclicity Penalties for DAG Learning.

## Our Verified Contribution

1. **Universal Cyclic-Penalty Objective Inflation proving positive penalty weight `lam >= 1` and cycle residual `hVal >= 1` strictly inflate penalized loss `loss < loss + lam * hVal` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bilevel DAG Acyclicity Penalty Objective Monotonicity) (Python `0/0/0`, `e7a1375ddd5262e6`):** exact-Q/integer verification.
