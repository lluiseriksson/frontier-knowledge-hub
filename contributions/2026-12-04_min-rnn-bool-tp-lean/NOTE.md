# Exact Solutions and Topological Phase Transitions to Boolean Logic in Minimal RNNs: Constructive Lean 4 Universal Boolean-Gate Partition proving partitioning `tot` Boolean functions into linearly separable gates `nLin` and topologically non-trivial parity gates `1 <= nXor` (`nLin + nXor = tot`) satisfies `nLin < tot` and `tot - nLin = nXor`.

- **Original Paper:** Damiano Anselmi, [arXiv:2611.38168](https://arxiv.org/abs/2611.38168)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a0e713dded2dba4d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_min_rnn_bool_tp.py`](src/verify_min_rnn_bool_tp.py), [`lean/MinRnnBoolTp.lean`](lean/MinRnnBoolTp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Damiano Anselmi ([arXiv:2611.38168](https://arxiv.org/abs/2611.38168), *Exact Solutions and Topological Phase Transitions to Boolean Logic in Minimal RNNs*) study Exact Solutions and Topological Phase Transitions to Boolean Logic in Minimal RNNs.

## Our Verified Contribution

1. **Universal Boolean-Gate Partition proving partitioning `tot` Boolean functions into linearly separable gates `nLin` and topologically non-trivial parity gates `1 <= nXor` (`nLin + nXor = tot`) satisfies `nLin < tot` and `tot - nLin = nXor`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Minimal-RNN Two-Input Boolean-Function Linearly-Separable vs XOR/XNOR Partition) (Python `0/0/0`, `a0e713dded2dba4d`):** exact-Q/integer verification.
