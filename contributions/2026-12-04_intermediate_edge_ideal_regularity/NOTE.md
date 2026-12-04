# Independent Verification & Constructive Formalization — `arXiv:2612.06271`

- **Target paper:** L. A. Dupont García and J. Martínez-Bernal, *"Regularity of intermediate ideals between powers of edge ideals"* (`arXiv:2612.06271`, `math.AC` / `math.CO`, December 2026)
- **Audit Outcome:** **CLEAN PASS** (all formulas, colon ideals, homological excess bounds, simplicial $\mathbb{RP}^2$ characteristic-$2$ jump, discrepancy module decompositions, and binomial counts verified rigorously), with explicit verification of the `m = s` negative-degree boundary convention in Theorem 5.3 (`V(G') = \emptyset, p \ge 1`).
- **Verification Floor:** Pure-stdlib zero-float exact verifier (`python -W error`, `OVERALL: ALL PASS` + SHA-256 certificate) and 20-theorem constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Certified Results

1. **Clique & Cone Edge Orders (Lemma 2.1(a)–(b), Proposition 3.1):**
   - Exhaustively verified exact integer edge packings $\nu_\alpha = \min\{\lfloor \sigma/2 \rfloor, \sigma-\mu\}$ and fractional edge packings $\nu^*_\alpha = \min\{\sigma/2, \sigma-\mu\}$ on $K_3$, $K_4$, and cone $G_2$ (eq. (2.2)), confirming $\nu_\alpha = \lfloor \nu^*_\alpha \rfloor$ so $I(G_d)^q = \overline{I(G_d)^q}$ for all $q \ge 1$ (`T1`–`T6`).
2. **Symbolic & Integral Counterexamples + Characteristic-$2$ $\mathbb{RP}^2$ Separation (Theorems A & B, Table 1, Corollary 3.3):**
   - Verified minimal symbolic cover weights and exact colon ideal $(I(G_2)^q : \theta h) = P\m$ for $q = 4, 5, 6$, excess identities $\max\{0, (d-1)(q-4)-2\}$ ($G_d$) and $\max\{0, (d-1)(q-4)-1\}$ ($E_d$), and first failures at $q=5$ ($d=4$ on $G_4$ with $\reg J = 11 > 10$; $d=3$ on $E_3$ with $\reg J = 12 > 11$) (`T7`–`T11`).
   - Built the explicit 10-facet triangulation of $\mathbb{RP}^2$ on $[6]$: verified complete 1-skeleton ($15$ edges, each in exactly $2$ facets, $6-15+10=1$) and computed exact boundary rank $\mathrm{rk}_{\mathbb{F}_2}(\partial_2) = 9$ ($\widetilde{H}_2 = \mathbb{F}_2$, $\reg H_0 = 4$) vs $\mathrm{rk}_{\mathbb{Q}}(\partial_2) = 10$ ($\widetilde{H}_2 = 0$, $\reg H_0 = 3$) (`T12`).
3. **Integral Discrepancy & Connecting Map Splitting (Theorem 4.2, Remark 4.4, Theorem 6.1):**
   - Verified all cover weights on $\omega f w^b h / x_i$ in $E_2$ ($\ge q+1$, `T13`–`T14`), edge independence of $K_3 \sqcup K_3$ ($\det = -2$ per triangle, `T18`), and exact binomial convolution $\sum_{b=1}^{q-3} \binom{q+2-b}{5}\binom{b+d-2}{d-1} = \binom{q+d+1}{d+5}$ (`T19`).
4. **Disjoint Cliques Rigidity & Negative-Degree Boundary (Theorems C, 5.3, 5.4, Prop 5.5):**
   - Verified Takayama budget identity $D = |\alpha| - 2\nu = \sum_{\ell=1}^u \epsilon_\ell + o$ and $|\alpha| + r \le 2q + m - 2$ (`T15`), the $m = s$ negative-degree boundary $0 \le 2p - 2$ (`T16`), Proposition 5.5's symbolic upper bound on $E_d$ (`T17`), and clique rigidity scaling (`T20`).

---

## Verification Evidence
- **Zero-float Python verifier:** `src/verify_intermediate_edge_ideal_regularity.py` (`python -W error`) -> `OVERALL: ALL PASS`, `ELAPSED_MS: 97`, SHA-256 `d506f858cce336788ba1e819efee3b40a974851cf3b06742440b4f52e52c94ee`.
- **Lean 4.36.0 proof:** `lean/IntermediateEdgeIdealRegularity.lean` (`lean -DwarningAsError=true`) -> 20/20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`.
