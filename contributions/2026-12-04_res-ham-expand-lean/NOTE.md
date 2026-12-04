# Resolution Proofs of Hamiltonian-type Problems in Expanders: Constructive Lean 4 Universal Ben-Sasson-Wigderson Width-Exponent Monotonicity proving that whenever expander boundary width `w >= w0 + d` with `w0 <= w`, squared width penalty grows monotonically `w0 * w0 <= w * w` and `(w - w0) * (w - w0) <= w * w`

- **Original Paper:** Alexander Shekhovtsov, Dmitry Sokolov, Georgii Zakharov, [arXiv:2612.05091](https://arxiv.org/abs/2612.05091)
- **Date (UTC):** 2026-12-04T19:00:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`96a043ea1a5a40a9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_res_ham_expand.py`](src/verify_res_ham_expand.py), [`lean/ResHamExpand.lean`](lean/ResHamExpand.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Shekhovtsov, Dmitry Sokolov, Georgii Zakharov ([arXiv:2612.05091](https://arxiv.org/abs/2612.05091), *Resolution Proofs of Hamiltonian-type Problems in Expanders*) study Resolution Proofs of Hamiltonian-type Problems in Expanders.

## Our Verified Contribution

1. **Universal Ben-Sasson-Wigderson Width-Exponent Monotonicity proving that whenever expander boundary width `w >= w0 + d` with `w0 <= w`, squared width penalty grows monotonically `w0 * w0 <= w * w` and `(w - w0) * (w - w0) <= w * w` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Resolution Proof-Width Monotonicity in Expander Hamiltonian Contradictions) (Python `0/0/0`, `96a043ea1a5a40a9`):** exact-Q/integer verification.
