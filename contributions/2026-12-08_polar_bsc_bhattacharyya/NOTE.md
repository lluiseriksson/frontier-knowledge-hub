# Recurrent and Exact Formulas for Polar-Code Bhattacharyya Parameters over Memoryless BSC (Cycle #1482)

- **Source paper:** `arXiv:2612.07288` (*Recurrent and Exact Formulas for Bhattacharyya Parameters of Coordinate Channels of a Polar Code Constructed over a Memoryless BSC*, S. G. Kolesnikov, V. M. Leontiev)
- **Verification suite:** [verify_polar_bsc_bhattacharyya.py](verify_polar_bsc_bhattacharyya.py) (exact `fractions.Fraction` / $\mathbb{F}_2$ combinatorics, zero float, SHA-256 certificate)
- **Lean 4.36.0 formalization:** [PolarBscBhattacharyya.lean](lean/PolarBscBhattacharyya.lean) (20 constructive `Init`-only theorems, 0 sorry, 0 classical/quotient axioms)

## Mathematical Summary

For a binary symmetric memoryless channel $\mathrm{BSC}(p)$ and Arikan polarization matrix $G_{2^n} = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}^{\otimes n}$, the coordinate-channel Bhattacharyya parameter $Z(W_{2^n}^{(i)}[p])$ admits exact algebraic reductions avoiding $2^{2N}$ summation:

1. **Channel-Transition Descent Recurrence (Theorems 1 & 2, Corollary 2):**
   Setting $q(p) = 2p - 2p^2$ satisfies $1 - 2q(p) = (1-2p)^2$, and $s$-fold composition gives $q_s(p) = \frac{1}{2}(1 - (1-2p)^{2^s})$ with $1 - 2q_s(p) = (1-2p)^{2^s}$. For $1 \le i \le 2^{n-s}$:
   $$Z\!\left(W_{2^n}^{(i)}[p]\right) = Z\!\left(W_{2^{n-s}}^{(i)}\!\left[\tfrac{1}{2}\big(1-(1-2p)^{2^s}\big)\right]\right), \qquad F^{(j)}_{n,i,z}(p) = \sum_{k=0}^{2^{n-1}} f^{(j)}_{n-1,i,z'}(k)\,q^k(1-q)^{2^{n-1}-k},$$
   while even-indexed coset enumerators obey discrete binomial weight convolution $f^{(j)}_{n,2s,z}(k) = \sum_{k'+k''=k} f^{(j)}_{n-1,s,z'}(k') f^{(j)}_{n-1,s,z''}(k'')$.

2. **Block-Symmetry Involution & Exact Subset Cardinalities (Lemma 1):**
   Partitioning balanced even-weight block vectors $M(t_1,\dots,t_{2^m}; f_1,\dots,f_{2^m}) = S \cup N_0 \cup N_1$ via the earliest nonsymmetric inner coordinate swap establishes a bijection $N_0 \leftrightarrow N_1$, giving exact counts
   $$|V_j(t_1,\dots,t_{2^m}; f_1,\dots,f_{2^m})| = \frac{1}{2}\!\left(\prod_{k=1}^{2^m}\binom{2^{n-m}-1}{2t_k-f_k} + (-1)^{j+\sum t_k}\prod_{k=1}^{2^m}\binom{2^{n-m-1}-1}{t_k-f_k}\right).$$

3. **$O(N)$-Addition Exact Closed Forms at $i = 2^m \pm 1$ (Theorem 3) & Additive Bases (Lemma 1/Section 2):**
   With $A = \frac{1}{2}(1 + (1-2p)^{2^{n-m}})$, binomial parity splitting collapses $A(0) = A$ and $A(1) = p^{-1}(1-p)(1-A)$, yielding the square-free rational/quadratic closed forms for $Z(W_{2^n}^{(2^m+1)})$ and $Z(W_{2^n}^{(2^m-1)})$ alongside explicit Arikan row decompositions (Theorem 4).
