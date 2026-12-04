# Critical Sequence Length: A Note on How Document Structure Bounds Gradient-Noise Reduction: Constructive Lean 4 Universal gradient-noise saturation bound proving once sequence length `S` exceeds document correlation scale `S_eff < S`, effective independent gradient samples `B * S_eff` strictly undershoot the naive i.i.d. `B * S` law for any `1 <= B`

- **Original Paper:** Sunny Guha, [arXiv:2612.03183](https://arxiv.org/abs/2612.03183)
- **Date (UTC):** 2026-12-04T04:51:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`707f594bdbea75df`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_crit_seq_grad.py`](src/verify_crit_seq_grad.py), [`lean/CritSeqGrad.lean`](lean/CritSeqGrad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sunny Guha ([arXiv:2612.03183](https://arxiv.org/abs/2612.03183), *Critical Sequence Length: A Note on How Document Structure Bounds Gradient-Noise Reduction*) study Critical Sequence Length: A Note on How Document Structure Bounds Gradient-Noise Reduction.

## Our Verified Contribution

1. **Universal gradient-noise saturation bound proving once sequence length `S` exceeds document correlation scale `S_eff < S`, effective independent gradient samples `B * S_eff` strictly undershoot the naive i.i.d. `B * S` law for any `1 <= B` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Critical Sequence Length Effective Independent-Gradient Sample Cap) (Python `0/0/0`, `707f594bdbea75df`):** exact-Q/integer verification.
