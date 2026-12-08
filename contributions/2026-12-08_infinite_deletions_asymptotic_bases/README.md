# Infinite Deletions from Asymptotic Bases (`arXiv:2612.11282`)

- **Cycle:** `#1870` | **Contrib:** `#18381` | **Domain:** `math.CO` (Combinatorial Number Theory & Additive Bases)
- **Paper:** *Infinite deletions from asymptotic bases*, `arXiv:2612.11282`
- **Python Verifier:** [`verify_infinite_deletions_asymptotic_bases.py`](./verify_infinite_deletions_asymptotic_bases.py) (`python -W error`, exact rational/integer arithmetic)
- **Lean 4.36.0 Module:** [`lean/InfiniteDeletionsAsymptoticBases.lean`](./lean/InfiniteDeletionsAsymptoticBases.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Exact Basis-Order Destruction (`Thm. main`):** For every integer $k \ge 3$, there exists an asymptotic basis $A_k \subseteq \mathbb{N}$ of exact order $k$ ($\Sigma_{\le k}(A_k) = \mathbb{N}$, $|\mathbb{N} \setminus \Sigma_{\le k-1}(A_k)| = \infty$) such that every infinite $B \subseteq A_k$ contains a $3$-element subset $D$ whose removal leaves infinitely many integers unrepresented even in $\Sigma_{\le k+1}(A_k \setminus D)$.
2. **Shift-Homogeneous Bijection (`Lem. trans`):** Writing $S_A = \{1\} \cup \{a+1 : a \in A\}$ and $D+1 = \{d+1 : d \in D\}$, bounded-length sums satisfy exact equivalence
   $$n \in \Sigma_{\le j}(A \setminus D) \iff n + j \in j(S_A \setminus (D + 1)).$$
3. **Balanced Sum Representation Density (`Lem. select`):** For multiples of $m$ above threshold $L \ge 3.9\, U$ within window $0.4 L \le x < y \le 0.6 L$, representation counts obey $r(L) \ge L / (100 m)$, verified via finite exact-$j$ sumset enumeration.
