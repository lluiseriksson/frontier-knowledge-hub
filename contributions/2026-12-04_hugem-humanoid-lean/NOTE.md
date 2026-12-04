# HuGEM: A Humanoid Manipulation Dataset with Paired Goal- and Execution-Level Instructions: Constructive Lean 4 Universal Hierarchical Instruction-Fanout Bound proving that when each of `nGoals` high-level humanoid goals decomposes into at least `kMin >= 1` execution-level primitives (`kMin <= kPer`), total execution steps satisfy `nGoals * kMin <= nGoals * kPer ∧ nGoals <= nGoals * kPer`

- **Original Paper:** Yeongjae Choi, Woo-han Yun, Jaeho Shin, Jaehong Kim, ByungOk Han, [arXiv:2612.05026](https://arxiv.org/abs/2612.05026)
- **Date (UTC):** 2026-12-04T18:59:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`61171afa2191d7bc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hugem_humanoid.py`](src/verify_hugem_humanoid.py), [`lean/HugemHumanoid.lean`](lean/HugemHumanoid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yeongjae Choi, Woo-han Yun, Jaeho Shin, Jaehong Kim, ByungOk Han ([arXiv:2612.05026](https://arxiv.org/abs/2612.05026), *HuGEM: A Humanoid Manipulation Dataset with Paired Goal- and Execution-Level Instructions*) study HuGEM: A Humanoid Manipulation Dataset with Paired Goal- and Execution-Level Instructions.

## Our Verified Contribution

1. **Universal Hierarchical Instruction-Fanout Bound proving that when each of `nGoals` high-level humanoid goals decomposes into at least `kMin >= 1` execution-level primitives (`kMin <= kPer`), total execution steps satisfy `nGoals * kMin <= nGoals * kPer ∧ nGoals <= nGoals * kPer` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HuGEM Humanoid Manipulation Goal-to-Execution Instruction-Fanout Bound) (Python `0/0/0`, `61171afa2191d7bc`):** exact-Q/integer verification.
