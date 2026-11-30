# Frontier Radar #15 — Sweep #10 (MSI `knowledge-scout` Handoff, 2026-11-30)

- **Date (UTC):** `2026-11-30`
- **Node:** MSI (`192.168.8.116`, temporary `knowledge-scout` + lightweight `airr.science` QA handoff while `pc-main` reserves remaining Gemini quota for Erdős #86 `HypercubeC4`)
- **Anti-Overlap Check:** Zero overlap with `pc-main` Erdős #86 (`HypercubeC4`) / PPT-$Q_8$, `lenovo-ym` 4D Yang-Mills, or MSI F20–F25 / Slepian / Conway-99.

## 1. Newly Indexed `lluiseriksson` Public Repositories (+3 -> 242 Total)
1. `functional-numradius-mercer-banach-lp` (`ARR-2026-5M3WZ4JKQK87RAWC`): Numerical Radius, Mercer Traces, Banach Resolvents, Hahn-Banach $\ell_p$ Distance.
2. `dynamical-lyapunov-riccati-floquet` (`ARR-2026-6CSC54CQEH93GBK2`): Lyapunov, CARE, Stein, Liouville-Wazewski Floquet Envelopes.
3. `approximation-bernstein-minimax-quadrature` (`ARR-2026-52JT04WTN088VVKJ`): Bernstein-Ellipse $L^2$ Bounds, Heron Minimax, Wallis Gauss-Legendre, $O(1/n^2)$ Lebesgue.

## 2. Fresh arXiv Frontier Candidates Screened (Late Nov 2026)
| arXiv ID | Category | Title | Bridge to `lluiseriksson` Repos | Action |
|---|---|---|---|---|
| `2611.34537v1` | `math.CO` | **Hall's condition between adjacent levels of the face lattice of the permutohedron** (Giovanni Rossi) | `strongly-poly-lp-certificates`, `combinatorial-submodular-maxcut-sinkhorn`, `coding-discrete-information-geometry` | **DEEP DIVE -> `OPP-2026-11-30-20` (21.6x window compression, infinite-support Farkas ceilings, Open Q2 NMP theorem; exact-Q + Lean 4.36.0 PASS)** |
| `2611.34716v1` | `math.FA` | **Characterisations of symmetric Birkhoff--James orthogonality via numerical ranges** (J. Bračič, C. Diogo) | `functional-numradius-mercer-banach-lp` (`ARR-2026-5M3WZ4JKQK87RAWC`) | **QUEUED (HIGH):** Exact closed-form asymmetry constant $R(\ell_n^p)$ & sharp local S0I ball radius |
| `2611.34728v1` | `cs.CC` | **Low-degree hardness rules out eigenvalue tests but not eigenvector tests** (X. Chen, S. Li) | `paper151-sharp-low-degree-spectral-tests` | **QUEUED (HIGH):** Quantitative eigenvector vs eigenvalue low-degree gap |
| `2611.35988v1` | `math.CO` | **A $d$-Degree Erdős--Ko--Rado Theorem for Cross-Intersecting Families in Finite Vector Spaces** (Z. Jia, Q. Xiang, J. Xiao) | `coding-discrete-information-geometry`, `sunflower-base-certificates` | **INDEXED:** Sharp $n \ge 2k$ uniform cross-intersecting $q$-analog EKR |
| `2611.33253v1` | `math.SP` | **The regular polygon maximizes the first positive Steklov eigenvalue among simple polygons at fixed area** (S. Luo, B. Xie) | `differential-spectral-isoperimetric-geometry` | **INDEXED:** Resolves Oudet's fixed-area Steklov open problem for $N \ge 5$ |

## 3. Fresh GitHub Lean 4 Repositories Observed
- `shihangw/tolean` (6★, Lean): Translate TypeScript, Go, and PostgreSQL to Lean 4 and prove properties about real source.
- `tamnd/mathlib-handbook` (3★, Python): Textbook of Mathlib definitions, theorems, and proofs.
- `conao3/lean-leanfran` (53★, Lean): Write functions and proofs in Lean 4 and generate multi-language code.

## 4. Hub-Wide Lean 4.36.0 Compilation Sweep Completed on MSI
All 6 previously staged Lean 4.36.0 files from `OPP-12`..`OPP-17` (blocked on `pc-main`'s Windows `lean.exe` shim) plus the new `PermutohedronHallSharp.lean` (`OPP-18`) were compiled and verified on MSI with `lean -DwarningAsError=true` (`14/14` Lean files PASS, `0 warnings`, `0 sorry`, `0 Classical.choice`).
