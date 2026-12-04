# Sweep #4230 — Four Exact Errata, All-56 Table 3 Certification & Constructive Lean 4 Core for Romaniv–Sagan's Strongly Clear Rings & Matrices (`arXiv:2612.05413`)

- **Date:** 2026-12-04
- **Paper:** Oleh Romaniv & Andrij Sagan (Ivan Franko National Univ. of Lviv), *Strongly clear rings and strongly clear matrices over local rings and integral domains*, `arXiv:2612.05413` (`math.RA`)
- **Contribution:** [#4130 — `contributions/2026-12-04_strongly_clear_matrices/NOTE.md`](../contributions/2026-12-04_strongly_clear_matrices/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4253` | **Lemma ID:** `LEM-2026-12-04-333315656`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`1019 ms`, SHA-256 `4f94f986d009b271998f3c349d29962bb2523b0c1025d81efef07494c579b55a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Contributions
1. **Universal Noncommutative Ring Core (`T1`–`T7`):** Constructively proves $r^{\#} \in \mathrm{comm}^2(r)$ (`T1`), full Theorem 1 $\mathrm{SClear}_{\mathrm{sr}}$ equivalence $(1)\Leftrightarrow(2)\Leftrightarrow(3)$ (`T2`), Theorem 2 Pierce idempotent criterion (`T3`), Prop 1(1) abelian $\mathrm{U}_{\mathrm{reg}}=\mathrm{S}_{\mathrm{reg}}$ + local-center invariance (`T4`), Lemma 1 $T_2(R)$ idempotent & group-inverse formulas (`T5`), Theorem 4 bidirectional Sylvester criterion (`T6`), and Theorem 5(2) $2\times 2$ & repaired $3\times 3$ scalar decompositions (`T7`).
2. **Four Concrete Errata Refuted & Repaired (`T8`–`T11`):**
   - **F1 (Line 314):** BOTH claimed $3\times 3$ inverses for $cI_3 = U_1 + U_2$ are wrong ($U_1 U_{1,\text{claimed}}^{-1} = I_3 + c^2 E_{23}$ and $U_2 U_{2,\text{claimed}}^{-1} = I_3 - 2c E_{32}$); repaired to $(U_1^{-1})_{33} = -c^2$ and $(U_2^{-1})_{12} = +c$.
   - **F2 (Prop 1(3), lines 161 & 166):** $M_2(\mathbb{Z})$ is $2$-good (clear) yet NOT strongly clear ($A_1$ and $\mathrm{diag}(1,3)$ fail $\mathrm{SClear}_{\mathrm{ur}}$), leaving the strongly clear center claim unproven.
   - **F3 (Cor 2(2), line 290):** $-2 = (-1)+(-1)$ IS $2$-good in $\mathbb{Z}$ (only $1 \notin \{-2,0,2\}$ blocks $2$-goodness of $A_5$).
   - **F4 (Line 227):** `12` (not `6`) matrices in $M_2(\mathbb{F}_2)$ fail to have charpoly $(t+1)^2$ (`t^2`: `4`, `t^2+t+1`: `2`, `(t+1)^2`: `4`, `t(t+1)`: `6`); true condition is charpoly in $\{t^2, t^2+t+1\}$.
3. **Full Witness Suite & All 56 Table 3 Counts Verified (`T12`–`T20`):** Exhaustively certifies $A_4 \in \mathrm{SClear}_{\mathrm{ur}} \setminus \mathrm{SClear}_{\mathrm{sr}}$, $A_2, A_3, \mathrm{diag}(1,3,3)$, and all 8 finite rings $M_2(\mathbb{Z}_m), T_2(\mathbb{Z}_m)$ ($m \in \{2,3,4,9\}$, including all `6,561` matrices in $M_2(\mathbb{Z}_9)$ and the exact `4/16` strongly $2$-good lifts of $I_2$ in $M_2(\mathbb{Z}_4)$).
