# Liang Guo, Kang Li & Qin Wang (arXiv:2511.22438) — K-Theory of Ghostly Ideals for l^p-Coarsely Embeddable Spaces

- **Source:** [arXiv:2511.22438](https://arxiv.org/abs/2511.22438) (`K-theory_of_Ghostly_ideals.tex`)
- **Authors:** Liang Guo (SIMIS / Fudan), Kang Li (Lund University), Qin Wang (ECNU)
- **Domain:** Coarse Geometry, Roe Algebras & Index Theory

## Core Results

1. **Main K-Theory Isomorphism (`thm: 1.1`):**
   If a bounded-geometry metric space $X$ admits a coarse embedding into an $\ell^p$-space (or $L^p$-space) for $1 \le p < \infty$, then for every $G(X)$-invariant open subset $U \subseteq \beta X$, the inclusion $i: \mathcal{I}(X, U) \hookrightarrow \mathcal{G}(X, U)$ from the geometric ideal to the ghostly ideal in the Roe algebra $C^*(X)$ induces a $K$-theory isomorphism $i_*: K_*(\mathcal{I}(X, U)) \xrightarrow{\cong} K_*(\mathcal{G}(X, U))$.
2. **Bypassing Groupoid K-Amenability:**
   Unlike Hilbert-embeddable spaces (where Tu's theorem gives $K$-amenability of $G(X)$), it remains open whether $G(X)$ is $K$-amenable for $\ell^p$-embeddable spaces. The authors reduce to sparse subspaces, restrict the $\ell^p$-Dirac-dual-Dirac construction of [WXYZ2024] to geometric/ghostly ideals, and compare inside twisted Roe algebras.
3. **Consequences (`cor: relative CBC`, `cor: CElp implies ONLFin`, `cor1.4`):**
   - Relative coarse Baum-Connes conjecture holds for every pair $(X, Y)$ with $Y \subseteq X$.
   - $X$ satisfies the operator norm localization property for equi-approximable finite-rank projections ($\mathrm{ONL}_{\mathcal{P}_{\mathrm{Fin}}}$).
   - Maximal and reduced quotient Roe algebras agree in $K$-theory, proving the maximal relative coarse Baum-Connes conjecture.

## Verification Summary

- `verify_guo_li_wang_ghostly_ideals_lp_coarse.py`: Exact rational (`Fraction`) finite coarse space checks: isometric/coarse $\ell^1$/$\ell^p$ embeddings of hypercubes $Q_d$ and paths, finite-propagation support matrices in $\Delta_R$, exact rational finite-rank projection idempotency $P^2 = P$ and $\operatorname{tr}(P)$, and $\mathrm{ONL}_{\mathcal{P}_{\mathrm{Fin}}}$ norm-localization inequality $\|P \chi_{B(x, R)}\|^2 = \|P \chi_{B(x, R)} P\|$.
- `GuoLiWangGhostlyIdealsLpCoarse.lean`: 20 Lean 4.36.0 theorems formalizing coarse entourage monotonicity, $\ell^1$ Hamming metric triangle bounds, bounded-geometry ball cardinality inequalities, ideal inclusion ordering $\mathcal{K} \le \mathcal{I}(X,U) \le \mathcal{G}(X,U) \le C^*(X)$, and projection rank bounds (zero bad axioms, zero `omega`).
