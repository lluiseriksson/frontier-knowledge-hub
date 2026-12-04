# ArkBench: Can Agents Discover Synergy in Combinatorial Decision Spaces?: Constructive Lean 4 Universal super-additive synergy proving whenever combined decision value strictly beats additive solo values (`vA + vB < vAB`), combinatorial synergy surplus `vAB - (vA + vB)` is strictly positive (`1 <= vAB - (vA + vB)` and `(vA + vB) + (vAB - (vA + vB)) = vAB`)

- **Original Paper:** Tianai Sheng, Liangyu Li, Ruijia Feng, Peijia Hou, Yihua Lu, Haoxiang Xu, [arXiv:2612.00888](https://arxiv.org/abs/2612.00888)
- **Date (UTC):** 2026-12-04T12:05:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`396efc889b31e0b3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_arkbench_synergy.py`](src/verify_arkbench_synergy.py), [`lean/ArkbenchSynergy.lean`](lean/ArkbenchSynergy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tianai Sheng, Liangyu Li, Ruijia Feng, Peijia Hou, Yihua Lu, Haoxiang Xu ([arXiv:2612.00888](https://arxiv.org/abs/2612.00888), *ArkBench: Can Agents Discover Synergy in Combinatorial Decision Spaces?*) study ArkBench: Can Agents Discover Synergy in Combinatorial Decision Spaces?.

## Our Verified Contribution

1. **Universal super-additive synergy proving whenever combined decision value strictly beats additive solo values (`vA + vB < vAB`), combinatorial synergy surplus `vAB - (vA + vB)` is strictly positive (`1 <= vAB - (vA + vB)` and `(vA + vB) + (vAB - (vA + vB)) = vAB`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ArkBench Combinatorial Super-Additive Synergy Surplus Bound) (Python `0/0/0`, `396efc889b31e0b3`):** exact-Q/integer verification.
