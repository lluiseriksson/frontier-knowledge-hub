# Cycle #1028 - Haripriya Sridharan (arXiv:2509.24362): Oka Principle in Higher Twisted K-Theory via Simplicial S^{-1}S

- **Source:** arXiv:2509.24362 (*The Oka Principle in Higher Twisted K-Theory*, Haripriya Sridharan).
- **Topic:** Defines higher twisted holomorphic $K$-theory $K^{-n, \mathcal{O}}_\alpha(X)$ and higher twisted topological $K$-theory $K^{-n, \mathcal{C}}_\alpha(X)$ for any torsion class $\alpha \in H^3(X, \mathbb{Z})$ on a reduced Stein space $X$ using a simplicially enriched Quillen $S^{-1}S$ construction, and proves that the inclusion $\mathcal{O} \hookrightarrow \mathcal{C}$ induces an isomorphism $K^{-n, \mathcal{O}}_\alpha(X) \xrightarrow{\sim} K^{-n, \mathcal{C}}_\alpha(X)$ for all $n \ge 0$.
- **Key Verified Facts:**
  - Exact algebraic verification of Quillen's $S^{-1}S$ formal-difference equivalence classes $(x, y) \sim (z, w)$ via translations $[s, f, g]$ on symmetric monoidal rank monoids.
  - Exact Čech $2$-cocycle coboundary verification $\delta \alpha = 0 \pmod m$ for torsion classes $\alpha \in H^3(X, \mathbb{Z})[m]$ governing $\mathrm{PGL}_n(\mathbb{C})$-lifting obstructions and twisted bundle cocycle transitions $g_{ij} g_{jk} = \zeta_m^{\alpha_{ijk}} g_{ik}$ over $\mathbb{F}_p^\times$.
  - 20 Lean 4 theorems verify $S^{-1}S$ cancellation, group-completion differences, and simplicial torsion cocycle parity in pure constructive `Nat`.
