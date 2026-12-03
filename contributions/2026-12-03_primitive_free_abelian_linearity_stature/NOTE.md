# Linearity & Finite Stature for Primitive Graphs of Free Abelian Groups (`arXiv:2612.00523`)

- **Paper:** Daniel T. Wise (Weizmann Institute of Science), *Linearity and finite stature for primitive graphs of free abelian groups*, `arXiv:2612.00523` (`math.GR`).
- **Artifacts:**
  - Zero-float exact verifier: `src/verify_primitive_free_abelian_linearity_stature.py` (`OVERALL: ALL PASS`, `20345 ms`, SHA-256 `1a10e5b4da28e3b5e21d3e489160c0b60346b8ce552e5a9a361c4f51148a2530`)
  - Deterministic certificate: `certificates/primitive_free_abelian_linearity_stature_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/PrimitiveFreeAbelianLinearityStature.lean` (`20/20` theorems, `2.37 s`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5` axiom-free `[]`)

## Key Verified Results & Constructive Extensions

1. **Full Exact $36 \times 36$ Polynomial-Matrix Realization of Wise's `Proposition 3.1` Embedding $G \hookrightarrow \mathrm{SL}_N(\mathbb{Q}[u])$ + NEW Sharp Rank-2 Möbius Threshold (`T1–T7`, Check 1):**
   - For any rank-2 finite-stature intersection lattice $\mathcal{L}$ with $k$ 1-dimensional subspaces, we prove the exact Möbius-inversion multiplicity factorization (`Eq. (3)`):
     $$m_V = q, \qquad m_{L_i} = q(q - 1), \qquad m_0 = q(q - 1)(q - k + 1),$$
     with **sharp positivity threshold $q \ge \max(2, k)$** (`T1`, tightening Wise's general $q > \max(2r, k + 2)$), edge-restriction invariance $k_C(C) = q^2, k_C(0) = q^3 - q^2$ (`T2`), and exact total dimension $\dim \mathcal{V} = q(3q^2 - kq + k - 2)$ (`T3`).
   - Built the complete exact `36 × 36` representation $\widehat{\rho} : G \hookrightarrow \mathrm{GL}_{36}(\mathbb{Q}[u])$ on $\operatorname{Sym}^2(\mathcal{V}_{\min})$ ($\dim \mathcal{V}_{\min} = 8$) for $G = \langle a, b, t \mid [a, b] = 1, t^{-1} a t = b \rangle$, verifying with zero floats over $\mathbb{Q}[u]$:
     - exact inverse $X_t X_{t^{-1}} = I_{36}$ (`T6`), exact HNN relation $\sigma(a) X_t = X_t \sigma(b)$,
     - exact pinch-detection quadratic form `Eq. (6)` $f_e \sigma(a^{a_x} b^{b_y}) x_f = 1$ ($e \ne f$) and $b_y^2$ or $a_x^2$ ($e = f$) (`T5`),
     - exact Shalen degree law $\deg_u \widehat{\rho}(g) = k$ with rank-1 leading matrix (`lead_nnz = 4`) on reduced HNN words of lengths `k = 1, 2, 3, 4` (`t`, `t a t^-1`, `t^-1 b t`, `t a t^-1 b t`, `t a^2 t^-1 b^-1 t a t^-1`), while pinched words (`t^-1 a t b^-1`, `t b t^-1`) collapse to degree `0`.

2. **Heisenberg Double $D = H *_{\langle a \rangle} H$ & Constructive `Proposition 4.2` Rank-Tangent Filtration (`T8–T13`, Check 2):**
   - Formalized `M^j = [[1,0],[j,1]]`, pairwise distinctness of all orbit lines $\mathbb{Z}(1, j)$, and Mathieu's criterion $\langle a \rangle \cap \langle a b \rangle = \{0\}$ (`T8–T10`).
   - **Axiom-free (`[]`) general formalization of Wise's `Proposition 4.2` filtration core (`T11–T12`):** over an arbitrary type `V` with commuting maps `X, Y : V → V`, if $X^j Y(\ker X^{j+1}) \subseteq \operatorname{im} X^{j+1}$ (`Eq. (8)`), then $Y(F_j) \subseteq F_{j+1}$ for $F_j = \ker X \cap \operatorname{im} X^j$, and any centralizer $S$ of $X$ preserves every $F_j$!
   - Verified `Proposition 4.2` on concrete `4 × 4` Jordan-block commuting nilpotents $X, Y \in M_4(\mathbb{Q})$ and centralizer $S$: both $\exp(Y)$ and $S \exp(Y) S^{-1}$ become simultaneously upper unitriangular in the flag basis `[e_0, e_3, e_1, e_2]` with trivial 3-fold commutators (class $\le 3$ nilpotent -> contradicting $F_2 \cong \langle b, sbs^{-1} \rangle$).

3. **Congruence `Lemma 5.1` (Mod-3 Rigidity) & Sharp Mod-2 Counterexample (`T14–T17`, Check 3):**
   - Formalized both arithmetic branches of `Lemma 5.1`: for $S = I + 3C$, $1 + S + S^2 = 3(I + 3C + 3C^2)$ with $(1 + 3c + 3c^2) \equiv 1 \pmod 3$ (`T14`), $(1 + S + \cdots + S^{p-1}) \equiv p \pmod 3$ (`T15`), and $\det(I + 3C) \equiv 1 \pmod 3$ (`T16`), audited on `10` concrete `GL_3(Z)` cases + all 9 cofactors of $\bigwedge^2 S$.
   - Formalized the sharp mod-2 counterexample $M = \operatorname{diag}(1, -1) \equiv I \pmod 2$ (`T17`, axiom-free `[]`), swapping $\mathbb{Z}(1, 1) \leftrightarrow \mathbb{Z}(1, -1)$ in an orbit of size `2`.

4. **Purity Closure (`Lemma 2.1`) & Virtual-Primitivity Obstruction (`Proposition 7.7`, `T18–T20`, Check 4):**
   - Axiom-free (`[]`) formalization of purity closure under arbitrary intersections and transitivity (`T18`) and modular reduction purity $C \cap m A = m C$ (`T19`), plus the index-multiplicativity invariance $[A_0 : \phi(A_0)] = [A : \phi(A)] = d > 1$ ruling out virtual primitivity for any strictly ascending loop (`T20`).
