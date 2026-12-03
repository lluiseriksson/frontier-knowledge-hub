# Sweep #2418 — arXiv:2611.41221: The D-Property in Domains & Monoids & Strict PSP_{k-1}\PSP_k Hierarchy

- **Source:** Mingyang Cen, Felix Gotti, Eric Guo, Patrek Ragnarsson, *The D-property in domains and monoids*, `arXiv:2611.41221` (`math.AC`).
- **Contribution:** `contributions/2026-12-03_d_property_monoids/` (Contrib `#2349`, `OPP-2026-12-03-2441`, `LEM-2026-12-03-333315614`).
- **Key Breakthrough Beyond Paper:**
  - **NEW Exact General-$k$ Strict $\mathrm{PSP}_{k-1} \setminus \mathrm{PSP}_k$ Hierarchy ($M_k \subset \mathbb{Q}_{\ge 0}^{2k+1}$, All $k \ge 3$):** Generalized Theorem 6.1 & Proposition 6.3 from $M_3$ (`17` supports, rank `7`) to all $k \ge 3$ with $|\mathcal{F}_k| = 2^{k+1} + k - 2$ (`17, 34, 67, 132`): every $M_k$ is a reduced divisible antimatter monoid strictly satisfying $\mathrm{PSP}_{k-1}$ (via pigeonhole pure-base lemma), failing $\mathrm{PSP}_k$ with infinitely many MCDs on a $k$-element subset, and universally non-realizable by any integral domain ($2^{k-2}$ forbidden supports).
- **Verification:** Python `ALL PASS` (`275 ms`, exhaustive bitmask verification of $M_3, M_4, M_5$ + `1,025` dyadic splits of Ex. 3.8 + Ex. 5.6, SHA-256 `8462fe74cb08f137...`) + Lean 4.36.0 `20/20` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `6` axiom-free).
