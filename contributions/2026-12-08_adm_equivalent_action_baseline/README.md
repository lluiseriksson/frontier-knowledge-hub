# Cycle #2029 — Action Decision Model Equivalence-Class Targets & Zero-Mean Baselines (`arXiv:2612.11711`)

- **Paper:** Zixian Ma, Piotr Teterwak, David An, Jiayuan Yan, Qijia He, Xunmei Liu, Arijit Ray, Shaoxuan Li, Linxin Song, Bryan A. Plummer, Kate Saenko, Zihan Wang, Jason Ren, Ranjay Krishna, *Action Decision Models for Computer Use*, [`arXiv:2612.11711`](https://arxiv.org/abs/2612.11711) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_adm_equivalent_action_baseline.py`](./verify_adm_equivalent_action_baseline.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/AdmEquivalentActionBaseline.lean`](./lean/AdmEquivalentActionBaseline.lean)

## Verified Core Results
1. **Equivalent-Action Soft-Target Simplex Normalization (`eq:equivalent-action-target`):** Exact rational checks confirming $y_{t,k} = \frac{\mathbf{1}[a_t^{(k)} \sim a_t^+]}{\sum_{j=1}^K \mathbf{1}[a_t^{(j)} \sim a_t^+]}$ yields a valid probability distribution on $\Delta^{K-1}$ whenever $M_t \ge 1$, preserving uniform weight across semantically equivalent GUI actions.
2. **Exact Zero-Mean Single & Equivalence-Class Advantage Baselines:** Exact rational verification that uniform candidate sampling yields $\sum_{k=1}^K (\mathbf{1}[k \sim a_t^+] - \frac{M_t}{K}) = 0$ and normalized positive advantage weights $w_t = \frac{v_t}{\frac{1}{L}\sum_{j=1}^L v_j}$ satisfy $\frac{1}{L}\sum_{t=1}^L w_t = 1$.
