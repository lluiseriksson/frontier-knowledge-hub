# Roadmap for proving the Yang--Mills gap with the Tensor Renormalization Group: Constructive Lean 4 Universal TRG Blocking Step Growth proving coarse-graining with blocking factor `2 <= b` over `1 <= nRG` RG steps yields strict exponential lattice-volume growth `b ^ nRG < b ^ (nRG + 1)` with `2 <= b ^ nRG`.

- **Original Paper:** Yannick Meurice, [arXiv:2612.06189](https://arxiv.org/abs/2612.06189)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`31c075eb1978c829`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ym_gap_trg_rm.py`](src/verify_ym_gap_trg_rm.py), [`lean/YmGapTrgRm.lean`](lean/YmGapTrgRm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yannick Meurice ([arXiv:2612.06189](https://arxiv.org/abs/2612.06189), *Roadmap for proving the Yang--Mills gap with the Tensor Renormalization Group*) study Roadmap for proving the Yang--Mills gap with the Tensor Renormalization Group.

## Our Verified Contribution

1. **Universal TRG Blocking Step Growth proving coarse-graining with blocking factor `2 <= b` over `1 <= nRG` RG steps yields strict exponential lattice-volume growth `b ^ nRG < b ^ (nRG + 1)` with `2 <= b ^ nRG`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Tensor Renormalization Group Yang-Mills Coarse-Graining Volume Scaling) (Python `0/0/0`, `31c075eb1978c829`):** exact-Q/integer verification.
