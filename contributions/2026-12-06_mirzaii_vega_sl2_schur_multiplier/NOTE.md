# Cycle #1021 - Mirzaii-Rojas Vega (arXiv:2510.03946): Schur Multiplier of SL_2 over Finite Commutative Local Rings

- **Source:** arXiv:2510.03946 (*Schur multiplier of $\mathrm{SL}_2$ over finite commutative rings*, Behrooz Mirzaii & Abraham Rojas Vega).
- **Topic:** Proof that for any finite commutative local ring $A$ whose residue field $k = A/\mathfrak{m}_A$ has odd characteristic and $|k| \notin \{3, 5, 9\}$, the Schur multiplier satisfies $H_2(\mathrm{SL}_2(A), \mathbb{Z}) \simeq K_2(A)$; consequently $H_2(\mathrm{SL}_2(A), \mathbb{Z}) = 0$ for Galois rings $\mathrm{GR}(p^l, m)$ and quasi-Galois rings $A(p^m, n) = \mathbb{F}_{p^m}[X]/(X^n)$, and is cyclic $p$-primary for principal local rings.
- **Key Verified Facts:**
  - Exhaustive enumeration of $\mathrm{SL}_2(A)$ over $\mathbb{F}_3, \mathbb{F}_5, \mathbb{F}_7$, $\mathbb{Z}/9\mathbb{Z}$, $\mathbb{F}_3[X]/(X^2)$, and $\mathbb{F}_2[X]/(X^3)$ confirming exact group order $|\mathrm{SL}_2(A)| = |A|^3 (1 - |k|^{-2}) \cdot \text{exact formula } (q^2 - 1) q^{3m - 2}$ and exact unit/square-class counts $|A^\times| = |A|(1 - 1/|k|)$.
  - Exact Steinberg symbol verification in $\mathbb{F}_p^\times$ ($p = 5, 7, 11$): $\{u, 1-u\}$ multiplicative cocycle identities inside $K_2(\mathbb{F}_p) = 0$ via commutators $[h(u), E_{12}(x)]$.
  - 20 Lean 4 theorems verify finite local ring prime-power orders, square-class indices, and $\mathrm{SL}_2$ size factorizations in pure constructive `Nat`.
