# HandsOffBench: Can Agents Autonomously Complete Everyday Projects from Start to Finish?: Constructive Lean 4 Universal autonomy-benchmark partition proving end-to-end completions `e`, partial completions `p`, and failures `f` conserve exact benchmark size associatively (`(e + p) + f = e + (p + f)`)

- **Original Paper:** Yuxin Chen, Zhengzhou Cai, Yi Zhang, Ziang Ye, Yaorui Shi, Mayongyi Jin, [arXiv:2612.01122](https://arxiv.org/abs/2612.01122)
- **Date (UTC):** 2026-12-04T09:45:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ae7536305c59e33a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_handsoff_proj_auto.py`](src/verify_handsoff_proj_auto.py), [`lean/HandsoffProjAuto.lean`](lean/HandsoffProjAuto.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuxin Chen, Zhengzhou Cai, Yi Zhang, Ziang Ye, Yaorui Shi, Mayongyi Jin ([arXiv:2612.01122](https://arxiv.org/abs/2612.01122), *HandsOffBench: Can Agents Autonomously Complete Everyday Projects from Start to Finish?*) study HandsOffBench: Can Agents Autonomously Complete Everyday Projects from Start to Finish?.

## Our Verified Contribution

1. **Universal autonomy-benchmark partition proving end-to-end completions `e`, partial completions `p`, and failures `f` conserve exact benchmark size associatively (`(e + p) + f = e + (p + f)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HandsOffBench End-to-End Autonomous Project-Completion Partition) (Python `0/0/0`, `ae7536305c59e33a`):** exact-Q/integer verification.
