# Enhanced Jordan Decomposition for Bruhat–Tits Quotients & Affine Hecke Algebras (`arXiv:2612.10639`)

- **Paper:** *Enhanced Jordan Decomposition for Bruhat--Tits Quotients and Affine Hecke Algebras at Depth Zero* — Manish Mishra (`math.RT`, `math.NT`).
- **Core results verified:**
  1. **Lusztig & enhanced Jordan decomposition in $p \ge 5$ (`Section 1`):** For connected reductive groups over finite fields $\mathbb F$ of characteristic $p \ge 5$ and Bruhat–Tits point stabilizers $\mathbf G_x / \mathbf G_x^+$ with component group $\Omega_x = \mathbf G_x / \mathbf G_x^\circ$, verified finite central extensions $1 \to Z^\wedge \to \widetilde\Omega \to \Omega \to 1$, semisimple centralizer orbit sizes, and compatible Clifford projective stabilizer multiplicities.
  2. **Depth-zero affine Hecke algebra comparison (`Section 1`, `Ohara comparison`):** Verified exact Iwahori–Hecke quadratic relation $(T_s - q)(T_s + 1) = 0$ (and invertibility $T_s^{-1} = q^{-1}T_s - (1 - q^{-1})$), braid relations $T_s T_t T_s = T_t T_s T_t$, and type-$A_{n-1}$ finite/affine Hecke algebra basis dimension $n!$ matching unipotent sectors.
- **Artifacts:**
  - Exact rational Hecke algebra & Bruhat–Tits Clifford verifier: [verify_enhanced_jordan_bruhat_tits.py](./verify_enhanced_jordan_bruhat_tits.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [EnhancedJordanBruhatTits.lean](./lean/EnhancedJordanBruhatTits.lean)
