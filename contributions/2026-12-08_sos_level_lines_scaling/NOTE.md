# Cycle #1457 — The 1:2:3 Scaling Relation for SOS Level Lines

- **Source:** [arXiv:2612.07964](https://arxiv.org/abs/2612.07964) (`math.PR`, `v3-SOS-upper-bound.tex`)
- **Authors:** Joseph Chen, Milind Hegde, Yujin H. Kim, Christian Serio
- **Domain:** Probability Theory / Statistical Mechanics & KPZ-Type Phase Separation

## Core Exact Theorems Verified
1. **1:2:3 Scaling Law (Main Theorem 1):** In the $(2+1)$D Solid-on-Solid model on $\Lambda_L = \llbracket -L, L\rrbracket \times \llbracket 0, 2L\rrbracket$ at low temperature $\beta \gg 1$ above a hard floor $\varphi \ge 0$, every $j$-th macroscopic level line $\mathcal{L}_j$ exhibits vertical fluctuations of scale $H_j \asymp L^{1/3}$ and horizontal correlation length $H_j^2 \asymp L^{2/3}$ while the ambient domain spans $L^{3/3} = L$.
2. **Tracy–Widom Upper Tails (Main Theorem 2):** On any flat-facet interval $\mathcal{J}$ of length $|\mathcal{J}| \le c R^{1/2} H_j^2$ ($1 \le R \le (\beta \log H_j^3)^{2/3}$),
   $$\pi_L^0\bigl(\sup_{x \in \mathcal{J}} \mathcal{L}_j(x) > R H_j\bigr) \le C e^{-c R^{3/2}},$$
   with geometrically decaying area-tilt parameters $\lambda_j = a_{\beta, L} e^{4\beta(j-1)}$ and equilibrium scale $H_j = \lambda_j^{-1/3} L^{1/3}$.
3. **Sharp Global Maximum Tightness (Corollary 1):** Over the entire flat facet, $\max_x \mathcal{L}_1(x)$ scales as $L^{1/3}(\log L)^{2/3}$, improving the prior $L^{1/3+\eta}$ bound.
4. **Double-Induction Base & Shrinking Domain Algebra (Section 2):** With $\eta \in (0, 1/120)$, outer induction starts at index $j_0 = \frac{1}{100}\mathfrak{h}$ where the prior upper bound yields $\mathfrak{s}_L = L^{1/3 - 1/600} = L^{199/600} = o(L^{1/3})$, and nested domain shrinkage $\mathcal{I}_j = (1 - 2\mathfrak{c})\mathcal{I}_{j+1}$ ($\mathfrak{c} \in (0, 1/8]$) preserves $\mathcal{I}_j \supset \mathcal{I}_1 \supset \llbracket -L^{2/3+5\eta}, L^{2/3+5\eta} \rrbracket$ using $\eta > 6\eta - 5\eta$.
