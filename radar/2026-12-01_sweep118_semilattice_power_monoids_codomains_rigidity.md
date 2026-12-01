# Radar Sweep #118 — Reduced Power Monoids of Semilattices (`arXiv:2611.38655`)

- **Date:** 2026-12-01
- **Source:** Stefano Bonzio & Laura Cossu, *"Isomorphisms of reduced power monoids of semilattices"* (`arXiv:2611.38655`, `math.RA` / `math.GR`)
- **Opportunity ID:** `OPP-2026-12-01-140`
- **Contribution #131:** [`contributions/2026-12-01_semilattice_power_monoids_codomains_rigidity/NOTE.md`](../contributions/2026-12-01_semilattice_power_monoids_codomains_rigidity/NOTE.md)
- **Target Repos:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/algebra-formal`

## Summary of Unconditional Contributions
1. **Exact IFF Structural Characterization of Reduced & Commutative Codomains (Generalizing `Proposition 4.7`):** Proves for **every** semilattice $H$ with identity: (a) every codomain $K$ with $\mathcal{Q}(H) \cong \mathcal{Q}(K)$ is reduced ($|K^\times| = 1$) $\iff F(H) = \varnothing$ (no free nodal element); (b) every codomain $K$ is commutative $\iff H \setminus \{1_H\}$ has no non-join CJ-twin pair; (c) a rectangular band $I \times J$ (`Remark 4.5`) is breakable $\iff \min(|I|, |J|) = 1$ (left-zero or right-zero), with explicit deletion-and-inflation construction $Y = H \setminus \{1_H, a\}, B_b = L_2$. Doubles coverage over `Proposition 4.7` at $n = 6$ ($2 \to 4$, incl. $C_2 \times C_3$) and nearly quadruples it at $n = 7$ ($4 \to 15$).
2. **Canonical $\Gamma$-Block Ordinal-Sum Decomposition & Multinomial $m!$-Families:** Proves order-convexity of every connected component of $\Gamma(H)$, giving $H \setminus \{1_H\} = B_1 \oplus \dots \oplus B_m$. Block permutations yield at least $\frac{m!}{m_1! \cdots m_k!}$ non-isomorphic semilattices with isomorphic reduced power monoids and embed $\prod S_{m_j}$ into $\mathrm{WAut}_1(H)$ (witnessed by $D \oplus D$ at $n = 7$: $F(H)=\varnothing$, 0 non-join CJ-twins, $|\mathrm{Aut}|=4 < 8 = |\mathrm{WAut}_1|$).
3. **Internal CJ-Module Swaps & Sharp Threshold $n = 7$ for $\Gamma$-Indecomposable Counterexamples:** Complete exhaustive census of all `78` semilattices with identity of order $n \le 7$ (`1, 1, 1, 2, 5, 15, 53` $\to$ `1, 1, 1, 2, 4, 11, 38` $\mathcal{Q}$-classes): `Example 5.9` is the unique colliding pair at $n = 5$; all `3` colliding classes at $n = 6$ are global $\Gamma$-block permutations; and **$n = 7$** is the exact minimum order of a $\Gamma$-indecomposable counterexample, realized uniquely by the Aut-rigid pair `SL#14 ↔ SL#22` ($|\mathrm{Aut}| = |\mathrm{WAut}_1| = 2$, $3$ vs $2$ atoms).
4. **Zero-`Classical.choice` Lean 4.36.0 Formalization:** `9/9` theorems (**`8/9` literally 0-axiom**), covering constructive rectangular-band dichotomy, $\Gamma$-convexity, condition-`(C)` transfer, and 4 kernel certificates (`SL#14 ↔ SL#22`, $C_2 \times C_3$, $D \oplus D$, $N_5$ left-zero Hall band).

## Verification
- **Python (zero-float):** `python -W error contributions/2026-12-01_semilattice_power_monoids_codomains_rigidity/src/verify_semilattice_power_monoids_sharp.py` -> `OVERALL: ALL PASS`, SHA-256 `99810439bc596b45f079d979ae38f655db7a79a318c72588827493fa6aced898`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `contributions/2026-12-01_semilattice_power_monoids_codomains_rigidity/lean/SemilatticePowerMonoidsSharp.lean` -> `EXIT 0`, `9/9` theorems (`8/9` literally 0-axiom), `0 sorry`, `0 warnings`, `0 Classical.choice` (`2.31s`).
