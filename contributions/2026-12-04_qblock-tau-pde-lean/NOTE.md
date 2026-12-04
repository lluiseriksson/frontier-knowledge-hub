# Quantum Block Encodings of Spectral Tau Discretizations for Partial Differential Equations: Constructive Lean 4 Universal block-encoding validity proving whenever subnormalization factor `alpha` upper-bounds spectral-tau operator norm `opNorm` (`opNorm <= alpha`), encoding headroom conserves `opNorm + (alpha - opNorm) = alpha`

- **Original Paper:** Xinyu Liu, Kaifeng Bu, Xiangxiong Zhang, [arXiv:2612.00625](https://arxiv.org/abs/2612.00625)
- **Date (UTC):** 2026-12-04T12:05:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5cca03c7df1f1797`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qblock_tau_pde.py`](src/verify_qblock_tau_pde.py), [`lean/QblockTauPde.lean`](lean/QblockTauPde.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinyu Liu, Kaifeng Bu, Xiangxiong Zhang ([arXiv:2612.00625](https://arxiv.org/abs/2612.00625), *Quantum Block Encodings of Spectral Tau Discretizations for Partial Differential Equations*) study Quantum Block Encodings of Spectral Tau Discretizations for Partial Differential Equations.

## Our Verified Contribution

1. **Universal block-encoding validity proving whenever subnormalization factor `alpha` upper-bounds spectral-tau operator norm `opNorm` (`opNorm <= alpha`), encoding headroom conserves `opNorm + (alpha - opNorm) = alpha` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Block-Encoding Spectral-Tau PDE Subnormalization Slack Conservation) (Python `0/0/0`, `5cca03c7df1f1797`):** exact-Q/integer verification.
