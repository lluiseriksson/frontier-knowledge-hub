# William Balderrama, Jack Morgan Davies & Sil Linskens (arXiv:2510.26711) — Affineness and Reconstruction in Complex-Periodic Geometry

- **Source:** [arXiv:2510.26711](https://arxiv.org/abs/2510.26711) (`main.tex`)
- **Authors:** William Balderrama (Bonn), Jack Morgan Davies (Wuppertal), Sil Linskens (Regensburg)
- **Domain:** Spectral Algebraic Geometry, Chromatic Homotopy Theory & Moduli Stacks

## Core Results

1. **$0$-Affineness Beyond Spectral Deligne–Mumford Stacks (`maintheorem:boundedaffineness`, `maintheorem:moaoriaffineness`):**
   Builds an $\infty$-category $\mathrm{Stk}$ of spectral stacks (fpqc sheaves of $\mathbb{E}_\infty$-rings avoiding universe sheafification issues) and generalizes Mathew–Meier's $0$-affineness theorem:
   - Every bounded-height complex-periodic stack $\mathfrak{X} \to \mathcal{M}_{\mathrm{FG}}^{\mathrm{or}}$ that is quasi-affine (more generally universally $0$-affine) satisfies $\mathrm{QCoh}(\mathfrak{X}) \simeq \mathrm{Mod}_{\Gamma(\mathcal{O}_{\mathfrak{X}})}$.
   - For any $\mathrm{MU}$-nilpotent $\mathbb{E}_\infty$-ring $A$ (including infinite-height spectra $A = \ko$ and $\tmf$), its complex-periodification $\mathcal{M}_A^{\mathrm{or}} = \Spec A \times \mathcal{M}_{\mathrm{FG}}^{\mathrm{or}}$ is $0$-affine, giving spectral lifts of Hopkins' moduli stacks of quadratic and Weierstrass cubic curves.
2. **Reconstruction from Global Sections (`maintheorem:reconstruction`, `maintheorem:reconstruction2`):**
   Proves that $0$-affine stacks affine over $\mathcal{M}_{\mathrm{FG}}^{\mathrm{or}}$ are reconstructible ($\mathfrak{X} \simeq \mathcal{M}_{\Gamma(\mathcal{O}_{\mathfrak{X}})}^{\mathrm{or}}$), giving equivalences $\mathcal{M}_{\mathrm{FG}\le\vec{h}}^{\mathrm{or}} \simeq \mathcal{M}_{\mathbb{S}_{\vec{h}}}^{\mathrm{or}}$, $\mathcal{M}_{\mathrm{Ell}}^{\mathrm{or}} \simeq \mathcal{M}_{\mathrm{TMF}}^{\mathrm{or}}$, $\mathcal{M}_{\mathrm{Tori}}^{\mathrm{or}} \simeq \mathcal{M}_{\mathrm{KO}}^{\mathrm{or}}$, and an equivalence between affine bounded-height complex-periodic stacks and $L_{\vec{h}}$-local $\mathbb{E}_\infty$-rings.

## Verification Summary

- `verify_balderrama_davies_linskens_spectral_affineness.py`: Exact integer/rational arithmetic verification of chromatic formal-group height degrees $|v_h| = 2(p^h - 1)$ across primes $p \in \{2, 3, 5, 7\}$ ($h=1..4$), $p$-typical Hazewinkel logarithm denominator $p$-valuations $v_p(p^k)$, Weierstrass elliptic curve invariants ($c_4^3 - c_6^2 = 1728\Delta$) for Tate/explicit integer models ($y^2 + y = x^3 - x$ with $\Delta = 37$, singular cusp/node $\Delta = 0$, $y^2 = x^3 - x$ with $\Delta = 64$), and Lubin–Tate Galois/Hopkins–Kuhn–Ravenel height period divisibilities.
- `BalderramaDaviesLinskensSpectralAffineness.lean`: 20 Lean 4.36.0 theorems formalizing formal-group height generator degree divisibilities (`2 | 2*(p^h - 1)`), bounded-height stabilization steps, Weierstrass discriminant identity scalars (`1728`), and 0-affineness descent bounds (zero bad axioms, zero `omega`).
