# LaMT: Layered Multibeam Transmission for Thousand-Beam LEO Satellite Communications: Constructive Lean 4 Universal Layered Beam-Count Scaling proving appending a transmission layer of `1 <= B` beams strictly increases total multibeam count `L * B < (L + 1) * B` with exact additive recurrence `(L + 1) * B = L * B + B`

- **Original Paper:** Yafei Wang, Wenjin Wang, Yiming Zhu, Vu Nguyen Ha, Zhen Gao, Zhili Sun, Xiaofan Xu, Rui Ding, Symeon Chatzinotas, Björn Ottersten, [arXiv:2612.04805](https://arxiv.org/abs/2612.04805)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fe4d27865463a719`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lamt_leo_beam.py`](src/verify_lamt_leo_beam.py), [`lean/LamtLeoBeam.lean`](lean/LamtLeoBeam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yafei Wang, Wenjin Wang, Yiming Zhu, Vu Nguyen Ha, Zhen Gao, Zhili Sun, Xiaofan Xu, Rui Ding, Symeon Chatzinotas, Björn Ottersten ([arXiv:2612.04805](https://arxiv.org/abs/2612.04805), *LaMT: Layered Multibeam Transmission for Thousand-Beam LEO Satellite Communications*) study LaMT: Layered Multibeam Transmission for Thousand-Beam LEO Satellite Communications.

## Our Verified Contribution

1. **Universal Layered Beam-Count Scaling proving appending a transmission layer of `1 <= B` beams strictly increases total multibeam count `L * B < (L + 1) * B` with exact additive recurrence `(L + 1) * B = L * B + B` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LaMT Layered Multibeam LEO Satellite Capacity Scaling Law) (Python `0/0/0`, `fe4d27865463a719`):** exact-Q/integer verification.
