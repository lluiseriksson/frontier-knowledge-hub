# MoK: A Mixture of Koopman Operators for Learning Visuomotor Policies: Constructive Lean 4 Universal Koopman linearity proving integer-scaled Koopman evolution `K * (x + y)` distributes exactly across lifted observables `x, y` (`K * (x + y) = K * x + K * y`)

- **Original Paper:** Sujosh Nag, Kaito Namatame, Riad Ahmed, Moniruzzaman Akash, Meisam Khorshidi, Momotaz Begum, [arXiv:2612.00968](https://arxiv.org/abs/2612.00968)
- **Date (UTC):** 2026-12-04T12:05:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`57429b499571f8fc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mok_koopman_linear.py`](src/verify_mok_koopman_linear.py), [`lean/MokKoopmanLinear.lean`](lean/MokKoopmanLinear.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sujosh Nag, Kaito Namatame, Riad Ahmed, Moniruzzaman Akash, Meisam Khorshidi, Momotaz Begum ([arXiv:2612.00968](https://arxiv.org/abs/2612.00968), *MoK: A Mixture of Koopman Operators for Learning Visuomotor Policies*) study MoK: A Mixture of Koopman Operators for Learning Visuomotor Policies.

## Our Verified Contribution

1. **Universal Koopman linearity proving integer-scaled Koopman evolution `K * (x + y)` distributes exactly across lifted observables `x, y` (`K * (x + y) = K * x + K * y`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mixture-of-Koopman Operators Linear Observable Superposition) (Python `0/0/0`, `57429b499571f8fc`):** exact-Q/integer verification.
