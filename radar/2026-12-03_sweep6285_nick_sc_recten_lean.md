# Sweep #6285 — A broadband superconducting rectenna based on nonreciprocal transport in infinite-layer nickelates: Constructive Lean 4 Universal Rectification Power Budget proving harvested DC power `pDC <= pRF` and unmatched/dissipated RF power `pRF - pDC` conserve incident microwave power `pDC + (pRF - pDC) = pRF`, achieving unity conversion iff `pDC = pRF`. (`arXiv:2612.05350`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Yuda Zhang, Xiaofang Fu, Jinwen Guo, Xu Han, Junlong Wu, Qiang Ma, Xiangyu Cao, Yingming Xie, Enze Zhang, Liang Qiao, Faxian Xiu ([arXiv:2612.05350](https://arxiv.org/abs/2612.05350))
- **Contribution:** `contributions/2026-12-04_nick-sc-recten-lean` (#6072)
- **Verification:** Python `0/0/0` (`e4eab3093ed800c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Rectification Power Budget proving harvested DC power `pDC <= pRF` and unmatched/dissipated RF power `pRF - pDC` conserve incident microwave power `pDC + (pRF - pDC) = pRF`, achieving unity conversion iff `pDC = pRF`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Infinite-Layer Nickelate Superconducting Rectenna RF-to-DC Power Balance) (`0/0/0`):** exact arithmetic audit (`e4eab3093ed800c7`).
