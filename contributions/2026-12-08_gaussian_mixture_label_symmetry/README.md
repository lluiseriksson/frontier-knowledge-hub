# Cycle #2171 — Two-Component Gaussian Mixture Label Symmetry (`arXiv:2612.11344`)

- **Paper:** Pamella Bezerra Cavalcanti Teixeira, Anttony Teixeira de Oliveira, Felipe Ricardo Santos de Gusmao, *Label symmetry, canonical parametrization and the homoscedastic restriction in two-component Gaussian mixtures*, [`arXiv:2612.11344`](https://arxiv.org/abs/2612.11344) (`stat.ME`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_gaussian_mixture_label_symmetry.py`](./verify_gaussian_mixture_label_symmetry.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/GaussianMixtureLabelSymmetry.lean`](./lean/GaussianMixtureLabelSymmetry.lean)

## Verified Core Results
1. **Label-Switching Invariance (`thm:ident`, `eq:homo`):** Exact algebraic checks showing homoscedastic two-component mixture density $f_h(x; p, \mu_1, \mu_2, v) = p\,\varphi(x; \mu_1, v) + (1-p)\,\varphi(x; \mu_2, v)$ and its moments are strictly invariant under involution $\tau(p, \mu_1, \mu_2, v) = (1-p, \mu_2, \mu_1, v)$.
2. **Mixture Variance Excess Identity (`var(X) >= v`):** Exact verification that $\operatorname{Var}(X) = v + p(1-p)(\mu_1 - \mu_2)^2 \ge v$, collapsing to pure homoscedastic variance $v$ iff $p \in \{0, 1\}$ or $\mu_1 = \mu_2$.
