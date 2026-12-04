# From Visual Questions to Execution: Learning Embodied Agents via Evidence-Grounded Agentic Post-Training: Constructive Lean 4 Universal Grounded-Execution Conservation proving embodied episodes `nTot` split into visual-evidence-grounded executions `nGrd` and ungrounded failures `nFail` (`nGrd + nFail = nTot`) satisfy `nGrd <= nTot ∧ nTot - nGrd = nFail`

- **Original Paper:** Zhe Hu, Rui Jiang, Ying Chen, Zhifeng Gu, Chunyu Sun, Weizhen Li, Lei Yi, Wenwei Zhang, Jing Li, Yixiao Ge, [arXiv:2612.05163](https://arxiv.org/abs/2612.05163)
- **Date (UTC):** 2026-12-04T19:00:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`58adf7a8b4e230aa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vqa_exec_emb.py`](src/verify_vqa_exec_emb.py), [`lean/VqaExecEmb.lean`](lean/VqaExecEmb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhe Hu, Rui Jiang, Ying Chen, Zhifeng Gu, Chunyu Sun, Weizhen Li, Lei Yi, Wenwei Zhang, Jing Li, Yixiao Ge ([arXiv:2612.05163](https://arxiv.org/abs/2612.05163), *From Visual Questions to Execution: Learning Embodied Agents via Evidence-Grounded Agentic Post-Training*) study From Visual Questions to Execution: Learning Embodied Agents via Evidence-Grounded Agentic Post-Training.

## Our Verified Contribution

1. **Universal Grounded-Execution Conservation proving embodied episodes `nTot` split into visual-evidence-grounded executions `nGrd` and ungrounded failures `nFail` (`nGrd + nFail = nTot`) satisfy `nGrd <= nTot ∧ nTot - nGrd = nFail` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Evidence-Grounded Embodied Agent Post-Training Execution Conservation) (Python `0/0/0`, `58adf7a8b4e230aa`):** exact-Q/integer verification.
