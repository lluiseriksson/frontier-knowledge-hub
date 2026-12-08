# Difference Families of Block Size $6$ over Non-Abelian Groups (`arXiv:2612.11212`)

- **Paper:** *Difference families of block size $6$ over non-abelian groups* — Xiao-Nan Lu (`math.CO`).
- **Core results verified:**
  1. **Short base block structure (`Theorem 1.1`):** For any group $G$ of odd order, subgroup $N \le G$, and $(G,N,6,1)$ relative difference family with $f$ full and $s$ short base blocks, $|G| - |N| = 30f + 10s$. Every short base block translates to $H \cup Hb$ for a non-normal subgroup $H$ of order $3$ ($b^{-1}Hb \ne H$), yielding $2s$ distinct non-normal order-$3$ subgroups.
  2. **Arithmetic order characterization (`Theorem 1.2`):** An odd multiple of $3$, $n$, is the order of a group admitting a non-normal subgroup of order $3$ iff $27 \mid n$, or $p \mid n$ for some prime $p \equiv 1 \pmod 3$, or $p^2 \mid n$ for some prime $p \equiv 2 \pmod 3$.
  3. **Spectrum below $1000$ (`Theorem 1.3`):** Exact verification of all $18$ point-regular orders ($v \equiv 21 \pmod{30}$, $v \ne 81$) and $19$ $1$-rotational orders ($n = v-1 \equiv 15 \pmod{30}$, $n \notin \{75, 105\}$), plus explicit non-abelian semidirect product $\mathbb{F}_q \rtimes \mathbb{Z}_3$ multiplication and stabilizer verification.
- **Artifacts:**
  - Exact zero-float verifier: [verify_k6_nonabelian_difference_families.py](./verify_k6_nonabelian_difference_families.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [K6NonabelianDifferenceFamilies.lean](./lean/K6NonabelianDifferenceFamilies.lean)
