# Learning to Solve Non-Potential Variational Inequalities with Amortized Extragradient: Constructive Lean 4 Universal amortized-equilibrium speedup proving reducing per-query extragradient steps (`kAm < kCold`) across `1 <= Q` parameterized multi-agent equilibria strictly reduces total iterations (`Q * kAm < Q * kCold`)

- **Original Paper:** Benjamin Hudson, Rui Yao, Kenan Zhang, Laurent Charlin, Emma Frejinger, [arXiv:2612.02714](https://arxiv.org/abs/2612.02714)
- **Date (UTC):** 2026-12-04T04:51:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`71de6a00a2499010`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_amort_extragrd.py`](src/verify_amort_extragrd.py), [`lean/AmortExtragrd.lean`](lean/AmortExtragrd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Benjamin Hudson, Rui Yao, Kenan Zhang, Laurent Charlin, Emma Frejinger ([arXiv:2612.02714](https://arxiv.org/abs/2612.02714), *Learning to Solve Non-Potential Variational Inequalities with Amortized Extragradient*) study Learning to Solve Non-Potential Variational Inequalities with Amortized Extragradient.

## Our Verified Contribution

1. **Universal amortized-equilibrium speedup proving reducing per-query extragradient steps (`kAm < kCold`) across `1 <= Q` parameterized multi-agent equilibria strictly reduces total iterations (`Q * kAm < Q * kCold`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Amortized-Extragradient Non-Potential Variational-Inequality Iteration Dominance) (Python `0/0/0`, `71de6a00a2499010`):** exact-Q/integer verification.
