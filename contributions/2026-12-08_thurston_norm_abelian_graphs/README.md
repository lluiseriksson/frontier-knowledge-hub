# 2612.08588 — Thurston Norm for Graphs of Free Abelian Groups and RAAGs

- **Paper:** Bora Olmez, *Thurston Norm for Graphs of Free Abelian Groups and RAAGs*, `arXiv:2612.08588`
- **Core Results Formalized & Verified:**
  1. **Dual Splitting Complexity & Thurston Seminorm (`thm_main`, `thm:general case`, `def:complexity_of_Gtree`)**: For a finite reduced graph of free abelian groups $G = \pi_1(\mathbb{X}) \not\cong \mathbb{Z}$, the $L^2$-polytope $\mathcal{P}(G)$ thickness satisfies $\|\phi\|_T = \operatorname{th}_\phi(\mathcal{P}(G)) = c(G;\phi) = -\chi^{(2)}(\ker\phi) = b_1^{(2)}(\ker\phi)$ for all epimorphisms $\phi: G \to \mathbb{Z}$, with $-\chi(\ker\phi)$ realized whenever $\ker\phi$ is finitely generated, exact scaling $\|k\phi\|_T = |k|\|\phi\|_T$, and $\operatorname{Aut}(G)$-invariance.
  2. **Explicit Two-Vertex & Amalgam / HNN Polytope Formulas**: Exact verification of Baumslag–Solitar groups $\operatorname{BS}(m,n)$ ($\mathcal{P}(G) \simeq (|m|-1)[0,\pi(a)]$) and torus-knot / amalgamated free products $G = \langle a, b \mid a^m = b^n \rangle$ ($d = \gcd(m,n)$, $\|\phi\|_T = \frac{mn-m-n}{d}|\phi(h)|$), matching $2g-1 = (m-1)(n-1)-1$ when $\gcd(m,n)=1$.
  3. **Right-Angled Artin Groups & Davis–Leary $L^2$-Betti Theorem (`thm_l2_RAAGs`)**: Exact rational RREF homology computation confirming $b_p^{(2)}(A_L) = \tilde{b}_{p-1}(L)$ and $\chi(A_L) = 1 - \chi(L)$ over flag complexes (trees, cycles $C_4, C_5$, complete graphs, octahedron $S^2$, bipartite $K_{a,b}$).
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_thurston_norm_abelian_graphs.py` -> exact integer/rational homology RREF, polytope width seminorm inequalities, and HNN/amalgam identities (`OVERALL: ALL PASS`).
  - `lean lean/ThurstonNormAbelianGraphs.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.
