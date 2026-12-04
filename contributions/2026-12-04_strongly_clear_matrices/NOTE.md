# Exact Errata Audit, Exhaustive Table 3 Verification & Constructive Lean 4 Formalization of Romaniv–Sagan's *Strongly Clear Rings and Strongly Clear Matrices* (`arXiv:2612.05413`)

- **Paper:** Oleh Romaniv & Andrij Sagan (Ivan Franko National University of Lviv), *Strongly clear rings and strongly clear matrices over local rings and integral domains*, `arXiv:2612.05413` (`math.RA`, Dec 2026)
- **Verification:** Pure-stdlib zero-float exact verifier [`verify_strongly_clear_matrices.py`](src/verify_strongly_clear_matrices.py) (`OVERALL: ALL PASS`, `1019 ms`, SHA-256 `4f94f986d009b271998f3c349d29962bb2523b0c1025d81efef07494c579b55a`) + 20-theorem zero-dependency constructive Lean 4.36.0 proof [`StronglyClearMatrices.lean`](lean/StronglyClearMatrices.lean) (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Executive Summary

We independently audited all theorems, proofs, matrix witnesses, and all 56 exact finite-ring counts in Table 3 of Romaniv & Sagan (`arXiv:2612.05413`). We establish **four concrete errata/logical defects (`F1`–`F4`) with exact repairs**, **confirm all 56 counts of Table 3 across $M_2(\mathbb{Z}_m), T_2(\mathbb{Z}_m)$ for $m \in \{2, 3, 4, 9\}$**, and **constructively formalize the paper's universal noncommutative ring-theoretic core (`T1`–`T7`)** over an arbitrary associative ring $R$ with zero `Classical.choice`.

## Four Concrete Errata & Repairs

### F1 (Critical Formula Errors in Theorem 5(2) Proof, Line 314 — BOTH $3 \times 3$ Inverses Are Wrong)
- **Paper (lines 312–314):** For $c I_3 = U_1 + U_2$ with $U_1 = \begin{pmatrix} c & 1 & 0 \\ 0 & c & 1 \\ -1 & 0 & 0 \end{pmatrix}$ and $U_2 = \begin{pmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & c \end{pmatrix}$, line 314 asserts
  $$U_{1,\text{claimed}}^{-1} = \begin{pmatrix} 0 & 0 & -1 \\ 1 & 0 & c \\ -c & 1 & 0 \end{pmatrix}, \qquad U_{2,\text{claimed}}^{-1} = \begin{pmatrix} 0 & -c & 1 \\ -1 & 0 & 0 \\ 0 & -1 & 0 \end{pmatrix}.$$
- **Universal Refutation (`T8`):** For every $c \neq 0$, **both** products fail to equal $I_3$:
  $$U_1 U_{1,\text{claimed}}^{-1} = I_3 + c^2 E_{23} \neq I_3, \qquad U_2 U_{2,\text{claimed}}^{-1} = I_3 - 2c E_{32} \neq I_3\ (\forall\, 2c \neq 0).$$
- **Exact Universal Repair (`T7`):** Over every commutative ring $R$ (certified universally in Lean 4 over $\mathbb{Z}$):
  $$U_1^{-1} = \begin{pmatrix} 0 & 0 & -1 \\ 1 & 0 & c \\ -c & 1 & -c^2 \end{pmatrix}, \qquad U_2^{-1} = \begin{pmatrix} 0 & c & 1 \\ -1 & 0 & 0 \\ 0 & -1 & 0 \end{pmatrix}.$$

### F2 (Logical Defect in Proposition 1(3), Lines 161 & 166 — Invalid Witness $M_2(\mathbb{Z})$)
- **Paper (lines 161 & 166):** Claims *"The center of a strongly clear ring need not be clear ($M_2(\mathbb{Z})$ is $2$-good, whereas $Z(M_2(\mathbb{Z})) \cong \mathbb{Z}$ is not clear)"*.
- **Refutation (`T9`):** $M_2(\mathbb{Z})$ is **$2$-good (ordinary clear), NOT strongly clear** — as the paper's own Section 5 proves, both $\mathrm{diag}(1,3)$ (since $3 \notin \{-2,-1,0,1,2\} = \mathrm{Clear}(\mathbb{Z})$) and $A_1 = \begin{pmatrix} 0 & -2 \\ 1 & 1 \end{pmatrix}$ fail to lie in $\mathrm{SClear}_{\mathrm{ur}}(M_2(\mathbb{Z}))$. Hence the proof of Proposition 1(3) only proves *"the center of a clear / $2$-good ring need not be clear"*, leaving the strongly clear statement unproven. Moreover, we prove universally (`T4`) that the center of any local ring is local (hence clear), ruling out local-ring salvages.

### F3 (Arithmetic Error in Corollary 2(2) Proof, Line 290 — $-2$ IS $2$-Good in $\mathbb{Z}$)
- **Paper (line 290):** For $A_5 = \begin{pmatrix} 1 & 3 \\ 0 & -2 \end{pmatrix} \in T_2(\mathbb{Z})$, writes *"while $-2 \notin \{-1, 0, 1, 2\}$ rules out clean and $2$-good decompositions in $T_2(\mathbb{Z})$"*.
- **Refutation & Repair (`T10`):** In $\mathbb{Z}$, $\mathrm{Clean}(\mathbb{Z}) = \{-1, 0, 1, 2\}$ whereas $2\text{-good}(\mathbb{Z}) = \{-2, 0, 2\}$; thus **$-2 = (-1) + (-1)$ IS $2$-good in $\mathbb{Z}$**. What actually excludes $2$-good decompositions of $A_5$ in $T_2(\mathbb{Z})$ is the $(1,1)$-entry $1 \notin \{-2, 0, 2\}$ (while $-2 \notin \{-1,0,1,2\}$ excludes clean decompositions). We also formally certify the full Sylvester criterion $\begin{pmatrix} 1 & b \\ 0 & -2 \end{pmatrix} \in \mathrm{SClear}_{\mathrm{sr}}(T_2(\mathbb{Z})) \iff 3 \mid b$.

### F4 (Precision Error in Line 227 — $12 \neq 6$ Matrices in $M_2(\mathbb{F}_2)$ Lack Charpoly $(t+1)^2$)
- **Paper (line 227):** Describes the 6 matrices over $\mathbb{F}_2$ whose lifts give 96 strongly $2$-good matrices in $M_2(\mathbb{Z}_4)$ as *"the $6$ matrices over $\mathbb{F}_2$ whose characteristic polynomial is not $(t+1)^2$"*.
- **Refutation & Repair (`T11`):** Partitioning all 16 matrices in $M_2(\mathbb{F}_2)$ gives `4` with $t^2$, `2` with $t^2+t+1$, `4` with $(t+1)^2$, and `6` non-trivial idempotents with $t(t+1)$ — so **12** matrices (not 6) fail to have characteristic polynomial $(t+1)^2$. The true condition is *"characteristic polynomial in $\{t^2, t^2+t+1\}$"* (equivalently, neither $(t+1)^2$ nor $t(t+1)$), matching Theorem 3(2)'s $\mathbb{F}_4$ eigenvalue-sum exclusion of $\{0, 1\}$.

## Positive Verifications & Constructive Lean 4 Core
- **Universal Noncommutative Ring Core (`T1`–`T6`):** Constructively proves $r^{\#} \in \mathrm{comm}^2(r)$ (`T1`), full Theorem 1 equivalence $(1) \Leftrightarrow (2) \Leftrightarrow (3)$ (`T2`), Theorem 2 Pierce idempotent criterion (`T3`), Proposition 1(1) abelian $\mathrm{U}_{\mathrm{reg}} = \mathrm{S}_{\mathrm{reg}}$ + local-center invariance (`T4`), Lemma 1 $T_2(R)$ idempotent & group-inverse formulas (`T5`), and Theorem 4 bidirectional operator Sylvester criterion (`T6`).
- **Witness Suite (`T12`–`T14`):** Independently certifies $A_4 = \begin{pmatrix} 3 & 1 \\ 0 & 1 \end{pmatrix} \in \mathrm{SClear}_{\mathrm{ur}}(M_2(\mathbb{Z})) \setminus \mathrm{SClear}_{\mathrm{sr}}(M_2(\mathbb{Z}))$ (`T12`), $A_2 = \begin{pmatrix} 0 & -3 \\ 1 & 1 \end{pmatrix}$, $A_3 = U_1 + U_1^2 \in M_3(\mathbb{Z}_{(2)})$ with irreducible cubic $t^3 + 4t^2 + 3t - 4$ (`T13`), $\mathrm{diag}(1,3,3)$, and the Eisenstein family $t^n - 3t^{n-1} + 6$ ($2 \le n \le 8$).
- **All 56 Table 3 Finite-Ring Counts Confirmed (`T15`–`T20`):** Exhaustively verified all 8 rings $M_2(\mathbb{Z}_m), T_2(\mathbb{Z}_m)$ for $m \in \{2, 3, 4, 9\}$ (including all 6,561 matrices in $M_2(\mathbb{Z}_9)$ in Python, and $M_2(\mathbb{Z}_2), T_2(\mathbb{Z}_2), M_2(\mathbb{Z}_3), T_2(\mathbb{Z}_3), T_2(\mathbb{Z}_4), M_2(\mathbb{Z}_4)$ plus the exact `4 / 16` strongly $2$-good lifts of $I_2$ in Lean 4 kernel `decide`).
