# Rota's Basis Conjecture in Dimension and Characteristic $p$ (`arXiv:2612.11136`)

- **Paper:** *Rota's basis conjecture in dimension and characteristic $p$* — Eren Ercan (`math.CO`, `math.NT`).
- **Core results verified:**
  1. **Universal last basis via prescribed determinant identity (`Theorem A`, `Theorem 1.1`):** For any prime $p$ and rank-$p$ space over $\mathbb F_p$, the prescribed signed determinant polynomial satisfies $P_a(A) \equiv (-1)^{(p+1)/2}\prod_{i=1}^p \det A_i \pmod p$ for all $a \in [p]^{p-1}$, yielding an invertible cofactor normal matrix $H_\sigma$ whose placement respects $p-1$ marked entries and completes every last basis.
  2. **Sharp prime & prime-square divisibility of signed $1$-factorizations (`Theorem C`):** On connected simple $r$-regular bipartite graphs of width $m > (r-1)^2$, the gcd $g_r(m)$ of signed $1$-factorization counts vanishes mod $\ell$ iff $r \ge 2\ell - 1$ and mod $\ell^2$ iff $r \ge 3\ell - 2$ or $(\ell,r)=(2,3)$, attaining $(g_3, g_4, g_5) = (4, 8, 384)$.
  3. **Rank-oracle whole-row threshold (`Theorem D`):** The number $K(n)$ of whole rows placable on rank queries satisfies $\lceil n/2\rceil \le K(n) \le \lfloor n/2\rfloor + 1$, forcing $K(2m+1) = m+1$ for every odd rank.
- **Artifacts:**
  - Exact $\mathbb F_p$ & signed determinant verifier: [verify_rota_prime_characteristic_basis.py](./verify_rota_prime_characteristic_basis.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [RotaPrimeCharacteristicBasis.lean](./lean/RotaPrimeCharacteristicBasis.lean)
