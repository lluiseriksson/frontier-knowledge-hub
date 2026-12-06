# Immersions of $C_2$-Projective Spaces via $KR$-Theory (arXiv:2604.25260)

- **Authors:** Manyi Guo, Jackson Morris, Alex Waugh (University of Washington), Albert Jinghui Yang (University of Pennsylvania), *Immersions of $C_2$-projective spaces via $KR$-theory*, arXiv:2604.25260 (`math.AT`, `math.KT`).
- **Core Results:**
  1. **Equivariant Immersions via Atiyah Real $K$-Theory (`Theorem main:immersions`):** Studies the projectivizations $P(n\rho) = S(n\rho)/\Sigma_2$ of multiples of the $C_2$-regular representation $\rho = 1 + \sigma$. Computing $KR^*(B_{C_2}\Sigma_2)$ via the Bhattacharya–Waugh–Zeng–Zou geometric filtration and Meier–Shi–Zeng localized slice spectral sequence, pushing forward along realification $KR^0(X) \to KO_{C_2}^0(X)$, and proving an equivariant bundle cancellation theorem (`Theorem thm:C2Cancellation`), proves that for every $n \ge 1$ there exists a $C_2$-equivariant immersion
     $$P(n\rho) \looparrowright 2^{\phi(2n-1)}\rho,$$
     where $\phi(m) = \#\{s \in \mathbb{Z} : 0 < s \le m,\; s \equiv 0,1,2,4 \pmod 8\}$ is the classical James function.
  2. **Equivariant James Periodicity (`Theorem thm:C2JamesPeriodicity`):** For each $n > 1$ and $k \in \mathbb{Z}$, proves a stable equivalence of equivariant stunted projective spaces
     $$\Sigma^{2^{\phi(2n-1)}\rho} P_{k\rho}^{(k+n)\rho} \simeq P_{(k+2^{\phi(2n-1)})\rho}^{(k+2^{\phi(2n-1)}+n)\rho}.$$
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_gmwy_kr_immersion_c2_projective.py`) computing exact James function values $\phi(m)$ across $m = 1 \dots 80$, verifying $\phi(m+8) = \phi(m) + 4$, $2^{\phi(2n-1)}$ equivariant bundle-order bounds vs the crude $2^n$ upper bound (confirming $2^{\phi(2n-1)} < 2^n$ improvement for all $n \ge 3$), exact Hurwitz–Radon periodicity residues $\{0,1,2,4\} \pmod 8$, and stunted $C_2$-projective dimension shifts.
  - Axiom-free Lean 4.36.0 formalization (`GmwyKrImmersionC2Projective.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
