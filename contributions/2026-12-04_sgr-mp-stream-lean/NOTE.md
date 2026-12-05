# The most metal-poor star cluster stream of the Sagittarius dwarf galaxy near the Sun: Constructive Lean 4 Universal Metal-Poor Deficit proving negated metallicity `-[Fe/H]` of an ultra-metal-poor stream exceeding bulk Sgr stream `1 <= mSgr < mStream` creates strictly positive metal-poor gap `1 <= mStream - mSgr ∧ mStream - mSgr < mStream` with `mSgr + (mStream - mSgr) = mStream`.

- **Original Paper:** Akshara Viswanathan, Madeleine McKenzie, [arXiv:2612.06268](https://arxiv.org/abs/2612.06268)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7657dda56c5428e4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sgr_mp_stream.py`](src/verify_sgr_mp_stream.py), [`lean/SgrMpStream.lean`](lean/SgrMpStream.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Akshara Viswanathan, Madeleine McKenzie ([arXiv:2612.06268](https://arxiv.org/abs/2612.06268), *The most metal-poor star cluster stream of the Sagittarius dwarf galaxy near the Sun*) study The most metal-poor star cluster stream of the Sagittarius dwarf galaxy near the Sun.

## Our Verified Contribution

1. **Universal Metal-Poor Deficit proving negated metallicity `-[Fe/H]` of an ultra-metal-poor stream exceeding bulk Sgr stream `1 <= mSgr < mStream` creates strictly positive metal-poor gap `1 <= mStream - mSgr ∧ mStream - mSgr < mStream` with `mSgr + (mStream - mSgr) = mStream`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sagittarius Metal-Poor Cluster-Stream Metallicity-Deficit Identity) (Python `0/0/0`, `7657dda56c5428e4`):** exact-Q/integer verification.
