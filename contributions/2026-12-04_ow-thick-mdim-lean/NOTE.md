# Finite thickening of Ornstein--Weiss limits and relative mean dimension: Constructive Lean 4 Universal Relative Mean-Dimension Accounting proving fiberwise relative mean dimension `dRel <= dTot` satisfies `dRel + (dTot - dRel) = dTot`, with zero base mean dimension iff `dRel = dTot`

- **Original Paper:** Yaohui Qu, Bingbing Liang, Guohua Zhang, [arXiv:2612.05274](https://arxiv.org/abs/2612.05274)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d48c887e29edf440`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ow_thick_mdim.py`](src/verify_ow_thick_mdim.py), [`lean/OwThickMdim.lean`](lean/OwThickMdim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yaohui Qu, Bingbing Liang, Guohua Zhang ([arXiv:2612.05274](https://arxiv.org/abs/2612.05274), *Finite thickening of Ornstein--Weiss limits and relative mean dimension*) study Finite thickening of Ornstein--Weiss limits and relative mean dimension.

## Our Verified Contribution

1. **Universal Relative Mean-Dimension Accounting proving fiberwise relative mean dimension `dRel <= dTot` satisfies `dRel + (dTot - dRel) = dTot`, with zero base mean dimension iff `dRel = dTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ornstein-Weiss Relative-vs-Total Mean-Dimension Law) (Python `0/0/0`, `d48c887e29edf440`):** exact-Q/integer verification.
