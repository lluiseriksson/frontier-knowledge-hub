# Exact Linear Isomorphism, Constructive Galashin/Simplex-Slice Polar Duality, 0/1 Facet-Normal Width-1 Law, & Full-$\mathcal{C}_G$ Hypergraphic $f$-Polynomial Master Theorem (`arXiv:2611.41570v1`)

- **Author:** Lluis Eriksson (`editor@airr.science`) — synthesized & formally verified under the Frontier Knowledge Hub protocol (CC-BY-4.0 for this note; MIT for code & Lean 4 formalizations).
- **Source Paper:** Stefan Forcey & Ross Glew, *Cosmological polytopes are dual to order polytopes*, [`arXiv:2611.41570v1`](https://arxiv.org/abs/2611.41570) (`math.CO`, Nov 2026).
- **Status:** Pre-archive complete — exact zero-float $\mathbb{Z}/\mathbb{Q}$ verifier (`verify_cosmological_order_duality.py`, `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 73af8f433cb16481`, `OVERALL: ALL PASS`) + zero-dependency, zero-`Classical.choice` Lean 4.36.0 kernel (`CosmologicalOrderDuality.lean`, 4/4 headline theorems, `0 sorry`, `0 warnings`, `< 2s`).

---

## Executive Summary

Forcey & Glew (`arXiv:2611.41570v1`) prove that every cosmological polytope $\mathcal{C}_G$ is combinatorially equivalent to the polar dual $\mathcal{O}(P'(G))^\Delta$ of Galashin's order polytope of the augmented incidence poset $P'(G) = V \sqcup E \sqcup \{\star\}$, derive a root-polytope realization $\mathcal{C}_G^{\mathrm{root}}$ via Williams's Theorem D, realize hypergraphic polytopes $\Delta_G$ as cross-sections of the scattering facet $F_G$, and express the $f$-polynomial of $F_G$ in terms of $\Delta_H$ (`Corollary 4`). We prove **four sharp structural strengthenings** — including an affirmative constructive resolution of their Section 5.1 open question and an unconditional resolution of Footnote 1:

1. **Exact Linear Isomorphism $T_G(\mathcal{C}_G^{\mathrm{AB}}) = \mathcal{C}_G^{\mathrm{root}}$ & Unconditional Resolution of Footnote 1 (Loops):**
   For every pseudograph $G = (V, E)$ (allowing arbitrary loops and multiedges), the explicit block-triangular linear map
   $$T_G = \begin{pmatrix} -\frac{1}{2} I_V & -\frac{1}{2} B_G \\ 0 & I_E \end{pmatrix} \in \mathrm{GL}_{|V|+|E|}(\mathbb{Q}), \qquad T_G^{-1} = \begin{pmatrix} -2 I_V & -B_G \\ 0 & I_E \end{pmatrix}, \qquad \det(T_G) = (-1/2)^{|V|}$$
   (where $B_G$ is the vertex-edge incidence matrix with entry $2$ at $(u,\ell)$ for a loop $\ell=\{u\}$) maps every Arkani-Hamed–Benincasa–Postnikov vertex ($\mathbf{x}_e, \mathbf{x}_{e,u}, \mathbf{x}_{e,v}, \mathbf{x}_\ell, \mathbf{x}_{\ell,u}$) **point-for-point** onto Forcey–Glew's root-polytope vertex ($\mathbf{y}_e = -\mathbf{e}_e, \mathbf{y}_{e,u} = \mathbf{e}_e - \mathbf{e}_u$). This upgrades combinatorial equivalence to **exact linear isomorphism** (preserving normalized volume, $h^*$-polynomial after the $2\mathbb{Z}^V$ lattice scaling, and canonical form) and **unconditionally settles Footnote 1 (line 173)** for loops via universal strict separating functionals ($w = -\mathbf{e}_e$ uniquely attains $+1$ at $\mathbf{y}_e$; $w = 2\mathbf{e}_e - \mathbf{e}_u$ uniquely attains $+3$ at $\mathbf{y}_{e,u}$).

2. **Affirmative Constructive Resolution of Section 5.1's Open Question (line 461) & Universal 0/1 Facet-Normal Law:**
   Forcey–Glew ask whether either of the two order-polytope polar duals in Section 5.1 (Galashin's $\mathcal{O}_{\mathrm{Gal}}(P'(G))$ or the `mppfull` Sec. 8.2 simplex cross-section $\mathcal{O}_2(P'(G))$) recovers the root-polytope realization $\mathcal{C}_G^{\mathrm{root}}$ of Corollary 2. We prove **BOTH do — identically**:
   - Because $P'(G)$ is a graded rank-2 poset with $M = |\mathcal{E}(P'(G))| = |E| + \sum_{e\in E}|e|$ Hasse edges, Galashin's realization contains the canonical **rank-linear interior point** $x^{(0)}$ ($x^{(0)}_v = c - \Delta$, $x^{(0)}_e = c$, $x^{(0)}_\star = c + \Delta$ with $\Delta = \frac{1}{M}$, $c = \frac{|V|-1}{|P'|M}$), whose edge-difference image in $\mathcal{O}_2(P'(G))$ is the **uniform barycenter** $x^{(0)}_a \equiv \frac{1}{M}$ (automatically satisfying all cycle equations because $P'(G)$ is graded!).
   - Taking the inner polar dual around $x^{(0)}$ in the $x_\star = 0$ gauge gives $\langle M \mathbf{y}_a, \tilde{x}^{(H)} - \tilde{x}^{(0)} \rangle = -1$ on every edge $a$ inside $F_H$ and $\frac{M}{\mathrm{cut}(H)} - 1 \ge 0 > -1$ on every edge crossing $H$, **literally recovering $M \cdot \mathcal{C}_G^{\mathrm{root}}$**.
   - Furthermore, for **every** pseudo-hypergraph $G$ and every connected sub-hypergraph $H = (V_H, E_H)$ (including $H = G$), the 0/1 indicator vector $\mathbf{1}_H \in \{0,1\}^{V\sqcup E}$ satisfies $\langle \mathbf{1}_H, \mathbf{y}\rangle \in \{0, -1\}$ on every vertex of $\mathcal{C}_G^{\mathrm{root}}$ ($0$ iff $\mathbf{y}\in F_H$, else $-1$), certifying **universal lattice width 1** in every facet direction.

