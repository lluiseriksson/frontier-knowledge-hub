# Cycle #1458 — Tensor Diagrams and Ward Identities in Unitary Matrix Models

- **Source:** [arXiv:2612.07961](https://arxiv.org/abs/2612.07961) (`hep-th` / `math-ph`, `UMM_008.tex`)
- **Authors:** Alexei Morozov (MIPT / Kurchatov / ITEP / IITP), Hasib Sifat (MIPT / MSU)
- **Domain:** Mathematical Physics / Random Unitary Matrices ($U(N)$ IZ & BGW Integrals)

## Core Exact Theorems Verified
1. **Partial-Matching Derivative Expansion (Proposition 1, Eq. 613–635):** Mixed derivatives $\prod_{a=1}^r \partial_{X_{j_a i_a}} \prod_{b=1}^s \partial_{Y_{k_b l_b}} I_{\mathrm{IZ}}[X,Y]$ enumerate over all partial matchings $P \in \mathscr{P}_{r,s}$ with total labeled count
   $$\mathcal{N}_{r,s} = \sum_{m=0}^{\min(r,s)} \binom{r}{m}\binom{s}{m} m!,$$
   producing $(2(r+s-m))$-point correlators ($\mathcal{N}_{3,2} = 1 + 6 + 6 = 13$).
2. **Infinitesimal Haar Ward Identity Generator (Eq. 706–745):** Under $U \mapsto e^{\varepsilon E_{pq}} U$, diagonal $X = \mathrm{diag}(x_1,\dots,x_N)$ yields $[X, E_{pq}] = (x_p - x_q) E_{pq}$ and $\delta S_{\mathrm{IZ}} = (x_p - x_q)(U Y U^\dagger)_{qp}$.
3. **Gaussian Relation Between BGW and IZ Correlators (Eq. 1780–1840):** Averaging the BGW integral $Z_{\mathrm{BGW}}[J, J^\dagger] = \int dU\, e^{\mathrm{Tr}(J^\dagger U + J U^\dagger)}$ over complex Gaussian entries $J$ with $\langle z^\dagger z \rangle_G = A$ maps BGW source contractions directly onto IZ Haar moments ($1/(2!\,2!)$ weighted terms matching $\frac{1}{2}$ Wick contractions).
4. **BGW Ward & Character Expansion (Eq. 2077–2130):** Unitarity $U U^\dagger = I$ imposes $\bigl(\sum_a \partial_{J^\dagger_{ai}}\partial_{J_{ja}} - \delta_{ij}\bigr) Z_{\mathrm{BGW}} = 0$, while two-point Haar average gives $\frac{1}{N} \delta_{il}\delta_{jk}$ and $U(N)$ Schur orthogonality yields $Z_{\mathrm{BGW}}[J,J^\dagger] = \sum_{\ell(\Delta)\le N} \frac{S_\Delta\{\delta_{k,1}\}^2}{S_\Delta[N]} S_\Delta\{\mathrm{Tr}(JJ^\dagger)^k\}$.
