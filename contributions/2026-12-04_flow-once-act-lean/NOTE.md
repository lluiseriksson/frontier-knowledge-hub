# Flow Once, Act Many: Towards Zero-Step Flow Policies for Robot Manipulation: Constructive Lean 4 Universal Action-Chunk Amortization Bound proving that generating an `h`-step action chunk (`2 <= h`) with a single flow pass of cost `cFlow >= 1` strictly undercuts per-step flow evaluation `cFlow < h * cFlow`

- **Original Paper:** Yuxuan Hu, Jindou Jia, Jiaxiao Shi, Xiangyu Chen, Chuhao Zhou, Jiaqi Bai, Yue Yang, Zirui Li, Jianfei Yang, [arXiv:2612.04832](https://arxiv.org/abs/2612.04832)
- **Date (UTC):** 2026-12-04T18:59:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a7ab13e0e0eb07c1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flow_once_act.py`](src/verify_flow_once_act.py), [`lean/FlowOnceAct.lean`](lean/FlowOnceAct.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuxuan Hu, Jindou Jia, Jiaxiao Shi, Xiangyu Chen, Chuhao Zhou, Jiaqi Bai, Yue Yang, Zirui Li, Jianfei Yang ([arXiv:2612.04832](https://arxiv.org/abs/2612.04832), *Flow Once, Act Many: Towards Zero-Step Flow Policies for Robot Manipulation*) study Flow Once, Act Many: Towards Zero-Step Flow Policies for Robot Manipulation.

## Our Verified Contribution

1. **Universal Action-Chunk Amortization Bound proving that generating an `h`-step action chunk (`2 <= h`) with a single flow pass of cost `cFlow >= 1` strictly undercuts per-step flow evaluation `cFlow < h * cFlow` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Flow Once, Act Many Amortized Action-Chunk Inference Speedup Bound) (Python `0/0/0`, `a7ab13e0e0eb07c1`):** exact-Q/integer verification.
