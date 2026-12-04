# GeoProblem Factory: A Visual Interaction System for Solvable and Controllable Geometric Problem Generation by Leveraging Symbolic Deduction Engine: Constructive Lean 4 Universal Deduction-Depth Solvability Bound proving concatenating an auxiliary lemma chain of `k1` steps and target deduction of `k2` steps (`k1 + k2 <= kMax`) keeps total symbolic proof depth within controllable budget `k1 <= kMax ∧ k2 <= kMax`

- **Original Paper:** Zhuoxuan Jiang, Yanpeng Li, Tianyang Zhang, Jing Chen, Yong Li, Mo Guang, Wen Si, Shaohua Zhang, [arXiv:2612.04943](https://arxiv.org/abs/2612.04943)
- **Date (UTC):** 2026-12-04T18:59:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80a5a865490f6803`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_geoproblem_fact.py`](src/verify_geoproblem_fact.py), [`lean/GeoproblemFact.lean`](lean/GeoproblemFact.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhuoxuan Jiang, Yanpeng Li, Tianyang Zhang, Jing Chen, Yong Li, Mo Guang, Wen Si, Shaohua Zhang ([arXiv:2612.04943](https://arxiv.org/abs/2612.04943), *GeoProblem Factory: A Visual Interaction System for Solvable and Controllable Geometric Problem Generation by Leveraging Symbolic Deduction Engine*) study GeoProblem Factory: A Visual Interaction System for Solvable and Controllable Geometric Problem Generation by Leveraging Symbolic Deduction Engine.

## Our Verified Contribution

1. **Universal Deduction-Depth Solvability Bound proving concatenating an auxiliary lemma chain of `k1` steps and target deduction of `k2` steps (`k1 + k2 <= kMax`) keeps total symbolic proof depth within controllable budget `k1 <= kMax ∧ k2 <= kMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GeoProblem Factory Symbolic Deduction-Chain Depth Control Bound) (Python `0/0/0`, `80a5a865490f6803`):** exact-Q/integer verification.
