# Radar Sweep #117 — Ghazal Tournament `d++(T)`: Near-Extremal Triangle-Spiked Chains & Exact Enumeration (`arXiv:2611.41216`)

- **Date:** 2026-12-01
- **Target:** Salman Ghazal, *Counting tournaments by the sum of their second out-degrees* (`arXiv:2611.41216`)
- **Contribution:** [`contributions/2026-12-01_tournament-dpp-near-extremal-triangle-spiked-chains-and-exact-enumeration/NOTE.md`](../contributions/2026-12-01_tournament-dpp-near-extremal-triangle-spiked-chains-and-exact-enumeration/NOTE.md)
- **Key Breakthroughs:**
  1. **Exact Classification & Closed-Form Enumeration of Near-Extremal Atoms (`d++(C) = 2m - 2`):** Classifies all near-extremal strong tournament atoms as canonical **triangle-spiked chain tournaments** $\mathrm{SpCh}_m(P, p)$, proving universally in Lean 4 that $\dpp = 2m - 2$, $t_3 = m - 1$, and exact closed form $s(m, 2m - 2) = (m - 2) \cdot 2^{m - 7}$ for $m \ge 6$ (`1` for $m = 5$), stratified across the exact $(m - 4)$ near-upset score classes ($2^{m-6}$ at endpoints, $2^{m-7}$ interior).
  2. **Exact 1-to-1 Bijection & Extension of Table `tab:s`:** Exhaustive vertex-extension closure proves an exact bijection with $\mathrm{SpCh}_m(P, p)$ across all $1 + 2 + 5 + 12 + 28 + 64 = 112$ near-extremal atoms for $m = 5 \dots 10$, extending Ghazal's Table `tab:s` to $s(10, 18) = 64$.
  3. **Sharp Separation of `d++` from Directed-Triangle Count `t_3`:** Proves $\dpp = 2m - 2 \implies t_3 = m - 1$ while certifying axiom-free in Lean 4 that $B_5$ ($\dpp=8$) and $D_5$ ($\dpp=9$) share both score $(1,2,2,2,3)$ and $t_3 = 4$.
- **Verification:** Python `SHA256-16: 7997b9098cff22e8` (`1.79s`, `AST 0/0/0`), Lean 4.36.0 `TournamentDppNearExtremal.lean` (6/6 theorems, 1 axiom-free, `1.91s`, `0 Classical.choice`).
