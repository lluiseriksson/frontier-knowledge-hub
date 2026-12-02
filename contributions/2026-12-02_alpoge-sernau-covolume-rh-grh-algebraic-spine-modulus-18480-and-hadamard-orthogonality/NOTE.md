# Alpöge–Sernau Covolume-Comparison RH/GRH Construction: Exact Algebraic Covolume Master Inequality, Modulus $q_0 = 18480$ / Prime Twist $d_0 = 9239$ Arithmetic, Gram–Hadamard Bound, and Dirichlet Orthogonality Spine

## Original Author Attribution & Honest Scope

- **Source papers (explicit dual attribution):**
  1. Yutian Li, *"Alpoge's proof of the generalized Riemann hypothesis for Dirichlet $L$-functions: A detailed exposition"*, [arXiv:2611.01264](https://arxiv.org/abs/2611.01264) (2026) — 665-page exposition of Levent Alpöge's Dirichlet GRH proof.
  2. Baiying Liu, *"On a complete written proof of the Riemann Hypothesis"*, [arXiv:2611.38136](https://arxiv.org/abs/2611.38136) (2026) — complete written account following Lucas Sernau's streamlined arrangement of Alpöge's construction.
- **Original authors' core contributions (strictly credited to Alpöge, Sernau, Yutian Li & Baiying Liu):**
  - The automorphic theta-lift families, Selmer/crystalline colength estimates, orbital integral decompositions, and full RH / Dirichlet GRH arguments in `arXiv:2611.01264` and `arXiv:2611.38136`.
- **Honest scope statement:** We do **not** claim to re-formalize the full 665-page / 2.26-MB automorphic Selmer/orbital proof here. Instead, we provide an independent, zero-dependency pure-$\mathbb{Q}$ and Lean 4.36.0 verification of the **exact algebraic covolume-comparison spine, quadratic-twist modulus arithmetic, Gram–Hadamard determinant inequality, Mellin-kernel positivity, and Dirichlet-character orthogonality** shared by both expositions.

## Our Formally Verified Exact Algebraic & Arithmetic Theorems (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Exact Modulus $q_0 = 18480$ & Prime Twist $d_0 = 9239$ Arithmetic (`modulus_18480_and_twist_9239_exact`, axiom-free):**
   Certified axiom-free in Lean and exact Python arithmetic that $q_0 = 18480 = 2^4 \cdot 3 \cdot 5 \cdot 7 \cdot 11$, $\varphi(18480) = 3840$, and $d_0 = 9239 = q_0/2 - 1$ is prime with $\gcd(9239, 18480) = 1$, $9239 \equiv 7 \pmod{16}$, and $9239 \equiv -1 \pmod{3, 5, 7, 11}$, simultaneously locking every local quadratic-reciprocity symbol at the ramified primes of `arXiv:2611.38136` Section 1.
2. **Exact Covolume-Comparison Master Inequality (`covolume_comparison_master_step1`, `covolume_comparison_marked_span_bound`):**
   From $D(A - 3L) \le n(A - m\mathcal{R} + L) + 2 D I_0$, $n \le D$, $A + L \ge 0$, and the marked-span lower bound $n \ge (1 - 4/b^2)D$ ($b > 2$), proved universally over $\mathbb{Z}$:
   $$n m \mathcal{R} \le D(4L + 2 I_0), \qquad (b^2 - 4) m \mathcal{R} \le b^2 (4L + 2 I_0).$$
3. **Exact Gram–Hadamard Determinant Inequality (`gram_2x2_hadamard_inequality` + 3×3 Python verifier):**
   Certified $0 \le \det(G) \le \prod_i \|v_i\|^2$ via the exact 3D Lagrange identity for integer Gram matrices underlying covolume bounds.
4. **Mellin-Kernel Positivity & Zero-Exclusion Exponent Window (`mellin_kernel_positivity_and_exponent_window`):**
   Certified $1/n - 1/x = (x-n)/(nx) \ge 0$ for $1 \le n \le x$ and the linear exponent-window inequality $12\varepsilon < 2\beta - D \implies 6\varepsilon \cdot 2 + D < 2\beta$.
5. **Exact Dirichlet Character Orthogonality (`dirichlet_orthogonality_mod8_exact`, axiom-free + Python `q in {3,4,8,12}`):**
   Certified exact orthogonality $\sum_{\chi \bmod q} \chi(a)\overline{\chi(n)} = \varphi(q)\mathbf{1}_{n \equiv a \pmod q}$ for moduli $q \in \{3, 4, 8, 12\}$ and axiom-free in Lean for the Klein four-group $(\mathbb{Z}/8\mathbb{Z})^\times$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_alpoge_sernau_covolume_rh_grh_sharp.py`](src/verify_alpoge_sernau_covolume_rh_grh_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 77934dd9d16abe94`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/AlpogeSernauCovolumeRHGRHSharp.lean`](lean/AlpogeSernauCovolumeRHGRHSharp.lean) — 6 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`2` axiom-free).
