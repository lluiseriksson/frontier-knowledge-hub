# AutoRankCS: Automatic Ranking of Clustering Systems through LLM Judges: Constructive Lean 4 Universal harmonic F1 monotonicity theorem proving `p1 <= p2` and `r1 <= r2` implies `F1(p1, r1) <= F1(p2, r2)` in exact cleared-denominator form `p1*r1*(p2+r2) <= p2*r2*(p1+r1)`

- **Original Paper:** Monica Leone, Alberto Gasparin, Sebastian Steindl, Laura Aina, Nikos Voskarides, [arXiv:2612.04124](https://arxiv.org/abs/2612.04124)
- **Date (UTC):** 2026-12-04T02:34:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`56167ef3b3a1be07`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_autorankcs_f1_mono.py`](src/verify_autorankcs_f1_mono.py), [`lean/AutorankcsF1Mono.lean`](lean/AutorankcsF1Mono.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Monica Leone, Alberto Gasparin, Sebastian Steindl, Laura Aina, Nikos Voskarides ([arXiv:2612.04124](https://arxiv.org/abs/2612.04124), *AutoRankCS: Automatic Ranking of Clustering Systems through LLM Judges*) study AutoRankCS: Automatic Ranking of Clustering Systems through LLM Judges.

## Our Verified Contribution

1. **Universal harmonic F1 monotonicity theorem proving `p1 <= p2` and `r1 <= r2` implies `F1(p1, r1) <= F1(p2, r2)` in exact cleared-denominator form `p1*r1*(p2+r2) <= p2*r2*(p1+r1)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AutoRankCS Reference-Free Clustering F1 Monotonicity) (Python `0/0/0`, `56167ef3b3a1be07`):** exact-Q/integer verification.
