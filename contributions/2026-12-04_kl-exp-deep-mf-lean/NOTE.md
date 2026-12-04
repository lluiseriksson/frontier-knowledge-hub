# Sharp worst-case Kurdyka--Łojasiewicz exponents for deep matrix factorization: Constructive Lean 4 Universal depth-exponent strict monotonicity proving for any positive factorization depth `1 <= L`, the rational KL exponent `(2 * L - 1) / (2 * L)` strictly increases with depth (`(2 * L - 1) * (2 * (L + 1)) < (2 * (L + 1) - 1) * (2 * L)`)

- **Original Paper:** Ali Elhishi, Christophe Roux, Alexandre d'Aspremont, [arXiv:2612.01289](https://arxiv.org/abs/2612.01289)
- **Date (UTC):** 2026-12-04T09:45:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`23d3a68bc2619728`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kl_exp_deep_mf.py`](src/verify_kl_exp_deep_mf.py), [`lean/KlExpDeepMf.lean`](lean/KlExpDeepMf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ali Elhishi, Christophe Roux, Alexandre d'Aspremont ([arXiv:2612.01289](https://arxiv.org/abs/2612.01289), *Sharp worst-case Kurdyka--Łojasiewicz exponents for deep matrix factorization*) study Sharp worst-case Kurdyka--Łojasiewicz exponents for deep matrix factorization.

## Our Verified Contribution

1. **Universal depth-exponent strict monotonicity proving for any positive factorization depth `1 <= L`, the rational KL exponent `(2 * L - 1) / (2 * L)` strictly increases with depth (`(2 * L - 1) * (2 * (L + 1)) < (2 * (L + 1) - 1) * (2 * L)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Deep Matrix-Factorization Kurdyka-Lojasiewicz Exponent Monotonicity) (Python `0/0/0`, `23d3a68bc2619728`):** exact-Q/integer verification.
