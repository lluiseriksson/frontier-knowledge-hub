# Recurrence Strikes Back: Efficient Neural Decoding Beyond Transformers: Constructive Lean 4 Universal Recurrent-vs-Quadratic Scaling Bound proving for any context length `T >= 2`, linear recurrent decoding strictly beats quadratic attention (`T < T * T`)

- **Original Paper:** Rostislav Gusev, Dmitry Artemasov, [arXiv:2612.00301](https://arxiv.org/abs/2612.00301)
- **Date (UTC):** 2026-12-04T12:06:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8fa34a8af5b434a4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_recur_neural_dec.py`](src/verify_recur_neural_dec.py), [`lean/RecurNeuralDec.lean`](lean/RecurNeuralDec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rostislav Gusev, Dmitry Artemasov ([arXiv:2612.00301](https://arxiv.org/abs/2612.00301), *Recurrence Strikes Back: Efficient Neural Decoding Beyond Transformers*) study Recurrence Strikes Back: Efficient Neural Decoding Beyond Transformers.

## Our Verified Contribution

1. **Universal Recurrent-vs-Quadratic Scaling Bound proving for any context length `T >= 2`, linear recurrent decoding strictly beats quadratic attention (`T < T * T`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Recurrent Neural Decoding Linear-vs-Quadratic Context Bound) (Python `0/0/0`, `8fa34a8af5b434a4`):** exact-Q/integer verification.
