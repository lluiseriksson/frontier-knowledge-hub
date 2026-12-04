# EmbodiEvo: Continual Experience Evolution for Self-Improving Embodied Agents: Constructive Lean 4 Universal experience-evolution balance proving that pruning `d <= prev + a` obsolete entries satisfies `(prev + a - d) + d = prev + a` and yields net growth (`prev <= active`) IFF `d <= a`

- **Original Paper:** Zhifeng Gu, Ying Chen, Zhe Hu, Rui Jiang, Zhengjie Zhang, Lei Yi, [arXiv:2612.03276](https://arxiv.org/abs/2612.03276)
- **Date (UTC):** 2026-12-04T02:34:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e353916f368dd9bf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_embodievo_exp_graph.py`](src/verify_embodievo_exp_graph.py), [`lean/EmbodievoExpGraph.lean`](lean/EmbodievoExpGraph.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhifeng Gu, Ying Chen, Zhe Hu, Rui Jiang, Zhengjie Zhang, Lei Yi ([arXiv:2612.03276](https://arxiv.org/abs/2612.03276), *EmbodiEvo: Continual Experience Evolution for Self-Improving Embodied Agents*) study EmbodiEvo: Continual Experience Evolution for Self-Improving Embodied Agents.

## Our Verified Contribution

1. **Universal experience-evolution balance proving that pruning `d <= prev + a` obsolete entries satisfies `(prev + a - d) + d = prev + a` and yields net growth (`prev <= active`) IFF `d <= a` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EmbodiEvo Continual Experience Store Conservation Balance) (Python `0/0/0`, `e353916f368dd9bf`):** exact-Q/integer verification.
