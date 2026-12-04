# From Static Portfolios to Online Switching: Robust MaxSAT Stochastic Local Search with Trajectory-Aware Selection: Constructive Lean 4 Universal MaxSAT Clause Conservation proving an online-switched move eliminating `1 <= d <= unsat0` falsified clauses strictly increases satisfied clauses `sat0 < sat0 + d` while conserving total formula clauses `(sat0 + d) + (unsat0 - d) = sat0 + unsat0`

- **Original Paper:** Furong Ye, Jianqiang Wang, Chuan Luo, Yi Chu, Thomas Bäck, Niki van Stein, [arXiv:2612.05946](https://arxiv.org/abs/2612.05946)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`22c5475e6309fbb4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_maxsat_onl_sls.py`](src/verify_maxsat_onl_sls.py), [`lean/MaxsatOnlSls.lean`](lean/MaxsatOnlSls.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Furong Ye, Jianqiang Wang, Chuan Luo, Yi Chu, Thomas Bäck, Niki van Stein ([arXiv:2612.05946](https://arxiv.org/abs/2612.05946), *From Static Portfolios to Online Switching: Robust MaxSAT Stochastic Local Search with Trajectory-Aware Selection*) study From Static Portfolios to Online Switching: Robust MaxSAT Stochastic Local Search with Trajectory-Aware Selection.

## Our Verified Contribution

1. **Universal MaxSAT Clause Conservation proving an online-switched move eliminating `1 <= d <= unsat0` falsified clauses strictly increases satisfied clauses `sat0 < sat0 + d` while conserving total formula clauses `(sat0 + d) + (unsat0 - d) = sat0 + unsat0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MaxSAT Online-Switching SLS Clause-Satisfaction Conservation) (Python `0/0/0`, `22c5475e6309fbb4`):** exact-Q/integer verification.
