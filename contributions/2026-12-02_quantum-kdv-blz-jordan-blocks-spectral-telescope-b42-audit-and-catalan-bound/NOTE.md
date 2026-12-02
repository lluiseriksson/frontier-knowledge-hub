# Quantum KdV Jordan Blocks from Resonant BLZ Polynomials at $c = -2$: Universal Spectral Telescope, Garsia–Procesi $B_{4,2}$ Audit, and Exact Local-Pole & Catalan Certificates

## Original Author Attribution & Provenance

- **Source paper:** Ye Zhou (Institute of Systems and Physical Biology, Shenzhen Bay Laboratory), *"Jordan blocks of quantum KdV from resonant BLZ polynomials at $c = -2$"*, [arXiv:2612.01968](https://arxiv.org/abs/2612.01968) (2026).
- **Original author's core contributions (strictly credited to Ye Zhou):**
  - Proof of the intrinsic classification of even rational extensions of the radial oscillator (Theorem `th:classification`, settling Masoero–Ruzza Conjecture 5.14) and the projected-eigenvector count $b_N(\beta)$ (Corollary `cor:count`, settling Conjecture 7.10).
  - Identification of the joint local-charge algebra on each resonant sector as the dual regular representation of the Garsia–Procesi algebra $B_{g,j}$ (Theorem `th:slice`), exact largest Jordan-block size $1 + \lfloor(\sqrt{m^2+8N}-|m|)/4\rfloor$ (Corollary `cor:globaljordan`), exact first-singular-level cutoff $r = |m|/2 + 1$ (Corollary `cor:cutoff`), and sharp shifted weight $2k+2$ with Catalan leading coefficient $\mathcal{C}_{2k}$ (Theorem `blz:sharp-bound`, settling Question 3.7).

## Our Formally Verified Algebraic Core & Exact Audits (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal Spectral Telescope & Sea-Shift Identity (`blz_spectral_telescope_and_sea_shift_identity`):**
   - Proved universally for all $n \ge 0$, $Y, m \in \mathbb{Z}$, and $t \ge 0$ (cleared of $2^{-2n}$) that $Q_n(x) = H_n(x + 1/2) - H_n(x - 1/2)$ with $H_n(u) = ((u^2 - 1/4)/2)^n$ and $\sum_{i=0}^{t-1} Q_n(b + 1/2 + i) = H_n(b + t) - H_n(b)$.
2. **Exact Singular-Vector Level & Minimal Jordan-Block Level Threshold (`singular_level_and_min_jordan_level_universal`):**
   - Proved universally for all $m, w, j, N \in \mathbb{N}$ that $h(m + 2w) - h(m) = w(m + w)/2$, $N_{\min}(m, j) = j(m + 2j)$, and $j(m + 2j) \le N \iff (4j + m)^2 \le m^2 + 8N$.
3. **Exact Degree-2 Local Pole Orbit Reduction & Catalan/Transposition Bounds (`degree2_local_pole_orbit_reduction`, `catalan_leading_coeff_and_transposition_bound`):**
   - Proved algebraically that $P(z) = z^2 - 2\beta(\beta \pm 3)z + \beta^2(\beta \pm 3)(\beta \mp 1)$ solves both degree-2 Frobenius pole equations identically; proved $c_{m,m} = \mathcal{C}_m$ for all $m \ge 1$ and the connected transposition bound $v + c \le m + 2$.
4. **Independent Exact-$\mathbb{Q}$ Computational Audits (`verify_quantum_kdv_blz_jordan_blocks_sharp.py`):**
   - Reconstructed all 5 Laguerre Wronskian polynomials $P_\lambda^{(2)}(z)$ at $m=2, N=4$ by exact rational continuation, independently confirming Ye Zhou's table and the $S_1 = 2M_3 - 38$ correction to `[MR2026 v3, (7.46)]`.
   - Certified the $B_{4,2}$ Garsia–Procesi algebra at $m=0, N=8$ (graded dimensions `(1, 3, 2)`, `eq:rankslice` ranks `(6, 3, 1, 0)` $\implies$ Jordan type `(3, 2, 1)` for $I_3, I_5, I_7$), the $b_N(m)$ generating function (`b_6(2)=5`, `b_12(10)=70`, self-conjugate match at $m=0$), the unique triple-root orbit $P_{(1,1,1)}^{(5/4)}(z) = (z + 15/16)^3$, and the square moments $s_1, s_2, s_3$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_quantum_kdv_blz_jordan_blocks_sharp.py`](src/verify_quantum_kdv_blz_jordan_blocks_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 6c062cb26aaa5365`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/QuantumKdVBLZJordanBlocksSharp.lean`](lean/QuantumKdVBLZJordanBlocksSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
