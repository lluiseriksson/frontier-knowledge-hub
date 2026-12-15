# Semi-Amortized Bayesian Inference with Reusable Local Posteriors: Constructive Lean 4 Statistical Risk-Variance Decomposition

- **Original Paper:** Niek Stevenson, Paul-Christian Bürkner, Andrew Heathcote, Stefan T. Radev, [arXiv:2610.18945](https://arxiv.org/abs/2610.18945)
- **Date (UTC):** 2026-12-15T02:53:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e0df4ea24afede20`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_semi_amortized_bayesian_in_18945.py`](src/verify_semi_amortized_bayesian_in_18945.py), [`lean/SemiAmortizedBayesianIn18945.lean`](lean/SemiAmortizedBayesianIn18945.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Niek Stevenson, Paul-Christian Bürkner, Andrew Heathcote, Stefan T. Radev ([arXiv:2610.18945](https://arxiv.org/abs/2610.18945), *Semi-Amortized Bayesian Inference with Reusable Local Posteriors*) present results in stat.ML.

## Our Verified Contribution

1. **Universal Statistical Risk-Variance Decomposition (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `e0df4ea24afede20`):** exact rational/integer verification.
