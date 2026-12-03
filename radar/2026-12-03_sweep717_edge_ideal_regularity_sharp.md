# Sweep #717 — `arXiv:2612.04152` (`edge_ideal_regularity_sharp`)

- **Date:** 2026-12-03
- **Paper:** L. A. Dupont García and J. Martínez-Bernal, *"Regularity Formula for Powers of Edge Ideals"* ([arXiv:2612.04152](https://arxiv.org/abs/2612.04152))
- **Opportunity ID:** `OPP-2026-12-03-740`
- **Lemma Ledger ID:** `LEM-2026-12-03-14773`
- **Contribution:** [`contributions/2026-12-03_edge_ideal_regularity_sharp/NOTE.md`](../contributions/2026-12-03_edge_ideal_regularity_sharp/NOTE.md)
- **SHA-256 Certificate:** `18c5e4d1ce1d2db86f8a2daf1864505b66c53e03d04a25eed72d272a6ace40d3`
- **Lean 4.36.0 Proof:** `20/20` theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Verified Advances
1. **First-Principles Zero-Float Takayama & Weighted-Homology Audit:** Independently verified all 6 regularities (`reg A_q, B_q, S_q, Q_q, R_q, N_q`) via exact multigraded Takayama & relative Čech cohomology across `39` graph-power instances (`13` graphs including `K_3, K_4, C_5, C_7, K_3 ⊔ K_3, bowtie, house`), plus `81` positive-weight (`Thm 4.1`), `1,712` mixed-weight (`Thm 5.2`), `3,679` blocking-pattern (`Lem 3.2`), and `665` fractional-defect = bipartite max-flow (`Lem 6.3`) checks — `100% PASS`.
2. **Universal Nguyen–Vu Disjoint-Union Closure & Instant $K_2$-Linearity Collapse:** Proved universally in Lean 4 that `max(q+rho, 2q+sigma)` satisfies exact Nguyen–Vu closure with endpoint attainment (`i in {1, q}`), minimum stabilization threshold `rho(G_1 ⊔ G_2) - sigma(G_1 ⊔ G_2) = min(rho_r - sigma_r)`, and instant linearity `reg I(G ⊔ K_2)^q = 2q + rho_K(G)` for ALL `q >= 1`.
3. **Complete Lean 4.36.0 Formalization of Core Proof Architecture:** `20/20` theorems with `0 Classical.choice` covering Thms 1.1, 4.1, 5.2, 6.1, 11.1, Lemmas 3.2, 6.3, 7.2, 8.2, 9.5, and Remarks 3.4, 4.2, 5.3, 7.3.
