# Sweep #250 — Alpöge–Sernau Covolume-Comparison RH/GRH Algebraic & Arithmetic Spine (`arXiv:2611.01264` & `arXiv:2611.38136`)

- **Date (UTC):** 2026-12-02T06:44:58Z
- **Original authors:** Yutian Li ([arXiv:2611.01264](https://arxiv.org/abs/2611.01264)) & Baiying Liu ([arXiv:2611.38136](https://arxiv.org/abs/2611.38136)), expounding Levent Alpöge & Lucas Sernau
- **Contribution:** `contributions/2026-12-02_alpoge-sernau-covolume-rh-grh-algebraic-spine-modulus-18480-and-hadamard-orthogonality` (#229)
- **Honest scope:** Verifies the exact algebraic covolume-comparison master inequality, modulus $q_0=18480$/prime twist $d_0=9239$ arithmetic, Gram–Hadamard bound, Mellin positivity, and Dirichlet orthogonality spine (does not claim to re-formalize the full 665-page/2.26-MB Selmer/orbital proof).
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 77934dd9d16abe94`; Lean 4.36.0 `6/6`, `0 Classical.choice`, `2` axiom-free):**
  - Axiom-free certification of $q_0 = 18480 = 2^4\cdot 3\cdot 5\cdot 7\cdot 11$, $\varphi(18480)=3840$, and prime $d_0 = 9239 \equiv 7\pmod{16}, \equiv -1\pmod{3,5,7,11}$.
  - Universal algebraic covolume-comparison bounds $n m\mathcal{R} \le D(4L+2I_0)$ and $(b^2-4)m\mathcal{R} \le b^2(4L+2I_0)$.
  - Exact 2D/3D Gram–Hadamard determinant inequality, Mellin-kernel positivity, and Dirichlet orthogonality (`q=3,4,8,12`; mod-8 axiom-free in Lean).
