# Explicit Limit Varieties of Groups of Exponent $p^2$ (`arXiv:2612.11108`)

- **Paper:** *Explicit limit varieties of groups of exponent $p^2$* — Zidong Gao, Miaomiao Ren (`math.GR`).
- **Core results verified:**
  1. **Heisenberg/class-$2$ exterior acting group $S(V) = V \oplus \Lambda^2 V$ (`Section 1.1`):** Over $V = \mathbb F_p^n$ (odd prime $p$), multiplication $(a,c)(b,d) = (a+b,\, c+d+\frac{1}{2}a\wedge b)$ satisfies associativity, $(a,c)^m = (ma,mc)$ yielding exponent $p$, exact commutator $[(a,c),(b,d)] = (0, a\wedge b)$, and order $|S(V)| = p^{n+\binom{n}{2}}$.
  2. **Even exterior units $X(c) = \prod_{i<j}(1 + c_{ij} e_i\wedge e_j)$ (`Section 1.2`):** Verified commutative multiplicative homomorphism $X(c+d) = X(c)X(d)$ inside $\Lambda^{\mathrm{even}}(\mathbb F_p^n)$ and alternating rank-$n$ completion trace functional $\Phi$.
  3. **Finite $p$-group limit generators $O_{p,n}$ (`Theorem 1.1`):** Verified semidirect exponent-$p^2$ structure in $(B^*/N) \rtimes S(V) \in \mathfrak B_p \mathcal T_p$ and exact parameter growth for odd $p \in \{3, 5\}$.
- **Artifacts:**
  - Exact $\mathbb F_p$ group & exterior algebra verifier: [verify_limit_variety_exponent_p_squared.py](./verify_limit_variety_exponent_p_squared.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [LimitVarietyExponentPSquared.lean](./lean/LimitVarietyExponentPSquared.lean)
