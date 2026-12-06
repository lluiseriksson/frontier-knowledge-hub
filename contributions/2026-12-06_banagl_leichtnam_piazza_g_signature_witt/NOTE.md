# Markus Banagl, Eric Leichtnam & Paolo Piazza (arXiv:2511.21586) — The G-Signature Theorem on Witt Spaces

- **Source:** [arXiv:2511.21586](https://arxiv.org/abs/2511.21586) (`BLP-arxiv-final.tex`)
- **Authors:** Markus Banagl (Heidelberg), Eric Leichtnam (IMJ-PRG), Paolo Piazza (Sapienza Roma)
- **Domain:** Stratified Spaces, Equivariant K-Homology & Signature Index Theory

## Core Results

1. **Atiyah-Segal-Singer G-Signature Formula on Witt Pseudomanifolds (`thm:intro-sign`):**
   For a compact oriented stratified Witt $G$-pseudomanifold $X$ of even dimension ($G = \langle g \rangle$ topologically cyclic) such that the inclusion $X^g \subset X$ is strongly equivariantly normally non-singular, the authors prove via equivariant $KK$-theory (extending Rosenberg's analytic proof without requiring a smooth topological $G$-index):
   $$\mathrm{Sign}(g, X) = \sum_{F \in \mathcal{C}} \left\langle \prod_{j=0}^k C(E_F(e^{i\theta_j})) \,;\, \mathcal{L}_*(F) \right\rangle$$
   where $\mathcal{L}_*(F)$ is the renormalized Goresky-MacPherson-Siegel intersection-homology $L$-class of each fixed Witt component $F$, and $C(E_F(e^{i\theta_j})) = \prod_m \frac{1 + e^{i\theta_j} e^{x_m}}{1 - e^{i\theta_j} e^{x_m}}$.
2. **Transversality Criterion for Strong Normally Non-Singular Fixed Sets (`thm:intro-normal`):**
   If $Y \subset M$ is a closed $G$-equivariant Whitney stratified subset of a closed $G$-manifold and $N \subset M^G$ is transverse to every stratum of $Y$, then $Y \cap N \subset Y$ is $G$-equivariantly strongly normally non-singular—upgrading Goresky-MacPherson's stratified homeomorphism to a stratified diffeomorphism using Mather-Verona tubular control.

## Verification Summary

- `verify_banagl_leichtnam_piazza_g_signature_witt.py`: Exact rational formal power-series (`Fraction`) verification of the AS/BLP characteristic class identity $\frac{1 + z e^x}{1 - z e^x} = (-1)(i\tan(\theta/2))^{-1}\frac{\tanh(i\theta/2)}{\tanh((x + i\theta)/2)}$ under exact Cayley rational parameterization $z = \frac{1+t}{1-t}$ up to degree $10$, plus Hirzebruch signature integral $[x^{2k}](x/\tanh x)^{2k+1} = 1$ on $\mathbb{C}P^{2k}$ ($k=0..4$) and $0$ on odd $\mathbb{C}P^{2k+1}$.
- `BanaglLeichtnamPiazzaGSignatureWitt.lean`: 20 Lean 4.36.0 theorems formalizing even-dimensional Witt fixed-component parity, eigenbundle dimension decompositions $E_F(-1) \oplus \bigoplus E_F(e^{i\theta_j})$, codimension link Parity, and fixed-set additivity bounds (zero bad axioms, zero `omega`).
