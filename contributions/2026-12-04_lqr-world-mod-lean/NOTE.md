# Linearize the World: A Linear-Quadratic Control Framework for World Models: Constructive Lean 4 Universal LQR State-Control Cost Partition proving positive state penalty `cState >= 1` and control effort `cCtrl >= 1` summing to `jTot` each strictly bound below `jTot`

- **Original Paper:** Ziheng Cheng, Xin Guo, Fanghan Liu, Qinxin Yan, [arXiv:2612.00552](https://arxiv.org/abs/2612.00552)
- **Date (UTC):** 2026-12-04T12:06:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bded593d6d70464a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lqr_world_mod.py`](src/verify_lqr_world_mod.py), [`lean/LqrWorldMod.lean`](lean/LqrWorldMod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ziheng Cheng, Xin Guo, Fanghan Liu, Qinxin Yan ([arXiv:2612.00552](https://arxiv.org/abs/2612.00552), *Linearize the World: A Linear-Quadratic Control Framework for World Models*) study Linearize the World: A Linear-Quadratic Control Framework for World Models.

## Our Verified Contribution

1. **Universal LQR State-Control Cost Partition proving positive state penalty `cState >= 1` and control effort `cCtrl >= 1` summing to `jTot` each strictly bound below `jTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Linear-Quadratic World-Model Stage-Cost Decomposition Bound) (Python `0/0/0`, `bded593d6d70464a`):** exact-Q/integer verification.
