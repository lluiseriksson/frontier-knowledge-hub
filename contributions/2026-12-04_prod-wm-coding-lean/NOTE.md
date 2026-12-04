# Predict the Product, Not the Observation: Product-Level World Models for Coding Agents: Constructive Lean 4 Universal Product-vs-Observation Compression Bound proving replacing `nObs` raw terminal-trace tokens with compact product-state tokens `nProd` (`nProd + nSave = nObs`, `1 <= nSave`) strictly shrinks rollout footprint across `h >= 1` planning steps: `h * nProd < h * nObs`

- **Original Paper:** Qingyao Li, Xinyi Dai, Di Yin, Xing Sun, Weiwen Liu, Weinan Zhang, Yong Yu, [arXiv:2612.04946](https://arxiv.org/abs/2612.04946)
- **Date (UTC):** 2026-12-04T18:59:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1e63fe8620e804f9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_prod_wm_coding.py`](src/verify_prod_wm_coding.py), [`lean/ProdWmCoding.lean`](lean/ProdWmCoding.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qingyao Li, Xinyi Dai, Di Yin, Xing Sun, Weiwen Liu, Weinan Zhang, Yong Yu ([arXiv:2612.04946](https://arxiv.org/abs/2612.04946), *Predict the Product, Not the Observation: Product-Level World Models for Coding Agents*) study Predict the Product, Not the Observation: Product-Level World Models for Coding Agents.

## Our Verified Contribution

1. **Universal Product-vs-Observation Compression Bound proving replacing `nObs` raw terminal-trace tokens with compact product-state tokens `nProd` (`nProd + nSave = nObs`, `1 <= nSave`) strictly shrinks rollout footprint across `h >= 1` planning steps: `h * nProd < h * nObs` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Product-Level Coding World-Model State-Compression Savings Bound) (Python `0/0/0`, `1e63fe8620e804f9`):** exact-Q/integer verification.
