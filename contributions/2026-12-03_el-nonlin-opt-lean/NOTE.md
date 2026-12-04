# Euler-Lagrange-like equations for the optimal control of arbitrary nonlinear systems with equality and inequality constraints: Preliminary results: Constructive Lean 4 Universal constraint-set conservation proving partitioning `C = cEq + cIneq` nonlinear optimal-control conditions reduces to classical equality-only Euler-Lagrange (`cEq = C`) IFF inequality constraints vanish (`cIneq = 0`)

- **Original Paper:** Michel Fliess, Cédric Join, Pierre-Vincent Koseleff, [arXiv:2612.01360](https://arxiv.org/abs/2612.01360)
- **Date (UTC):** 2026-12-04T07:17:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bf09a080c994a61b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_el_nonlin_opt.py`](src/verify_el_nonlin_opt.py), [`lean/ElNonlinOpt.lean`](lean/ElNonlinOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michel Fliess, Cédric Join, Pierre-Vincent Koseleff ([arXiv:2612.01360](https://arxiv.org/abs/2612.01360), *Euler-Lagrange-like equations for the optimal control of arbitrary nonlinear systems with equality and inequality constraints: Preliminary results*) study Euler-Lagrange-like equations for the optimal control of arbitrary nonlinear systems with equality and inequality constraints: Preliminary results.

## Our Verified Contribution

1. **Universal constraint-set conservation proving partitioning `C = cEq + cIneq` nonlinear optimal-control conditions reduces to classical equality-only Euler-Lagrange (`cEq = C`) IFF inequality constraints vanish (`cIneq = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Nonlinear Optimal-Control Equality-and-Inequality Constraint Partition) (Python `0/0/0`, `bf09a080c994a61b`):** exact-Q/integer verification.
