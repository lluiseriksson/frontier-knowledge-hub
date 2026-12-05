# WAX: Grounding World-Action Representation for Cross-Embodiment Robot Learning: Constructive Lean 4 Universal Cross-Embodiment Parameter Amortization proving sharing a world-action backbone `1 <= pSh` across `E >= 2` robot morphologies with per-robot heads `pHead` strictly reduces total parameters `pSh + E * pHead < E * (pSh + pHead)`

- **Original Paper:** Zhihao Sun, Xinjiang Wang, Yujian Hu, Liu Liu, Yuhan Guo, Haoyi Jiang, Xia Chen, Taojun Ding, Zhizhong Su, Yu-Gang Jiang, Zuxuan Wu, [arXiv:2612.06185](https://arxiv.org/abs/2612.06185)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1aeed73bae1cc7f5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wax_xemb_rob.py`](src/verify_wax_xemb_rob.py), [`lean/WaxXembRob.lean`](lean/WaxXembRob.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhihao Sun, Xinjiang Wang, Yujian Hu, Liu Liu, Yuhan Guo, Haoyi Jiang, Xia Chen, Taojun Ding, Zhizhong Su, Yu-Gang Jiang, Zuxuan Wu ([arXiv:2612.06185](https://arxiv.org/abs/2612.06185), *WAX: Grounding World-Action Representation for Cross-Embodiment Robot Learning*) study WAX: Grounding World-Action Representation for Cross-Embodiment Robot Learning.

## Our Verified Contribution

1. **Universal Cross-Embodiment Parameter Amortization proving sharing a world-action backbone `1 <= pSh` across `E >= 2` robot morphologies with per-robot heads `pHead` strictly reduces total parameters `pSh + E * pHead < E * (pSh + pHead)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (WAX Cross-Embodiment Shared World-Action Parameter Amortization) (Python `0/0/0`, `1aeed73bae1cc7f5`):** exact-Q/integer verification.
