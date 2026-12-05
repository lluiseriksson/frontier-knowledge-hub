# A broadband superconducting rectenna based on nonreciprocal transport in infinite-layer nickelates: Constructive Lean 4 Universal Rectification Power Budget proving harvested DC power `pDC <= pRF` and unmatched/dissipated RF power `pRF - pDC` conserve incident microwave power `pDC + (pRF - pDC) = pRF`, achieving unity conversion iff `pDC = pRF`.

- **Original Paper:** Yuda Zhang, Xiaofang Fu, Jinwen Guo, Xu Han, Junlong Wu, Qiang Ma, Xiangyu Cao, Yingming Xie, Enze Zhang, Liang Qiao, Faxian Xiu, [arXiv:2612.05350](https://arxiv.org/abs/2612.05350)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e4eab3093ed800c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nick_sc_recten.py`](src/verify_nick_sc_recten.py), [`lean/NickScRecten.lean`](lean/NickScRecten.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuda Zhang, Xiaofang Fu, Jinwen Guo, Xu Han, Junlong Wu, Qiang Ma, Xiangyu Cao, Yingming Xie, Enze Zhang, Liang Qiao, Faxian Xiu ([arXiv:2612.05350](https://arxiv.org/abs/2612.05350), *A broadband superconducting rectenna based on nonreciprocal transport in infinite-layer nickelates*) study A broadband superconducting rectenna based on nonreciprocal transport in infinite-layer nickelates.

## Our Verified Contribution

1. **Universal Rectification Power Budget proving harvested DC power `pDC <= pRF` and unmatched/dissipated RF power `pRF - pDC` conserve incident microwave power `pDC + (pRF - pDC) = pRF`, achieving unity conversion iff `pDC = pRF`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Infinite-Layer Nickelate Superconducting Rectenna RF-to-DC Power Balance) (Python `0/0/0`, `e4eab3093ed800c7`):** exact-Q/integer verification.
