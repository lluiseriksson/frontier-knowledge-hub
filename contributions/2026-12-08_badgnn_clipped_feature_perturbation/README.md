# Cycle #2097 — BadGNN Bilevel Convex Weighting & Box-Clipped Feature Perturbation (`arXiv:2612.11681`)

- **Paper:** Md Nabi Newaz Khan, Yu Bi, *BadGNN: Multi-Class, Adaptive, and Learnable Graph Backdoor Attack*, [`arXiv:2612.11681`](https://arxiv.org/abs/2612.11681) (`cs.LG`, `cs.CR`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_badgnn_clipped_feature_perturbation.py`](./verify_badgnn_clipped_feature_perturbation.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/BadgnnClippedFeaturePerturbation.lean`](./lean/BadgnnClippedFeaturePerturbation.lean)

## Verified Core Results
1. **Box-Clipped Triggered Feature Admissibility (`main_arxiv.tex`):** Exact rational checks on `X_tilde = clip(X + sigma M f_g, X_min, X_max)` proving strict box admissibility `X_min <= X_tilde <= X_max` and fixed-point idempotence whenever `X` already sits inside `[X_min, X_max]` at trigger scale `sigma = 0`.
2. **Bilevel Clean-vs-Poisoned Convex Surrogate (`eq:outer_node`):** Exact check that `alpha L_clean + (1-alpha) L_poison` interpolates monotonically inside `[min, max]` for all `alpha in [0, 1]`.
