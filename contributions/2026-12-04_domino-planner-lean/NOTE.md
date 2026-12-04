# DominoPlanner: Making Physical Dynamics Programmable in Video Generation: Constructive Lean 4 Universal causal-chain timing law proving strictly ordered physical collision triggers `t0 < t1 < t2` satisfy exact delay additivity `(t1 - t0) + (t2 - t1) = t2 - t0` and transitive separation `2 <= t2 - t0`

- **Original Paper:** Jinfa Huang, Yusheng Xie, Yipeng Gao, Junzhe Sun, Tianyi Xiong, Chenxi Liu, [arXiv:2612.02403](https://arxiv.org/abs/2612.02403)
- **Date (UTC):** 2026-12-04T09:44:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8bb749c84b2cf4e0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_domino_planner.py`](src/verify_domino_planner.py), [`lean/DominoPlanner.lean`](lean/DominoPlanner.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinfa Huang, Yusheng Xie, Yipeng Gao, Junzhe Sun, Tianyi Xiong, Chenxi Liu ([arXiv:2612.02403](https://arxiv.org/abs/2612.02403), *DominoPlanner: Making Physical Dynamics Programmable in Video Generation*) study DominoPlanner: Making Physical Dynamics Programmable in Video Generation.

## Our Verified Contribution

1. **Universal causal-chain timing law proving strictly ordered physical collision triggers `t0 < t1 < t2` satisfy exact delay additivity `(t1 - t0) + (t2 - t1) = t2 - t0` and transitive separation `2 <= t2 - t0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DominoPlanner Causal Physical-Event Trigger-Chain Additivity) (Python `0/0/0`, `8bb749c84b2cf4e0`):** exact-Q/integer verification.
