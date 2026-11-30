# Frontier Radar — Sweep #32 (2026-11-30)

- **Opportunity:** `OPP-2026-11-30-47` -> **Contribution #39** (`contributions/2026-11-30_odd-cycle-tensor-cat0-tree-bounds/`)
- **Target Paper:** Emile Anand, *The Asymptotic Rank of the Five-Cycle Tensor*, `arXiv:2611.36285v1` (Nov 2026; Sections 5.3, 5.4, & 6)
- **Status:** **PROVED, VERIFIED, FORMALIZED (Lean 4.36.0, 18/18 theorems, `0 Classical.choice`)**

## Frontier Delta
Anand (`arXiv:2611.36285v1`) pinned down $\gamma_5 = 49/12$ for $C_5$ via $L + r_{e+3} \le 3S$ and test vector $3\mathbf{1} - e_i$, leaving open the odd-cycle exponent gap $m - 1 + \frac{1}{4(m-2)} \le \gamma_m \le m - 1 + \frac{1}{m+1}$ for all odd $m \ge 7$ and the Petersen graph bounds $12 \le \gamma(\mathrm{Petersen}) \le 49/4$.

We deliver four original, machine-verified theorems:
1. **Theorem 1 (All-Odd-$m$ Universal Copositive Reduction):** Generalized selection inequality $(m-3)^2 E + 2(m-3)\min_i r_i \le 4(m-2) N$ + integer test vector $v^{(m,i)} = (2m-4)\mathbf{1}_m - (m-3)e_i$ yields $E \le m - 1 + \frac{1}{4(m-2)}$ identically for ALL odd $m \ge 5$, closing Anand's Prop. 5.5 window.
2. **Theorem 2 (Exact All-Odd-$m$ Planar PSD Extremal Family):** $(A^{(m-1)/2}, B^{(m-1)/2}, C^1)$ with $a^* = \frac{4u^2-1}{4u^2}, b^* = \frac{2u+1}{4u}, h^* = \frac{\sqrt{16u^3+12u^2-1}}{8u^2} > 0$ ($u=m-2$) satisfies $J - 2P^* \succeq 0$ via an exact 2-square SOS certificate and attains exact equality for every odd $m \ge 5$.
3. **Theorem 3 (Unconditional All-Odd-$m$ Tree/$\mathbb{R}^1$/Ultrametric Resolution):** Proves $(m-3)^2 E + 2(m-3)\min_i r_i \le 4(m-2) N$ unconditionally for ALL weighted trees and ALL odd $m \ge 5$ via centroid branch divisibility ($h \nmid 2h+1$) and the exact concave-quadratic factorization $k(m-2)(m-1-2k) - (m-3)(m-2k) = (k-1)((m-2)(m-3-2k)+2(m-3)) \ge 0$.
4. **Theorem 4 (All-Odd-$m$ 3-Block Grouping Optimality, Petersen Ceiling $= 12$, & Zhou/Ptolemy Separation):** Proves $(m-2, 1, 1)$ is uniquely optimal among all 3-block groupings of $C_m$ (generalizing Anand Prop. 5.2 to all odd $m \ge 5$); proves exhaustively across all $19{,}683$ 3-block partitions of the Petersen graph that $\max \omega_{\mathbb{F}} = 12$; proves exact Zhou non-CAT(0) excess $\mathrm{LHS} - \mathrm{RHS} = m - 3 > 0$ and uniform-chord $C_7$ Ptolemy bound $< 6125/1123 < 5.46 < 49/8$.

## Artifacts & Checks
- Note: [`contributions/2026-11-30_odd-cycle-tensor-cat0-tree-bounds/NOTE.md`](../contributions/2026-11-30_odd-cycle-tensor-cat0-tree-bounds/NOTE.md)
- Python verifier (`SHA256-16: 72146df9a1ab483a`, `OVERALL: ALL PASS`, zero floats): [`src/verify_odd_cycle_cat0_tree.py`](../contributions/2026-11-30_odd-cycle-tensor-cat0-tree-bounds/src/verify_odd_cycle_cat0_tree.py)
- Lean 4.36.0 kernel (`-DwarningAsError=true`, 18/18 theorems, `0 sorry`, `0 Classical.choice`): [`lean/OddCycleCAT0TreeBounds.lean`](../contributions/2026-11-30_odd-cycle-tensor-cat0-tree-bounds/lean/OddCycleCAT0TreeBounds.lean)
