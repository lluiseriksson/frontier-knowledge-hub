# Exact Zero-Float Verification of `arXiv:2612.05618` — Boundary vs Coboundary Reduction: Geometry and Complexity

Source paper: `arXiv:2612.05618` (Nello Blaser, Thobias Kvalvik Høivik, Erlend Raa Vågset, *Boundary versus Coboundary Reduction: Geometry and Complexity*).

## Verified Statements and Exact Algebraic/Algorithmic Checks

1. **Full $\mathbb{F}_2$ Reduction Engine & Exact Geometric Filtrations (`thm:rng-count`, `thm:cech-secondary`, `thm:onegraph`, `cor:positive-bars`)**
   - Implemented exact pure-`int`/`Fraction` squared-distance Rips and exact Čech circumradius-squared filtrations, Kruskal $\MST(P)$, open-lune $\RNG(P)$, and closed-diametral-ball $\Gab(P)$.
   - Executed standard $\mathbb{F}_2$ boundary reduction ($\partial_2$) and coboundary reduction ($\delta^1$ with Kruskal clearing and apparent-pair detection) across planar clouds, 3D clouds, perturbed $k\times k$ square grids ($(k-1)^2$ positive-length Rips bars), and Čech exceptional-edge witnesses.
   - Verified bit-for-bit equality of barcodes (`persistence_pairs(boundary) == persistence_pairs(coboundary)`), Rips exact set equality $S = C = E(\RNG)\setminus E(T)$, and Čech containment $S \subseteq C = (E(\RNG)\setminus E(T)) \dot\cup X \subseteq E(\Gab)\setminus E(T)$, obeying planar sparsity limits $m-3$ and $2m-5$.

2. **Exact Line Separation & Unwinding Potential (`thm:line-sep`)**
   - On generically perturbed collinear clouds ($m = 5,\dots,12$) under lexicographic refinement: verified zero secondary pivots, zero surviving coboundary columns, zero coboundary additions, **exact coboundary cofacet examination cost $\binom{m}{3}$**, and $\Omega(m^4)$ boundary additions driven by the decreasing edge-gap potential $\Psi(C)$.

3. **Exact Perturbed Odd-$m$-Gon Separation (`thm:polygon-sep`, $m = 9, 11, 13$)**
   - Verified unique secondary pivot / surviving column $e_\circ$ and refinement-invariant Čech coboundary additions **$(m^2 - 9)/8 \in \{9, 14, 20\}$** (each of weight $m-2$, cost $\Theta(m^3)$) against $\Theta(m^4)$ wedge boundary unwinding.

4. **Gram Realizability in $\mathbb{R}^{m-1}$ (`prop:realizable`)**
   - Verified Sylvester positive-definiteness (all leading principal minors $> 0$ in exact `Fraction`) of $G_{ij} = \frac{s_{im}+s_{jm}-s_{ij}}{2}$ for arbitrary strict $K_m$ edge orders ($m=4,5,6$).

## Machine-Checked Artifacts
- Pure-stdlib exact `int`/`Fraction` + $\mathbb{F}_2$ verifier: [`verify_boundary_vs_coboundary.py`](verify_boundary_vs_coboundary.py)
- Machine-readable certificate: [`cert_boundary_vs_coboundary.json`](cert_boundary_vs_coboundary.json)
- Constructive Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`): [`BoundaryVsCoboundary.lean`](BoundaryVsCoboundary.lean)
