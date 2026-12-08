# Bounding $|\mathrm{Aut}(\mathcal C)| \le 2$ for Any Self-Dual $[72,36,16]$ Code (`arXiv:2612.10610`)

- **Paper:** *The automorphism group of a self-dual $[72, 36, 16]$ code has order at most $2$* — Jae-Hyun Baek, Jon-Lark Kim (`cs.IT`, `math.CO`).
- **Core results verified:**
  1. **Extremal doubly-even bound & unique Gleason weight enumerator (`Section 1`, `Lemma 2.1`):** For any binary self-dual $[72,36,16]$ code $\mathcal C$, $d \le 4\lfloor 72/24\rfloor + 4 = 16$, and its Gleason weight enumerator satisfies $A_{16}=249849, A_{20}=18106704, \dots, A_{72-i}=A_i$, summing to $2^{36}$.
  2. **Residual $[56,21,16]$ code & isometric $14$-dimensional orthogonal quotient (`Lemma 2.1`):** Fix $c\in\mathcal C$ of weight $16$ with support $S$ and complement $T$ ($|T|=56$). Then $\mathcal C^T = \mathcal E_{16}$, $\dim\mathcal C_S = 36 - 15 = 21$, every nonzero $y \in \mathcal C_S^\perp$ satisfies $\mathrm{wt}(y) \ge 16 - \min(\mathrm{wt}\,v, 16-\mathrm{wt}\,v) \ge 8$, and $\mathcal Q = \mathcal C_S^\perp / \mathcal C_S$ carries the nondegenerate quadratic form $q(y+\mathcal C_S) = \frac{1}{2}\mathrm{wt}(y)\bmod 2$ isometric to $\mathcal E_{16}/\langle \mathbf 1_{16}\rangle$.
  3. **Triangular graph $T(16)$ obstruction for order-$5$ automorphisms (`Proposition 1.1`):** The $\binom{16}{2} = 120$ pairs in $S$ induce a triangular graph $T(16)$ with $\frac{120 \cdot 28}{2} = 1680$ edges (verified directly alongside the explicit $8$-invariant weight-distribution equations for $\mathcal C_S$ and $[24,12,8]$ binary Golay $\mathcal G_{24}$ model).
- **Artifacts:**
  - Exact integer linear-code & Gleason enumerator verifier: [verify_aut_self_dual_72_code.py](./verify_aut_self_dual_72_code.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [AutSelfDual72Code.lean](./lean/AutSelfDual72Code.lean)
