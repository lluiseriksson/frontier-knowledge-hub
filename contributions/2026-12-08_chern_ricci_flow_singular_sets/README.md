# Research Pack: arXiv:2612.11047 (`ChernRicciFlowSingularSets`)

- **Paper:** `arXiv:2612.11047` (`math.DG`)
- **Title:** Singular sets and collapsing subvarieties in the Chern-Ricci flow
- **Authors:** Kefeng Liu, Yang Shen, Liangdi Zhang
- **Sweep / Cycle:** `SW=19936` / `Cycle #1929` / `OPP-2026-12-08-19966`

## Summary of Exact-Q & Constructive Lean Content
We formalize the analytic estimates governing collapsing subvarieties and singular sets along the Chern-Ricci flow on Hermitian/Fano manifolds: the uniform $S^1$-profile corridor $\frac{1}{2} \le b(t, y) \le \frac{3}{2}$ with unit mass $\int_{S^1} b(t, y) dy = 1$, bilateral metric equivalence $C_L^{-1} \theta \le \omega_\varepsilon(t) \le C_L \theta$ and curvature ceiling $|\mathrm{RmCh}| \le C_L$ ($C_L > 1$), maximal lifespan $T_\varepsilon = \varepsilon \in (0, \varepsilon_L)$, and uniform Hermitian determinant bounds $0 < a I \le G \le b I \implies a^n \le \det G \le b^n$ in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_chern_ricci_flow_singular_sets.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/ChernRicciFlowSingularSets.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
