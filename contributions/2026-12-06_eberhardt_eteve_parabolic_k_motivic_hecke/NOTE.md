# Jens Niklas Eberhardt & Arnaud Eteve (arXiv:2511.19618) — The Parabolic K-Motivic Hecke Category

- **Source:** [arXiv:2511.19618](https://arxiv.org/abs/2511.19618) (`main.tex` & `Inhalt/Intro.tex`)
- **Authors:** Jens Niklas Eberhardt (Mainz), Arnaud Eteve (MPIM Bonn)
- **Domain:** Geometric Representation Theory, K-Motives & Soergel Bimodules

## Core Results

1. **Parabolic K-Motivic Hecke Category & Formality (`corol:weight-complex-functor-is-an-equiv`):**
   For a (possibly disconnected) Kac–Moody group $G$ with standard finite-type parabolics $P, Q \subset G$, the parabolic $K$-motivic Hecke category $\mathcal{H}_{P,Q} \subset \mathrm{DK}(P \backslash G / Q)$ (inside Hoyois' genuine equivariant reduced $K$-motives) satisfies pointwise purity for Bott–Samelson pushforwards and is formal:
   $$\mathcal{H}_{P,Q} \simeq \mathrm{Ch}^b(\mathcal{H}_{P,Q}^{\mathrm{pure}}).$$
2. **Equivalence with Singular K-Theory Soergel Bimodules (`thm:K-is-an-equivalence`):**
   Assuming simple roots of $G$ are linearly independent and $\pi_1(G)$ is free, the $K$-theory realization functor $\mathbb{K}$ is strictly monoidal and identifies pure $K$-motives with singular $K$-theory Soergel bimodules $\mathbb{SB}\mathrm{im}_{P,Q}$ over $\mathbb{R}_P = K_0(\mathrm{pt}/P)$ (using an equivariant projective bundle formula via the Pittie–Steinberg theorem, twisted by $\Gamma = \pi_0(G)$ when disconnected):
   $$\mathcal{H}_{P,Q} \simeq \mathrm{Ch}^b(\mathbb{SB}\mathrm{im}_{P,Q}).$$
3. **Quantum K-Theoretic Satake Bridge (`Section 1.5`):**
   In the spherical affine case $G = L\mathring{G} \rtimes \mathbb{G}_m$, $P = L^+\mathring{G} \rtimes \mathbb{G}_m$, this matches pure $K$-motives on $P \backslash G / P$ with Cautis–Kamnitzer's $K$-theoretic convolution category and annular spider category $\mathcal{AS}p_n(q)$ for $\mathrm{SL}_n$.

## Verification Summary

- `verify_eberhardt_eteve_parabolic_k_motivic_hecke.py`: Exact multivariate polynomial ($\mathbb{Z}[x_1, x_2, x_3]$) verification of the $K$-theoretic BGG–Demazure push-pull operators $\Delta_i(f) = \frac{x_i f - x_{i+1} s_i(f)}{x_i - x_{i+1}}$ for type $A_2$ ($W = S_3$): verifies exact divisibility $(x_i - x_{i+1}) \Delta_i(f) = x_i f - x_{i+1} s_i(f)$, idempotency $\Delta_i^2 = \Delta_i$, braid identity $\Delta_1 \Delta_2 \Delta_1 = \Delta_2 \Delta_1 \Delta_2$, parabolic $\mathbb{R}^{s_i}$-linearity, and Pittie–Steinberg index $|W| = 6$ / singular bimodule Bott–Samelson dimensions.
- `EberhardtEteveParabolicKMotivicHecke.lean`: 20 Lean 4.36.0 theorems formalizing type-$A$ Weyl cardinalities, parabolic coset index division, Pittie–Steinberg rank products, Bott–Samelson chain complex degree bounds, and convolution tensor associativity (zero bad axioms, zero `omega`).
