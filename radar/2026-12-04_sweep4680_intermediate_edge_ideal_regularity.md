# Sweep #4680 — Regularity of Intermediate Ideals Between Powers of Edge Ideals (`arXiv:2612.06271`, Cycle #306)

- **Date:** 2026-12-04
- **Paper:** L. A. Dupont García & J. Martínez-Bernal, *Regularity of intermediate ideals between powers of edge ideals*, `arXiv:2612.06271` (`math.AC`, `math.CO`)
- **Contribution:** [#4578 — `contributions/2026-12-04_intermediate_edge_ideal_regularity/NOTE.md`](../contributions/2026-12-04_intermediate_edge_ideal_regularity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4703` | **Lemma ID:** `LEM-2026-12-04-333315666`
- **Verification:** Clean pass audit — pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`97 ms`, SHA-256 `d506f858cce336788ba1e819efee3b40a974851cf3b06742440b4f52e52c94ee`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Clique & Cone Packing Orders & Transfer Excess (`T1`–`T10`):** Exact brute-force vs closed-form verification of integral/fractional packings on $K_3, K_4, G_2$ (`nu_alpha = floor(nu*_alpha)`), colon ideal $(I(G_2)^q : \theta h) = P\mathfrak{m}$, and Table 1 excess formulas $\max\{0,(d-1)(q-4)-2\}$ ($G_d$, first failure $q=5, d=4$: $11>10$) and $\max\{0,(d-1)(q-4)-1\}$ ($E_d$, first failure $q=5, d=3$: $12>11$).
2. **10-Facet $\mathbb{RP}^2$ Characteristic-$2$ Jump (`T11`–`T12`):** Explicit construction of $\Delta$: complete 1-skeleton ($15$ edges, $2$ facets/edge), $\mathrm{rk}_{\mathbb{F}_2}(\partial_2)=9$ ($\reg H_0=4$) vs $\mathrm{rk}_{\mathbb{Q}}(\partial_2)=10$ ($\reg H_0=3$), Corollary 3.3(b) gap $=t$.
3. **Integral Discrepancy & Balanced Clique Rigidity (`T13`–`T20`):** Remark 4.4 non-symbolic weights ($\ge q+1$), Takayama budget $D=|\alpha|-2\nu=\sum\epsilon_\ell+o$ and $m=s$ boundary ($0\le 2p-2$), Proposition 5.5 symbolic bound, triangle edge independence ($\det=-2$), and Theorem 6.1 binomial convolution.
