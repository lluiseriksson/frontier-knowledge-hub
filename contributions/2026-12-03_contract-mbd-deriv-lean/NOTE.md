# Contracted Derivatives for Multibody Dynamics: Analysis and Optimization: Constructive Lean 4 Universal derivative-contraction complexity bound proving for `n >= 1` degrees of freedom, avoiding explicit 3-tensor intermediates (`n^2` vs `n^3`) saves exactly `n * n * (n - 1)` scalar operations

- **Original Paper:** Horea-Alexandru C\u{a}r\u{a}mizaru, Shuli Wang, Carlos Mastalli, Michael Mistry, [arXiv:2612.03114](https://arxiv.org/abs/2612.03114)
- **Date (UTC):** 2026-12-04T02:34:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6134a3df9142a051`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_contract_mbd_deriv.py`](src/verify_contract_mbd_deriv.py), [`lean/ContractMbdDeriv.lean`](lean/ContractMbdDeriv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Horea-Alexandru C\u{a}r\u{a}mizaru, Shuli Wang, Carlos Mastalli, Michael Mistry ([arXiv:2612.03114](https://arxiv.org/abs/2612.03114), *Contracted Derivatives for Multibody Dynamics: Analysis and Optimization*) study Contracted Derivatives for Multibody Dynamics: Analysis and Optimization.

## Our Verified Contribution

1. **Universal derivative-contraction complexity bound proving for `n >= 1` degrees of freedom, avoiding explicit 3-tensor intermediates (`n^2` vs `n^3`) saves exactly `n * n * (n - 1)` scalar operations (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Contracted Multibody Dynamics Derivative Complexity Reduction Theorem) (Python `0/0/0`, `6134a3df9142a051`):** exact-Q/integer verification.
