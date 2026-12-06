# The Homotopy Type of Spaces of Flat Connections for Classical Lie Groups (Davis, `arXiv:2512.15004`)

- **Cycle:** `954`
- **Date:** `2026-12-06`
- **Paper:** *The Homotopy Type of Spaces of Flat Connections for Classical Lie Groups* (`main.tex`)
- **Author:** Andrew Davis
- **ArXiv:** `2512.15004` (`math.AT`, `math.DG`, `math.KT`)
- **Primary Lemma:** `davis_flat_connections_classical_lie_groups`
- **Verification:** `OVH Python (verify_davis_flat_connections_classical_lie_groups.py, -W error) + Lean 4.36.0 (DavisFlatConnectionsClassicalLieGroups.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Homotopy Rank Lower Bounds & Component Obstructions (`Theorem introthm1`):**
   Let $M$ be a closed, smooth, connected $d$-manifold and $E \to M$ a flat principal $G$-bundle for a classical compact Lie group $G$:
   - If $G \in \{O(n), SO(n), \mathrm{Spin}(n)\}$ and $0 < m \le n - d - 2$, then $\mathrm{Rank}(\pi_m(\mathcal{A}_{\mathrm{flat}}(E), A_0)) \ge \sum_{i=1}^\infty \beta_{3m+4i+1}(M)$; if $\sum_{i=1}^\infty \beta_{4i+1}(M) > 0$ and $n \ge d+2$, then $\pi_0(\mathcal{A}_{\mathrm{flat}}(E))$ is infinite.
   - If $G = SU(n)$ and $0 < m \le 2n - d - 1$, then $\mathrm{Rank}(\pi_m(\mathcal{A}_{\mathrm{flat}}(E), A_0)) \ge \sum_{i=2}^\infty \beta_{m+2i+1}(M)$ (infinite $\pi_0$ when $\sum_{i=2}^\infty \beta_{2i+1}(M) > 0$).
   - If $G = U(n)$ and $0 < m \le 2n - d - 1$, the same bound holds starting at $i = 1$.
2. **Holonomy Homotopy-Fiber Model (`Theorem lbl9`):**
   $\mathcal{A}_{\mathrm{flat}}(E) \simeq \mathrm{hofib}_{B(\mathcal{H}(A))\circ f}(f^* \circ B)$ for the classifying map $f \colon M \to B\pi_1(M, m_0)$ and $B \colon \mathrm{Hom}(\Gamma, G) \to \mathrm{Map}_*(B\Gamma, BG)$.
3. **Chern–Weil Vanishing Above Cohomological Dimension (`Theorem lbl4`):**
   If $X$ has $H^j(X; \mathbb{Q}) = 0$ for $j > m$ and $X$ or $Z$ has finite type, every rational characteristic class from $H^{2m+2i}(BG;\mathbb{Q})$ ($i > 0$) vanishes on $E_\rho(Z) \to X \times Z$.
