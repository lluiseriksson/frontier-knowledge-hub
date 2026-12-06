# Cycle #1013 - Maarten Solleveld (arXiv:2510.17260): Twisted Equivariant K-Theory of Reductive p-Adic Group C*-Algebras

- **Source:** arXiv:2510.17260 (*Group algebras of reductive $p$-adic groups, their representations and their noncommutative geometry*, Maarten Solleveld).
- **Topic:** Proof of Theorem 6.18 and Corollary 6.20 settling the ABPS topological $K$-theory conjecture for reductive $p$-adic groups $G$, computing $K_*(C_r^*(G))$ (including torsion) as a direct sum over Bernstein blocks of $2$-cocycle twisted $W_{\mathfrak{s}}^e$-equivariant $K$-theory of compact unramified unitary character tori $X_{\mathrm{nr}}^u(L)$.
- **Key Verified Facts:**
  - Exact finite-group $2$-cocycle checks on $V_4 = \mathbb{Z}/2 \times \mathbb{Z}/2$ over $\mathbb{F}_5^*$ ($i^2 \equiv -1 \pmod 5$), verifying cocycle associativity $\alpha(g,h)\alpha(gh,k) = \alpha(g,hk)\alpha(h,k)$, twisted regular representation $T_g T_h = \alpha(g,h) T_{gh}$, and Burnside $\sum d_j^2 = |W|$ collapse from $4 \times 1^2$ untwisted irreps to $1 \times 2^2$ twisted projective irrep.
  - Exact integer Iwahori-Hecke quadratic and braid relations $(T_s - q)(T_s + 1) = 0$ and $T_1 T_2 T_1 = T_2 T_1 T_2$ in type $A_2$ ($S_3$, dimension $6$).
  - 20 Lean 4 theorems verify compact torus Euler/rank $K_0, K_1$ symmetries, Weyl-group Burnside degree sums, and $\mathbb{Z}/2$-graded Bott periodicity bounds in pure constructive `Nat`.
