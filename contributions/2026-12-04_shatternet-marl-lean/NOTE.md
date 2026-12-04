# ShatterNet: Progress-Dependent Parameter Sharing for Multi-Agent Reinforcement Learning: Constructive Lean 4 Universal Partial-Sharing MARL Parameter Dominance proving sharing `pSh >= 1` trunk parameters across `nAg >= 2` agents with specialized heads `pSp` strictly beats independent networks (`pSh + nAg * pSp < nAg * (pSh + pSp)`)

- **Original Paper:** William Stone, Jayanth Mani, Leo Kozachkov, [arXiv:2612.04531](https://arxiv.org/abs/2612.04531)
- **Date (UTC):** 2026-12-04T18:58:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c573b8d240e7446e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_shatternet_marl.py`](src/verify_shatternet_marl.py), [`lean/ShatternetMarl.lean`](lean/ShatternetMarl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

William Stone, Jayanth Mani, Leo Kozachkov ([arXiv:2612.04531](https://arxiv.org/abs/2612.04531), *ShatterNet: Progress-Dependent Parameter Sharing for Multi-Agent Reinforcement Learning*) study ShatterNet: Progress-Dependent Parameter Sharing for Multi-Agent Reinforcement Learning.

## Our Verified Contribution

1. **Universal Partial-Sharing MARL Parameter Dominance proving sharing `pSh >= 1` trunk parameters across `nAg >= 2` agents with specialized heads `pSp` strictly beats independent networks (`pSh + nAg * pSp < nAg * (pSh + pSp)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ShatterNet Progress-Dependent MARL Parameter-Sharing Savings Bound) (Python `0/0/0`, `c573b8d240e7446e`):** exact-Q/integer verification.
