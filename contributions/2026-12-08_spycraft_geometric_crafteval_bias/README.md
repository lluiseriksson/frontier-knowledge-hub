# Cycle #2048 — SpyCraft Zero-Initialized EMA Bias Correction & CraftEval AM–GM (`arXiv:2612.11545`)

- **Paper:** Yujiang Pu, Zhixin Shu, Jing Shi, Gang Wu, Qiucheng Wu, Yu Kong, Handong Zhao, *SpyCraft: Learning Image Retouching Agents through Asymmetric-Information Self-Play*, [`arXiv:2612.11545`](https://arxiv.org/abs/2612.11545) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_spycraft_geometric_crafteval_bias.py`](./verify_spycraft_geometric_crafteval_bias.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SpycraftGeometricCraftevalBias.lean`](./lean/SpycraftGeometricCraftevalBias.lean)

## Verified Core Results
1. **Exact EMA Initialization Bias Correction (`X_suppl.tex`):** Exact rational induction proving that for $\tilde b^{(0)} = 0$ and $\tilde b^{(t)} = \lambda \tilde b^{(t-1)} + (1-\lambda) R$, the running weight sum equals $\sum_{k=0}^{t-1} (1-\lambda)\lambda^k = 1 - \lambda^t$, making $b^{(t)} = \tilde b^{(t)} / (1 - \lambda^t) = R$ exact on stationary rewards across all steps $t \ge 1$.
2. **CraftEval Geometric Score Enclosure (`eq:crafteval_overall`):** Exact rational checks on $\mathrm{Overall}^4 = \mathrm{ESR}\cdot\mathrm{PSR}\cdot\mathrm{AMR}\cdot(100-\mathrm{OER})$, bounding $0 \le \mathrm{Overall} \le \tfrac{1}{4}(\mathrm{ESR}+\mathrm{PSR}+\mathrm{AMR}+100-\mathrm{OER}) \le 100$.