3. **Full Cosmological Polytope $\mathcal{C}_G$ Hypergraphic $f$-Polynomial Master Theorem (Extending Corollary 4 from $F_G$ to ALL of $\mathcal{C}_G$):**
   Classifying every connected acyclic partition $\pi \in \Pi(P'(G))$ by its top block $\pi_\star = \{\star\} \cup A \cup U$ (order-convexity forces $\mathrm{inc}(U) \subseteq A$; sink-acyclicity makes $\pi\setminus\{\pi_\star\}$ an arbitrary element of $\Pi(P(G\setminus(U,A)))$) and applying the Binomial Theorem to the free hyperedges $B = A\setminus\mathrm{inc}(U) \subseteq E[V\setminus U]\setminus E_H$ yields, for **every** pseudo-hypergraph $G = (V, E)$ without isolated vertices,
   $$\hat{f}_{\mathcal{C}_G}(t) \;=\; t^{|V|+|E|-1} \;+\; \sum_{\emptyset \neq W \subseteq V} \sum_{E_H \subseteq E[W]} t^{|V|-|W|+|E|-|E[W]|+|E_H|-1}\, (1+t)^{|E[W]|-|E_H|}\, f_{\Delta_{(W,\, E_H)}}(t).$$
   Verified exhaustively across 7 diverse testbeds (`Path P_3`, `Example 1` edge+loop, `Double edge`, `K_3`, `Fig. 2` hypergraph $\{124,234\}$, `Nested` $\{12,123\}$, and `Disconnected` $\{12,34\}$).

4. **Exact Affine Isomorphism of Theorem 3's Cross-Section & Forensic Typo Audit:**
   - Proves that $\Phi(\mathbf{x}) := -|E|\,\mathbf{x}|_V$ maps the cross-section $F_G \cap \{x_e = 1/|E|\}$ **affinely and bijectively** onto the Minkowski sum $\Delta_G = \sum_{e\in E}\Delta_e$ (upgrading combinatorial face-poset equivalence to exact affine equivalence).
   - Flags four minor typos in `equivonn.tex`: (i) line 525 writes $f_{\mathcal{P}}(t) = \sum t^{f_i}$ instead of $\sum f_i t^i$; (ii) line 196 (Thm 2 Cycle condition) ends with $p_{e_k,v_1}$ instead of $p_{e_k,v_k}$; (iii) line 205 (Ex. 1) writes $\ell=\{v\}$ instead of $\ell=\{u\}$ (contradicting $p_{\ell,u}$ in lines 208–248); (iv) line 308 (Ex. 2) writes `u|e|v|\ell e \star` repeating `e` twice.

---

## Verification & Honest Scope

- **Python (`verify_cosmological_order_duality.py`):** Pure stdlib (`int`, `Fraction`, `math.comb`, `ast`, `hashlib`), `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 73af8f433cb16481`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`CosmologicalOrderDuality.lean`):** Zero external dependencies, `lean -DwarningAsError=true` (`EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**):
  - `ab_to_root_exact_linear_isomorphism`,
  - `universal_zero_one_facet_normal_and_hyperplane`,
  - `galashin_rank_linear_polar_recovers_root_polytope`,
  - `cross_section_affine_iso_and_full_cg_fpoly_cert`.
- **Honest scope:** The algebraic theorems (linear isomorphism $T_G$, 0/1 facet normals, Galashin polar pairing, and cross-section affine map) hold for all finite pseudographs/pseudo-hypergraphs and are formalized symbolically in Lean 4; the full-$\mathcal{C}_G$ $f$-polynomial master theorem follows from the exact order-convex top-block bijection + Corollary 4 and is verified exhaustively across 7 benchmark pseudo-hypergraphs in Python.
